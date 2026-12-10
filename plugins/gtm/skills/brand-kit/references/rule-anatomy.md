# Rule anatomy

What a kit covers, what to look for in each area, and how to write a usage
rule an agent can follow.

## Contents

- [How to write a usage rule](#how-to-write-a-usage-rule)
- [Quotas](#quotas)
- [Areas](#areas)
- [Worked example](#worked-example)
- [Where rules come from](#where-rules-come-from)

## How to write a usage rule

A value says what something is. A rule says when to use it, how much, and
what never to do with it. Write each rule in five parts:

| Part | What it is | Example |
| :--- | :--------- | :------ |
| Rule | One instruction, behaviour not adjective | "Use the accent blue for one moment per screen: a single hero field, chart series or callout." |
| Why | What it does for this brand | "One saturated moment makes the page feel deliberate; two makes it look like a template." |
| Tell | How you spot a miss | "The accent appears in more than one block, or fills more than 15% of the screen." |
| Fence | Where it stops applying | "Focus rings and inline links don't count; they use the accent at small size." |
| Do / don't | A real asset or crop of each | `assets/examples/do/hero-one-moment.png`, `assets/examples/dont/blue-everywhere.png` |

Adjectives ("clean", "bold", "premium") are not rules. Ask what the
designer would change in an asset that fails the adjective, and write that.

## Quotas

Tokens carry every value at equal weight, so agents use them at equal
weight. Most brands have a few elements that only work because they're rare.
Give each one a quota, and a number where possible so it can be checked:

- the accent colour (one moment per screen; a coverage limit)
- the highlight or signal colour (only for buttons, link states, markers)
- the display face (headings only, never body, never below a size)
- the mark or symbol (once per screen; never on a busy background)
- gradients, textures and hero fields (which page types get one)
- an editorial or italic face (a word or a line, not a paragraph)
- motion (where, how long, and what happens with reduced motion)

Put the number in `brand-kit.json` as `max_coverage` on the colour, or in
`checks`. Keep the counted ones ("once per screen") as written rules.

A quota measures pixels, so it can't tell the brand's own primary button
from a misused yellow card. List the components a quota permits under
`quota_exempt`, and set `max_coverage_narrow` where a phone screen makes
the permitted uses a bigger share.

## Scopes

Some colours and faces are right in one place and wrong everywhere else:
the extra stops in a hero gradient, a sub-brand or product palette, a mono
face for code. Give them `only_in` with the selectors of those places, so
the check allows them there and flags them anywhere else. A flat palette
can only say "in the kit" or "not in the kit"; scopes say where.

## Areas

Work through each area. Skip one only when the brand genuinely has no rule
for it, and say so.

| Area | Look for | Typical rules |
| :--- | :------- | :------------ |
| Colour | Every colour in use, by role; which are neutrals; dark mode pairs | Role of each colour; quotas for saturated colours; which colours may carry text; pairs that pass contrast |
| Type | Faces and their jobs; scale; weights; tracking; line length | Display face for headings only; body face and minimum size; mono only for code and commands; maximum line length |
| Layout | Grid, content width, gutters, density, alignment | Content width; how sections stack; how much whitespace; left-aligned or centred |
| Shape | Radius, borders, shadows, dividers | One radius for standalone cards, square corners in grids; hairlines over shadows |
| Components | Buttons, links, cards, labels, forms | Which button is primary and how many per screen; link treatment; label style |
| Mark and logo | Lockups, clear space, minimum size, backgrounds | Clear space as a multiple of a letter; minimum size; never on a gradient; never recoloured |
| Imagery | Photography, illustration, product UI, diagrams, icons | Real product UI only, never mocked results; illustration line weight; icon set |
| Data and charts | Series colours, axis style, labels | Series order; accent only for the series that matters; label directly, no legends where possible |
| Motion | Easing, duration, what moves | One easing curve; nothing loops; reduced motion shows the final state |
| Accessibility | Contrast, focus, text size, alt text | Contrast minimums; visible focus; no text in images |
| Copy | Voice profile pointer; never list; preferred terms; claims | Point to the voice profile; scan for banned phrases; claims go through proof |

## Worked example

From a real rebrand: a light system with one saturated blue, a yellow
highlighter and a pink signal colour, a heavy display serif for headings,
a book sans for body, and a small orb mark.

```markdown
### Accent blue — one moment per screen  (ratified)
Use `accent` for a single moment per screen: one hero field, the key chart
series or one callout block.
Why: the system is mostly white and ink; one saturated moment gives each
page a focal point. More than one turns it into a template.
Tell: two blue blocks on one screen, or blue covering more than 15% of it.
Fence: links, focus rings and small icons don't count.
Do: assets/examples/do/one-blue-moment.png  Don't: assets/examples/dont/two-blue-blocks.png
Checked by: check_visual.py (max_coverage 0.15) + a person for "one moment".

### Yellow is a highlighter, not a paint  (ratified)
Use `highlight` only for primary buttons, the link hover sweep and the
tilted word-mark behind one word in a headline.
Why: yellow is the brand's light. As a fill it looks cheap and fights the blue.
Tell: a yellow card, section background or text colour.
Fence: none.
Checked by: check_visual.py (max_coverage 0.06, `quota_exempt` the primary button and the word-mark) + a person.

### Pink is a light, not a paint  (proposed)
Use `signal` for motion, live markers, chart series and gradient bridges.
Never for fills, body text, word highlights or the mark.
Tell: pink text or a pink block.

### Product colours stay on their product  (ratified)
Each product's two colours appear only on that product's plate, icon and
markers. `only_in: ["[class*='fam']", "[data-product]"]`
Why: the colours tell products apart; on general pages they'd read as a new brand colour.
Tell: a product's teal on a section, button or chart on a general page.

### Display face for headings only  (ratified)
Set every heading in the display face; never body copy, labels or buttons.
Why: the face is heavy and characterful; in running text it shouts.
Tell: display face below 20px, or on a button.
Checked by: check_visual.py (fonts allowed per role) + a person.

### Mono for code and commands only  (ratified)
`only_in: ["code", "pre", "kbd", ".cmd"]`
Tell: mono numbering, eyebrows or labels. (The first check of this kit
caught mono step numbers on its own homepage, which the rule hadn't
anticipated: the owner decides whether the rule or the page changes.)

### The mark appears once per screen  (ratified)
The orb is the logo's full stop. Use it once per screen, in the lockup or as
the favicon. Never on a hero gradient, never as decoration.
Tell: the mark repeated as a bullet, pattern or background.
```

Notice that each rule is something an agent can act on and a checker can
test, and that the reason lets the agent handle a case the rule didn't name.

## Where rules come from

- **Corrections.** Each time the owner or a designer changed an asset, the
  change is a rule. Ask for five recent ones.
- **The best assets.** What do the five assets the owner is proudest of have
  in common that a generic asset doesn't?
- **The existing CSS.** Comments, class names and one-off overrides often
  hold rules nobody wrote down ("one saturated moment per page").
- **A two-variant question.** When a rule is unclear, make two small
  versions that differ on that one thing and ask which is right. Offer the
  choice, don't ask an open question; the reason given is the rule.
