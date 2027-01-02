---
title: "Automatic IP and language redirects: why they hurt SEO"
description: Redirecting visitors by IP address or browser language can hide your other locales from Googlebot and frustrate users. What goes wrong and what to do instead.
date: 2027-01-02
cluster: Local & International
tags: international seo, redirects, hreflang, googlebot
photo_query: road direction signs
photo_alt: A signpost with several arrows pointing in different directions
---
Googlebot mostly crawls from US addresses and sends no `Accept-Language` header, so a site that redirects by location or browser language shows it the same locale every time. The other locales are crawled rarely or not at all, and travellers and expats get trapped on the wrong version. Give each locale its own URL, let people choose, and suggest the local version with a banner.

## Key takeaways

- **Googlebot's default crawl comes from the US**, without an `Accept-Language` header. A redirect by location or language sends it to the same place every time.
- **Google advises against automatic redirects** between language versions and against adapting content by IP.
- **Every locale needs its own URL** that returns the same content to every visitor, connected with hreflang.
- **Suggest, don't force.** A dismissible banner or a language selector keeps users and crawlers able to reach every version.
- **One acceptable exception:** a root URL that only redirects and is marked as `x-default`, as long as every locale is reachable directly.

## What Google says

Two Google documents cover this directly. The guide to [managing multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) advises against automatically redirecting users from one language version to another and against using IP analysis to adapt content, and recommends links so users can pick their version. The page on [locale-adaptive pages](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages) explains why: Googlebot's default IP addresses appear to be in the USA, and the crawler sends requests without an `Accept-Language` header.

The same page notes that Googlebot also crawls from some non-US IP addresses, uses the same user agent everywhere, and should be treated like any visitor from that country. But Google still recommends separate locale URLs with hreflang as the primary setup. Locale-adaptive serving is something it tolerates, not something it suggests.

## What goes wrong in practice

### Locales Google never sees

Picture `example.com/` redirecting German visitors to `/de/`, French visitors to `/fr/` and everyone else to `/en/`. Googlebot, crawling from the US, always lands on `/en/`. If `/de/` and `/fr/` are only reachable through that redirect, Google may barely know they exist. If they are linked from a selector and listed in hreflang, Google can still find them, but every internal link that passes through the root sends it back to English.

The worst version is redirecting **every** URL, not just the home page. A German visitor who clicks a search result for `/en/pricing/` gets bounced to `/de/preise/`. If Googlebot asks for `/de/preise/` from a US IP and gets bounced to `/en/pricing/`, the German page can't be crawled at all.

### Same URL, different content

Some sites skip redirects and change the content on one URL: dollars for US visitors, euros for Germans, all at `/product/kettle/`. That is locale-adaptive serving. Google indexes what Googlebot sees from the US, so the euro version never appears in search, and German searchers may see dollar prices in results. [Multi-regional ecommerce SEO basics](/blog/multi-regional-ecommerce-seo-basics/) covers the per-market URL alternative for shops.

### Users who are not where you think

IP geolocation guesses country from network data. It's wrong for travellers, people on VPNs or corporate networks, cross-border commuters and many mobile connections. Browser language is a better hint of preference, but plenty of people use an English browser while preferring another language, and the reverse. A forced redirect turns a wrong guess into a dead end.

### Caches serving the wrong locale

If the redirect or content depends on IP or headers, a CDN or browser cache can store one variant and serve it to everyone. Using a `Vary: Accept-Language` header tells caches the response depends on that header, but it fragments the cache and doesn't fix the crawling problem. Separate URLs avoid the issue entirely.

## What to do instead

| Pattern | SEO impact | Verdict |
|---|---|---|
| Separate URL per locale, same content for everyone, hreflang between them | Each locale crawlable and indexable | Recommended |
| Dismissible banner suggesting the local version | No effect on crawling | Recommended |
| Language or country selector with plain links | Helps discovery of alternates | Recommended |
| Root URL that redirects by locale, marked `x-default`, locales also linked directly | Acceptable if every locale is reachable | Acceptable |
| Remember a user's explicit choice in a cookie and redirect on later visits | Fine for users; crawlers don't keep cookies | Acceptable |
| Redirect every URL by IP or `Accept-Language` | Locales hidden from Googlebot | Avoid |
| Change content on one URL by IP | Only the US variant indexed | Avoid |

### The banner

When the detected country or language doesn't match the page, show a small, dismissible message at the top: "You're viewing the US site. Go to the UK site?" with a link to the **equivalent** UK page, not the UK home page. Remember the dismissal. Keep it out of the way of the main content so it doesn't become an intrusive interstitial on mobile.

### The selector

Put a language or country selector in the header or footer of every page. Use real `<a href>` links to the equivalent page in each locale, and label each option in its own language ("Deutsch", "Français"). [x-default and language selectors done right](/blog/x-default-and-language-selectors-done-right/) goes into the markup.

### The root URL

If you want `example.com/` to send people to their locale, that is the one place a redirect is defensible. Google's [localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) documentation mentions home pages that redirect by locale as a use for `x-default`. Use a temporary redirect (302 or 307), because the destination varies by visitor, and make sure every locale home page is linked from the selector and listed in hreflang. See [301 vs 302 vs 307 vs 308](/blog/301-vs-302-vs-307-vs-308-choosing-the-right-redirect/) for the status codes.

### Respect explicit choices

When a user picks a locale in the selector, honour it. Don't redirect them back because their IP says otherwise. Store the choice, and use it on later visits to the root URL only.

## How to test your site

You can reproduce what Googlebot sees with `curl`. Fetch the same URL with no language header, then with others, and compare the status and `Location`:

```bash
# No Accept-Language, like Googlebot's default crawl
curl -sI https://example.com/de/preise/ | grep -iE "^(HTTP|location|vary)"

# German browser preference
curl -sI -H "Accept-Language: de-DE,de;q=0.9" https://example.com/de/preise/ | grep -iE "^(HTTP|location|vary)"

# French browser preference on the German page
curl -sI -H "Accept-Language: fr-FR,fr;q=0.9" https://example.com/de/preise/ | grep -iE "^(HTTP|location|vary)"
```

Every one of those should return `200` for `/de/preise/` with no `Location` header. If any of them redirects, a crawler or user with those settings can't reach the page. To test IP-based behaviour, repeat from a VPN or a cloud server in another country, and check your CDN's geo rules: some sites block or challenge whole countries, which can also block Googlebot's crawls from those regions.

Then use Search Console's URL Inspection live test on a few locale URLs. It shows the status and rendered page Google receives.

## Fixing an existing redirect setup

1. **Inventory the rules.** Check application code, the web server, the CDN and any edge functions. Geo redirects often live in more than one place.
2. **Remove redirects on inner pages first.** Each locale URL should return 200 to everyone.
3. **Keep or convert the root redirect** to a 302 with `x-default`, or replace it with a selector page.
4. **Add the banner** for mismatched visitors.
5. **Check hreflang** points at the final 200 URLs, not URLs that used to redirect.
6. **Watch crawl stats and indexing** for each locale folder over the following weeks.

## Check it with br-web-seo

br-web-seo flags this with `INTL-010` (no forced locale redirects): it fetches locale URLs with different `Accept-Language` headers and checks that none of them is bounced elsewhere. It also checks that hreflang targets return 200 and are canonical (`INTL-005`), that redirects are server-side rather than JavaScript or meta refresh (`CRAWL-024`), and that redirect chains stay short (`CRAWL-022`).

```text
Use the br-web-seo skill to test whether https://example.com redirects visitors by language or location, fetching each locale's home and pricing page with no Accept-Language header and with de, fr and en-GB, and tell me what to change.
```
