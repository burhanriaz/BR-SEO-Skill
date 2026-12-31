---
title: 103 Early Hints explained
description: How the 103 Early Hints status lets browsers preconnect and preload while your server builds the page, which browsers support it, and when it isn't worth it.
date: 2026-12-31
cluster: Performance & Core Web Vitals
tags: early hints, http 103, preload, preconnect, ttfb
photo_query: server room rack
photo_alt: Server room rack with blinking status lights on stacked servers
---
Early Hints is an informational HTTP status (103) that a server sends before the real response. It carries `Link` headers that tell the browser to preconnect to origins or preload critical files while the server is still generating the page. It helps when your server takes hundreds of milliseconds to produce HTML. It does little for static or cached pages that already respond instantly.

## Key takeaways

- Early Hints turns "server think-time" into useful download time for CSS, fonts and the hero image.
- It applies only to top-level navigations, and browsers accept it over HTTP/2 and HTTP/3.
- As of November 2026, Chrome and Edge support preconnect and preload in Early Hints; Firefox supports both; Safari supports preconnect only.
- Only hint stable, cacheable resources. A hint for a URL the HTML doesn't use wastes bandwidth.
- It makes TTFB look smaller because browsers count the 103 as the first byte. Track server time separately.

## The problem it solves

A typical uncached page request looks like this: the browser asks for the HTML, the server spends 300 to 800 ms querying databases and rendering, and only then sends the response. During that wait, the browser has nothing to do. It can't fetch the stylesheet or the hero image because it doesn't know about them yet.

Many of those resources are the same on every page of a template. The server knows, before it starts the slow work, that the page will need `/css/main.css` and a connection to the image CDN. Early Hints lets it say so immediately.

## What the exchange looks like

```http
HTTP/2 103
link: </css/main.css>; rel=preload; as=style
link: <https://images.example-cdn.com>; rel=preconnect

HTTP/2 200
content-type: text/html; charset=utf-8
link: </css/main.css>; rel=preload; as=style

<!doctype html>
...
```

The browser receives the 103, starts downloading `main.css` and opens a connection to the image host. When the 200 arrives, the stylesheet is already in the cache or on its way. The status code is defined in [RFC 8297](https://www.rfc-editor.org/rfc/rfc8297), and [MDN's 103 Early Hints reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103) has more examples.

## Browser support and rules

From [Chrome's Early Hints documentation](https://developer.chrome.com/docs/web-platform/early-hints), as of November 2026:

| Browser | preconnect | preload |
|---|---|---|
| Chrome and Edge | 103+ | 103+ |
| Firefox | 120+ | 123+ |
| Safari | 17+ | Not supported |

Rules worth knowing:

- **Navigations only.** Early Hints works for the main document request, not for images, scripts or API calls.
- **HTTP/2 or HTTP/3.** Most browsers only accept it over these protocols. Some older HTTP/1.1 clients and bots mishandle 1xx responses, so send the 103 only when the request carries `Sec-Fetch-Mode: navigate`.
- **Only the first 103 counts.** MDN notes that browsers process only the first early hints response.
- **preconnect and preload only.** Chrome doesn't support `prefetch` in Early Hints.
- **Cross-origin redirects cancel it.** If the final response is a redirect to another origin, Chrome discards what the hints fetched.

## Choosing what to hint

Early Hints isn't a copy of your HTML preloads. The best candidates are:

| Good candidate | Why |
|---|---|
| The main stylesheet for the template | Render-blocking, same on every page, cacheable |
| A critical font file | Discovered late (inside CSS), stable URL |
| Preconnect to an image or font host | Saves the handshake without knowing exact URLs |
| A hero image that is the same across pages | Rare, but a direct LCP win |

Avoid:

- **Per-page images.** The server would have to know the hero before rendering, which defeats the purpose. Preconnect to the image origin instead.
- **Non-cacheable resources.** Preloaded files go into the HTTP cache. If the response says `no-store`, the browser fetches it again when the HTML asks for it.
- **Frequently changing asset URLs.** If your hints point to `main.a1b2c3.css` but a deploy changed it to `main.d4e5f6.css`, the browser downloads a file the page never uses. Generate hints from the same build manifest as your HTML.
- **Responsive images.** Chrome's docs note that `imagesrcset`, `imagesizes` and `media` on preload `Link` headers may not be supported in Early Hints.
- **Long lists.** Two to four hints is plenty. Hinting everything turns them into noise that competes with the HTML itself.

The [preconnect guide](/blog/preconnect-and-dns-prefetch-when-resource-hints-help/) and [fetchpriority and preload guide](/blog/fetchpriority-and-preload-speed-up-your-hero-image/) explain which resources deserve a hint in the first place.

## How to send Early Hints

Many CDNs can generate a 103 automatically from `Link: rel=preload` or `rel=preconnect` headers your origin sends on the 200, and cache those hints for the next visitor. Check your CDN's documentation for whether it supports this and how it's enabled. This is the easiest route because it needs no application changes.

If you control the application server, you can send the 103 yourself. In Node.js:

```javascript
import http from 'node:http';

http.createServer(async (req, res) => {
  if (req.headers['sec-fetch-mode'] === 'navigate') {
    res.writeEarlyHints({
      link: [
        '</css/main.css>; rel=preload; as=style',
        '<https://images.example-cdn.com>; rel=preconnect',
      ],
    });
  }
  const html = await renderPage(req); // the slow part
  res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
  res.end(html);
}).listen(8080);
```

Send the hints before any slow work starts, such as database queries, authentication checks or calls to other services. Hints sent after rendering is finished save nothing.

### A worked example

Say a product page takes 600 ms to generate because it queries stock, prices and reviews. Without Early Hints, the browser fetches the 40 KB stylesheet and opens a connection to the image host only after those 600 ms. With a 103 sent before the queries start, both are done by the time the HTML arrives. The page can render as soon as the HTML is parsed, and the hero image request skips its handshake.

## When it isn't worth it

- **Static sites and cached HTML.** If the server or CDN responds in 50 ms, there is no idle time to fill. Ordinary `<link rel="preload">` and `preconnect` in the HTML already do the job.
- **Pages where TTFB is already low.** web.dev's guidance is that Early Hints helps least where the response is immediate.
- **When the real problem is server time.** Early Hints hides a slow backend rather than fixing it. A page that takes 2 seconds to generate is still slow for search crawlers, which don't use the hints, and still hurts your crawl rate. Fix the slow step too; see [Time to First Byte: what slows it](/blog/time-to-first-byte-what-slows-it-and-how-to-fix-it/).

## Measuring the effect

Two measurement details catch people out:

1. **TTFB drops artificially.** Browsers treat the 103 as the first byte for `responseStart`. Chrome briefly changed this from version 115 and reverted the change in Chrome 133 because it broke tools. The final response's headers are exposed separately as `finalResponseHeadersStart` in Navigation Timing. If you track server time, use that field or your own [Server-Timing](/blog/server-timing-headers-for-diagnosing-slow-pages/) values.
2. **Judge it by LCP.** The point is to get render-blocking files and the LCP resource earlier. Compare field LCP for the template before and after, not TTFB.

In DevTools, open the HTML request and look at the response headers: Chrome shows the early hints headers, and the hinted requests appear in the Network panel before the document finishes downloading. Chrome's documentation reports LCP improvements from several hundred milliseconds to about a second on pages with slow server response, but your gain depends on how long your server thinks.

## Does it matter for SEO?

Indirectly. Googlebot doesn't need Early Hints to crawl or render your page, and it isn't a ranking signal. The benefit is for real users: faster LCP in the field, which feeds the Core Web Vitals that Google's page experience signals use. Because the 103 is only sent for navigations with `Sec-Fetch-Mode: navigate`, crawlers that don't send that header see a normal response.

## Check it with br-web-seo

br-web-seo has no dedicated Early Hints check. It measures server response time under CRAWL-026, which tells you whether there is enough server think-time for Early Hints to help, and it reads field LCP under PERF-001 to confirm the result. It also flags render-blocking CSS and scripts (PERF-004), which are the usual things worth hinting.

```text
Use the br-web-seo skill to measure server response time on the main templates of https://example.com, list the render-blocking CSS, fonts and cross-origin hosts each template needs, and tell me whether 103 Early Hints would help and which two to four hints to send.
```
