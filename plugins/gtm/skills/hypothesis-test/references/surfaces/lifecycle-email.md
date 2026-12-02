# Testing on lifecycle email

Lifecycle email (onboarding, nurture, re-engagement, expansion) tests a
message on people who already know you. The audience is warm, the volume is
predictable, and you can usually split it cleanly.

## What it can tell you

Which message moves people you already have to the next step: activate,
upgrade, come back, book a call. Results apply to this audience at this
stage; a message that works on trial users may not work on cold prospects.

## Set-up

1. **Split at random within one segment and stage.** Most email tools can do
   this. Check the split before reading results.
2. **Change one thing:** the angle of the email, the offer, or the timing.
   Subject lines are worth testing only if opens feed the decision metric,
   and opens are now unreliable (privacy features in email clients record
   opens that never happened).
3. **Decide on the action after the email:** the feature used, the upgrade,
   the call booked, within a fixed window (for example seven days after
   send). Clicks are a diagnostic.
4. **Guardrails:** unsubscribe and complaint rates. A message that wins
   clicks and doubles unsubscribes may have lost.
5. **Hold out a control group** that gets no email (or the current one) when
   the question is whether the email does anything at all.

## Sample size and timing

Lifecycle volume builds slowly for small companies: a weekly onboarding
cohort may be a few dozen people. Use the table in `../significance.md` to
see how many cohorts a decision needs, and decide in advance whether to wait
or act on directional evidence. Changing an onboarding email back is usually
cheap.

## Reading it

- Compare like with like: cohorts that signed up in the same period, from the
  same sources.
- Watch for later effects: an email that drives an upgrade now may pull it
  forward rather than add to it. If the decision depends on that, extend the
  window.
