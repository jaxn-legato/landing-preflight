# Landing page checklist

Seventeen checks. Each line gives an id, the check, and the pass criterion.

## Title and meta

- T1 Title length. Pass at 52 to 58 characters.
- T2 Title content. Pass if the primary keyword appears in the first 33 characters and the brand name appears at most once.
- M1 Meta description present. Pass if exactly one tag exists.
- M2 Meta description length. Pass at 128 to 153 characters.

## Headings

- H1 Single H1. Pass if exactly one h1 exists and it is non-empty.
- H2 H1 and title agree. Pass if the H1 shares the primary keyword with the title.
- H3 Outline depth. Pass if there are at least 3 h2 tags and no h3 appears before the first h2.

## Open Graph

- O1 Core tags. Pass if og:title, og:description, og:image and og:url are all present.
- O2 Image size hint. Pass if og:image is an absolute https URL and a twitter:card tag exists.

## Structured data

- S1 JSON-LD present. Pass if at least one application/ld+json block parses as JSON.
- S2 Type fit. Pass if a SoftwareApplication, Product, Organization or FAQPage type matches what the page shows.
- S3 No orphan claims. Pass if every rating, price or review in the markup also appears in the visible page.

## Links and images

- L1 Internal links. Pass at 5 or more internal links in the body, at least 2 pointing to non-nav pages.
- L2 Anchor quality. Pass if no anchor reads "click here", "read more" or "here".
- I1 Image alts. Pass if 0 content images lack an alt attribute.

## Canonical and robots

- C1 Canonical. Pass if one rel=canonical exists, it is absolute, and it matches the final URL (ignoring tracking parameters).
- R1 Robots. Pass if no noindex or nofollow appears in the robots meta tag on a page meant to rank.
