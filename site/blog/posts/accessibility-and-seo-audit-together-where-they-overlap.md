---
title: "Accessibility and SEO audit together: where they overlap"
description: Which accessibility checks also help SEO, which don't, and how to run both audits in one pass: alt text, headings, link text, landmarks, language and zoom.
date: 2026-12-29
cluster: Audits & Tooling
tags: accessibility, wcag, seo audit, alt text, semantic html
photo_query: keyboard typing hands
photo_alt: Hands typing on a keyboard while navigating a web page without a mouse
---
A screen reader and a search crawler depend on much of the same markup: image alt text, a logical heading outline, descriptive link text, real links and buttons, the page language, and content that's present without interaction. Checking both in one pass saves time, but they aren't the same audit. Contrast, focus styles and keyboard access matter to people, not to crawlers.

## Key takeaways

- The overlap is semantic HTML. A page that exposes its structure clearly to assistive technology usually exposes it clearly to search engines too.
- Alt text, link text, headings, `lang` and crawlable links are shared checks. Fix them once and both audits improve.
- Accessibility goes further than SEO. Contrast, focus, keyboard support and form labels rarely affect rankings but matter to real users and often to the law.
- Google hasn't documented accessibility as a ranking signal. Don't sell accessibility work as an SEO tactic. Do it because people need it.
- Use WCAG 2.2 as the accessibility standard and automated tools for a first pass, then test manually with a keyboard and a screen reader.

## Why the two audits overlap

A search engine crawler and a screen reader have something in common: neither sees the visual design. Both work from the document's structure. An image with no alt text is a blank to both. A `<div>` styled to look like a link, with a click handler and no `href`, is invisible to both. A page whose "headings" are bold paragraphs has no outline for either.

Google's documentation makes the connection directly in places. Its guide to [crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) says Google can only reliably follow `<a>` elements with an `href`, and that for image links it uses the image's `alt` as anchor text. Its [image SEO guidance](https://developers.google.com/search/docs/appearance/google-images) calls alt text the most important image attribute and points to accessibility guidelines for writing it.

AI agents that browse pages add a third reader with the same needs. Many of them use the accessibility tree to understand a page. Our post on [making your website usable by AI agents that browse](/blog/making-your-website-usable-by-ai-agents-that-browse/) covers that side.

## The overlap map

| Check | Accessibility reason | SEO reason | Overlap |
|---|---|---|---|
| Descriptive `alt` on content images | Screen readers announce it | Google uses it to understand images and as anchor text for image links | Strong |
| Empty `alt=""` on decorative images | Avoids noise for screen reader users | Keeps image understanding focused on meaningful images | Strong |
| One H1 and a logical H2/H3 outline | Screen reader users jump by heading | Headings help search engines understand page structure | Strong |
| Descriptive link text | Links are often read out of context | Anchor text describes the target page | Strong |
| Real `<a href>` links and `<button>` controls | Keyboard and assistive tech can use them | Crawlers can only follow real links | Strong |
| `<html lang>` set correctly | Screen readers pick the right pronunciation | Google detects language from visible content, but other engines and tools read the attribute | Medium |
| Content not hidden behind interaction | Users who can't trigger the interaction miss it | Crawlers don't click or scroll like users | Medium |
| Zoom not disabled | Low-vision users need to zoom | Part of a usable mobile page | Medium |
| Captions and transcripts | Deaf and hard-of-hearing users | Text that can be indexed and quoted | Medium |
| Landmarks and skip links | Faster navigation | Little direct effect | Weak |
| Colour contrast | Readability | No direct effect | None |
| Visible focus and keyboard order | Keyboard users | No direct effect | None |
| Form labels | Users know what each field is for | No direct effect on search | None |

The bottom rows still belong in the audit. They're just not SEO findings, and the report should say so.

## Running both audits in one pass

### Step 1: automated scan per template

Run Lighthouse or axe on one URL per template. Both flag missing alt attributes, empty links and buttons, missing form labels, duplicate `id` values, missing `lang` and low contrast. Treat the result as a list of candidates, not a verdict. Automated tools catch only a share of accessibility problems, so a clean score doesn't mean a page is accessible.

```bash
# Lighthouse accessibility and SEO categories only, from the command line
npx lighthouse https://www.example.com/products/blue-mug \
  --only-categories=accessibility,seo --output=json --output-path=./lh-product.json
```

### Step 2: check the shared items by hand

Automated tools can tell you that `alt` exists. They can't tell you whether it's useful. For each template:

- **Alt text.** Read the alt text of the main images out loud. Does it describe the image in the context of the page? "Image1.jpg", "photo", or a string of keywords fail both audits. Google's image guidance warns specifically against keyword-stuffed alt attributes.
- **Headings.** List the headings in order (a browser extension or the accessibility tree in DevTools will show them). Does the outline make sense without the visual design? Are headings used for structure rather than for big text?
- **Link text.** List the links on the page. Can you tell where each goes from its text alone? Repeated "Read more" links with no context are a problem for screen reader users and give search engines nothing.
- **Interactive elements.** Tab through the page. Anything that navigates but can't be reached or activated by keyboard is probably a `<div>` with a click handler, which also means a crawler can't follow it.
- **Hidden content.** Content inside closed accordions and tabs is fine if it's in the DOM. Content that only loads from the server after a click isn't available to crawlers.

Our guide to [anchor text best practices](/blog/anchor-text-best-practices-for-internal-and-external-links/) covers the link text side in more detail, and [image SEO and performance](/blog/image-seo-and-performance-formats-sizing-and-lazy-loading/) covers image markup beyond alt text.

### Step 3: the accessibility-only checks

Then finish the accessibility audit against [WCAG 2.2](https://www.w3.org/TR/WCAG22/), the current W3C recommendation as of November 2026 (WCAG 3 is still a draft). The items that SEO audits skip:

- Colour contrast of at least 4.5:1 for body text and 3:1 for large text (level AA).
- Visible focus indicators and a logical tab order.
- Labels on every form field, and error messages that say what went wrong.
- Target size: interactive targets at least 24 by 24 CSS pixels, a WCAG 2.2 addition.
- Keyboard traps, motion and animation, and time limits.
- A screen reader pass on key journeys: navigation, search, a form, checkout.

### Step 4: write one report, two labels

Report each finding once, tagged with which audits it affects. A missing alt attribute on product images is one fix with two benefits. Low contrast in the footer is an accessibility fix with no SEO benefit. Labelling them honestly keeps priorities straight: developers fixing the shared items get both wins, and nobody claims a contrast fix will improve rankings.

## Where the advice conflicts

There are a few places where SEO habits harm accessibility:

- **Keyword-stuffed alt text** makes screen readers read out a list of search terms. It also risks being treated as spam.
- **Hidden text for search engines**, such as off-screen keyword blocks, is a spam policy violation and confuses screen readers, which may read it.
- **Headings chosen for keywords** rather than structure produce an outline that makes no sense when listened to.
- **Disabling zoom** to "fix" a mobile layout fails accessibility and is a sign the layout has deeper problems.

In each case, the accessible choice is also the one that's safe for search.

## Check it with br-web-seo

br-web-seo includes an accessibility area alongside its SEO checks and counts both in the Mobile and accessibility score. The shared checks are `IMG-002` and `IMG-003` (descriptive alt and alt present), `IMG-004` (linked images have alt), `ONPAGE-010` (heading hierarchy), `LINK-012` (descriptive anchor text), `LINK-002` (no onclick-only navigation), `HTML-007` (`<html lang>`) and `MOBILE-003` (zoom not disabled). The accessibility-specific ones are `A11Y-001` to `A11Y-008`, covering skip links, landmarks, accessible names, form labels, unique ids, iframe titles, contrast and keyboard focus.

```text
Use the br-web-seo skill to run a combined accessibility and SEO audit of https://www.example.com: check one page per template, tag each finding as SEO, accessibility or both, and order the fixes so the shared ones come first.
```
