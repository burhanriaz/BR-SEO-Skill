---
title: "Auditing an international site: a step-by-step process"
description: "A step-by-step international SEO audit: map markets to URLs, test crawl access per locale, validate hreflang and canonicals, and read results by country."
date: 2026-12-30
cluster: Local & International
tags: international seo, seo audit, hreflang, multilingual
photo_query: laptop analytics dashboard
photo_alt: Laptop on a desk showing an analytics dashboard with charts by country
---
Start by mapping each market to its URLs, then check in order: can crawlers reach every locale, does each locale index as itself, are hreflang sets valid and complete, is the content and markup really localized, and how does each market perform in Search Console? Fix access and canonical problems before hreflang, because hreflang can't work on pages Google won't index.

## Key takeaways

- Write down the intended market model first. You can't judge hreflang without knowing which pages should exist for whom.
- Test access per locale with no `Accept-Language` and a US-like request, the way Googlebot arrives.
- Canonicals come before hreflang: a cross-language canonical makes the set irrelevant.
- Sample by template, not by page. One broken template is thousands of broken pages.
- Read Search Console results per country and per folder, not site-wide.

## Step 0: write down the market model

Before crawling anything, get a table like this from the site owner or build it from the site:

| Market | Language | URL pattern | hreflang | Currency | Notes |
|---|---|---|---|---|---|
| Germany | German | `/de/` | `de` | EUR | Also serves Austria |
| Switzerland | German, French | `/de-ch/`, `/fr-ch/` | `de-CH`, `fr-CH` | CHF | Separate prices |
| France | French | `/fr/` | `fr` | EUR | |
| UK | English | `/en-gb/` | `en-GB` | GBP | |
| Rest of world | English | `/en/` | `en`, `x-default` | USD | Fallback |

This is the reference for every later check. Most findings are a difference between this table and what the site does. If the model itself is unclear, for example two English versions with no real differences, that is the first finding.

## Step 1: choose your sample

For each locale, pick one URL per key template: home, category, product or service, article, and any locale-specific templates such as store locators. Five templates across six locales gives 30 URLs: small enough to inspect by hand, broad enough to catch template bugs. Use a full crawl afterwards to measure how widespread each problem is.

## Step 2: crawl access per locale

Googlebot's default IPs appear to be in the US and it sends no `Accept-Language` header, according to Google's [locale-adaptive pages documentation](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages). Test each sample URL that way, then with a local language header:

```bash
while read -r url; do
  a=$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' "$url")
  b=$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -H 'Accept-Language: fr-FR' "$url")
  echo "$url | none: $a | fr: $b"
done < sample-urls.txt
```

| Check | Pass when |
|---|---|
| Status | Every locale URL returns 200 with and without the header |
| Redirects | No locale URL redirects based on header or IP; only the bare root may |
| robots.txt | No locale folder disallowed by mistake |
| Robots meta and headers | No `noindex` on locale pages meant to rank |
| Bot rules | A Googlebot user agent gets the same status as a browser |

Google's [multi-regional sites guidance](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) advises against IP-based content adaptation and automatic redirects. If you find one, it is usually the highest-impact fix of the audit. [Language detection and Accept-Language](/blog/language-detection-and-accept-language-serve-the-right-version/) covers the fixes.

## Step 3: indexing and canonicals per locale

For every sample URL, record the canonical and the robots directives:

- Each locale page should be **its own canonical**. A French page canonicalizing to English is a critical finding.
- The canonical must match the URL used in hreflang, the sitemap and internal links.
- In Search Console, use URL Inspection on a few pages per locale and compare the user-declared and Google-selected canonical. If Google keeps choosing the other region for same-language pairs, the pages are probably too similar.

[Hreflang and canonical tags: making them agree](/blog/hreflang-and-canonical-tags-making-them-agree/) explains the patterns to look for.

## Step 4: hreflang

Now collect hreflang from wherever it is declared: HTML `<head>`, HTTP `Link` headers and sitemaps. Note which method is used. If more than one is, every source must agree.

Check, for each set:

1. **Codes**: valid ISO 639-1 language, optional ISO 3166-1 alpha-2 region, no `en-UK`, no country codes used as languages. Google's [localized versions documentation](https://developers.google.com/search/docs/specialty/international/localized-versions) lists the supported formats.
2. **Self-reference**: each page lists itself.
3. **Return links**: if A lists B, B lists A.
4. **Targets**: every `href` returns 200 directly, is indexable and is its own canonical.
5. **Completeness**: every locale in your market model that has an equivalent page appears in the set.
6. **x-default**: present if you have a selector page or redirecting root.
7. **Placement**: HTML tags inside `<head>`, not pushed into `<body>` by an invalid element earlier in the head.

A crawl is the only practical way to check return links at scale: build a graph of every annotation and look for one-way edges. The detailed workflow is in [hreflang errors: how to validate and fix them](/blog/hreflang-errors-how-to-validate-and-fix-them/).

Search Console no longer reports hreflang errors: the International Targeting report was deprecated in 2022. Your crawl is the source of truth.

## Step 5: language and localization quality

Hreflang only tells Google which version is for whom. The page itself has to deliver:

| Check | How |
|---|---|
| `<html lang>` matches content | Compare the attribute with the visible text |
| Main content translated | Not just navigation and footer; Google treats pages with the same main-content language as duplicates |
| Metadata localized | Title, meta description, headings and image alt text in the page's language |
| Local details | Prices, currency, phone numbers, addresses, shipping and legal pages for that market |
| Same-language variants differ | `en-GB` vs `en-US`: spelling, prices and terms, not just a flag |
| Mixed-language pages | No large untranslated blocks, reviews or widgets in another language |
| Language selector | Real links to the equivalent page, labelled in each language's own name |

Machine translation isn't banned, but untranslated or poorly translated templates are common audit findings.

## Step 6: structured data per locale

Extract the JSON-LD from the same product or article in each locale and diff it. Look for:

- Prices and currencies that don't match the visible page, usually copied from the default store.
- Names and descriptions left in the default language.
- `Organization` nodes that differ between locales, or a different `@id` for the same company.
- Addresses and phone numbers from the head office on local store pages.

## Step 7: sitemaps and internal links

- One sitemap set per locale, or one index covering all, with only 200, canonical, indexable URLs.
- Every locale's important pages appear in the sitemaps.
- Internal links within a locale stay in that locale. A German page linking to English product pages leaks users and signals.
- The language selector links to the equivalent page, not every locale's home page.

## Step 8: performance by market

Compare server response time and field Core Web Vitals per market where you have the data. A site hosted in one region with uncached HTML can be fast at home and slow abroad. Test from a location near each major market, not just from the office.

## Step 9: results by country

In Search Console's Performance report:

1. Filter by **page** (URL contains `/de/`) and look at the **Countries** tab. Most German-folder clicks should come from German-speaking countries.
2. Filter by **country** (Germany) and look at **Pages**. If many clicks land on `/en/` pages, Google may be showing the wrong version: check hreflang and canonicals for those pages.
3. Compare queries per locale. Untranslated queries ranking on the wrong locale are a clue to missing or broken alternates.

If each locale has its own Search Console property (common with ccTLDs or subdomains), repeat this per property.

## Step 10: prioritize and report

| Severity | Typical findings |
|---|---|
| Critical | Forced geo or language redirects; cross-language canonicals; locale folders blocked or `noindex` |
| High | Hreflang targets redirecting or non-canonical; missing return links on key templates; markup prices in the wrong currency |
| Medium | Missing self-reference; inconsistent methods; untranslated metadata; mixed-language templates |
| Low | Missing `x-default`; `lang` attribute mismatch; selector labelled with flags |

Report each finding with the template affected, the number of URLs, an example URL and the exact fix. A developer should be able to act on it without re-running your audit.

## Check it with br-web-seo

br-web-seo runs the whole INTL area: valid codes (INTL-001), self-reference (INTL-002), return tags (INTL-003), x-default (INTL-004), targets that are 200 and canonical (INTL-005), hreflang kept off `noindex` pages (INTL-006), consistent methods (INTL-007), `lang` agreement (INTL-008), cross-language canonicals (INTL-009) and forced locale redirects (INTL-010). It combines them with canonical, sitemap and structured data checks such as INDEX-013, CRAWL-010 and SCHEMA-003, and scores the result.

```text
Use the br-web-seo skill to audit https://www.example.com as an international site: map its locales and URL patterns, test each locale for forced redirects and cross-language canonicals, validate every hreflang set, and give me a prioritized fix list grouped by template and market.
```
