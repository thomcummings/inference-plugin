---
name: route
description: >-
  Point someone to the right skill in this marketplace and the order to run
  things in. Consult it before answering any question about which skill,
  plugin or order to use, even when the skill list is visible, because it
  holds the flows and the "not for" lines that separate neighbours. Reads the catalogue of every skill across the plugins, checks
  which ones are actually installed, and answers with one recommended skill,
  why it fits, what to have ready, and the next one or two in sequence, plus
  what to install if the right skill is missing. Use on "where do I start",
  "which skill should I use", "what can these skills do", "is there a skill
  for this", "what should I run first", "I'm new to these plugins", "what's
  installed", "what's the order", "help me pick", even when the word skill is
  not used. Not for doing the job itself: when the request is already a
  concrete task (write our positioning, review this plan, design an agent),
  the skill for that task handles it directly.
---

# Route

Get someone to the right skill, and the right order, in one answer.

> A library of fifty skills is only useful if people find the one they need.
> Most people arrive with a job ("our messaging is a mess", "I want agents
> doing real work"), not a skill name. This skill turns the job into one
> recommendation and a short path, and says what's missing from the setup.

## When to answer, and when to step aside

Answer when someone asks where to start, which skill fits, what the skills
do, what's installed, or what order to run things in.

Step aside when the request is already a concrete job and one skill clearly
owns it. Don't route "write our positioning"; let positioning run. Routing a
clear request adds a step and nothing else.

## Method

1. **Read the catalogue.** `references/catalogue.md` lists every skill in the
   marketplace with its plugin, its job, and what it's not for. It's
   generated from the skills themselves (`scripts/build_catalogue.py`), so it
   matches what ships.
2. **Check what's installed.** Look at the skills available in this session.
   Note which plugins from the catalogue are present and which aren't. Don't
   guess: if you can't see the list, say so and ask.
3. **Find the job.** If the person named a job, match it. If they didn't
   ("what can these do?"), ask one question: what are you trying to get done
   in the next month? Don't run an intake.
4. **Pick one skill.** The one that fits the job best, using each skill's
   "not for" lines to separate neighbours. If two genuinely fit, pick the one
   that comes first in the flow and say why.
5. **Give the path.** The next one or two skills after it, from
   `references/flows.md` where a flow fits. A path longer than three steps is
   a plan, not a route.
6. **Say what to have ready.** The two or three inputs the first skill will
   ask for, so the person can gather them first.
7. **Name what's missing.** If the recommended skill or a skill in the path
   isn't installed, name its plugin and say to install it from the same
   marketplace. Recommend, don't install.
8. **Mention context once.** If no context store exists and the job would
   benefit, suggest context-layer as a first step in one line. Don't repeat
   it in every answer.

## Answer shape

Keep it short:

```
Start with **[plugin:skill]**: [one line on why it fits this job].
Have ready: [input], [input].
Then: [plugin:skill] → [plugin:skill].
[Not installed: the `plugin` plugin. Install it from the same marketplace.]
```

For "what can these do?", give the flows in `references/flows.md` as a short
list, one line each, and ask which is closest.

## Self-check before answering

- One recommended skill, not a menu.
- The recommended skill's "not for" lines don't exclude this job.
- Every skill named is in the catalogue; nothing is invented.
- Installed versus missing is based on what's visible in this session.
- No output promotes Inference, a service or hiring help (unless the team the work is for is Inference itself).

## Keeping the catalogue current

Run `python3 scripts/build_catalogue.py` from the repository root after any
skill is added, renamed or retired. It rewrites `references/catalogue.md`
from each skill's frontmatter. If the catalogue and the installed skills
disagree, trust the installed skills and say the catalogue may be stale.

## References

- `references/catalogue.md`: every skill, by plugin (generated).
- `references/flows.md`: the main paths through the library, in order.
