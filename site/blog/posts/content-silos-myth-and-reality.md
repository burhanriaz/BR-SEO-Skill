---
title: "Content silos: myth and reality"
description: What SEO silos are, which claims about them hold up against Google's own documentation, and how to group content by topic without cutting useful links.
date: 2027-01-02
cluster: Links & Authority
tags: silos, site architecture, internal linking, topic clusters
photo_query: sticky notes whiteboard
photo_alt: Whiteboard covered in sticky notes grouped into separate columns
---
A content silo groups pages on one topic and links them mainly to each other, sometimes mirrored in folders like `/running-shoes/trail/`. The useful part is real: grouping and tightly linking related pages helps users and Google see how pages relate. The myths are that folders alone create relevance, that cross-topic links leak value, and that strict isolation is required. Group by topic, but link wherever a reader needs to go.

## Key takeaways

- Siloing means organising pages into topic groups with dense internal links inside each group.
- Google learns structure mainly from links, not URL folders. A folder silo with no internal links does little.
- There is no Google guidance saying links between topics hurt you. Cutting useful cross-links hurts users.
- `nofollow` on internal links to "seal" a silo is a leftover from old PageRank sculpting, and it doesn't work that way.
- In practice, a modern silo is a well-wired topic cluster with clear hubs and intentional cross-links.

## Where the idea came from

Siloing became popular in the 2000s, when SEO advice leaned heavily on how PageRank and keyword relevance might flow through a site. The reasoning went: if pages about running shoes only link to other running-shoe pages, all the "relevance" and link value stays concentrated in that theme, and the theme ranks better. Practitioners described two forms:

| Form | How it works | Example |
|---|---|---|
| Physical silo | Topic mirrored in the directory structure | `/running-shoes/`, `/running-shoes/trail/`, `/running-shoes/road/` |
| Virtual silo | Topic groups created by internal link patterns, whatever the URLs | Trail-shoe pages link to each other and the trail hub, rarely elsewhere |

Some versions went further: strip all cross-topic links, use `nofollow` on links that "leak" between silos, and keep sitewide navigation minimal. That strict version is where the claims start to fall apart.

## Claim by claim

### "The folder structure tells Google what the page is about"

Partly true at best. Google's [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) says grouping similar pages in directories can help Google learn how often URLs in each directory change, and that this tends to matter once a site has more than a few thousand URLs. Its [ecommerce structure guidance](https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure) adds that Google doesn't rely mainly on URL structure and instead looks at the links between pages.

Descriptive words in a path may help a little with understanding a page, and folders make your own reporting easier. But a folder silo that isn't backed by internal links is mostly cosmetic.

### "Links between silos leak authority"

No primary source supports this. Google's [link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) encourage linking to related pages in context wherever that helps readers understand the current page. A guide to trail running that links to a waterproof jacket page is helping the reader, even if the jacket sits in a different department.

There is a grain of truth behind the worry: if every page links to everything, links stop carrying much meaning. The answer is selective linking, not walls. The post on [how PageRank flows through internal links](/blog/how-pagerank-flows-through-internal-links-in-plain-english/) explains why.

### "Use nofollow to seal the silo"

This one is out of date. Google changed how it handles `nofollow` years ago: links marked `nofollow` do not redirect their share to the other links on the page, so nofollowing cross-silo links doesn't concentrate anything. It just removes a discovery path. Internal `nofollow` is a common audit finding for exactly this reason. See the [link attributes guide](/blog/nofollow-sponsored-and-ugc-link-attributes-explained/) for when `nofollow` is appropriate (paid and untrusted outbound links, not your own pages).

### "Topical grouping helps"

True. Google uses links between pages to understand what pages are about, and its [ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) describes link analysis systems, including PageRank, as part of that. A hub that links to every page in its topic, with descriptive anchors, and spokes that link back, gives a clear picture. This is the part of siloing worth keeping, and it is the same idea as a topic cluster.

## Silo versus cluster: the practical difference

| Aspect | Strict silo | Topic cluster |
|---|---|---|
| Links inside the topic | Dense | Dense |
| Links across topics | Avoided or nofollowed | Allowed where useful, kept intentional |
| URL folders | Required | Optional |
| Sitewide navigation | Minimised | Normal |
| Main risk | Dead ends; users can't reach related topics | Over-linking if every page links to every page |

For most sites, the cluster model gives the benefits without the cost. If you want more detail on planning clusters, read [topical authority with content clusters](/blog/topical-authority-how-to-build-it-with-content-clusters/).

## When a stricter grouping does make sense

There are cases where tighter boundaries are sensible:

- **Very different audiences.** A company selling to both consumers and enterprises may keep those sections separate because the readers rarely overlap, not for PageRank reasons.
- **Large multi-topic publishers.** Clear sections (`/health/`, `/finance/`) with their own hubs and navigation make sites easier to maintain and report on.
- **Crawl management on huge sites.** On sites with millions of URLs, directory grouping can help Google learn which sections change often, as the starter guide notes.

In each case the boundary is about users, maintenance or crawl patterns. None of them requires removing useful links between sections.

Take a hypothetical outdoor retailer with sections for running, hiking and cycling. A strict silo would stop the "trail running shoes" guide from linking to hiking socks or a waterproof jacket. But a trail runner reading that guide is the kind of person who buys those things. Keep the sections, keep their hubs, and let the guide link to the two or three hiking pages a runner would want.

## How to build a sensible "virtual silo"

1. **List your topics.** Five to ten for a typical business site, based on how customers think about what you offer.
2. **Assign each page to one primary topic.** Pages that fit two topics pick one home and link to the other.
3. **Create a hub per topic** that introduces it and links to every important page in it.
4. **Link spokes to their hub** early in the body, and to siblings where a reader would want the other page next.
5. **Add cross-topic links on purpose.** Ask whether a reader of this page would plausibly want that page. If yes, link it.
6. **Make breadcrumbs reflect the primary topic**, so each page shows its position.
7. **Leave navigation alone.** A normal main menu across all topics is fine.

A simple test for each cross-link:

```text
Keep the link if:
  - the target answers a question this page raises, or
  - the target is the next step for this reader (product, booking, deeper guide)
Remove or skip it if:
  - it exists only to pass "value", or
  - the anchor would have to be forced to fit the sentence
```

## Measuring whether your grouping works

Silo or cluster, you can check it with a crawl:

- Count inbound internal links per page, grouped by topic. Each hub should be the most linked page in its topic.
- Check click depth. Pages in each topic should sit within three clicks of the home page through the hub.
- Look for orphans inside a topic: pages the hub forgot.
- Look for cannibalisation: two pages in the same topic targeting the same query. Tight grouping makes these easy to spot, and the [cannibalization guide](/blog/keyword-cannibalization-find-it-and-fix-it/) covers the fix.

## Check it with br-web-seo

br-web-seo doesn't score "silo purity", because there's no evidence it matters. It does check the parts that do: click depth (LINK-010), orphan pages (LINK-011), descriptive anchors (LINK-012) and `nofollow` on internal links (LINK-009), which is how strict silos often show up. It also checks that each folder level resolves instead of returning a 404 (CRAWL-028) and that URLs stay short and readable (URL-005).

```text
Use the br-web-seo skill to group my pages by topic folder, report internal links within and across topics, and flag internal nofollow links and orphans in each group.
```
