# landing-preflight

A Claude Code skill that runs an SEO preflight on one landing page before you ship it. Give it a URL. A small Python script fetches the page and reports the title, meta description, canonical, robots tag, heading outline, Open Graph tags, JSON-LD types, link counts and images missing alt. Claude then grades that report against a 17-point checklist.

The output is a Markdown fix list ranked blocker, should-fix, nice-to-have, with paste-ready replacement snippets (title tag, meta description, JSON-LD block, internal link anchors) so the changes can go straight into a PR. The skill also tells Claude to check its own work. It re-counts characters, validates the JSON-LD, refuses to invent link targets, and lists what it could not verify.

## Install

1. Clone this repo.
2. Copy the skill folder into your Claude Code skills directory.

   ```
   git clone https://github.com/jaxn-legato/landing-preflight.git landing-preflight-repo
   cp -r landing-preflight-repo/landing-preflight ~/.claude/skills/
   ```

3. Start a new Claude Code session. Requires Python 3.9 or newer. No packages to install.

## Use

```
> preflight https://yoursite.com/pricing
```

Or run the fetch step on its own.

```
python3 ~/.claude/skills/landing-preflight/scripts/fetch_page.py https://yoursite.com/pricing
```

If the page's source is in the repo you are working in, the fix list names the file to edit. A sample result is in [examples/tallybird-preflight.md](examples/tallybird-preflight.md). It is invented output for a fictional product, there to show the format.

## What it catches

- Title tags outside 52 to 58 characters, and meta descriptions outside 128 to 153
- Missing, duplicate or empty H1, and outlines that skip levels
- Missing og:image, og:url or twitter:card
- JSON-LD that does not parse, or marks up claims the page does not show
- Thin internal linking and "click here" anchors
- Content images with no alt text
- Canonicals that point at the wrong host, and stray noindex tags

## Limits

The script reads server-rendered HTML only. Pages built entirely in the browser will come back mostly empty, and the skill says so instead of grading them. It audits one page per run and does not crawl.

## Layout

```
landing-preflight/
  SKILL.md        instructions Claude follows
  checklist.md    17 checks with pass criteria
  scripts/fetch_page.py
examples/         sample output
```
