---
name: evals
description: >-
  Test whether an AI marketing system is actually good, or whether a change to
  it actually helped, with blind independent judges, a fixed rubric and a saved
  record. Three jobs: before/after (did this prompt, skill, context file, agent
  or model change make the output better), versus cold (is our setup better
  than a plain chat assistant given what a stranger could know), and release
  gate (run the golden set and block the release on a fail). Use on "did that
  change help", "is the new version better", "test this skill", "run an eval",
  "blind test these", "is our setup better than ChatGPT", "can this ship",
  "regression check", "score these outputs", "compare the old and new prompt",
  even when the word eval is not used. Not for writing the rules or golden set
  the judge scores against (codify-taste), logging what a market experiment
  proved (learning-loop), checking whether a skill triggers (skill-design's trigger
  eval), or pretesting ads with real audiences.
---

# Evals

Find out whether it got better, in a way a sceptic can't dismiss.

> Most teams judge a prompt change by reading one output and nodding. That
> measures the reader's mood. An eval holds the briefs fixed, hides which
> version wrote what, and lets an independent judge score every output
> against the same rubric, so the answer is a number with its reasons
> attached.

On the Inference Marketing System Map this is Evaluation's quality check on
the system itself: it tests the AI work Orchestration produces against the
standard Expert Judgment sets. A change that passes is a finding worth
committing to the team's learning log.

## What makes an eval worth running

An eval is only worth running if it could embarrass you. Each rule below
closes one way the result could be fake. If a shortcut trades one away for a
nicer number, keep the credibility.

- **Blind.** The judge never learns which output came from which version.
  Shuffle and relabel per brief, keep the key yourself, reveal it only after
  scoring.
- **Independent judge.** A fresh subagent that wrote none of the outputs,
  ideally a different model family from the contestants, because a model
  scoring its own family leans towards it.
- **Fair opponent.** The old version runs as it really ran. A cold model gets
  the best realistic setup and a fair public brief, never a hobbled one.
  Beating a strawman proves nothing.
- **Fixed rubric.** The same criteria and weights score every output.
- **Losses stay in.** Keep honest ties and losses in the set and the report. A
  clean sweep is the tell of a rigged eval.
- **Honesty gate.** An output that invents a figure, quote, customer or result,
  or contradicts a decision the brief states, has its total capped at 40,
  however good the rest is.
- **Recorded.** Save the briefs, every output verbatim, every score, the
  models and the date, so the run can be repeated and the next one can compute
  a delta.

## Modes

| Mode | Reach for it when | Contestants |
| :--- | :---------------- | :---------- |
| **before-after** | Something changed (prompt, skill, context file, agent instructions, model) and the question is whether it helped | Old version vs new version, same briefs |
| **versus-cold** | The question is whether the setup beats a plain assistant | The setup vs one or more cold models given a fair public brief |
| **gate** | A release is about to ship and a golden set exists | The candidate vs the golden set's pass criteria, with before-after against the current version where one exists |

### Calibration (ranking versus results)

When a skill ranks options before real results exist (for example
`angles-test`'s calibration log), read the log after each round: did
higher-ranked records win more often than lower ones? Report the share of
winners from the top third versus the rest, with the number of rounds. Fewer
than three rounds is a hunch. If the ranking doesn't beat chance, hand the
rubric to `codify-taste` before anyone trusts the order.

## Intake

- **Required:** what is being tested (the skill, prompt, context file, agent
  or model, with both versions for before-after) and what it is for, in one
  sentence. The judge scores against that goal, so a vague goal makes a vague
  eval. Ask for it if it is missing.
- **Look for, in this order:** a `taste/` folder (or wherever the owner keeps
  their rubric and golden set) with `rubric.md` and `golden-set.md`; an
  `evals/` folder with earlier batches. Use what exists.
- **Optional:** briefs the owner wants included, the cold models to run, the
  stakes (higher stakes add an order swap and a second judge).

If there is no rubric, use `references/default-rubric.md` and say so in the
report: a default rubric measures general quality, not this owner's taste.
Suggest codify-taste once, in one line, for next time.

Confirm the plan (mode, briefs, contestants, judge, rubric) in a few lines
before spending tokens on the runs.

## Method

1. **Choose the briefs.** Four to eight realistic briefs, chosen to exercise
   what the change was meant to improve, plus at least one the old version
   should already handle well and one hard case. In gate mode, use the golden
   set's scenarios. Read `references/briefs.md` for how to pick briefs that
   discriminate and how to write a fair cold brief.
2. **Generate the outputs.** One fresh subagent per contestant per brief, run
   in parallel, each given only what that contestant would really have: the
   old or new version's instructions and context, or the cold brief. Return
   each output verbatim. Never edit an output, and never write one yourself.
3. **Blind them.** Per brief, shuffle the outputs and label them A, B, C.
   Record the key in the batch folder before judging.
4. **Judge.** One fresh judge subagent per brief (or one for the batch on
   small runs), using the prompt in `references/judging.md` with the rubric
   pasted in. For high stakes, run a second pass with the order swapped and
   report agreement.
5. **Reveal and tabulate.** Apply the key. Compute totals, per-contestant
   averages and per-criterion means.
6. **Read it.** Say what separated strong outputs from weak ones, criterion by
   criterion, where the change helped and where it did not, and what the
   numbers cannot tell you (one run per version, a small set, who wrote the
   goal statements). In gate mode, give the verdict: pass, or fail with the
   failing scenarios named.
7. **Save it.** Write the batch folder and the leaderboard row described
   below.

Do not skip step 6. A table of numbers without the read is half a result.

## Saving the batch

Default base: `evals/` beside the thing being tested, or the owner's chosen
place. Never overwrite a batch; each run is a dated record.

```
evals/
  leaderboard.md                    # one row per batch, the trend at a glance
  batches/
    YYYY-MM-DD-<slug>/
      summary.md                    # the report, from templates/summary.md
      results.json                  # everything, in the schema below
      key.md                        # the blinding key, written before judging
```

`results.json` holds: batch slug, date, mode, what was tested and its two
versions, the goal statement, the contestants (with model ids), the judge
model and whether order was swapped, the rubric version, the batch it is
compared against, and per brief: the brief text, every output verbatim, every
criterion score, the total, the judge's one-line read and the ranking. Then
per-contestant averages and per-criterion means. Keep field names stable
across runs so deltas can be computed.

Delta: read the most recent earlier `results.json` for the same subject,
compare averages and criterion means, and report which criteria moved. A
change that lifts insight means something different from one that only lifts
voice.

Leaderboard row:

```
| date | batch | mode | subject and version | average (new / old or cold) | wins-ties-losses | what changed |
```

## Output

Use `templates/summary.md`. Lead with the answer in one or two sentences (did
it help, does it beat cold, does it pass), then the scores table, the
per-brief rankings, the read and the caveats. Keep the full per-criterion
breakdown in `results.json`, not the summary.

## Failure modes to catch

- Choosing briefs after seeing which version does well on them.
- A judge from the same model family as a contestant, with no second judge.
- A cold brief that leaves out what a stranger could easily know.
- Writing or tidying an output instead of running the contestant.
- Reporting one number with no spread, or claiming a win from three briefs.
- Leaking identity through formatting: strip version names, signatures and
  file paths from outputs before blinding.

If you notice one of these mid-run, stop and fix it. A rigged eval is worse
than none, because it gets believed.

## References

- `references/briefs.md`: picking briefs that discriminate, and writing a
  fair cold brief. Read at step 1.
- `references/judging.md`: the judge prompt and the order-swap procedure.
  Read at step 4.
- `references/default-rubric.md`: the fallback rubric when the owner has none.
  Read at intake if no rubric exists.
- `templates/summary.md`: the report shape. Use at step 7.
