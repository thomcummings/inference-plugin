# Test plan: <short name>

Written: <YYYY-MM-DD> · Owner: <who decides on the result> · Status: planned | running | read

## The belief

**Belief:** <in the team's words>
**Decision it feeds:** <what the team will do differently depending on the result, and by when>
**Kind of decision:** cheap to reverse | expensive to reverse

## The risky assumption

**Assumption stack:** <the assumptions the belief depends on>
**Testing:** <the one assumption that matters most and has least evidence>
**Why this one:** <one line>

## Hypothesis

<Threshold: "At least X% of [audience] will [behaviour] on [surface] within [time]."
or Comparison: "[B] beats [A] on [decision metric] by at least [N] for [audience].">

## Test

**Surface:** <ads | landing page | outbound | lifecycle email | buyer panel | other>
**Audience:** <who, and how they're reached; note if it's a friendly or warm audience>
**Variants:** <A (control): …  B: …  up to D>
**Changes between variants:** <the one layer under test>
**Held constant:** <audience, page, budget, sender, timing, format…>

## Rules (set before launch)

**Decision metric:** <one number>
**Diagnostics:** <clicks, opens, scroll… not verdicts>
**Guardrail:** <what must not get worse>
**Baseline:** <current rate, or [UNKNOWN]>
**Smallest lift worth acting on:** <relative or absolute>
**Sample or run length:** <per variant, from the significance reference; or whole weeks>
**Evidence needed:** significant result | directional is enough (and why)
**Stopping rule:** <when it's read; no reading the winner before then>

| Outcome | What it means | What we do |
| :------ | :------------ | :--------- |
| Win | | |
| Loss | | |
| Tie or not enough data | | |

## Checks during the run

- [ ] Traffic split matches the design
- [ ] Tracking fires for every variant, through to the decision metric
- [ ] Nothing else changed (launch, price, holiday): <notes>

## Approval

Launched by: <person> on <date>. The skill doesn't publish, send or spend.
