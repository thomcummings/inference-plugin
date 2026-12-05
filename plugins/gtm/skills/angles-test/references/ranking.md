# Checks and ranking

Nothing is removed. Checks add flags; ranking orders the whole bank.

## Checks (flag with a reason)

| Check | Flag when | Who checks |
| :---- | :-------- | :--------- |
| On positioning | The angle contradicts the positioning or targets a buyer outside the ICP | This skill |
| Provable | A claim has no matching proof | `proof-and-claims` |
| On voice | Tone or words break the voice rules | `voice` |
| Surface limits | Too long, wrong format, breaks platform policy | `references/surfaces.md` |
| Distinct | A named competitor could sign it unchanged | This skill, against `competitive-scan` notes or their sites and ads |

A flagged record keeps its place in the bank. Flags lower Confidence and
the reason shows in the ranked view.

## Defined ICE

Each letter scores 1 to 5 by the rules below. Total = I + C + E (3 to 15).
Show the three parts, not only the total.

**Impact: will it move the buyer, and will we learn something?**

- Score clarity (a buyer gets it in one read), relevance (it's about their
  situation), value (it matters to them) and differentiation (a competitor
  couldn't say it), 1 to 5 each. Impact = their average, rounded half up.
- Learning bonus, +1 (cap 5): the angle answers an open question the team
  has recorded (in the positioning, the plan or the findings log), or, after
  the first round, it is unlike anything already tested.

**Confidence: what backs it?** Confidence = 1 + the number of yes answers,
capped at 5:

- Grounded in the buyer's own words (calls, reviews, interviews).
- Any factual claim is backed by proof the team can show. A post that makes
  no factual claim (an opinion, a question) counts as yes.
- Matches a past result or finding (`learning-loop`).
- Motive heard in interviews, not guessed.

A flag lowers Confidence by one. It does not also lower Ease.

**Ease: can we run it well?** Score by what the execution still needs:

| Score | Paid or site surfaces | Organic posts |
| :---- | :-------------------- | :------------ |
| 5 | Runs as written, copy only | Hook and body ready, no link or asset needed |
| 4 | Needs a static image | Needs a body written, nothing else |
| 3 | Needs a matching landing page change | Needs a link target or an image |
| 2 | Needs new proof to be gathered | Needs a permission (a quote, a client name) |
| 1 | Needs video, a new page or an offer decision | Needs something that doesn't exist yet |

## Blind scoring

The message rubric is scored by a separate pass that sees only: the rubric,
the buyer description and the executions, with ids shuffled. It doesn't see
families, flags, motives or the builder's notes. Merge its scores back by id.
If the run can't start a separate pass, say "Impact scored by the builder,
provisional" in the bank's header.

## Tie-breaks and placement

- Ties: higher rubric average first, then higher Confidence.
- In a first round, place at least one anxiety or habit angle in the top
  picks even if its score is a point lower.
- Spread the top picks across families; two executions of one angle in the
  top three wastes a round. The ranked view shows each concept's best
  execution, with the rest nested under it.
- Panel objections (`customer-panel`) go in the notes. They can move a
  record by one place at most: a simulated buyer is the lowest form of
  evidence.

## What each record shows

`rank · id · angle · total (I/C/E) · flags · why here · what we'd learn`

"Why here" is one line: the reason this sits above the next one.
"What we'd learn" is one line: the decision the result would change.

## Calibration

After every round, note each tested record's rank and result. Over rounds,
`evals` (calibration mode) checks whether higher ranks won more often. If
not, adjust the rubric through `codify-taste` before trusting the order.
