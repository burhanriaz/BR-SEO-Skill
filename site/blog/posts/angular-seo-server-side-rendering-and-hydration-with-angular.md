---
title: Angular SEO: server-side rendering and hydration with Angular
description: A default Angular app serves crawlers an empty shell. Use @angular/ssr render modes per route, real 404s, server-set meta tags and clean hydration.
date: 2026-12-31
cluster: Technical SEO
tags: angular, server-side rendering, hydration, javascript seo, prerendering
photo_query: code on monitor
photo_alt: TypeScript code open in an editor on a desktop monitor
---
To make an Angular app search-friendly, add server rendering with `@angular/ssr`, choose a render mode per route (prerender for stable pages, server for dynamic ones, client only for app screens), set titles and meta tags with Angular's `Title` and `Meta` services, return real 404 status codes from the server, and enable hydration so the browser reuses the server HTML instead of rebuilding it.

## Key takeaways

- A default Angular CLI app without SSR serves an empty `<app-root>` to every URL. Non-rendering crawlers see nothing.
- `@angular/ssr` gives three render modes per route: `RenderMode.Prerender`, `RenderMode.Server` and `RenderMode.Client`.
- Status codes are set in the server route config or at runtime through the `RESPONSE_INIT` token. Without them, missing pages are soft 404s.
- Hydration needs the server and client DOM to match. Direct DOM manipulation and invalid HTML nesting are the usual causes of mismatch errors.
- Test the production server build, not `ng serve`.

## What an Angular app looks like to a crawler

Without SSR, the built `index.html` holds a shell: `<app-root></app-root>`, a few script tags and whatever title you hard-coded. Google can render it, as described in its [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), but rendering is a later, separate step, and most AI crawlers never do it. The fix is server rendering, which older articles call "Angular Universal". That project now lives in the CLI as `@angular/ssr`.

Add it to a new or existing app:

```bash
ng new my-site --ssr
# or, in an existing workspace
ng add @angular/ssr
```

This creates a server entry, an `app.config.server.ts` and a server routes file. The [Angular SSR guide](https://angular.dev/guide/ssr) documents the full setup.

## Choose a render mode per route

The server routes file maps paths to render modes. A typical content site might look like this:

```typescript
// app.routes.server.ts
import { inject } from '@angular/core';
import { RenderMode, ServerRoute } from '@angular/ssr';
import { PostService } from './post.service';

export const serverRoutes: ServerRoute[] = [
  { path: '', renderMode: RenderMode.Prerender },
  { path: 'about', renderMode: RenderMode.Prerender },
  {
    path: 'blog/:slug',
    renderMode: RenderMode.Prerender,
    async getPrerenderParams() {
      const posts = inject(PostService);
      const slugs = await posts.allSlugs();
      return slugs.map((slug) => ({ slug }));
    },
  },
  { path: 'products/:id', renderMode: RenderMode.Server },
  { path: 'account/**', renderMode: RenderMode.Client },
  { path: '**', renderMode: RenderMode.Server, status: 404 },
];
```

What each mode means for SEO:

| Mode | HTML built | Use it for | Watch out for |
|------|-----------|-----------|---------------|
| `RenderMode.Prerender` | At build time | Home, landing pages, blog posts, docs | Content is only as fresh as the last build |
| `RenderMode.Server` | Per request | Products, listings, anything with live data | Server latency and errors become crawl problems |
| `RenderMode.Client` | In the browser | Account, dashboards, checkout | Never use it for a page meant to rank |

Two details matter. First, `inject()` inside `getPrerenderParams` must be called before any `await`, as the guide notes. Second, prerendered routes with parameters have a fallback for paths that weren't generated: `PrerenderFallback.Server` (the default) renders them on demand, `PrerenderFallback.Client` sends them to the browser, and `PrerenderFallback.None` refuses them. For SEO, the server fallback is the safe choice: a new blog post published after the build still gets server HTML.

For a broader comparison of these modes across frameworks, see [SSR vs SSG vs ISR vs CSR](/blog/ssr-vs-ssg-vs-isr-vs-csr-choosing-a-rendering-mode-for-seo/).

## Return real status codes

The last route above gives unknown paths a 404 status. That handles URLs the router doesn't know. It doesn't handle `/products/99999`, a valid route pattern whose product doesn't exist. For that, set the status at runtime with the `RESPONSE_INIT` token:

```typescript
import { Component, inject, RESPONSE_INIT } from '@angular/core';

@Component({
  selector: 'app-product-page',
  templateUrl: './product-page.html',
})
export class ProductPage {
  private responseInit = inject(RESPONSE_INIT);

  markNotFound() {
    // RESPONSE_INIT is null in the browser and during prerendering
    if (this.responseInit) {
      this.responseInit.status = 404;
    }
  }
}
```

Call that when your data lookup comes back empty, and render a helpful "not found" view. The view can be friendly, as long as the HTTP status says 404. Check it with a random ID:

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://www.example.com/products/does-not-exist-8813
```

If that prints 200, you have soft 404s. Our [soft 404 guide](/blog/soft-404-errors-what-they-are-and-how-to-fix-them/) covers how Search Console reports them.

## Titles, meta tags and canonicals

Angular has two built-in services in `@angular/platform-browser`: `Title` and `Meta`. With SSR, whatever you set during the server render ends up in the HTML. The router also accepts a `title` property per route, which covers simple cases.

```typescript
import { inject } from '@angular/core';
import { Meta, Title } from '@angular/platform-browser';
import { DOCUMENT } from '@angular/common';

export function setSeo(t: string, description: string, canonical: string) {
  inject(Title).setTitle(t);
  inject(Meta).updateTag({ name: 'description', content: description });

  const doc = inject(DOCUMENT);
  let link = doc.head.querySelector<HTMLLinkElement>('link[rel="canonical"]');
  if (!link) {
    link = doc.createElement('link');
    link.rel = 'canonical';
    doc.head.appendChild(link);
  }
  link.href = canonical;
}
```

Call it from a component constructor or resolver, which runs in an injection context. Keep three rules:

- **Set head tags on the server.** If you set them only in `afterNextRender` or in browser-only code, they won't be in the HTML.
- **Use `updateTag`, not `addTag`, for tags that already exist.** `addTag` on every navigation leaves duplicate descriptions behind.
- **Build absolute canonicals from a configured origin**, not from the request host, so a staging or preview host never leaks into production HTML.

## Hydration: reuse the server HTML

Without hydration, Angular destroys the server-rendered DOM on load and rebuilds it, which causes a visible flicker and can shift layout. With hydration, it reuses the existing nodes. Enable it with `provideClientHydration()` in your app config. The [Angular hydration guide](https://angular.dev/guide/hydration) lists the options, including `withEventReplay()`, which records clicks made before hydration finishes and replays them afterward, and `withI18nSupport()` for apps that use i18n blocks.

Hydration expects the DOM the browser parsed to match what the client renders. The guide names the common breakers:

- **Direct DOM manipulation.** Code that uses `innerHTML`, `appendChild`, `document.querySelector` or moves nodes around before hydration.
- **Invalid HTML nesting.** A `<div>` inside a `<p>`, an `<a>` inside an `<a>`, or a `<table>` without an explicit `<tbody>`. The browser's parser "fixes" these, so the DOM no longer matches Angular's template.
- **Platform checks in templates.** Using `isPlatformBrowser` to show different markup on the server and client causes mismatches. Run browser-only code in `afterNextRender` instead.
- **Inconsistent whitespace settings** between the server and browser TypeScript configs.

`ngSkipHydration` on a component host makes Angular re-render that component from scratch. Treat it as a temporary escape hatch, not a fix. Our post on [hydration errors](/blog/hydration-errors-and-content-mismatches-that-confuse-google/) explains why mismatches matter for search beyond console noise.

### Incremental hydration and @defer

Recent Angular versions can hydrate parts of a page lazily, tied to `@defer` blocks with hydrate triggers such as `hydrate on viewport`. The deferred content is still rendered on the server, so it's in the HTML. That's the SEO-friendly part: the delay applies to JavaScript, not to the content. A plain `@defer` block without hydration triggers behaves differently on the server: it renders its placeholder, so content inside it may not be in the raw HTML. Check which one your templates use.

## Data fetching and the transfer cache

When a component calls `HttpClient` during the server render, Angular serializes the response into the HTML and reuses it during hydration, so the browser doesn't fetch the same data twice. That's on by default with `provideClientHydration()`. Two SEO-relevant points:

- If an API call fails on the server, the server HTML is missing that content. Log server render errors and alert on them, or you'll only discover it through rankings.
- The cache excludes requests with auth headers by default. Keep it that way for anything personal.

## An Angular SEO checklist

| Check | How to verify |
|-------|---------------|
| Raw HTML has the main content | `curl -s URL` and search for a sentence from the page |
| Each public route has the right render mode | Review `app.routes.server.ts` |
| Unknown and empty-data URLs return 404 | `curl -w "%{http_code}"` on random paths and IDs |
| One title, one description, one canonical | Count them in the raw HTML |
| Links are `<a routerLink>` elements with `href` | Inspect rendered anchors, avoid `(click)` navigation |
| No hydration errors in the console | Dev build console and Angular DevTools |

## Check it with br-web-seo

br-web-seo compares raw and rendered HTML for each Angular template: `RENDER-002` flags content that appears only after JavaScript, `RENDER-003` and `RENDER-005` catch canonicals and titles that JavaScript rewrites, `RENDER-007` reports blocking console errors, and `CRAWL-019` tests that missing pages return a real 404. In repo mode it also reads your server routes file to see which routes are client-only.

```text
Use the br-web-seo skill to audit this Angular workspace and its production URL
https://www.example.com: check the render mode of each public route, confirm
missing products return 404, and list any hydration or head-tag problems.
```
