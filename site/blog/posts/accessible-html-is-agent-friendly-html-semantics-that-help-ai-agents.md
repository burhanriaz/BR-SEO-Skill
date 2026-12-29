---
title: "Accessible HTML is agent-friendly HTML: semantics that help AI agents"
description: The HTML semantics that help AI agents use your site: landmarks, headings, names, states, forms, tables and live regions, and how to test them.
date: 2026-12-29
cluster: AI Search & GEO
tags: accessibility, ai agents, semantic html, aria, forms
photo_query: keyboard typing hands
photo_alt: Hands typing on a laptop keyboard with a web form visible on the screen
---
AI agents that operate websites read the accessibility tree: the browser's list of elements with a role, a name, a state and a description. Pages built with native HTML elements, real landmarks, logical headings, labeled forms, exposed states and data tables with headers give agents the same clear map they give screen readers. Use ARIA only to fill gaps native HTML can't, and test the tree directly.

## Key takeaways

- Agents and assistive technology read the same structure: role, name, state and description.
- Landmarks and headings let an agent jump to the right region instead of scanning everything.
- States such as expanded, selected, current and invalid tell an agent what its last action did.
- Group related form fields with `fieldset` and `legend`, and use `autocomplete` tokens.
- Native elements first. ARIA added on top of the wrong element makes things worse.
- Test the accessibility tree with browser tools or automated snapshots, not just visually.

## Why the accessibility tree matters to agents

Browsers build an accessibility tree from the DOM for assistive technologies. MDN's [accessibility tree entry](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility_tree) lists what each node carries:

| Property | What it means | Example |
|---|---|---|
| Role | What kind of thing it is | button, link, textbox, navigation |
| Name | What it's called | "Add to cart", "Email address" |
| State | Its current condition | expanded, checked, disabled, invalid |
| Description | Extra explanation | "Must be at least 8 characters" |

Browser agents use this tree, often alongside screenshots, because it's compact and unambiguous. A screenshot shows a blue rectangle; the tree says "button, Continue to payment, disabled". The basics (real links, real buttons, labels and `alt` text) are covered in [making your website usable by AI agents that browse](/blog/making-your-website-usable-by-ai-agents-that-browse/). This post goes into the semantics that help an agent understand the page and the result of what it just did.

## The first rule: use native elements

The W3C's [Using ARIA](https://www.w3.org/TR/using-aria/) note opens with the rule that matters most: if a native HTML element or attribute already has the semantics and behavior you need, use it instead of adding ARIA to something else. A `<button>` comes with a role, keyboard support and focus handling. A `<div role="button">` comes with a role and a promise you now have to keep in JavaScript.

```html
<!-- Native: role, name, focus and keyboard for free -->
<button type="button" aria-expanded="false" aria-controls="filters">Filters</button>

<!-- Re-implemented: easy to get wrong, often missing keyboard support -->
<div class="btn" role="button" tabindex="0">Filters</div>
```

ARIA is for the gaps: states on custom widgets, relationships between elements, and names for controls that have no visible text.

## Landmarks: give the page regions

Landmarks let an agent jump to "main content" or "site navigation" without reading the header first. Native elements create them:

```html
<header>…site header…</header>
<nav aria-label="Main">…primary links…</nav>
<main>
  <h1>Blue Kettle 1.5 L</h1>
  …
</main>
<aside aria-label="Related products">…</aside>
<footer>…</footer>
```

Rules: one `<main>` per page; label each `<nav>` when there's more than one ("Main", "Breadcrumb", "Footer"); wrap search in `<search>` or a form with `role="search"`.

## Headings: an outline the agent can follow

An agent looking for "returns policy" on a long help page scans the headings. Give every page one `<h1>` that states its topic, then nest `<h2>` and `<h3>` in order without skipping levels for visual size. Don't use headings for styling alone: a "Subscribe now" `<h2>` in the footer of every page pollutes the outline.

## Names: specific and unique

Every interactive element needs an accessible name, and on a list of products those names must be unique. Ten buttons all named "Add to cart" force the agent to guess which one belongs to which product.

```html
<!-- Ambiguous in a product grid -->
<button>Add to cart</button>

<!-- Unique: visible text stays short, the name is specific -->
<button aria-label="Add to cart: Blue Kettle 1.5 L">Add to cart</button>
```

If you use `aria-label` on a control with visible text, start the label with that exact visible text, so voice-control users and agents matching on what they see still find it. Link text follows the same rule: "Compare plans" beats "Learn more" repeated six times.

## States: tell the agent what happened

After an agent clicks, it needs to know whether anything changed. States carry that answer.

| Situation | Use | What the agent learns |
|---|---|---|
| Menu, accordion, filter panel | `aria-expanded="true/false"` on the toggle | Whether the panel is open |
| Current page in navigation | `aria-current="page"` | Where it is |
| Selected tab or option | `aria-selected="true"` with proper tab roles | Which option is active |
| Toggle buttons | `aria-pressed="true/false"` | Whether a setting is on |
| Unavailable action | Native `disabled` | That it can't proceed yet |
| Field with an error | `aria-invalid="true"` plus `aria-describedby` to the message | What's wrong and where |
| Disclosure | `<details>` and `<summary>` | Open or closed, natively |

Keep states in sync with what's shown. A panel that's visibly open while the toggle says `aria-expanded="false"` misleads every tool that reads the tree.

## Forms: structure, not just labels

Labels are the minimum. Agents filling a form also need to know how fields relate and what format each expects.

```html
<fieldset>
  <legend>Delivery speed</legend>
  <label><input type="radio" name="speed" value="standard" checked> Standard (3 to 5 days, free)</label>
  <label><input type="radio" name="speed" value="express"> Express (next day, $9.00)</label>
</fieldset>

<label for="phone">Phone number</label>
<input id="phone" name="phone" type="tel" autocomplete="tel" aria-describedby="phone-hint">
<p id="phone-hint">We only call about delivery problems.</p>
```

- `fieldset` and `legend` group radio buttons and checkboxes under a question.
- Correct `type` values (`email`, `tel`, `number`, `date`) set expectations.
- `autocomplete` tokens such as `email`, `given-name`, `postal-code` and `cc-name` tell agents and browsers exactly what each field holds.
- Put hints and formats in text linked with `aria-describedby`, not only in placeholders, which disappear on input.
- Mark required fields with `required`, not just an asterisk.

## Tables: let facts line up

Comparison and spec tables are where agents extract facts. A table built from `<div>`s loses every relationship between a value and its header.

```html
<table>
  <caption>Plan comparison</caption>
  <thead>
    <tr><th scope="col">Feature</th><th scope="col">Starter</th><th scope="col">Team</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Users</th><td>3</td><td>25</td></tr>
    <tr><th scope="row">Price per month</th><td>$12</td><td>$49</td></tr>
  </tbody>
</table>
```

With `th` and `scope`, "$49" is understood as "Team, Price per month". Use tables for data, not layout.

## Dynamic updates: announce them

When an action updates part of the page without a reload ("Added to cart", "3 results found", "Saved"), announce it in a live region so tools reading the tree see the change:

```html
<p role="status">Blue Kettle 1.5 L added to cart. Cart total: $39.00</p>
```

Use `role="status"` for confirmations and `role="alert"` for errors that need attention. Use the native `<dialog>` element for modals, with a visible close button and a heading, so agents can tell they're in a dialog and how to leave it.

## How to test

Look at the tree, not the pixels.

1. **Browser DevTools.** Chrome and Firefox both have an Accessibility panel showing each element's role, name and state. Check your key controls.
2. **Automated snapshots.** Playwright's [ARIA snapshots](https://playwright.dev/docs/aria-snapshots) produce a YAML outline of the tree (role, name and nesting) that you can store and compare between releases, which catches regressions such as a button losing its name.
3. **Automated checkers.** Lighthouse and axe-based tools flag missing names, labels and invalid ARIA.
4. **Keyboard pass.** Complete the main flow using only the keyboard. Focus order and focus visibility problems surface quickly.
5. **Standards check.** [WCAG 2.2](https://www.w3.org/TR/WCAG22/) is the reference if you need a full conformance review.

The same fixes help checkout flows, which matter most when agents shop; see [agentic commerce: preparing product pages and checkout](/blog/agentic-commerce-preparing-product-pages-and-checkout-for-ai-agents/). For anchor wording, see [anchor text best practices](/blog/anchor-text-best-practices-for-internal-and-external-links/).

## Check it with br-web-seo

br-web-seo checks the semantics that overlap with agent readiness: LINK-001 (links are crawlable anchors), LINK-002 (no onclick-only navigation), LINK-012 (descriptive anchor text), IMG-002 and IMG-003 (descriptive and present `alt` attributes), HTML-007 (`<html lang>`) and RENDER-009 (no content behind interaction). It reports each issue with the element and the fix, and flags anything it couldn't verify in the rendered DOM.

```text
Use the br-web-seo skill to audit the product and checkout templates of https://www.example.com for agent-friendly semantics: native controls, accessible names, form labels, link text and alt attributes.
```
