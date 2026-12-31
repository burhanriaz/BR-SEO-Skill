---
title: Adding JSON-LD in Next.js and React without hydration issues
description: Render JSON-LD from server components in Next.js, escape it safely, keep values stable between server and client, and avoid client-only markup.
date: 2026-12-31
cluster: Structured Data
tags: json-ld, next.js, react, hydration, structured data
photo_query: code on monitor
photo_alt: Code editor on a computer monitor showing a component file
---
In Next.js, render JSON-LD as a plain `<script type="application/ld+json">` inside a server component (a `page` or `layout`), build it from the same data the page displays, and serialize it with `JSON.stringify` plus an escape for `<`. Server components don't re-render on the client, so the markup can't drift during hydration, and it lands in the raw HTML that every crawler reads.

## Key takeaways

- Next.js recommends a native `<script>` tag in `layout` or `page` components, not `next/script` and not the Metadata API.
- Escape `<` as `\u003c` before inserting JSON with `dangerouslySetInnerHTML`. `JSON.stringify` alone doesn't stop a `</script>` breakout.
- Keep JSON-LD in server components. Values computed at render time (`new Date()`, random IDs, locale formatting) are the usual source of mismatches in client components.
- React 19 doesn't hoist inline scripts to `<head>`. That's fine: Google reads JSON-LD in the body.
- A client-only SPA puts JSON-LD in the DOM only after JavaScript runs. Google renders it; many other parsers never see it.

## Why hydration is the wrong place for structured data

Hydration is React attaching event handlers to HTML the server already sent. To do that, React renders the client components again in the browser and expects the same output. If a component produces different text on the server and on the client, React logs a hydration error and may re-render that part of the tree.

JSON-LD has no event handlers and needs no interactivity. It's data. So the cleanest approach is to keep it out of the hydration process entirely. In the App Router, React Server Components do exactly that: their output is rendered on the server and sent as finished markup, and the browser never runs that component's code again. A JSON-LD block rendered in a server component can't produce a hydration mismatch, because there's no second render to disagree with.

That's also the best place for search. Content in the initial HTML is read by Google at crawl time, by Bing, by social scrapers and by AI crawlers that don't run JavaScript. Google's documentation on [generating structured data with JavaScript](https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript) says Google can process JSON-LD added to the DOM during rendering, but it also warns that dynamically generated Product markup can make Shopping crawls less frequent and less reliable.

## The pattern Next.js documents

The [Next.js JSON-LD guide](https://nextjs.org/docs/app/guides/json-ld) (last updated March 2026) shows a native script tag in the page component, with `<` replaced by its Unicode escape. A small reusable component keeps that rule in one place:

```typescript
// app/components/json-ld.tsx (no 'use client': this stays a server component)
import type { Thing, WithContext } from 'schema-dts'

export function JsonLd<T extends Thing>({ data }: { data: WithContext<T> }) {
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{
        __html: JSON.stringify(data).replace(/</g, '\\u003c'),
      }}
    />
  )
}
```

`schema-dts` is an optional community package of TypeScript types for schema.org. It catches misspelled property names at build time, which is about the cheapest validation there is. If you don't want the dependency, type `data` as `Record<string, unknown>`.

Use it in a page, with data from the same fetch that renders the visible content:

```typescript
// app/products/[slug]/page.tsx
import type { Product, WithContext } from 'schema-dts'
import { JsonLd } from '@/app/components/json-ld'
import { getProduct } from '@/lib/products'

export default async function Page({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params
  const product = await getProduct(slug)

  const jsonLd: WithContext<Product> = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    '@id': `https://www.example.com/products/${slug}/#product`,
    name: product.name,
    image: product.images,
    description: product.summary,
    sku: product.sku,
    offers: {
      '@type': 'Offer',
      price: product.price.toFixed(2),
      priceCurrency: product.currency,
      availability: product.inStock
        ? 'https://schema.org/InStock'
        : 'https://schema.org/OutOfStock',
      url: `https://www.example.com/products/${slug}/`,
    },
  }

  return (
    <main>
      <JsonLd data={jsonLd} />
      <h1>{product.name}</h1>
      {/* price, gallery, description rendered from the same product object */}
    </main>
  )
}
```

`params` is a Promise in current App Router versions, which is why it's awaited. The price shown on the page and the price in the markup come from one object, so they can't disagree. That matters more than any validator: Google's [structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) say markup must describe content visible to the reader.

### Why the escape matters

`JSON.stringify` produces valid JSON, but it leaves `<` alone. If a product name or review contains `</script><script>…`, the browser's HTML parser ends your script element there and runs whatever follows. Replacing `<` with `\u003c` keeps the JSON identical to a JSON parser and inert to the HTML parser. Next.js notes that you can use a maintained serializer such as `serialize-javascript` instead, if your team prefers.

### Site-wide entities in the layout

Put the `Organization` and `WebSite` nodes in the root layout only if you want them on every page, and keep them short there. Detailed facts belong on the homepage, as covered in [Organization and WebSite schema](/blog/organization-and-website-schema-the-foundation-every-site-needs/). Use the same `@id` in the layout and in page-level references so the nodes join up; the [@id and entity graphs](/blog/json-ld-id-and-entity-graphs-explained-simply/) post explains the pattern.

## What causes hydration problems

| Cause | Where it bites | Fix |
|---|---|---|
| `new Date()` or `Date.now()` in the object | Client components: server and browser times differ | Use stored timestamps from your CMS or database |
| `toLocaleString()` for prices or dates | Server locale and browser locale differ | Use machine formats: `"129.00"`, ISO 8601 dates |
| `Math.random()` or `crypto.randomUUID()` for `@id` | Every render produces a new ID | Build `@id` from the canonical URL |
| Markup built in `useEffect` | Not in the server HTML at all | Move it to a server component |
| Values from `window`, cookies or A/B flags | Server has no `window`; variants differ per visitor | Derive markup only from page data that's the same for everyone |
| Browser extensions editing the DOM | Any page | Not your bug; confirm in a clean profile |

The first three are the same mistake: computing a value during render instead of reading it from data. Even in a server component where they won't cause a hydration error, they make your markup change on every request, which turns monitoring into noise.

`suppressHydrationWarning` hides the warning for one element's attributes and text. It doesn't fix the cause, and it's not a reason to keep JSON-LD in a client component.

## Things that look right but aren't

- **`next/script` for JSON-LD.** The Next.js docs say it's built for loading and executing JavaScript. Structured data isn't code, so a native `<script>` is the right tool.
- **The Metadata API.** `metadata` and `generateMetadata` handle title, description, Open Graph and similar tags. There's no JSON-LD field, so render the script in the page.
- **Expecting the script in `<head>`.** React 19 hoists `<title>`, `<meta>` and `<link>`, and only hoists scripts that have `src` and `async`. The [React `<script>` reference](https://react.dev/reference/react-dom/components/script) states that inline scripts are rendered where they are and aren't de-duplicated. Google reads JSON-LD in `<head>` or `<body>`, so a body script is fine.
- **Duplicate blocks.** Because inline scripts aren't de-duplicated, a layout and a page can both emit an `Organization`. Decide which level owns each entity.

## Pages Router and Vite SPAs

On the Pages Router, the same `JsonLd` component works in any page rendered with `getStaticProps` or `getServerSideProps`, because the page is server-rendered and then hydrated. Pass stable data through props, and the server and client output will match. You can also place the script inside `next/head` with a `key` to avoid duplicates.

A Vite or Create React App single-page app has no server render. JSON-LD added by React exists only after the bundle runs. Googlebot renders JavaScript, so Google can still read it, later and less predictably. Social scrapers and most AI crawlers won't. If structured data matters to you, prerender the routes that carry it, or move those templates to a framework with server rendering. [JavaScript SEO for React, Vue and Next.js](/blog/javascript-seo-making-react-vue-and-next-js-sites-crawlable/) covers the rendering options, and [Auditing a Next.js site for SEO](/blog/auditing-a-next-js-site-for-seo/) covers the rest of a Next.js audit.

## A quick test before you ship

1. Run `curl -s https://staging.example.com/products/ridge-runner-2/ | grep -c 'application/ld+json'` and confirm the count matches what you expect. That's the raw HTML, with no JavaScript.
2. Open the page with DevTools console open and check for hydration warnings.
3. Paste the URL into the Rich Results Test for Google eligibility.
4. Compare the price, name and availability in the JSON-LD with the rendered page.

## Check it with br-web-seo

br-web-seo flags pages with no JSON-LD in the raw HTML (`SCHEMA-901`) and checks that head metadata, including JSON-LD, is in the server response rather than added by JavaScript (`RENDER-006`). It parses every block (`SCHEMA-001`), compares marked-up facts with the visible page (`SCHEMA-003`) and checks that `@id` and `url` values are absolute production URLs (`SCHEMA-013`).

```text
Use the br-web-seo skill to audit the JSON-LD in this Next.js repo: find every component that renders application/ld+json, check it runs in a server component, is escaped, uses stable @id values and matches the visible page, then write a fix report.
```
