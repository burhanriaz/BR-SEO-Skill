---
title: "Annotating Search Console and analytics: keeping a change log"
description: "How to keep an SEO change log: use Search Console and GA4 annotations for key events, and keep a master log so every traffic change can be matched to its cause."
date: 2027-01-01
cluster: Audits & Tooling
tags: search console, ga4, annotations, change log, seo operations
photo_query: laptop analytics dashboard
photo_alt: Laptop on a desk showing an analytics dashboard with line charts and data tables
---
Keep one master change log of everything that could move search traffic (releases, content changes, migrations, tracking changes, campaigns and Google updates), with a date, what changed, which URLs and who did it. Then mirror the important entries as annotations in Search Console and Google Analytics, so anyone looking at a chart sees the cause next to the line. The log answers "what happened on that date?" in seconds.

## Key takeaways

- Most traffic investigations start with "what changed?" A change log turns that into a lookup.
- Search Console has had custom annotations since November 2025; GA4 has them too. Both are shared with everyone on the property.
- Search Console annotations are short (120 characters), capped at 200 per property and deleted after 500 days, so they can't be your only record.
- Log tracking changes as carefully as site changes. Many "drops" are measurement breaks.
- Write each entry at the time, by the person who made the change.

## Why a change log pays off

When organic clicks fall 20% in a week, the first hour of the investigation is usually spent asking around. Did we release something? Did marketing stop a campaign? Did someone change the consent banner? Was there a Google update? Did Search Console have a reporting issue?

A change log answers most of these immediately. It also makes the other SEO jobs easier: a before-and-after test needs exact dates, a forecast review needs to know when projects shipped, and an executive summary needs a confident "why". Google's guide to debugging search traffic drops lists technical issues, ranking updates, seasonality and site moves as common causes. A good log covers every one of them.

## What to log

| Category | Examples |
|----------|----------|
| Releases | Template changes, new page types, framework or CMS upgrades, navigation changes |
| SEO changes | Title rewrites, canonical or robots changes, redirects, sitemap changes, structured data |
| Content | Batches of new pages, consolidations, deletions, large refreshes |
| Infrastructure | CDN or WAF rule changes, hosting moves, HTTPS or domain changes, bot management settings |
| Tracking | Analytics tag changes, consent banner changes, new filters, property moves |
| Marketing | TV, PR or paid campaigns that lift branded search; email sends to blog content |
| External | Google ranking updates, Search Console data anomalies, competitor launches, outages |

For external events, link the source: Google's [Search Status Dashboard](https://status.search.google.com/) for ranking updates and incidents, and the [data anomalies page](https://support.google.com/webmasters/answer/6211453) for known Search Console reporting issues.

## The master log

Keep it somewhere everyone can write to and nobody can lose: a shared spreadsheet, a table in your wiki, or a file in the repository. A small fixed set of columns is enough:

```text
date,type,summary,urls_or_scope,owner,ticket,expected_effect,annotated
2026-03-03,release,Category template v2 (new filters; canonical moved to SeoHead),/category/*,dev-team,WEB-1412,neutral,gsc+ga4
2026-03-06,seo-fix,Restored server-side canonical on category template,/category/*,dev-team,WEB-1420,recovery,gsc+ga4
2026-03-10,tracking,Consent banner v3: analytics waits for consent,site-wide,analytics,MKT-88,sessions may drop,ga4
2026-03-12,external,Google core update started (Search Status Dashboard),site-wide,seo,,unknown,gsc
```

A few rules make the log useful:

- **One row per change**, dated with the day it went live in production, not the day it was merged.
- **Write it at the time.** Reconstructed logs miss the small changes that cause the big problems.
- **Name the scope**: a template, a folder or a URL list. "Site-wide" should mean site-wide.
- **Link the ticket or pull request**, so anyone can see exactly what changed.
- **Note the expected effect.** It makes surprises visible.

Adding a log entry can be part of your release checklist: see [SEO QA in the release process](/blog/seo-qa-in-the-release-process/).

## Annotations in Search Console

Google announced [custom annotations in Search Console](https://developers.google.com/search/blog/2025/11/custom-chart-annotations) in November 2025. As of November 2026, the [Search Console help page on annotations](https://support.google.com/webmasters/answer/16530728) says:

- You add one in the Performance report by right-clicking the chart on a date, picking the date and typing a note.
- Each note is up to 120 characters, and a property can hold up to 200.
- Owners and full users can add and delete annotations; restricted users can only view them.
- Annotations can't be edited, only deleted and re-created.
- They show regardless of filters, but not in comparison mode or the 24-hour view.
- Annotations older than 500 days are deleted automatically.
- Everyone with access to the property sees them, so leave out personal information.
- Search Console also adds its own system annotations for data processing and reporting issues.

Given the 200-note cap and 500-day expiry, use Search Console annotations for the events that matter for search: significant releases, SEO fixes, migrations, ranking updates. Keep a consistent format so notes are easy to scan:

```text
[release] Category template v2: canonical moved client-side (WEB-1412)
[fix] Server-side canonical restored on /category/* (WEB-1420)
[google] Core update started per Search Status Dashboard
```

## Annotations in Google Analytics 4

GA4 has its own annotations. According to the [Analytics help page on annotations](https://support.google.com/analytics/answer/15884203), as of November 2026:

- You right-click a data point on a line chart in Reports and choose to add an annotation, with a title (up to 60 characters), a description (up to 150), a single date or a date range, and a colour.
- A property can hold up to 1,000 annotations.
- Creating, editing or deleting them needs Analyst access or higher; Viewers can see them.
- They appear on report line charts across the property, and the full list is under Admin, in the Data display section.
- They can also be created through the Admin API, which is useful for adding release entries automatically.
- Google Analytics may add system annotations for events that affect data.

Use the date-range option for things with a duration, such as a campaign or a test, and a single date for releases. Pick colours by type, for example one colour for releases, one for tracking changes and one for external events, and write the scheme down in the master log.

## Keeping the three in sync

| Record | Holds | Keep |
|--------|-------|------|
| Master log | Everything, with full detail and links | Forever |
| Search Console annotations | Search-relevant events, short notes | Up to 200, 500 days |
| GA4 annotations | Events that affect traffic or tracking | Up to 1,000 |

Make the master log the source of truth and mark in an `annotated` column where each entry has been mirrored. Once a month, check that the important rows appear on both charts. If you have engineering help, a small script can read the log and create GA4 annotations through the Admin API after each release.

## Using the log when something moves

When a metric changes, filter the log to the two weeks before the change and to the affected scope. Then:

1. Check external events first: a ranking update or a known data anomaly.
2. Check tracking changes: did measurement change rather than traffic?
3. Check releases and SEO changes on the affected templates.
4. Confirm the suspected cause in the data: does the drop line up with the template, not just the date?

Our post on [diagnosing a sudden ranking drop](/blog/diagnosing-a-sudden-ranking-drop-after-a-google-update/) covers the rest of that process, and [drift checks between releases](/blog/catching-seo-regressions-between-releases-with-drift-checks/) show how to capture exactly what a release changed.

## Check it with br-web-seo

br-web-seo checks that the data you're annotating is trustworthy: CRAWL-030 (Search Console set up and clean), HTML-008 (each analytics or tag-manager ID loads once, so sessions aren't double-counted), HTML-009 (production analytics property) and PERF-011 (Core Web Vitals monitored over time). Its drift compare between two snapshots gives you a precise list of what a release changed, ready to paste into the change log.

```text
Use the br-web-seo skill to compare yesterday's and today's snapshots of https://example.com, summarise every SEO-relevant change in under 120 characters for a Search Console annotation, and write a full change log row with date, type, scope and check IDs.
```
