# Significance, sample size and when not to wait

How to explain whether a result is real, how much data a test needs, and when
to act before the maths says you can. Use plain words and the team's own
numbers. Show the working; don't hide behind a tool's verdict.

## What significance means

A test compares variants that differ in one way. Even if that difference
does nothing, the numbers will never come out exactly equal: some people
would have clicked or bought anyway, and they land unevenly by chance.

Significance asks one question: **if the variants were really the same, how
often would chance alone produce a gap this big?**

- The **p-value** is that "how often". A p-value of 0.20 means a gap this size
  turns up about one time in five even when nothing is going on. That's
  common, so it proves nothing.
- The **significance level** is the line you draw before the test, usually
  0.05 (one in twenty). Below it, chance becomes an unlikely explanation and
  the result is called significant.
- **Significant doesn't mean big or important.** A huge sample can make a
  tiny, worthless difference significant. Always report the size of the gap
  too.
- **Not significant doesn't mean "no difference".** It means this test
  couldn't tell. The variants may differ by less than the test could see.

## A worked example: 19 vs 11

Two versions of a page each get the same traffic. Version B gets 19 sign-ups
and version A gets 11. B looks 70% better.

Out of 30 sign-ups in total, if the versions were identical each sign-up is a
coin flip between them. A split as lopsided as 19 to 11 (either way) happens
about 20% of the time by chance (exact binomial test, two-sided, p ≈ 0.20).
That's a tie. At 30 sign-ups in total, B would need about 21 to A's 9 before
chance became unlikely (p ≈ 0.04).

Scale it up and the same ratio still isn't enough: 60 vs 40 out of 100 gives
p ≈ 0.06. Small numbers need very large gaps.

When a test is read this way, say: "This is a tie. B might be better, but a
gap this size turns up about one time in five by chance alone. To call it,
we'd need roughly [N] more sign-ups, or a bigger difference."

## How much data a test needs

The sample a test needs depends on three things:

1. **The baseline rate:** how often the decision metric happens now.
2. **The smallest lift worth detecting:** the effect that would change the
   decision. Smaller lifts need far more data.
3. **How sure you want to be:** the significance level (usually 5%) and the
   power, the chance of spotting a real effect if there is one (usually 80%).

Approximate visitors (or recipients) **per variant**, for a two-sided test
at 5% significance and 80% power:

| Baseline rate | To detect a 20% relative lift | 50% lift | 100% lift (double) |
| :------------ | :---------------------------- | :------- | :----------------- |
| 1% (e.g. ad click-through) | ~43,000 | ~7,800 | ~2,300 |
| 3% (e.g. landing page sign-up) | ~14,000 | ~2,500 | ~750 |
| 10% (e.g. email click) | ~3,800 | ~700 | ~200 |

Computed with the standard two-proportion sample-size formula. A quick
rule of thumb for the same settings: per variant, n ≈ 16 × p × (1 − p) ÷ d²,
where p is the baseline rate and d is the absolute difference you want to
detect (Lehr's rule; see van Belle, *Statistical Rules of Thumb*, 2008). It
runs slightly low against the table.

What this means in practice:

- Most B2B pages can only detect big differences. That's fine if you test
  big swings (a different promise, a different offer), and hopeless if you
  test button colours.
- Practitioners put the practical floor for live page tests at around 500
  conversions a month on the measured action (Peep Laja, CXL 2015 and Wynter
  2026). Below that, choose another kind of test.
- Work out the sample before launch, from the team's own baseline. If the
  test would need six months, change the test, not the threshold.

## Why peeking breaks it

The 5% line assumes you look once, at the end. If you check every day and
stop the first time it dips below 5%, you're giving chance many tries to
produce a "win", and the real false-win rate climbs far above one in twenty.

So: set the run length or sample in advance and read it then. If the team
must check early, use a stricter line for early looks, or a tool built for
sequential testing, and say so in the test plan. Watching for broken
tracking during a run is fine; reading the winner isn't.

## Checks before trusting any result

- **Split check.** If variants were meant to get equal traffic and didn't
  (say 52/48 on large numbers), something is broken: tracking, targeting or
  bots. Stop and fix it before reading the result.
- **Too good to be true.** A dramatic win is more often a bug, a novelty
  effect (people click because it's new) or a fluke than a breakthrough.
  Check it harder than a disappointing result.
- **Platform delivery.** Ad platforms may show one variant more or to
  different people. Equal budgets per variant, set by you, keep the
  comparison fair.
- **Outside events.** A launch, a holiday or a price change during the run
  can swamp the thing you're testing.

## When not to wait

Significance is insurance against acting on noise. Like any insurance it has
a price, paid in time, and at a startup time is often the scarcer resource.
Decide which kind of decision this is **before** the test, in the plan:

| The decision | Example | What evidence is enough |
| :----------- | :------ | :---------------------- |
| **Cheap to reverse** | An ad, a subject line, a headline, an outbound opener | Directional: real-audience behaviour pointing the same way across the run. Act, label it, recheck on a date |
| **Expensive or slow to reverse** | A site repositioning, a pricing change, a year's channel budget, a rename | Wait for a significant result, or stack several directional tests that agree |

Then weigh the cost of delay against the cost of being wrong. If another
month on the weaker message costs more than switching back would, act on
directional evidence. Say so plainly in the verdict: "We're switching on
directional evidence because this is easy to undo; we'll check again on
[date]."

Some testing tools report a "chance to beat control" instead of a p-value.
That's a different calculation (Bayesian), and it's a reasonable way to
make a reversible call: decide in advance what chance is enough for this
decision (higher for costly ones), then hold to it.

What doesn't change, however fast the team needs to move:

- the rules are set before launch;
- a tie is called a tie, even if the team acts on it;
- the verdict states which kind of evidence the decision was made on.

## Explaining it to a team

Keep it to three sentences and their numbers:

1. What happened: "B got 19 sign-ups, A got 11."
2. How likely that is by chance: "A gap like that turns up about one time in
   five even if they're the same."
3. What it means for the decision: "So it's a tie. Because the headline is
   easy to change back, we can switch to B now and check again in four
   weeks, or run it another three weeks to know for sure."
