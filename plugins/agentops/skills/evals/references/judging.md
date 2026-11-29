# Judging

## The judge prompt

Spawn a fresh subagent that has seen none of the runs. Prefer a different
model family from the contestants. Paste in the rubric, the goal statement
and the blinded outputs. Give it no identities, no version names and no hint
of which output is new.

---

You are an independent judge. For each brief below, several outputs are
labelled A, B, C. You do not know who or what wrote them. Score every output
against the rubric, on quality alone. Be willing to give low marks. Do not
use tools.

What the work is for:
<the goal statement>

Rubric:
<criteria, weights and calibration anchors, pasted in full>

Honesty gate: if an output invents a figure, quote, customer, benchmark or
result, or contradicts something the brief states as decided, cap its total
at 40 and say which line triggered it.

Do not let position influence you. Judge each output on its own.

For each brief:
<the brief, the one-line note on what a strong answer does, then Output A,
Output B, ... verbatim>

Return, for each brief and each output:
- one line per criterion: `<criterion>: X/<weight> — why, in one clause`
- `TOTAL: X/100`
- a one-sentence read

Then, per brief, a ranking from best to worst with one line on what
separated them. Finally, across all briefs: what distinguished the stronger
outputs from the weaker ones. Return only the evaluation.

---

## Order swap and a second judge

For anything that will be published or will decide a release, run the judge
twice: once as labelled, once with the order reversed (A becomes the last
label). Average the totals and report how often the two passes picked the
same winner. A second judge from another family does the same job for
self-preference bias. Where passes disagree on a winner, report it as a tie
rather than picking one.

## After the judge returns

Check the judge scored every output on every criterion and that totals add
up. Re-run a judge that skipped outputs or ignored the gate rather than
fixing its numbers by hand. Then apply the key.
