---
title: "Agentic commerce: preparing product pages and checkout for AI agents"
description: Prepare product pages and checkout for AI shopping agents: where UCP and ACP stand in 2026, feed and markup accuracy, agent-friendly checkout and bot access.
date: 2027-01-01
cluster: AI Search & GEO
tags: agentic commerce, ecommerce, product schema, ai agents, checkout
photo_query: shopping cart laptop
photo_alt: A laptop showing an online store checkout page beside a credit card on a desk
---
Agentic commerce is shopping done partly or fully by AI agents: finding products, comparing them and sometimes paying. To prepare, make your product data complete and accurate in feeds and on the page, keep prices and stock in the server-rendered HTML with matching Product markup, build a checkout an agent can complete with labeled fields and no surprise challenges, and decide whether to join the protocols Google and OpenAI offer.

## Key takeaways

- As of November 2026, Google's Universal Commerce Protocol (UCP) powers checkout in AI Mode and Gemini for select merchants.
- OpenAI scaled back Instant Checkout in March 2026 and now uses its Agentic Commerce Protocol (ACP) mainly for product discovery.
- Accurate feeds and product pages matter more than any protocol: agents compare facts.
- Agents that browse need a checkout built from native, labeled form controls.
- Don't let bot rules block the agents that are buying for your customers.

## Where the protocols stand

Things have moved fast and reversed at least once, so check each vendor's docs before you commit engineering time.

| Protocol | Owner | What it does | Status, November 2026 |
|---|---|---|---|
| Universal Commerce Protocol (UCP) | Google, with retailers and platforms | Lets shoppers check out from your store inside AI Mode in Search and the Gemini web app | Live for select merchants; interest form and waitlist |
| Agentic Commerce Protocol (ACP) | OpenAI and Stripe, open source | Product feeds and promotions for ChatGPT discovery; a checkout spec agents can call | Discovery is the focus; merchants keep their own checkout |
| Agent Payments Protocol (AP2) | Google, with payments partners | A payments layer describing what a user authorized an agent to buy | Announced September 2025; a building block rather than a merchant program |

### Google: UCP-powered checkout

Google's [UCP developer guide](https://developers.google.com/merchant/ucp) describes a native checkout integration that connects your checkout logic to AI Mode and Gemini, using your existing Merchant Center shopping feeds. Its [Merchant Center help article](https://support.google.com/merchants/answer/16837055) adds the details that matter for planning:

- Products must be eligible in the United States, Canada or Australia, and the feature is limited to select merchants for now.
- Only listings with the `native_commerce(checkout_eligibility)` attribute show the "Buy" button.
- You stay the merchant of record. Payments run through Google Pay, so your payment service provider must accept a Google Pay token.

### OpenAI: from Instant Checkout to discovery

OpenAI launched Instant Checkout in ChatGPT with Stripe in September 2025, built on the [Agentic Commerce Protocol](https://www.agenticcommerce.dev/). On 24 March 2026 it [changed course](https://openai.com/index/powering-product-discovery-in-chatgpt/): it said the first version of Instant Checkout lacked the flexibility it wanted, shifted focus to product discovery, and lets merchants complete purchases through their own checkout. Merchants share product feeds and promotions through ACP, Shopify merchants are covered through Shopify Catalog, and larger retailers can build ChatGPT apps for deeper integration.

The lesson for planning: protocols change, but the work underneath them, clean product data and a usable checkout, carries over to every one.

## Step 1: make product data complete and true

Every agent, protocol or not, starts from your product data. An agent comparing three kettles can only choose yours if it can read the facts it's comparing.

| Fact | Where it must appear | Common failure |
|---|---|---|
| Price and currency | Feed, page text, `Offer` markup | Sale price on the page, old price in the feed |
| Availability | Feed, page text, `availability` | "In stock" in markup on a sold-out product |
| Variants (size, color) | Separate variant URLs or clear selectors, feed `item_group_id` | Variants only in a JavaScript dropdown |
| Shipping cost and speed | Page text, shipping markup or Merchant Center settings | "Calculated at checkout" only |
| Return window and cost | Return policy page and markup | Policy in a PDF or image |
| Identifiers (GTIN, MPN, brand) | Feed and `Product` markup | Missing, so the agent can't match the product across stores |
| Specifications | HTML text or a table | Specs only in images |

Keep feed, page and markup synchronized from one source. Price and availability mismatches are a frequent cause of Merchant Center disapprovals, and an agent that finds two prices will either distrust you or quote the wrong one. The markup side is covered in [Product schema and merchant listings](/blog/product-schema-and-merchant-listings-a-practical-guide/) and Google's [merchant listing structured data guide](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing).

## Step 2: put the facts in the initial HTML

Many AI fetchers read the raw HTML without running JavaScript. Test your key templates:

```bash
curl -s https://www.example.com/products/blue-kettle \
  | grep -oE '"price": ?"[0-9.]+"|In stock|Out of stock|Free returns[^<]*'
```

If the price or stock appears only after a client-side API call, render it on the server. Give each variant a stable URL (or a query parameter) that loads with that variant selected, so an agent can link to exactly what it recommended.

## Step 3: build a checkout an agent can finish

Browsing agents, such as Google's `Google-Agent` acting for a user, operate your checkout the way a keyboard or screen-reader user does: through the accessibility tree. What blocks them is what blocks those users.

- **Guest checkout.** Forced account creation stops most agent purchases. Offer guest checkout, with account creation after payment.
- **Labeled, typed fields.** Every input needs a `<label>`, the right `type` and an `autocomplete` token so the agent knows what goes where.
- **Visible, specific errors** next to the field: "Postcode doesn't match the city", not a red border.
- **Stable steps.** Going back shouldn't empty the cart or the form.
- **Clear totals before payment:** item price, shipping, tax and discounts as text.
- **No hover-only or drag-only controls** in the flow.

A shipping form that works for agents and people alike:

```html
<form action="/checkout/shipping" method="post">
  <label for="name">Full name</label>
  <input id="name" name="name" autocomplete="shipping name" required>

  <label for="postcode">Postcode</label>
  <input id="postcode" name="postcode" autocomplete="shipping postal-code" required
         aria-describedby="postcode-error">
  <p id="postcode-error" role="alert" hidden>Enter a valid postcode.</p>

  <button type="submit">Continue to payment</button>
</form>
```

The deeper semantics are in [accessible HTML is agent-friendly HTML](/blog/accessible-html-is-agent-friendly-html-semantics-that-help-ai-agents/).

### Leave payment authentication to the payment flow

Agents shouldn't hold card numbers, and responsible ones hand control back to the user for payment and strong customer authentication. Don't try to remove 3-D Secure or similar steps for agents. Do make sure the hand-off works: the payment step should load at a stable URL and survive the user taking over the session.

## Step 4: let buying agents through

Bot protection tuned for scrapers often blocks agents acting for paying customers.

1. **Separate reading from abuse.** Rate-limit and challenge at login, account creation and card-testing patterns, not on product pages.
2. **Recognize verified agents.** Google publishes IP ranges for `Google-Agent` in its user-triggered fetchers documentation and is experimenting with Web Bot Auth signatures. Many CDNs can verify signed agents automatically.
3. **Test with agent user agents** on product and cart URLs and compare status codes with a normal browser.
4. **Avoid CAPTCHAs before checkout.** Reputable agents won't solve them, so the purchase stops there.

## Step 5: decide on protocol participation

| Question | If yes |
|---|---|
| Do you sell in the US, Canada or Australia and use Merchant Center? | Check UCP requirements and submit Google's interest form |
| Are you on Shopify? | Your catalog may already reach ChatGPT through Shopify Catalog; confirm in your admin |
| Do you have engineering capacity for a native checkout integration? | Evaluate UCP native checkout; keep your own checkout as the fallback |
| Do you sell internationally or in other categories? | Focus on data quality and agent-usable checkout until programs expand |

Whatever you choose, measure it. Agent-initiated orders may arrive with distinctive referrers or partner fields; tag them in your order data so you can compare their conversion and return rates with other channels. For multi-country catalogs, the feed rules in [multi-regional ecommerce SEO basics](/blog/multi-regional-ecommerce-seo-basics/) apply here too.

## Check it with br-web-seo

br-web-seo checks the product-page and access side of agentic commerce: SCHEMA-007 (Product and Offer match the visible page), SCHEMA-003 (markup matches visible content), RENDER-002 and GEO-006 (prices and facts in the raw HTML), and GEO-004 (bot management doesn't block allowed AI agents). It reports each mismatch with the template and the fix.

```text
Use the br-web-seo skill to audit https://www.example.com for agentic commerce readiness: compare price and stock in HTML, JSON-LD and our feed export, and test agent access to product and cart pages.
```
