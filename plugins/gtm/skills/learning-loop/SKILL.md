---
name: learning-loop
description: >-
  Keep a marketing team's validated findings so knowledge compounds instead of
  leaking away when people leave or forget. Commits what an experiment, test,
  campaign or eval proved as a tagged finding (channel, funnel stage, segment,
  confidence, status), rolls findings up into the learnings they support,
  briefs any new piece of work with the active findings that apply before
  anything is written, and retires or supersedes findings when newer evidence
  disagrees. Use on "commit this finding", "log what we learned", "we tested
  this before, what happened", "what do we know about email for this
  segment", "brief me before I start this campaign", "this result contradicts
  what we thought", "stop us re-testing
  the same things", even when the word learning is not used. Not for testing
  whether an AI system's output improved (evals), writing the rules an AI
  follows (codify-taste), building the wider context store (context-layer),
  planning experiments (growth-bets), or diagnosing a metric drop
  (root-cause).
---

# Learning loop

Make sure the team only ever gets smarter about its own market.

> Most marketing teams have a negative learning rate. They run tests, keep the
> results in someone's head or a slide, and re-test the same idea a year later
> after that person has left. Like a ratchet, it turns one way: every validated
> finding is committed, every new piece of work starts from what is already
> known, and nothing slips back without new evidence.

## Where it sits in the marketing system

On the Inference Marketing System Map, marketing runs as a loop: Signals
come in, Memory holds what is known, Orchestration turns it into work, and
Evaluation reads the results. This skill is the part of that loop that
learns. It carries two connections:

- **Evaluation to Memory (commit).** A result becomes a finding, and moves
  from working memory (a read-out in a doc or a head) into learning memory.
- **Memory to the next piece of work (brief).** What is known reaches the
  people and agents doing the work before they start.

Memory has three states, and this skill uses them as they are:

| State | What it holds here | Who moves it |
| :---- | :----------------- | :----------- |
| **Working** | A result that has not been committed: a dashboard, a slide, a retro note | Anyone, by committing it |
| **Learning** | Findings and the learnings they support. Usable in briefs, not yet the official line | This skill, on a person's confirmation |
| **Canonical** | Approved strategy, positioning, messaging, ICP, standards | Only the owner of that canonical item, never this skill |

When a learning reaches `settled`, propose the canonical change it implies
(for example "add this objection to the messaging", "narrow the ICP") to the
person who owns that item. That hand-off is how the loop compounds instead of
just accumulating notes.

Every finding is also tagged with the part of the map it changes
(`imsm_part`), so the team can see where it is learning and where it is not.

## How it works

Two levels, so the log stays queryable as it grows:

- **Findings:** one file per result. What was tested, what happened, the
  evidence, how confident, where it applies. Dated and never edited into a
  different finding.
- **Learnings:** one file per theme ("short subject lines for the finance
  segment", "webinars as a demo source"). A learning states the current claim
  and links the findings behind it. Its confidence moves as findings accrue.

Where the team already has a context store with a Learnings section (for
example one built by context-layer), learnings live there and findings sit
beside them. Otherwise use:

```
learnings/
  INDEX.md                      # every learning: claim, confidence, status, tags
  <theme-slug>.md               # one per learning
  findings/
    YYYY-MM-DD-<slug>.md        # one per finding
```

Field definitions and allowed values are in `references/schema.md`. Keep the
tags to the fixed lists there plus free tags; a log nobody can filter is a
diary.

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **commit** | A result is in: an experiment, A/B test, campaign read-out, win-loss pattern, customer research finding or an eval of an AI system |
| **brief** | Someone is starting a piece of work and needs to know what is already known |
| **review** | On a schedule, or when a result contradicts a learning: which findings still hold |
| **setup** | No log exists yet, or old results are scattered in decks and docs |

## Non-negotiables

1. **Evidence or it isn't a finding.** A finding names what was done, the
   result, and where the evidence lives (a dashboard, a report, an eval
   batch). An opinion with no test behind it is a hypothesis: log it as one,
   at `speculative`, or send it to growth-bets.
2. **Propose, then write.** Show the finding or the change in the
   conversation before writing it. A person on the team confirms. In a git
   store the pull request is the proposal.
3. **Never overwrite history.** A finding that turns out wrong is superseded
   by a new finding that links back to it, not edited. The trail of what the
   team believed and why is part of the value.
4. **Only a person sets `settled`.** Confidence can rise with evidence, but
   the top level needs three or more independent findings and a person's
   sign-off.

## Commit

1. Get the result: what was tested, against what, for whom, over what
   period, the numbers and the read. Ask for the evidence link if it is
   missing.
2. Write the finding from `templates/finding.md`. Grade confidence honestly
   from the sample, the effect size and whether it has been replicated. A
   single test with a small sample is `speculative` or `growing`, whatever
   the result looked like.
3. Find the learning it belongs to. Update its claim, evidence list and
   confidence, or create a new learning from `templates/learning.md`.
4. Check for conflict. If the finding disagrees with an active learning, do
   not pick a winner silently. Keep both findings, note the difference in
   conditions (channel, segment, period, offer), and ask the owner whether
   the learning should narrow, split or be superseded.
5. Update `INDEX.md`.

## Brief

1. Read the work's scope: channel, funnel stage, segment, offer, goal.
2. Pull every active learning whose tags match, plus any speculative ones
   that bear directly on it.
3. Show them at the start of the work, before anything is drafted, as a short
   list: the claim, its confidence, the date it was last checked, one line on
   how it applies here. Flag any past test this work would repeat.
4. Leave it to the person to drop what doesn't apply. Then carry the kept
   learnings into the work's brief or context.

Keep the brief to the learnings that change what someone would do. Ten
loosely related items read as noise; three sharp ones get used.

## Review

1. List learnings whose last review date has passed (default: six months, or
   the recheck date on the learning), plus any with a new conflicting
   finding.
2. For each, propose one of: keep (with a new review date), lower confidence,
   narrow the claim, supersede, or retire because the conditions it was found
   under no longer hold (a new product, market, channel algorithm or
   audience).
3. Note which learnings keep getting used in briefs and held up, and which
   never get pulled. A learning nobody uses is a candidate to archive.

## Setup

1. Collect old results from wherever they live: test logs, campaign reports,
   board decks, retro notes, analytics annotations, interviews.
2. Commit each as a finding, dated to when it happened, with the evidence
   link. Mark findings with no surviving evidence `speculative`.
3. Group them into learnings and show the owner the list before writing.
4. Say where the log will live and how new findings get in: after each
   experiment closes, at each retro, after each eval batch.

## Reading the loop's health

At each review, report four numbers from the log, because they show whether
the loop is actually turning:

- findings committed since the last review, by `imsm_part`;
- briefs that pulled at least one learning;
- learnings that changed confidence or were superseded;
- learnings proposed for canonical memory, and how many the owners accepted.

A part of the map with no findings for two reviews is a part the team is not
learning about. Say so plainly; it usually means no one is testing there.

## Evals feed it too

When an eval shows a change to an AI system made its output better (a new
prompt, skill rule or context file), that is a finding. Commit it with
channel `ai-system`, `imsm_part` set to the part the AI system serves, the eval batch as evidence, and the change as what was
tested. The next person to touch that prompt is then briefed with what
already worked.

## Angles

When a finding comes from an `angles-test` round, keep its angle id in
`tags` (for example `angle:A01`) and note where the angle could carry
(site, email, outbound, organic). A brief for any surface can then pull
every finding about that angle, not only those from the same channel.

## References

- `references/schema.md`: every field, the fixed tag lists, confidence
  levels, lifecycle states, and a worked example. Read at commit and setup.
- `templates/finding.md`, `templates/learning.md`: the file shapes.
