---
name: site-check
description: >-
  Check one web page against four playbooks (search basics, AI search, metadata and
  sharing, accessibility), give it a level from 0 to 3 on each, and hand back a short,
  ranked fix list with the exact new text or tag for each fix. Reads the live or staging
  page, so it works on any platform: Next.js, Astro, Webflow, Framer, WordPress. Use on
  "check this page", "is this page ready to ship", "how does our homepage do for SEO",
  "will ChatGPT or Perplexity understand this page", "is this page AI-search ready",
  "check our metadata", "quick accessibility check", "what should we fix on this page
  first", even when the word audit is not used. Not for a whole-site crawl or audit,
  rewriting the page (messaging or copywriting skills), developing positioning
  (positioning), or ranking and traffic analysis, which needs Search Console data.
---

# Site check

One page in, four levels and a short fix list out. The point is not a score. It's the three to five changes that would most improve how this page is found, understood, quoted and used, each written so someone can make it this week.

It reads what's actually served (the HTML, and the page as a browser renders it), so it doesn't need access to the site's code or builder.

## What you need

- **The page URL.** A staging or preview URL works too. Then pass the public address with `--site-url`, so the sitemap and internal links are matched correctly.
- **Optional, and it sharpens the judgement:** who the page is for, and what it should get them to do. If the user has a context folder (positioning, ICP, messaging), read it first. Don't ask for anything the page or the folder already tells you.

## Method

### 1. Collect the evidence

```bash
uv run --with playwright scripts/page_evidence.py URL --out site-check/<page-slug> --render [--site-url PUBLIC_URL]
```

This writes `evidence.json`, `page-text.md` (the rendered text with headings), `raw-text.md` (what a crawler that doesn't run JavaScript sees), and desktop and mobile screenshots. If Playwright or its browser isn't available, run without `--render` and say in the report that the rendered checks could not run. Don't install browsers without asking.

If the page can't be fetched at all (blocked, login, network), stop and say so. Don't check a cached or remembered copy.

### 2. Read the page like a buyer, then like a machine

Before scoring anything:

1. Read `page-text.md` top to bottom, then look at both screenshots.
2. Write the five-second sentence (check A4): what a stranger would say this is, who it's for, and why it's different. Use only the first screen of text.
3. Write down the two or three questions a buyer would ask an AI assistant that this page should answer (A7).
4. Compare `raw-text.md` with `page-text.md`. If big parts are missing from the raw text, that is usually the most important AI-search finding.

### 3. Run the playbooks

Work through `references/playbooks.md` in order: search basics, AI search, metadata and sharing, accessibility. For every check, record pass, fail or could not run, with the evidence. Quote the page for every **(read)** check.

The level is the highest level whose checks all pass. Don't round up. A page with a strong level 3 but a failing level 1 check is at level 0 on that playbook, and the report says why.

### 4. Pick what to fix first

From all the failures, choose at most five. Rank them by:

1. Fails that block a whole playbook (a noindex, words missing without JavaScript, no H1).
2. Fails that change what a buyer or an AI engine understands (the five-second sentence, the self-contained answer, sections that don't answer their headings).
3. Fails that are cheap and visible (share card, title, description, contrast).

Merge failures that one change fixes. For every fix, **draft the change**: the new title, the one-sentence answer, the tag, the colour value. "Improve the meta description" is not a fix. A new 150-character description is.

Never invent facts for a draft. If a fix needs a number, customer name or claim the page doesn't have, write the sentence with a marked gap, `[number: e.g. hours saved per week]`, and say who has to supply it.

### 5. Write the report

Use `templates/report.md`. Save it as `site-check/<page-slug>/report.md` next to the evidence, and give the user the levels table, the five-second sentence and the top fixes in the chat.

## Judgement rules

- **Strict on the read checks.** A4 to A8, S7, S8, M3 and M4 are where this skill earns its keep. Generic output ("consider clarifying your value proposition") is a fail of the skill, not the page. Quote, then say exactly what to change.
- **Evidence or it didn't happen.** Every result points at a value in `evidence.json`, a quote, or a screenshot.
- **Platform-aware fixes.** Say where the change is made: the page's code, the builder's page settings (Webflow and Framer both have per-page SEO and Open Graph fields), the CMS, or the robots and sitemap files.
- **Lab, not field.** Speed and accessibility numbers come from one automated load. Say so, and don't overstate them.
- **No sales lines.** The report never recommends a vendor, agency or service, and never says the page needs "a full audit". It lists what this check can't see, and stops.

## Self-check before you hand over

- [ ] Every check has a result and evidence. "Could not run" says why.
- [ ] The five-second sentence is written, and is specific to this page.
- [ ] No more than five fixes. Each has drafted text or an exact value, an effort, and the level it moves.
- [ ] No invented facts in any draft. Gaps are marked.
- [ ] The report names no company, service or person as the one to hire.
- [ ] The "can't see" section is there and honest.

## Hand-offs

- The page's message is unclear and the fix is bigger than a sentence: `positioning`, then `messaging-framework`.
- The claims need sources before they can be made specific: `context-layer`.
- Many pages need the same checks on a schedule: `routine-design` (agentops plugin), to turn this into a recurring check.
