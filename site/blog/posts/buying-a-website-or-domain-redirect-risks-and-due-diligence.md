---
title: "Buying a website or domain: redirect risks and due diligence"
description: Before you buy a website or domain, check its history, links and Search Console. Then keep it, merge it with page-level redirects or retire it.
date: 2026-12-30
cluster: Links & Authority
tags: domain purchase, redirects, due diligence, site migration
photo_query: signing contract office desk
photo_alt: Hand signing a printed purchase contract on an office desk beside a laptop
---
Buying a website or domain is fine in Google Search; buying one to borrow its rankings is where the risk sits. Before you pay, check the domain's history, backlinks, Search Console status and traffic claims. After you buy, either keep the site running for its audience or merge it with page-to-page redirects to equivalent content. Redirecting a whole unrelated domain to your home page wastes the purchase.

## Key takeaways

- Google's policies target buying domains *to manipulate rankings*, not buying domains or businesses as such.
- Value carries over when content and purpose carry over. Change the topic and the old signals mostly stop applying.
- Get Search Console access, or a live screen share of it, before the sale closes: manual actions and security issues stay with the domain.
- When you merge, redirect each old URL to its closest equivalent and let the rest return 404 or 410.
- Keep redirects for at least a year, and keep the old domain registered for as long as anyone still links to it.

## What Google's policies say

Three parts of Google's documentation apply when you acquire a site or domain.

- **Expired domain abuse.** Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) define it as buying an expired domain and repurposing it primarily to manipulate rankings with content of little or no value. Google's [March 2024 announcement](https://developers.google.com/search/blog/2024/03/core-update-spam-policies) added that it's fine to use an old domain for a new, original site designed to serve people.
- **Link spam.** The same page defines link spam as links created primarily to manipulate rankings. Buying domains to redirect them for their backlinks sits squarely in that territory, whatever the mechanism.
- **Site moves.** Google's [guide to site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) says not to redirect many old URLs to one irrelevant destination such as the home page, and to return 404 or 410 for content that isn't moving.

Taken together: buying a business and its website, or a good brand name, is ordinary. Buying links in the form of a domain isn't.

## Common acquisition scenarios

| Scenario | Typical intent | Risk | Sensible approach |
|----------|---------------|------|-------------------|
| You buy a competitor or a complementary business, including its site | Business acquisition | Low | Keep it running, or merge with page-level redirects |
| You buy a content site in your niche that has its own readers | Audience acquisition | Low to medium | Keep publishing; merge only pages that overlap with yours |
| You buy a better brand domain for your own company | Rebrand | Low | Treat it as a site move to the new domain |
| You buy an aftermarket domain that hosted unrelated content | Name only | Low if you build something new | Ignore the old links; build your own site |
| You buy expired domains to redirect into your site | Link equity | High | Don't |
| You buy expired domains to host thin content linking to you | Link network | High | Don't. See [why PBNs fail](/blog/private-blog-networks-pbns-why-they-fail/) |

## Due diligence before you pay

### 1. History

- **Wayback Machine (archive.org):** look at snapshots across several years. Was it always about the same topic? Did it change hands and turn into a link farm, a casino site or a foreign-language spam site at some point?
- **WHOIS and registration history:** a domain that dropped and was re-registered has lost continuity, and that's worth knowing even if the current owner is honest.
- **Search results:** search the brand and the domain. Are there complaints, scam reports or spam associated with it?

### 2. Search Console

This is the most important step for an operating site, and sellers who refuse it are telling you something.

- Ask to be added as a restricted user on the seller's Search Console property before closing, or have the seller share their screen.
- Check **Manual actions** and **Security issues**. Either one stays with the domain after purchase.
- Check the **Performance** report for the last 16 months: which queries and pages bring clicks, and whether there were sudden drops.
- Check the **Links** report: top linking sites and anchors. Look for signs of bought links.
- Check **Page indexing** for large numbers of spam or unexpected URLs.

### 3. Backlinks

Export links from Search Console and, if you have one, a backlink tool. You're looking for two things: whether the links are real (editorial, relevant) and whether any were built in a way that could become your problem. The [link quality method](/blog/judging-a-links-quality-without-third-party-metrics/) helps here. If most of the "authority" comes from links the seller paid for, the price is for something Google already discounts or may act on.

### 4. Traffic and revenue claims

Ask for read access to analytics, not screenshots. Compare analytics sessions with Search Console clicks for the same period. Large gaps can mean paid, referral or bot traffic presented as organic.

### 5. Technical and legal

- Who owns the content, images and code? Is any of it licensed only to the seller?
- Trademarks: does the name conflict with someone else's mark?
- Email: is the domain on spam blocklists? Is there active email you'll take over?
- Existing redirects and subdomains: what does the server already do, and what depends on it?
- Hosting and registrar: can the domain be transferred cleanly, with DNS you control?

## After the purchase: keep, merge or retire

### Option A: keep the site running

If the site has its own audience, the safest path is to run it as a separate site. Link between your sites where it helps readers, not with keyword anchors on every page. Verify the property in your own Search Console account and keep the existing structure until you understand what traffic depends on it.

### Option B: merge it into your site

If the content overlaps with yours or you don't want two sites, merge with care:

1. **Inventory every URL** on the old site with clicks, links or both (Search Console, analytics, backlink exports, a crawl).
2. **Map each URL to its closest equivalent** on your site. Move content you want to keep before redirecting.
3. **Let unmatched URLs go.** Pages with no equivalent should return 404 or 410, not redirect to your home page. A mass redirect to an irrelevant page is likely to be treated as a soft 404 and helps no one.
4. **Use permanent, server-side redirects** (301 or 308) in a single hop. See [301 vs 302 vs 307 vs 308](/blog/301-vs-302-vs-307-vs-308-choosing-the-right-redirect/).
5. **Use the Change of Address tool** in Search Console if you're moving the whole domain. Google's [Change of Address help](https://support.google.com/webmasters/answer/9370220) requires a 301 from the old home page, ownership of both properties, and says its effect lasts 180 days.
6. **Update links you control**: internal links, profiles, ads, email signatures. Ask the most valuable linking sites to update their links.

A redirect map stays readable as a simple table:

```text
old URL                                       new URL                                          status
https://oldbrand.example/                     https://example.com/about/oldbrand/              301
https://oldbrand.example/guides/tent-care     https://example.com/guides/how-to-clean-a-tent/  301
https://oldbrand.example/products/tent-2p     https://example.com/products/2-person-tent/      301
https://oldbrand.example/blog/2019-trade-show (no equivalent)                                  410
```

### Option C: retire it

If you bought the name only and don't need the old content, let old URLs return 404 or 410 and build your own site. Don't expect the old site's links to help a new site on a different topic.

## Redirect risks to avoid

| Mistake | What happens |
|---------|--------------|
| Whole domain redirected to your home page | Old URLs likely treated as soft 404s; users land somewhere unrelated |
| Several unrelated domains redirected into one money site | Looks like a link scheme; links likely ignored |
| Temporary redirects (302) for a permanent merge | Old URLs may stay in results; slower consolidation |
| Redirect chains through old migrations | Slow, fragile; see [redirect chains and loops](/blog/redirect-chains-and-loops-how-to-find-and-fix-them/) |
| Removing redirects after a few months | Links and bookmarks break; Google's site move guide says keep them generally at least a year |
| Letting the old domain expire | Someone else can register it, and every link to it goes to them |

## Check it with br-web-seo

When you merge an acquired site, br-web-seo checks the mechanics: CRAWL-023 confirms permanent moves use 301 or 308, CRAWL-022 flags chains and loops, CRAWL-019 catches old URLs that redirect to the home page or return soft 404s, and CRAWL-025 checks that every protocol and host variant reaches one origin in a single hop. CRAWL-030 records any manual action in Search Console, which you'll want to know about before the domain is yours.

```text
Use the br-web-seo skill to review the site I'm buying: check its Search Console exports and backlinks for risks, then build a redirect map that merges its pages into mine without soft 404s.
```
