---
title: Building an editorial calendar from search data
description: Use Search Console, Google Trends and keyword data to score topics, publish ahead of seasonal peaks, and split fixed capacity between new pages and refreshes.
date: 2027-01-01
cluster: Content & Keywords
tags: editorial calendar, content planning, search console, google trends
photo_query: wall calendar planner desk
photo_alt: Paper wall calendar with handwritten publishing dates above an office desk
---
Schedule each piece for when people search for it, and rank the backlog by demand, business value and how winnable the topic is. Start from Search Console queries you already show up for, add seasonality from Google Trends, score every topic the same way, then slot new pages and refreshes into a fixed weekly capacity. Review it monthly against what the data shows.

## Key takeaways

- Your own Search Console data is the best starting point: it shows demand you can already win.
- Publish seasonal content six to ten weeks before the peak so it has time to be crawled and settle.
- Score every candidate with the same formula so the calendar isn't driven by whoever shouts loudest.
- Reserve a fixed share of capacity for refreshes. New posts aren't the only way to grow.
- A calendar is a hypothesis: review it monthly and move slots when the data changes.

## Why base the calendar on search data

Many editorial calendars are built from ideas: what the team finds interesting, what a competitor just published, what the CEO saw at a conference. Some of those ideas are good. The problem is that nothing tells you which ones people search for, when they search for them, or whether you could rank.

Search data answers those three questions. It won't tell you what to say, and it shouldn't be the only input: product launches, customer questions and original research belong on the calendar too. But it makes the default order defensible.

## Step 1: Collect demand

Pull three sources into one sheet.

### Search Console queries

In the [Performance report](https://support.google.com/webmasters/answer/7576553), set the date range to the full 16 months available and export queries with clicks, impressions and average position. The interface export is capped at 1,000 rows. For larger sites, the [Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) returns far more and can split by page and date.

The most useful rows are queries with impressions but few clicks, at positions 8 to 30. You already have some relevance for them. A dedicated page, or a better section on an existing page, often moves them.

### Seasonality from Google Trends

For each candidate topic, check [Google Trends](https://support.google.com/trends/answer/4365533) over five years in your target country. Trends shows relative interest on a 0 to 100 scale, not absolute volume, so use it for timing: when does interest start rising, when does it peak, and is the topic growing or fading year on year?

### Keyword tool data (optional)

An Ahrefs, Semrush or SE Ranking export adds volume estimates and difficulty scores for topics you don't rank for yet. Treat both as rough. Volume estimates are weakest for specific, long-tail queries, and difficulty scores are each vendor's own model. The [keyword research workflow](/blog/keyword-research-from-scratch-a-step-by-step-workflow/) covers building this list from scratch.

## Step 2: Group into topics, not keywords

A calendar slot is a page, not a keyword. Group queries that the same page should answer. A practical test is search result overlap: if two queries return mostly the same top results, they belong on one page. The [keyword clustering guide](/blog/keyword-clustering-by-serp-overlap-build-pages-that-rank-for-dozens-of-terms/) explains the method.

For each group, record whether you already have a page that targets it. That decides whether the slot is a new page or a refresh.

## Step 3: Score every topic the same way

Use one simple formula, for example:

| Factor | Score 1 | Score 3 | Score 5 |
|--------|---------|---------|---------|
| Demand (impressions or estimated volume, relative to your site) | Low | Medium | High |
| Business value | Loosely related to what you sell | Supports a product or service | Directly leads to a conversion |
| Winnability | Results dominated by much stronger sites | Mixed | You already rank on page 2 or have unique expertise |
| Effort (reversed) | Needs original research or new design | Moderate | Quick: mostly existing knowledge |

Priority = demand × business value × winnability × effort. Multiplying, rather than adding, means a topic with no business value scores low however much traffic it has.

A sheet row might look like this:

```text
topic,type,demand,value,winnable,effort,priority,peak_month,publish_by
"tax deadline checklist",new,5,4,3,4,240,April,February
"invoice template",refresh,4,5,4,5,400,none,next open slot
"history of accounting",new,2,1,2,3,12,none,backlog
```

## Step 4: Set the publish date from the peak

For seasonal topics, work backwards from the peak shown in Trends:

1. **Find the start of the rise**, not just the peak. Many topics climb for weeks before they top out.
2. **Publish six to ten weeks before the rise** for new pages. New URLs need time to be discovered, crawled and to settle in the results. This is a planning buffer, not a Google rule.
3. **Refresh existing seasonal pages three to four weeks before the rise.** They're already indexed; they only need updating.
4. **Keep the same URL every year.** A page at `/tax-deadline-checklist/` updated annually builds links and history. A new `/tax-deadline-checklist-2027/` starts from zero each time.

Evergreen topics fill the gaps between seasonal slots, in priority order.

## Step 5: Fit it to real capacity

A calendar that assumes more output than the team can produce well becomes a source of thin content. Set capacity first, then fill it:

- **Count realistic slots.** If two writers can each produce one solid piece a week with review, you have eight slots a month, not twenty.
- **Reserve 30 to 50 percent for refreshes.** On an established site, updating a page that ranks on page 2 often beats a new page. The [content decay guide](/blog/content-decay-spot-falling-pages-before-traffic-disappears/) shows how to find candidates.
- **Leave one flexible slot a month** for news, launches and opportunities nobody planned.
- **Assign an owner and a brief to every slot** at least two weeks ahead. The [content brief guide](/blog/how-to-write-a-content-brief-writers-can-actually-use/) covers what the brief should contain.

## Step 6: Review monthly

At the start of each month:

- **Check last month's pieces.** Are they indexed? Use URL Inspection for anything not showing impressions after a few weeks.
- **Re-pull Search Console data** and look for new queries gaining impressions. These are emerging topics.
- **Move slots** when Trends or Search Console shows a shift. A topic that peaked earlier than last year should move up.
- **Retire ideas** that have sat in the backlog for six months with low scores. A long backlog is noise.

## Common mistakes

- **Scheduling by keyword.** Ten slots for ten variants of one query produce ten competing pages. Group first.
- **Publishing on the peak.** A Black Friday guide published in late November is too late for that year.
- **Ignoring refreshes.** Teams that only publish new pieces leave their best rankings to decay.
- **Planning by volume alone.** High-volume, low-value topics fill the calendar and the analytics without filling the pipeline.
- **Trusting tool volume over your own data.** Where Search Console impressions and a vendor estimate disagree, your impressions are real.

## Check it with br-web-seo

In keyword research mode, br-web-seo reads a Search Console export, groups queries into topics, separates topics that need a new page from those an existing page should cover, and produces a keyword map you can schedule from. When pages go live, its audit confirms each one matches the search intent of its target query (ONPAGE-019), has a unique, descriptive title (ONPAGE-002, ONPAGE-004) and is linked from the site so it's found (LINK-011).

```text
Use the br-web-seo skill to turn my Search Console export (gsc-queries.csv) into a prioritised topic list for example.com, marking each topic as new page or refresh, and suggest publish-by dates for anything seasonal.
```
