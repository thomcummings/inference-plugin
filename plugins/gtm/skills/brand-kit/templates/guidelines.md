# [Brand] guidelines

Kit version [x.y.z] · owner [name] · updated [YYYY-MM-DD]

[Two or three sentences: what the brand should feel like in use, in plain
words, and the one thing that makes it recognisable. Then the positioning
line, verbatim from its source, if the team has one.]

How to read this: each rule has a reason, the tell that shows a miss, the
fence where it stops applying, and a do and a don't. `ratified` rules are
settled. `proposed` rules are the current default: follow them, and say when
you relied on one. "Checked by" says whether a script checks the rule or a
person does.

## Colour

| Role | Token | Value | Use | Never |
| :--- | :---- | :---- | :-- | :---- |
| [accent] | `--color-accent` | [#hex] | [one moment per screen] | [text on dark, two blocks] |

### [Rule title]  ([ratified / proposed])
[Rule.]
Why: [reason].
Tell: [how a miss shows].
Fence: [where it stops applying].
Do: [assets/examples/do/...]  Don't: [assets/examples/dont/...]
Checked by: [check_visual.py (limit) / a person / both].

## Type

| Role | Face | Sizes | Use | Never |
| :--- | :--- | :---- | :-- | :---- |

[Rules in the same shape.]

## Layout and shape

[Rules.]

## Components

[Buttons, links, cards, labels: rules. Point to the classes in
`components.css`; don't describe what the CSS already holds.]

## Mark and logo

[Lockups, clear space, minimum size, backgrounds: rules.]

## Formats

[One entry per asset type the team makes: size, margins, type sizes at that
size, what the first screen holds, how to check it (e.g.
`check_visual.py --size 1200x630`).]

## Imagery, data and motion

[Rules.]

## Accessibility

[Contrast minimums, focus, minimum text size. These are also in `checks`.]

## Copy

Voice: [path to the voice profile]. Never list and preferred terms are in
`brand-kit.json` under `copy` and checked by `check_copy.py`. Claims and
numbers: [path to the proof bank, or "ask the owner"].

## What the scripts check, and what a person checks

| Checked by script | Checked by a person |
| :---------------- | :------------------ |
| [colours in use, contrast, fonts, minimum text size, accent coverage, banned phrases] | [one moment per screen, hierarchy, imagery style, use of the mark, fit for the brief] |
