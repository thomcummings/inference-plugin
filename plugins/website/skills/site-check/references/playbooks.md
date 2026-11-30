# The four page playbooks

Each playbook has three levels, a short list of checks, and the ask that moves a page up a level. A page is at the highest level whose checks **all** pass. A failing level 1 check means level 0, which is a real result: say so plainly.

Evidence keys refer to `evidence.json` from `scripts/page_evidence.py`. A check marked **(read)** is judged by reading `page-text.md` and the screenshots, not by a script. Judge those strictly, and quote the page when you do.

Report every check as **pass**, **fail** or **could not run**, with the evidence. Never guess a pass. If the renderer didn't run, the rendered checks are "could not run" and the level is capped where the missing checks start.

---

## 1. Search basics

> Without this, search engines can't tell what the page is, or show it well.

| Level | Done means |
| --- | --- |
| 1. Findable | The page can be crawled and indexed, and has one clear title and H1 |
| 2. Well described | Title and description are written for the searcher, and the structure tells a crawler what matters |
| 3. Connected | The page sits in the site's structure: in the sitemap, linked with descriptive anchors, fast on mobile |

**Level 1**
- S1. Page returns 200, with no `noindex` in `meta_robots` or the `x-robots-tag` header.
- S2. `robots_txt.page_blocked_for` does not include `*`.
- S3. Exactly one H1 in the rendered page (`rendered.h1_count == 1`, or `raw.h1_count` if not rendered).
- S4. A `title` exists, 15 to 65 characters.
- S5. A `canonical` exists and points at this page's public address, or at a page you can name a reason for.

**Level 2**
- S6. A `meta_description` exists, 70 to 160 characters, and is not the same as the title.
- S7. **(read)** The title leads with what the page is about in the words a searcher would type, not only a slogan or the brand name.
- S8. **(read)** The H1 says what the page offers or answers. A clever line passes only if a subheading right under it says it plainly.
- S9. No heading skips (`heading_skips` is empty), and H2s read as an outline of the page.
- S10. `lang` is set.

**Level 3**
- S11. `sitemap.lists_this_page` is true.
- S12. At least 3 internal links (`links_internal`), and no vague anchors (`links_vague_text` empty).
- S13. Mobile render: `lcp_ms` under 2,500, `cls` under 0.1, no horizontal overflow. Lab numbers from one load: say so.
- S14. Total transfer under 3 MB and requests under 100 on first load.

**The ask:** title and description rewrites (give the exact new text), H1 or subhead fix, add the page to the sitemap, add internal links from named pages.

---

## 2. AI search

> AI answer engines quote pages they can read without JavaScript and that answer a question in a sentence or two. Pages that only hint, or that need a script to show their words, get skipped.

| Level | Done means |
| --- | --- |
| 1. Readable | AI crawlers are allowed, and the words are in the HTML without running JavaScript |
| 2. Quotable | The page says what it is, for whom and why, in plain sentences an engine could lift |
| 3. Citable | Claims carry specifics and sources, the entity is marked up, and the site offers a machine-readable summary |

**Level 1**
- A1. None of the AI crawlers in `robots_txt.ai_bots` are blocked from this page (`page_blocked_for` holds none of them). If the team blocks training bots on purpose, that's a choice: pass, and note it.
- A2. `raw_vs_rendered_words` is 0.8 or higher. Below that, crawlers that don't run JavaScript miss part of the page. Below 0.3 is a fail on its own.
- A3. Title, description, canonical and JSON-LD are not added by JavaScript (`changed_by_javascript` absent or empty).

**Level 2**
- A4. **(read)** The five-second test: from the first screen of text alone, could a stranger say what this is, who it's for, and why it's different? Write the sentence they would come away with. Fail if you can't, or if it would be generic enough to fit a competitor.
- A5. **(read)** There's at least one self-contained answer: a sentence or two that defines the offer or answers the page's main question, near the top, with no warm-up. Quote it, or say it's missing.
- A6. **(read)** Sections answer their headings. Pick the three most important H2s and say whether the first two sentences under each answer it. Two of three must pass.
- A7. **(read)** Name the two or three questions a buyer would ask an AI assistant that this page should be the answer to. Fail if the page doesn't answer any of them directly.

**Level 3**
- A8. **(read)** Claims are specific and checkable: numbers, names, dates, examples. Count the vague claims ("world-class", "leading", "trusted by teams") against the specific ones. Fail if vague claims outnumber specific ones in the main content.
- A9. JSON-LD describes the entity: `Organization` (or `Person`, `Product`, `SoftwareApplication`, `Service`) on a home or product page, `Article` on a post, `FAQPage` only if the questions are visible. `jsonld_errors` must be empty.
- A10. `llms_txt.status` is 200 and starts with an H1. This is an emerging convention, so it is level 3 only and never a reason for a lower level.

**The ask:** the one-sentence answer to put near the top (draft it), heading-to-answer rewrites, which vague claims need a number or example, server-render the text, add or fix schema.

---

## 3. Metadata and sharing

> When the page is shared in Slack, LinkedIn or a chat, this decides whether it shows a clear card or a bare link.

| Level | Done means |
| --- | --- |
| 1. Present | Open Graph title, description and image exist |
| 2. Right | The card says the same thing as the page, with an image made for sharing |
| 3. Complete | Twitter card, site name, favicon and canonical agree everywhere |

**Level 1**
- M1. `og.title`, `og.description` and `og.image` all exist.
- M2. `og.image` is an absolute URL.

**Level 2**
- M3. **(read)** The OG title and description match the page's offer. Not stale, not a different page's text, not only the brand name.
- M4. **(read)** The OG image is a share image (a card with words or a product shot, roughly 1200x630), not a logo or icon. Judge by its filename and the page when you can't open it, and say which.
- M5. `twitter.card` is `summary_large_image` when there is a share image.

**Level 3**
- M6. `og.url` equals the canonical.
- M7. `og.site_name` and a favicon exist.
- M8. Title, OG title and Twitter title don't contradict each other (they may differ in length).

**The ask:** the exact tags to add or change, and a spec for the share image.

---

## 4. Accessibility

> If people using keyboards, screen readers or small screens can't use the page, you lose them, and you fail the legal floor in many markets.

These are automated and heuristic checks. They catch common failures, not all of them. Never call a page "accessible" from this playbook alone. Say "no common failures found".

| Level | Done means |
| --- | --- |
| 1. No blockers | Images, links, buttons and form fields all have names; the page has a language and a main landmark |
| 2. Readable | Text contrast and size pass, and the page works at phone width |
| 3. Navigable | Structure, tap targets and skip links let people move through it easily |

**Level 1**
- X1. `images_missing_alt` is 0. Decorative images may use empty alt.
- X2. `links_without_name` and `buttons_without_name` are 0.
- X3. `form_fields_unlabelled` is 0.
- X4. `lang` is set, and `landmarks.main` is true.

**Level 2**
- X5. `contrast_fail_count` is 0 on both widths. Report the failures with their ratios. Elements over images or floating headers are skipped (`contrast_unknown`); say how many, and check the screenshot by eye for those.
- X6. Mobile `small_text_count` (under 12px) is 0, or only legal small print.
- X7. Mobile `overflow_x` is false.

**Level 3**
- X8. Heading order has no skips, and there's one H1.
- X9. Mobile `small_tap_target_count` (under 24px) is 0. Inline text links in a paragraph are allowed.
- X10. A skip link exists, or the page has a `nav` and `main` so screen readers can jump.

**The ask:** the elements to fix with their current and target values (for example "the 'THE THESIS' label is 3.2:1 at 10px; darken to #5a5a5a and raise to 12px").
