---
name: landing-preflight
description: Run an SEO preflight on a single landing page URL before it ships. Use when the user says "preflight this page", "check the SEO on <url>", "audit this landing page", or asks for title, meta description, structured data, canonical, Open Graph, heading or internal link fixes on one page. Produces a prioritized fix list with paste-ready snippets for a PR.
---

# landing-preflight

Preflight one landing page. Fetch it, grade it against the checklist, and hand back fixes that can go straight into a pull request.

## Inputs

- One URL (required). If the user gives several, run them one at a time and keep separate fix lists.
- Optional: the target keyword and the product name. If missing, infer them from the H1 and title, and say you inferred them.

## Steps

1. Run the fetch script from this skill folder.

   ```
   python3 ~/.claude/skills/landing-preflight/scripts/fetch_page.py <url>
   ```

   If the script exits non-zero or prints a fetch error, stop and report the error. Do not guess at page contents.

2. Read `checklist.md` in this folder. Grade every check as pass, fail, or not checkable from the report. Quote the measured value next to each fail (for example "title is 71 chars, limit 58").

3. If the page source lives in the current repo, find the template or content file that renders it, so the snippets can name the exact file to edit. If it does not, say so and give snippets only.

4. Write the fix list in the format below. Order by severity, then by effort (cheapest first).

5. Check your own work before returning. Re-count every character length you quote. Confirm each JSON-LD snippet parses as valid JSON. Confirm every internal link target you suggest actually appeared in the fetched page or the repo, and never invent a URL. List anything you could not verify under "Not verified".

## Severity

- blocker: stops indexing or breaks the page in search or social (noindex on a live page, missing or wrong canonical, no H1, invalid JSON-LD).
- should-fix: measurable loss in click-through or relevance (title or description out of range, missing Open Graph image, thin internal linking).
- nice-to-have: polish with small upside (extra schema types, alt text on decorative-adjacent images).

## Output format

```
# Preflight: <url>
Checked <date>. <n> blockers, <n> should-fix, <n> nice-to-have.

## Blockers
### 1. <short finding>
Check: <checklist id>. Found: <measured value>. Want: <criterion>.
Why it matters: <one sentence>.
Fix (<file path if known>):
<paste-ready snippet>

## Should-fix
...
## Nice-to-have
...
## Passed
<comma-separated checklist ids>
## Not verified
<anything the script could not see, such as JS-rendered content>
```

## Snippet rules

- Title tag and meta description snippets state their final character count in a comment line above the snippet.
- JSON-LD goes in a full `<script type="application/ld+json">` block using only facts present on the page. Do not invent ratings, prices, reviews, or addresses.
- Internal link suggestions give the anchor text and the target path. Anchors describe the target page, never "click here".
- Keep copy in the brand voice already on the page. Do not add claims the page does not make.

## Limits

The script reads server-rendered HTML only. If the report shows an empty body or no H1 on a page that is plainly a JavaScript app, say the audit is incomplete and ask for the rendered HTML instead of failing the page.
