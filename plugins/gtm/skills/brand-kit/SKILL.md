---
name: brand-kit
description: >-
  Turn a brand's design guidelines into a kit AI agents can build with, not a
  PDF people read. Writes visual rules as usage rules with reasons and real
  do/don't examples (which colour is the accent and how much of a screen it
  may cover, which face is for headings, where the mark goes), keeps every
  value in one file that generates tokens.css and tokens.json, adds copy and
  visual checks that flag a draft before a person sees it (contrast,
  off-palette colours, accent coverage, fonts, banned phrases), and versions
  the kit with a manifest and an owner. Modes: build, check, update. Use on
  "make our brand guidelines usable by AI", "agents keep making off-brand
  designs", "turn this brand PDF into something our agents can use", "design
  tokens for our agents", "is this asset on brand", even when the word kit
  is not used. Not for voice rules from samples (voice), claims
  (proof-and-claims), brand personality (brand-archetype), taglines
  (essence-craft) or designing a page.
---

# Brand kit

Hand the brand to agents in a form they can build with and be checked against.

> Brand guidelines were made for people: a PDF, a Figma file, a folder of
> logos. A designer read them once and then used judgement. An agent can't
> read a type scale from a PDF, can't ask the designer, and keeps working
> from whatever version it was given. Give it a token file and it stays
> on-palette while putting the accent colour on everything, because the file
> holds every value and none of the rules for when to use them. The work is
> the usage rules, and a check that catches a miss before a person has to.

On the Inference Marketing System Map this is Memory and Evaluation working
together: the brand is written down once, in a form people and agents share
(Memory), and every asset is checked against it before it ships (Evaluation).

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **build** | No agent-ready kit exists: guidelines live in a PDF, a Figma file, a site's CSS or someone's head |
| **check** | An asset (an HTML page, a URL, an image, a piece of copy) needs to be checked against the kit |
| **update** | A rule or value should change, a check keeps flagging the same thing, or the brand has moved |

If check is asked for and no kit exists, say so and offer a quick build from
whatever is to hand. Don't check against values you inferred in the same run.

## The kit

One folder, wherever the team keeps shared context (a context store, a repo,
a shared drive). Every agent that makes anything visual reads it first.

```
brand-kit/
├── AGENTS.md          # read order, never list, when to ask, owner, version
├── guidelines.md      # the usage rules, with reasons and do/don't examples
├── brand-kit.json     # the one structured source: values, usage, check limits
├── tokens.css         # generated from brand-kit.json
├── tokens.json        # generated (design-tokens format, for design tools)
├── components.css     # the signature components (buttons, links, highlights, fields), copied from the brand's own CSS
├── checks/            # check_copy.py, check_visual.py, copied in so the kit stands alone
├── assets/            # logos (metadata stripped), fonts/, examples/do, examples/dont
├── manifest.json      # generated: every file, its hash, the kit version
└── CHANGELOG.md       # what changed, why, who approved it
```

When the team has a shared context store (see `context-layer`), the kit
gets one row there, `core/foundations/brand-kit`: a pointer to the folder
with owner, version and last reviewed, so agents find it from the store's
start page. The values stay in the kit, never copied into the store. Rule
status maps across: `proposed` reads as the store's `working`, `ratified` as
`canonical`, and only the kit owner promotes either. The store's foundations
freshness (365 days) is the kit's review date.

`brand-kit.json` is the only place a value lives. The CSS and token files
are generated from it by `scripts/build_kit.py`, so the human page, the CSS
and the agents can't disagree.

## Build

**Intake.**

- **Who owns the brand.** The person who can say "yes, that's us" and
  approve a rule. A kit nobody owns goes stale while agents keep using it.
- **Sources, best first:** existing tokens or CSS; a design system or Figma
  file; the guidelines PDF; the live site; 5 to 15 assets the owner is proud
  of; any assets the owner rejected or a designer corrected, with the fix.
  Corrections are the strongest material, because people describe their
  taste worse than they use it.
- **What agents will make.** Ads, social cards, decks, one-pagers,
  proposals, landing pages, product UI. This decides which rules matter
  most and which briefs the trial uses.
- **Where the kit will live**, and how agents will be pointed at it.

**Method.**

1. **Collect the values and name them by role.** Take values from existing
   tokens or CSS first, then the design file, then computed styles on the
   live site (open it in a browser and read the computed font, colour,
   radius and spacing of the headline, body, buttons, cards and links), then
   the PDF. Name every colour by its job (`accent`, `ink`, `surface`,
   `highlight`), never by its hue. Where sources disagree, list both and ask
   the owner. Record where each face loads from (`files` on its type entry:
   font files in `assets/fonts/` if the licence allows, or the URL the site
   uses) and any other name it goes by in CSS (`aliases`). Without files,
   agents name the face and every render falls back to a system font, so
   neither people nor checks can judge the result.
2. **Write the usage rules.** This is the work. Go through
   `references/rule-anatomy.md` area by area and write each pattern you find
   as a rule: the instruction, why it matters for this brand, the tell that
   shows a miss, the fence where it stops applying, and a real do and don't.
   Give every limited element a quota (the accent, the mark, the display
   face, gradients, imagery styles), because quotas are what tokens can't
   carry and agents overuse.
3. **Decide what can be checked.** Anything with a number goes into
   `brand-kit.json` under `checks` and onto the colour or type entry it
   limits: contrast minimums, maximum accent coverage, allowed fonts,
   minimum text size, palette tolerance. Three fields carry the rules a flat
   palette can't:
   - `only_in`: CSS selectors for the places a colour or face is allowed
     (a hero field's gradient stops, a product's own palette, mono only in
     code). Used anywhere else, it's flagged.
   - `quota_exempt`: the components a quota permits (the primary button,
     the highlighted word), left out when coverage is measured, so the
     quota catches misuse rather than the brand's own button.
   - `max_coverage_narrow`: a different quota for phone widths, where one
     full-width button is a large share of the screen.
   Use the selectors the brand's own pages actually use, and check them on
   the first run: a scope that names the wrong class flags every correct
   use. Anything that needs taste (fit, hierarchy, whether a layout feels
   like the brand) stays a written rule, with a person as the check. Say
   which is which in `guidelines.md`.
4. **Add the copy rules.** If the team has a voice profile, point to it
   rather than copying it. Put only the never list and the preferred terms
   into `brand-kit.json` under `copy`, so `check_copy.py` can scan for them.
   Claims and numbers belong to proof-and-claims. Say in `AGENTS.md` what
   an agent does when it can't reach the voice profile.
5. **Copy the signature components, don't describe them.** The highlighted
   word, the buttons, the link treatment, form fields: take their CSS from
   the brand's own stylesheet into `components.css`, rewritten to use the
   tokens, with one line of markup each. Agents given only a description
   guess the angle, the padding and the radius, and the guesses drift. Use
   the same class names the `quota_exempt` scopes name.
6. **Write the formats the team makes.** For each asset type from the
   intake (share card, ad, slide, event page), the size, the margins, the
   type sizes that work at that size, and what the first screen holds. Web
   tokens such as fluid heading sizes mean nothing on a fixed 1200×630 card.
7. **Show the owner, one area at a time.** Present the rules for colour,
   then type, then the rest, in plain language. Where a rule is unclear,
   show two small variants and ask which is right; the reason they give is
   the rule. Mark each rule `ratified` or `proposed`. Agents treat proposed
   rules as defaults and say when they relied on one.
8. **Assemble the kit.** Fill `templates/AGENTS.md`,
   `templates/guidelines.md`, `templates/brand-kit.json`,
   `templates/components.css` and `templates/CHANGELOG.md`. Copy `scripts/check_copy.py` and
   `scripts/check_visual.py` into `checks/`. Put logo files (with editor
   metadata stripped) and do/don't examples in `assets/`: at least one real
   example per asset type, such as a screenshot of the brand's best page.
   An empty examples folder that `AGENTS.md` points to costs more trust than
   no folder. Then run
   `python3 scripts/build_kit.py <kit-folder>` to validate the JSON and write
   `tokens.css`, `tokens.json` and `manifest.json`.
9. **Run the checks on the brand's own best page first.** Every flag on a
   page the owner already approves is either a rule the kit hasn't written
   down (a sanctioned colour, a component the quota should leave out) or a
   real inconsistency for the owner to settle. Fix the kit, or put the call
   to the owner as two or three options, and rerun until only real calls
   remain.
10. **Trial it on real briefs.** Take three briefs from the intake's list
   (for example an ad, a one-pager and a social card). Make each twice: once
   with a short brand note (the way most people prompt), once with the kit,
   and render both with the real fonts so the comparison is fair. Run both
   checks on all six (`--size` for fixed-size assets), then show the owner
   the pairs without saying which is which. Ask the kit makers what was
   unclear, missing or in their way: that list is the next version. The kit
   passes when the owner picks the kit version every time and the checks
   flag nothing the owner would let ship. Every miss becomes a proposed rule
   or a tighter check limit.
11. **Hand over.** Name the owner and the version in `AGENTS.md`. Add one line
   to every agent's standing instructions that points at the kit (see the
   template). Say how changes are made: through update mode, never by
   editing values in place.

## Check

1. **Read `AGENTS.md` and `brand-kit.json` first**, every time.
2. **Run the checks that fit the asset:**
   - Copy (text, markdown or HTML):
     `python3 checks/check_copy.py --kit brand-kit.json <file>`
   - HTML file or URL:
     `python3 checks/check_visual.py --kit brand-kit.json <file-or-url>`
     (needs Playwright for Python; checks colours in use and where, contrast,
     fonts and their roles, text size and quota coverage at desktop and
     phone widths; add `--size 1200x630` for a fixed-size asset such as a
     share card or ad)
   - Image (PNG, JPG, WebP):
     `python3 checks/check_visual.py --kit brand-kit.json <image>`
     (needs Pillow; checks palette and accent coverage only)
3. **Read the asset against the written rules** the scripts can't check:
   hierarchy, imagery style, use of the mark, the moments with a quota. Cite
   the rule for every comment.
4. **Report, don't rewrite.** One line per finding: what, where, the rule or
   limit, and the fix. Then an overall read: ships, fix first, or off-brand,
   with the two changes that would move it furthest. A checker that rewrites
   flattens everything into one safe look, and the maker stops learning what
   the brand is.

## Update

1. **Start from the evidence.** A flag that keeps coming back means either
   the rule is wrong or makers need a better example. Ask the owner which.
2. **Change `brand-kit.json` and `guidelines.md` together**, batched, never
   one value at a time. Bump the kit version (minor for new or loosened
   rules, major when a value or ratified rule changes).
3. **Run `scripts/build_kit.py`.** It regenerates the tokens and the
   manifest and warns if files changed without a version bump.
4. **Write the CHANGELOG entry:** what changed, why, who approved it.
5. **Rerun the trial briefs** when a ratified rule changed, so the kit is
   still better than no kit.

## Self-check before handing over

- Every colour is named by role, and every limited element has a quota.
- Every rule has a reason, a tell, a fence and a real do/don't example, and
  is marked ratified or proposed.
- Every value lives once, in `brand-kit.json`; generated files were rebuilt
  in this run.
- `guidelines.md` says which rules are checked by script and which by a
  person.
- `AGENTS.md` names the owner, the version and how to ask.
- No value, rule or example was invented: each traces to a source or to the
  owner's answer.
- No output promotes Inference, a service or hiring help (unless the team
  the work is for is Inference itself).

## Files

- `references/rule-anatomy.md`: the areas a kit covers, what to look for in
  each, and how to write a usage rule, with worked examples. Read during
  build step 2 and when writing a new rule in update.
- `templates/AGENTS.md`, `templates/guidelines.md`,
  `templates/brand-kit.json`, `templates/components.css`,
  `templates/CHANGELOG.md`: the kit's shapes.
  Read during build step 6.
- `scripts/build_kit.py`: validates `brand-kit.json`, writes the tokens and
  the manifest. Run in build and update.
- `scripts/check_copy.py`, `scripts/check_visual.py`: the checks. Copied into
  every kit; run in check mode.

## Handoffs

- **voice:** to capture the writing voice the kit points to.
- **proof-and-claims:** when copy makes claims or uses numbers.
- **codify-taste:** when the rules needed are judgement beyond the visual
  system, or to build an answer key from the owner's corrections.
- **evals:** to test blind whether a kit change made assets better.
- **context-layer:** to give the kit a home beside positioning and voice:
  one pointer row at `core/foundations/brand-kit`, with an owner and a status.
- **brand-architecture, brand-archetype:** when the brand itself is unsettled.

## Method lineage

Prompted by a public LinkedIn post by Orçun Seviğ, "From PDFs to AGENTS.md"
(December 2026), describing a design
studio's handover with AGENTS.md, guidelines, tokens, a manifest and a copy
check, and by the replies pointing out that tokens carry values without
usage rules and that nothing checked the visual side. The usage-rule
structure, quotas, the generated-from-one-source layout and the trial are
our own, developed on a real rebrand. The rule shape (rule, reason, tell,
fence) is shared with codify-taste and voice. `tokens.json` follows the
Design Tokens Community Group format; contrast uses the WCAG 2.x formula.
