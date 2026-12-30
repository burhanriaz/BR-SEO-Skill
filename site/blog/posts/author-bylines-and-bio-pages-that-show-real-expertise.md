---
title: Author bylines and bio pages that show real expertise
description: Name a real person, link to one bio page, and back expertise with specific experience and credentials. Plus matching Article, Person and ProfilePage markup.
date: 2026-12-30
cluster: Content & Keywords
tags: author pages, bylines, e-e-a-t, structured data, trust signals
photo_query: business card on desk
photo_alt: Printed business card with a name and job title lying on a wooden office desk
---
A useful byline names a real person, links to a bio page, and shows why that person is qualified to write this article. The bio page should state concrete experience, relevant credentials and other places the author is known, not adjectives. Google recommends accurate bylines where readers expect them. Mark the author up with `Article` and `Person` structured data that matches the visible page, using the same author URL everywhere.

## Key takeaways

- Google "strongly encourages" accurate authorship information, such as bylines, where readers would expect it.
- A bio proves expertise with specifics: years doing the work, projects, qualifications, published work.
- Every byline should link to one author page per person, and that URL should be the same everywhere.
- Markup must match what's visible. `author.name` holds only the name; job titles go elsewhere.
- For health, money, legal and safety topics, add a named, qualified reviewer as well as the author.

## Why bylines matter

Google's [helpful content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) has a "Who" section that asks whether pages carry a byline where one might be expected, and whether bylines lead to information about the author's background and areas of expertise. It says: "We strongly encourage adding accurate authorship information, such as bylines to content where readers might expect it." It also warns against deceptive authorship information.

Note the framing: authorship is about readers trusting the page. There is no evidence that a byline by itself lifts rankings, and Google doesn't say it does. A byline that leads to a real person with real experience helps readers judge the content, and that is what the E-E-A-T concept describes. The broader picture is in [E-E-A-T in practice](/blog/e-e-a-t-in-practice-signals-you-can-add-this-week/).

## Where bylines are expected

| Content type | Byline expected? | Notes |
|--------------|------------------|-------|
| Articles, guides, reviews, opinion | Yes | Name the person who wrote it |
| Health, finance, legal, safety content | Yes, plus a reviewer | "Reviewed by" with the reviewer's credential |
| News and analysis | Yes | Often with a date and location |
| Product and category pages | Usually not | The business is the author; site-level trust pages matter more |
| Documentation | Optional | A team or "maintained by" note can work |
| Tools and calculators | Optional | Say who built and maintains it, especially for financial tools |

## Writing the byline

Keep the byline itself short and put the detail on the bio page. The examples in this article use a hypothetical author, Sara Ahmed, on a hypothetical heating site.

```text
By Sara Ahmed, Heating engineer (Gas Safe registered, 14 years in domestic installs)
Reviewed by Tom Price, Chartered building services engineer
Last updated 20 November 2026
```

Guidelines:

- **Use a real name.** Not "Admin", "Staff" or "The Team". If a team wrote the content, name the editor responsible.
- **Add a short credential line** when it's relevant to the topic. Skip it when it isn't.
- **Link the name** to the author's page.
- **Put it near the top**, under the H1, where readers look for it.
- **Show multiple authors individually** when more than one person wrote it.

## Writing the bio page

The bio page is where expertise is shown. Replace adjectives with facts.

| Weak bio | Strong bio |
|----------|-----------|
| "Sara is a passionate writer who loves home improvement." | "Sara has installed and serviced domestic heating systems since 2012 and runs a four-person installation business in Leeds." |
| "An industry expert." | "Gas Safe registered engineer (registration number on request); City and Guilds Level 3 in heat pump installation." |
| "Featured in top publications." | "Has written about heat pumps for [named trade magazine], with links to the articles." |
| No photo, no links | A real photo, plus links to a professional profile, company page and published work |

A strong bio page usually contains:

1. **Name and current role.** What they do now and for whom.
2. **Relevant experience.** Years, types of work, notable projects. First-hand experience is the hardest thing to fake and the most useful to show.
3. **Qualifications.** Only those relevant to the topics they write about. A marketing degree doesn't qualify someone to review medication advice.
4. **What they write about here.** The topics they cover, so readers can see the fit.
5. **External profiles.** Professional directories, registration lookups, a company page, conference talks, a professional social profile.
6. **Their articles.** A list of what they've written on the site.
7. **Editorial standards link.** How the site checks facts and handles corrections.

Never invent credentials, borrow a real expert's name without involvement, or attach a stock photo to a made-up persona. If it's discovered, the trust damage is far worse than having no byline.

## Structured data that matches the page

Google's [Article structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/article) lists author markup best practices. The main points:

- Include every author shown on the page, each in its own `author` entry.
- Use `Person` for people and `Organization` for organizations.
- Put only the name in `author.name`. A job title belongs in `jobTitle`, not appended to the name.
- Add `url` (or `sameAs`) so the author can be identified, ideally pointing to their author page.

On the article:

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "How to size a heat pump for an older house",
  "datePublished": "2026-02-10T08:00:00+00:00",
  "dateModified": "2026-11-20T10:30:00+00:00",
  "author": {
    "@type": "Person",
    "@id": "https://example.com/authors/sara-ahmed/#person",
    "name": "Sara Ahmed",
    "jobTitle": "Heating engineer",
    "url": "https://example.com/authors/sara-ahmed/"
  }
}
```

On the author page, Google recommends [ProfilePage structured data](https://developers.google.com/search/docs/appearance/structured-data/profile-page) with the person as `mainEntity`. A blog's author page or a news site's author page are valid uses.

```json
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "mainEntity": {
    "@type": "Person",
    "@id": "https://example.com/authors/sara-ahmed/#person",
    "name": "Sara Ahmed",
    "jobTitle": "Heating engineer",
    "description": "Gas Safe registered heating engineer with 14 years in domestic installs.",
    "image": "https://example.com/images/authors/sara-ahmed.webp",
    "sameAs": [
      "https://www.linkedin.com/in/example-sara-ahmed",
      "https://example-heating-company.co.uk/team/sara"
    ]
  }
}
```

Using the same `@id` for the person on every page lets the markup describe one entity rather than many copies. That approach is explained in [JSON-LD @id and entity graphs](/blog/json-ld-id-and-entity-graphs-explained-simply/), and the full Article field list is in [Article and BlogPosting schema done right](/blog/article-and-blogposting-schema-done-right/).

## Reviewers for sensitive topics

For content where errors could harm someone's health, finances, safety or legal position, an author isn't enough. Add a reviewer:

- Name them visibly ("Medically reviewed by…", "Reviewed by…").
- State the relevant credential and link to their bio.
- Show the review date.
- Make sure the review actually happened. A reviewer who never saw the article is deceptive authorship.

Schema.org has a `reviewedBy` property on `WebPage`. Google doesn't document a feature that uses it, so treat it as optional context; the visible reviewer line is what readers rely on.

## Common mistakes

- **One generic "Editorial Team" author** across a site where individuals clearly wrote the pieces.
- **Author pages that are just archives**: a name and a list of posts, no bio.
- **Different author URLs** for the same person across templates, such as `/author/sara/`, `/team/sara-ahmed/` and `/contributors/12/`.
- **Name fields stuffed with credentials**: "Sara Ahmed, Gas Safe, MSc, Expert" in `author.name`.
- **Byline in markup but not on the page**, or the other way round.
- **Ghost authors**: content written by one person, credited to a better-known one who didn't contribute.

## Check it with br-web-seo

br-web-seo checks authorship as part of trust and structured data review. `TRUST-005` requires health, finance, legal and safety content to name its author (and reviewer where relevant) with a linked bio and `author` schema, `SCHEMA-006` checks Article markup for `author` with a `url`, `SCHEMA-003` confirms marked-up authors are visible on the page, and `SCHEMA-008` checks that the same person uses the same `@id` across pages.

```text
Use the br-web-seo skill to audit author bylines and author pages on example.com/blog/, check that every byline links to one consistent author URL with matching Person and ProfilePage markup, and list bios that need concrete experience added.
```
