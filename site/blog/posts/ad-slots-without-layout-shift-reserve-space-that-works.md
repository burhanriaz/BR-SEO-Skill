---
title: "Ad slots without layout shift: reserve space that works"
description: "How to stop display ads from pushing content around: size ad slots from fill data, handle multi-size and fluid slots, and avoid collapsing empty slots."
date: 2027-01-02
cluster: Performance & Core Web Vitals
tags: cls, ads, layout shift, core web vitals, css
photo_query: news website laptop screen
photo_alt: A laptop showing a news website with display ad spaces beside the article
---
Ad slots cause layout shift when the page gives them no height until a creative arrives. Reserve space in CSS before the ad script runs: a fixed size or a `min-height` per breakpoint, based on the creatives that serve most often. Don't collapse unfilled slots above the fold, keep fluid ads below the fold, and confirm with field CLS.

## Key takeaways

- An empty `<div>` waiting for an ad has zero height. When the creative renders, everything below it moves, and that counts toward CLS.
- Reserve space with CSS, not JavaScript. A script that sets the height can itself run too late.
- For multi-size slots, choose between reserving the largest, smallest or most common size. Your fill data decides which.
- Fluid ads can't reserve space in advance. Keep them below the fold.
- Measure in the field. Lab tests often load no ads, or a different ad from the one your visitors get.

## Why ads shift layout

A typical ad slot starts as an empty container in the HTML. The ad library loads, runs an auction, and then injects an iframe with the winning creative. Until that moment, the browser has nothing to size the container by, so it lays out the page as if the ad isn't there. When a 250 px tall creative appears, every element below it drops 250 px.

[web.dev's guide to optimizing CLS](https://web.dev/articles/optimize-cls) names ads as one of the largest sources of layout shift on the web. They combine every risk factor: they load late, they come from a third party, their size isn't known until the auction ends, and they often sit near the top of the page, where a shift moves the most content.

The shift doesn't need to happen during load either. An ad that refreshes every 30 seconds with a taller creative, or a slot that loads lazily as the reader scrolls, shifts content while someone is reading. Scrolling is not a user input that excuses a shift, so those count too. The [main CLS guide](/blog/cumulative-layout-shift-stop-your-page-from-jumping/) explains how shifts are scored and grouped.

## Reserve space in CSS

The core fix is a rule in your stylesheet that gives the container a size before any script runs:

```html
<div class="ad-slot ad-slot--in-article" id="div-gpt-ad-article-1"></div>
```

```css
.ad-slot--in-article {
  min-height: 250px;
  display: flex;
  align-items: center;
  justify-content: center;
}

@media (min-width: 768px) {
  .ad-slot--in-article { min-height: 90px; }
}
```

`min-height` rather than `height` lets the slot grow if a larger creative serves. That growth is still a shift, but a smaller one than growing from zero. Centring the creative inside the reserved box makes leftover space look intentional when a smaller ad fills it.

Google's [Publisher Tag guide on minimizing layout shift](https://developers.google.com/publisher-tag/guides/minimize-layout-shift) makes the same recommendation and adds a warning: don't reserve space with JavaScript. If the script that sets the height loads after the first paint, you get the shift anyway.

### Sizes per breakpoint

Ad sizes usually differ between phones and desktops. A leaderboard (728×90) on desktop might become a 320×50 or a 300×250 unit on mobile. Put each size in a media query that matches the size mapping in your ad server, so the reserved space and the requested sizes stay in step. If your ad ops team changes the size mapping, the CSS needs to change with it. That is an easy dependency to forget.

## Multi-size slots: pick a strategy

Many slots accept several sizes, for example 300×250, 300×600 and 336×280. You can only reserve one height, so you trade blank space against shift risk:

| Strategy | Shift risk | Blank space | Good for |
|---|---|---|---|
| Reserve the largest size | None | Most, when a small ad wins | Slots above the fold |
| Reserve the most common size | Low | Some | Most in-content slots |
| Reserve the smallest size | High, when a large ad wins | Least | Slots far below the fold |

Google's guide suggests using your ad server's historical data to choose. If the reporting shows that 300×250 serves 80% of the time in a slot, reserving 250 px covers most impressions with no shift. Check the expansion and contraction settings in your ad server too, because they control which sizes can win in that slot.

As a rule of thumb, be more conservative the higher the slot sits on the page. A shift near the top moves more of the viewport, so it scores higher.

## Empty slots: don't collapse above the fold

When an auction returns no ad, many setups collapse the slot to zero height. If the slot was reserved at 250 px and then collapses, the content below moves up by 250 px. That is a layout shift in the other direction, and it counts the same.

Options, in order of preference for slots near the top:

1. Keep the space and show a house ad, a placeholder or a neutral background.
2. Collapse only slots that are unlikely to fill, and start them collapsed. Google Publisher Tag lets you choose whether a slot starts expanded or collapsed. Use your fill rate per slot to decide.
3. Collapse slots that sit well below the fold, where the shift happens before the reader gets there.

A simple placeholder style:

```css
.ad-slot:empty::before {
  content: "Advertisement";
  font: 12px/1 system-ui, sans-serif;
  color: #767676;
}
```

The label also helps readers tell ads apart from content, which is one of the questions in [Google's page experience self-assessment](https://developers.google.com/search/docs/appearance/page-experience): can visitors easily tell the main content apart from other content?

## Fluid, sticky and refreshing ads

**Fluid ads** size themselves to their content after rendering. There is no size to reserve in advance, so Google's guide says they will always shift layout. Use them only below the fold, and request them early so they resize before the reader scrolls to them.

**Sticky and anchor ads** are positioned with `position: fixed` or `sticky`. A fixed element sits outside the normal flow, so its appearance doesn't move other content. The risk is different: a large sticky ad that covers much of a phone screen works against the reader. Keep anchor ads small and easy to dismiss. The [interstitials post](/blog/intrusive-interstitials-and-googles-page-experience-guidance/) covers where an overlay becomes intrusive.

**Refreshing ads** can swap a 250 px creative for a 600 px one mid-read. Either restrict the refresh to the same size or reserve the larger size from the start.

**Lazy-loaded ads** that load as the reader approaches them are good for performance, but only if the slot is already sized. An unsized lazy slot shifts content during scrolling, right where the reader's eyes are.

## How to find ad-related shifts

Lab tests are a weak guide for ads. A Lighthouse run from a data centre may get a different creative, or no ad at all, because of targeting and consent. Use several sources:

- **DevTools Performance panel.** Record a load on a throttled phone profile, then scroll. The Layout shifts track highlights the elements that moved. If the moved element is the content under an ad container, the ad is the cause.
- **Publisher Ads Audits for Lighthouse.** Google's guide mentions this Lighthouse plugin, which has an audit for ad-related layout shift.
- **Real user monitoring.** The web-vitals library's attribution build reports the element behind the largest shift. Group results by template and by slot ID.
- **Field data.** Your Core Web Vitals report and CrUX show whether p75 CLS stays at 0.1 or below. As of November 2026, 0.1 is still the "good" threshold. [Lab and field data](/blog/lab-data-vs-field-data-why-pagespeed-scores-disagree/) disagree most often on CLS, and ads are a common reason.

## A checklist for every ad slot

1. The slot has a CSS size or `min-height` in the stylesheet, not set by JavaScript.
2. Each breakpoint's reserved height matches the size mapping in the ad server.
3. Multi-size slots reserve a height chosen from fill data.
4. Slots above the fold don't collapse when unfilled.
5. Fluid ads appear only below the fold.
6. Refreshes keep the same size, or the larger size is reserved.
7. Field CLS is tracked per template, with the shifting element recorded.

Ads also add JavaScript, network requests and main-thread work. That affects INP and LCP more than CLS, and it is covered in [third-party scripts](/blog/third-party-scripts-the-hidden-core-web-vitals-killer/).

## Check it with br-web-seo

br-web-seo rates CLS against the 0.1 and 0.25 thresholds with check PERF-003, using field data when it exists and labelling lab-only results. On ad-heavy templates it lists the containers that shift content and the reserved heights they need, and MOBILE-006 flags overlays that cover the main content on a phone. The fix report gives the CSS per slot and per breakpoint.

```text
Use the br-web-seo skill to audit layout shift from ads on https://example.com/news/: list every ad slot with its reserved height, flag slots that collapse or have no reserved space, and give the CSS fixes per breakpoint.
```
