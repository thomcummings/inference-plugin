# [Brand] brand kit — read this first

Kit version [x.y.z] · owner [name, role] · updated [YYYY-MM-DD]

This folder is how [Brand] looks and sounds, written for people and agents.
Use it for anything visual or written that carries the brand: ads, social
cards, decks, one-pagers, proposals, pages, product UI.

## Read in this order

1. `guidelines.md`: the usage rules. Each has a reason; use the reason to
   handle cases the rule doesn't name.
2. `brand-kit.json`: the values and their limits. Use `tokens.css` (it also
   loads the fonts) or `tokens.json` in code and design tools; never type a
   value by hand. For pages, link `tokens.css` and then `components.css`, and
   use its classes for buttons, links and highlights.
3. `assets/`: logos and do/don't examples. Look at the examples for the kind
   of asset you're making.
4. [Voice profile: path or link]: how the brand writes. If you can't reach
   it, follow the Copy section of `guidelines.md` and say so.

## Never

- Use a colour, font or radius that isn't in the kit.
- [The brand's own hard limits, e.g. "Put the mark on a gradient or photo."]
- [e.g. "Use yellow as a fill, a background or a text colour."]
- Invent product screens, customer logos, quotes, results or numbers.
- Edit this kit. Propose changes to the owner instead.

## Ask the owner first

- Anything a rule here doesn't cover and the reasons don't settle.
- Any use of a `proposed` rule in something going outside the company.
- A new asset type (for example the first video, the first print piece).

## Before you hand anything over

- Run `python3 checks/check_copy.py --kit brand-kit.json <file>` on the copy.
- Run `python3 checks/check_visual.py --kit brand-kit.json <file-or-url-or-image>`.
- Fix what they flag, or say why a flag doesn't apply.
- Say which kit version you used, and any `proposed` rule you relied on.

## Pointer for other agents' instructions

Add this line to the standing instructions of any agent that makes branded work:

> Before making anything that carries the [Brand] brand, read
> `[path]/brand-kit/AGENTS.md` and follow it. Run its checks before handing over.
