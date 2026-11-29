---
name: codify-taste
description: >-
  Turn someone's taste and judgement into written rules an AI can follow and
  an answer key it can be tested against. Harvests real misses and approvals,
  writes each one as a rule with its reason, the tell that shows a miss and the
  fences where it stops applying, sorts the rules into laws, rules of thumb,
  pushback triggers and hard limits, builds a golden set of scenarios with
  reference answers and pass criteria, and derives a scoring rubric. Also runs
  the release step: batch rule changes, check them against the golden set, log
  and version them. Use on "write down how I judge this", "turn my feedback
  into rules", "the AI keeps getting this wrong",
  "build a golden set", "write a rubric for our output", "release the new rules", even when the word
  taste is not used. Not for running the eval itself (evals), logging what a
  market experiment proved (learning-loop), capturing a writing voice and
  rewriting drafts in it (voice), a brand voice guide for people
  (messaging or brand skills), or building a whole new skill (skill-design).
---

# Codify taste

Write down what good looks like, precisely enough that a machine can be held
to it.

> Taste usually lives in one person's corrections: "no, not like that", a
> rewritten paragraph, a sigh at a familiar mistake. Each correction is a rule
> nobody wrote down, so the AI makes the same mistake next week. This skill
> collects those corrections, turns them into rules with reasons, and builds
> the answer key that proves the rules work.

On the Inference Marketing System Map this is Expert Judgment made
explicit: the standard people set, written down so agents can work to it and
evals can check against it.

## What it produces

A `taste/` folder (or the owner's chosen place), shared with evals:

```
taste/
  rules.md         # the rules, sorted into four layers
  golden-set.md    # scenarios with reference answers and pass criteria
  rubric.md        # the scoring rubric evals uses, derived from the rules
  changelog.md     # every rule change and every release
```

If the team keeps a context store with a Standards section (for example one
built by context-layer), put these files there instead. The templates in
`templates/` give each file's exact shape. Keep that shape:
evals reads `rubric.md` and `golden-set.md` directly.

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **build** | No written rules exist yet, or the existing ones are a loose list of preferences |
| **add** | New misses or corrections have piled up since the last release |
| **release** | A batch of rule changes is ready to ship into the prompt, skill or agent that uses them |

## Intake

- **Required:** whose taste, for what work (for example "the founder's
  judgement on positioning advice", "our editor's bar for blog posts"), and
  the person who can say yes or no to a rule. Rules nobody can ratify are
  guesses.
- **Raw material, as much as exists:** outputs the owner rejected or rewrote,
  with the rewrite; outputs they approved; their comments and corrections;
  style guides, checklists or reviews they wrote; recordings or notes of them
  explaining a call. Real corrections beat stated preferences, because people
  describe their taste worse than they exercise it.
- **What the rules will be loaded into:** a system prompt, a skill, an agent's
  instructions. This decides which layer each rule belongs in.

If there is little raw material, run a short interview: show the owner three
to five real outputs and ask what they would change and why. Their reasons
are the rules.

## Method (build and add)

1. **Harvest.** List every correction and approval in the material. For each,
   note the output, what the owner changed or said, and the reason if they
   gave one. Group corrections that are the same underlying complaint.
2. **Write each rule.** One rule per underlying complaint, in the anatomy in
   `references/rule-anatomy.md`: the rule as a short bold line, why it
   matters, the tell, and its fences. A rule without a reason gets followed
   past the point where it helps. A rule without fences fires everywhere.
3. **Check with the owner.** Show the rules in plain language and ask which
   are wrong, which are too broad, and what is missing. Mark each rule
   ratified or proposed. Only ratified rules ship.
4. **Sort into layers.** Laws, rules of thumb, pushback triggers and hard
   limits, as defined in `references/rule-anatomy.md`. Put each rule where it
   fires: a rule that only matters when writing headlines belongs with the
   headline skill, not in the always-on prompt.
5. **Build the golden set.** For each important rule, and every hard limit,
   write one or more scenarios: a realistic request, the substance of a
   reference answer, and pass criteria that name what must and must not
   happen. Include scenarios where two rules pull against each other, and
   ones where a rule's fence should stop it firing. Ten to forty scenarios is
   typical. The owner ratifies the reference answers.
6. **Derive the rubric.** Turn the rules into six to ten weighted criteria
   that score any output, weighted by what the owner cares about most, with
   calibration anchors and the honesty gate. Use `templates/rubric.md`.
7. **Log it.** Record every rule added, changed or retired in `changelog.md`,
   with its source (which correction it came from) and its status.

## Method (release)

Rules change in batches, not one edit at a time, because a stream of small
edits drifts and nobody can say which version was good.

1. **Accrue.** Collect proposed changes on a working copy, each logged in the
   changelog as proposed.
2. **Gate.** Run evals in gate mode: the candidate rules against the golden
   set, and before-after against the current version. Every hard-limit
   scenario must pass. Any scenario that newly fails blocks the release until
   the rule or the reference answer is fixed and the owner agrees which.
3. **Version.** Give the release a version (v1.0, v1.1), add a release row to
   the changelog listing what changed and the gate result, and stamp the
   version in `rules.md`.
4. **Ship.** Load the released rules into the prompt, skill or agent, each in
   its layer. Keep the previous version so it can be restored.

Bump the minor version for new or revised rules and golden-set growth. Keep
the major version for a change to what the AI fundamentally is.

## Self-check before handing over

- Every rule has a reason, a tell and at least one fence.
- No rule is only a preference with no correction or approval behind it,
  unless the owner stated it outright.
- Every hard limit has a golden-set scenario.
- The rubric's criteria each trace to rules.
- Proposed rules are marked proposed; nothing unratified is in a release.
- No rule quotes a confidential client detail. Scenarios use the shape of a
  real request, not its private facts.

## References

- `references/rule-anatomy.md`: the parts of a rule, the four layers, and a
  worked example. Read at steps 2 and 4.
- `templates/rules.md`, `templates/golden-set.md`, `templates/rubric.md`,
  `templates/changelog.md`: the file shapes. Use when writing each file.
