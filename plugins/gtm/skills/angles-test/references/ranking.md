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

Each letter scores 1 to 5 from checkable criteria, not a gut feel. Total =
I + C + E (3 to 15). Show the parts, not only the total.

**Impact: will it move the buyer, and will we learn something?**

- Message rubric, blind and clean-context scored, 1 to 5 each, averaged:
  clarity (a buyer gets it in one read), relevance (it's about their
  situation), value (it matters to them), differentiation (a competitor
  couldn't say it).
- Learning bonus, +1 (cap 5): the angle is unlike anything already tested,
  or it answers an open question the team has.

**Confidence: what backs it?** Count the yes answers, scale to 1 to 5:

- Grounded in the buyer's own words (calls, reviews, interviews).
- Backed by proof the team can show.
- Matches a past result or finding (`learning-loop`).
- Motive heard in interviews, not guessed.
- No flags.

**Ease: can we run it well?**

- 5: fits the surface as is, copy only.
- 3: needs a static image or a matching landing page change.
- 1: needs video, new proof or a new page.

## Tie-breaks and placement

- In a first round, place at least one anxiety or habit angle in the top
  picks even if its score is a point lower.
- Spread the top picks across families; two variants of one angle in the
  top three is a waste of a round.
- Panel objections (`customer-panel`) go in the notes. They can move a
  record by one place at most, never more: a simulated buyer is the lowest
  form of evidence.

## What each record shows

`rank · id · angle · total (I/C/E) · flags · why here · what we'd learn`

"Why here" is one line: the reason this sits above the next one.
"What we'd learn" is one line: the decision the result would change.

## Calibration

After every round, note each tested record's rank and result. Over rounds,
`evals` (calibration mode) checks whether higher ranks won more often. If
not, adjust the rubric through `codify-taste` before trusting the order.
