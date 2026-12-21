> EXAMPLE OUTPUT. Fictional product ("Tallybird", a made-up invoicing tool) and a made-up URL. Shows the format landing-preflight produces; nothing here was measured on a real site.

# Preflight: https://tallybird.example/invoicing
Checked 2026-12-14. 2 blockers, 4 should-fix, 2 nice-to-have.

## Blockers

### 1. Canonical points at the staging host
Check: C1. Found: `https://staging.tallybird.example/invoicing`. Want: absolute canonical matching the live URL.
Why it matters: search engines may consolidate ranking onto a host that returns 401 to crawlers.
Fix (`templates/layout.html`):
```html
<link rel="canonical" href="https://tallybird.example/invoicing">
```

### 2. JSON-LD block does not parse
Check: S1. Found: one block, trailing comma after `"offers"`. Want: valid JSON.
Why it matters: invalid blocks are ignored, so the page gets no rich result eligibility.
Fix (`templates/invoicing.html`):
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Tallybird",
  "applicationCategory": "BusinessApplication",
  "operatingSystem": "Web",
  "url": "https://tallybird.example/invoicing"
}
</script>
```
Pricing and rating fields were left out on purpose. The page shows a "from $19" price but no rating, so add `offers` only if the price stays on the page.

## Should-fix

### 3. Title is 69 characters
Check: T1. Found: "Tallybird Invoicing Software for Freelancers and Agencies | Tallybird" (69). Want: 52 to 58.
Why it matters: the tail gets cut off in results, and the brand name appears twice.
Fix (`templates/invoicing.html`):
```html
<!-- 58 chars -->
<title>Invoicing Software for Freelancers and Studios | Tallybird</title>
```
This swaps "Agencies" for "Studios" to land in range. If the team needs "Agencies" for keyword reasons, use "Invoicing Software for Freelancers, Fast | Tallybird" (52) and move "agencies" into the H1.

### 4. Meta description is 94 characters
Check: M2. Found: 94. Want: 128 to 153.
Fix (`templates/invoicing.html`):
```html
<!-- 137 chars -->
<meta name="description" content="Send invoices in two clicks, track who has paid, and chase late payments automatically. Free for your first five clients, no card needed.">
```
The free-tier claim is taken from the pricing section of the page. Confirm it is still current before merging.

### 5. og:image missing
Check: O1, O2. Found: og:title, og:description, og:url present, no og:image, no twitter:card. Want: all four tags plus a twitter:card (checks O1 and O2).
Fix (`templates/layout.html`):
```html
<meta property="og:image" content="https://tallybird.example/img/invoicing-og.png">
<meta name="twitter:card" content="summary_large_image">
```
The image file must exist at 1200 by 630 pixels. It was not in the fetched page, so add the asset in the same PR.

### 6. Only 3 internal links in the body
Check: L1. Found: 3 internal, 1 of them to the pricing page. Want: 5 or more, 2 or more to non-nav pages.
Fix (`content/invoicing.md`), anchors and targets taken from existing pages in the repo:
- "recurring invoice templates" to `/guides/recurring-invoices`
- "how late fees are calculated" to `/guides/late-payment-fees`
- "compare Tallybird plans" to `/pricing`

## Nice-to-have

### 7. Two images have no alt text
Check: I1. Found: `/img/dashboard-shot.png`, `/img/client-portal.png`. Want: 0 missing.
Fix:
```html
<img src="/img/dashboard-shot.png" alt="Tallybird dashboard listing unpaid invoices by due date">
<img src="/img/client-portal.png" alt="Client portal view of a single invoice with a Pay now button">
```

### 8. Heading outline skips straight to h3
Check: H3. Found: the first h3 appears before any h2 in the hero. Want: h2 first.
Fix: change the hero tagline from `<h3>` to `<p class="tagline">` so styling stays and the outline is clean.

## Passed
T2, M1, H1, H2, S2, S3, L2, R1

## Not verified
The pricing table is rendered by JavaScript, so its text and any offer markup could not be checked from server HTML.
