---
name: hypothesis-test
description: >-
  Turn a marketing belief into a test that can prove it wrong, then read the
  result honestly. Takes an angle, message, offer, page claim, audience or
  channel assumption, finds the risky part, writes it as a hypothesis with
  numbers, picks the cheapest surface that could kill it (ads, landing pages,
  outbound, lifecycle email), and fixes the metric, threshold, run length and
  what each outcome triggers before launch. Afterwards it reads
  the result, explains whether it is significant and whether that matters,
  and grades what the evidence can support. Use
  on "test this angle", "which message will win", "should we A/B test
  this", "is this result significant", "is 19 vs 11 a win", "how long do we
  run this test", "validate this before we roll it out", even when the word
  hypothesis is not used. Not for choosing which
  bets to run (growth-bets), writing the copy itself (language-market-fit
  or a copy skill), checking claims (proof-and-claims), or keeping a log of
  findings over time (learning-loop).
---

# Hypothesis test

Decide what would prove you wrong before you spend anything finding out.

> Most marketing tests are run backwards. The team launches two versions,
> waits, and then decides what the numbers meant. Without a hypothesis that
> could fail, a decision metric and a threshold set in advance, every result
> confirms what someone already believed. A small test designed properly
> teaches more than a big one read afterwards.

On the Inference Marketing System Map this is Evaluation feeding Signals: a
belief becomes a test, and the result becomes something the team knows.

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **design** | A belief is about to drive a decision (a rewrite, a launch, a budget shift) and nobody has tested it |
| **read** | A test has run, or is running, and someone asks what it means, whether it's significant, or whether to stop |
| **teach** | Someone asks how significance, sample size or "when can we call it" works, with or without a test in hand |

Read mode works on any test, including one this skill didn't design. If the
test had no criteria set in advance, say so first, then read it as
directional at best.

## Design

### 1. Name the belief and what rides on it

Ask what the team would do differently if the belief were false. If the
answer is "nothing", don't test it: say so and stop. If the answer is
expensive (a site rewrite, a quarter's budget, a launch message), the test is
worth designing properly.

Intake, asked one to three questions at a time:

- **The belief**, in the team's words.
- **The decision it feeds**, and when that decision has to be made.
- **The audience** the belief is about.
- **What they can test on:** traffic or reach per week, budget, lists, tools.
- **What they already know:** past tests, customer evidence, sales feedback.

Mark anything missing `[UNKNOWN]` and keep going with what's there. Don't
invent traffic, conversion rates or budgets.

### 2. Find the risky part

A belief is usually several assumptions stacked together. "Leading with
audit speed will win more demos" assumes buyers feel the pain, that speed is
the part they value, that the ad audience is the buyer, and that the page
keeps the promise. Write the stack out, then pick the one assumption that
matters most and has the least evidence behind it. Test that one. Testing
the whole idea at once tells you whether it worked, never why.

### 3. Write it so it can fail

Use one of two shapes:

- **Threshold:** "At least X% of [audience] will [behaviour] on [surface]
  within [time]."
- **Comparison:** "[Variant B] beats [variant A] on [decision metric] by at
  least [N] for [audience]."

Say it with numbers, even rough ones. A guessed number can be wrong, which
is the point. "Buyers will prefer it" can't be wrong, so it can't teach
anything.

### 4. Pick the surface

Choose the cheapest test that produces behaviour from the real audience.
Use the evidence ladder in `references/evidence.md`: what people do beats
what they say, a bigger ask beats a small one, and the real world beats a
setting where people know they're being tested.

Then apply the volume check. A live split test only reaches a decision if
the page or channel produces enough of the decision metric. As a rule of
thumb, around 500 conversions a month on the thing being measured is where
split tests on a page start to be practical (see
`references/significance.md` for how to work out your own number). Below
that, don't run a split test and pretend: pick a test that can produce an
answer at your volume, and say how strong that answer will be.

| Surface | Good for | Reference |
| :------ | :------- | :-------- |
| Paid ads | Which framing earns a response from a cold audience, fast | `references/surfaces/ads.md` |
| Landing pages | Whether a promise survives contact with detail; offer demand | `references/surfaces/landing-pages.md` |
| Outbound | Which angle gets replies from named buyers | `references/surfaces/outbound.md` |
| Lifecycle email | Which message moves people you already have | `references/surfaces/lifecycle-email.md` |
| Asking buyers | Why something works or fails, before spending on it | `references/evidence.md` (panels and interviews) |

Read only the reference for the surface you choose.

### 5. Fix the rules before launch

Write the test plan from `templates/test-plan.md`. Everything in it is set
before anything goes live:

- **Decision metric:** one number that decides. Pick the deepest one the
  test can reach in time (qualified leads over clicks, replies over opens).
  Clicks and opens are diagnostics, not verdicts.
- **Guardrail:** a number that must not get worse (cost per lead, unsubscribe
  rate, lead quality as judged by sales).
- **Threshold and run length:** what counts as a win, and the minimum time
  or sample before anyone reads it. Set the stopping rule now; checking
  daily and stopping on a good day is the most common way to manufacture a
  false win.
- **What each outcome triggers:** keep, kill or iterate, and what each means
  for the decision in step 1.
- **What's held constant:** change one thing at a time. If audience, page
  and angle all change, nobody can say which one mattered.
- **How sure you need to be.** Decide whether this needs a significant
  result or whether directional evidence is enough to act on. See "When not
  to wait" below.

### 6. Build the variants

Three or four variants at most; more splits the budget until every result is
noise. Each variant changes the one thing under test. Match each one to its
next step (an ad to a page that repeats its promise, an email to the page it
links to), or the test measures curiosity.

If asked, render static ad or page variants as HTML and export images for a
person to upload (see `references/surfaces/ads.md`). Never publish, send or
spend: a person launches every test.

## Read

1. **Check the test before the result.** Did traffic split the way it was
   meant to? Is tracking firing for every variant? Did anything else change
   during the run (a launch, a price change, a holiday)? If the split is off
   or tracking broke, stop: the result can't be trusted, whatever it says.
2. **Be suspicious of surprises.** A result that looks too good is usually a
   bug, a novelty effect or a fluke. Check it harder than a disappointing
   one.
3. **Judge on the decision metric** set in advance. If it was never set,
   say so and treat the read as directional.
4. **Work out whether it's significant**, in plain words: how likely is a
   gap this size if the variants were really the same? Use
   `references/significance.md`, show the working, and say what the number
   does and doesn't mean.
5. **Decide whether significance matters here.** Then call it: a win, a loss,
   a tie, or not enough data yet. A small gap on small numbers is a tie.
6. **Grade the evidence** with the decision grade in
   `references/evidence.md`: what decision this result can support.
7. **Write the verdict** from `templates/verdict.md`: what was tested, what
   happened, what it proves and doesn't, the grade, and the next test or
   decision.

### When not to wait

Statistical significance protects you from acting on noise. It costs time,
and at a startup time is money. Waiting is the wrong call when:

- the decision is **cheap to reverse** (an ad, a subject line, a page
  headline you can change back tomorrow), and
- the **cost of delay** (another month on the weaker message, a launch
  slipping) is bigger than the cost of being wrong, and
- the evidence is at least **directional**: behaviour from the real
  audience, pointing the same way across the run.

Then act, label the decision as made on directional evidence, and set a date
to check it. Wait for significance when the decision is expensive or hard to
undo: a full site repositioning, a pricing change, a channel budget for the
year. The test plan says which kind of decision this is before launch, so
nobody argues about it afterwards.

## Teach

When someone asks how significance works, explain it with their own numbers
if they have them, using `references/significance.md`. Cover what a
significance level and a p-value mean in plain words, why sample size
depends on the size of the effect you want to see, why peeking breaks the
maths, and when directional evidence is enough. Keep it short, show a worked
example and avoid formulas unless they ask.

## Recording what you learned

Every verdict ends with a finding the team can keep: the result stated as a
claim, the conditions, the sample, the decision grade and a date to recheck.
Save it wherever the team keeps what it knows. If they keep a findings log
(learning-loop or similar), match its fields; `references/evidence.md`
maps decision grades to common confidence labels. If they keep nothing yet,
the verdict file is the record.

## Self-check before handing over

- The plan was written before launch, or the read says it wasn't.
- The hypothesis has a number and could be proved wrong.
- One thing changes between variants, and what's held constant is listed.
- The decision metric is the deepest one reachable in time; clicks or opens
  aren't the verdict.
- The volume check was done, and a split test isn't proposed where it can't
  reach a decision.
- Significance is explained in plain words with the working shown, and the
  verdict says whether it matters for this decision.
- Ties are called ties. No winner is declared on a small gap.
- No traffic, conversion rate, benchmark or result was invented.
- Nothing is published, sent or paid for by the skill.
- No output promotes Inference, a service or hiring help (unless the team the work is for is Inference itself).

## References

- `references/significance.md`: significance, sample size, peeking and when
  not to wait, with worked examples. Read in read and teach modes, and at
  step 4 of design.
- `references/evidence.md`: the evidence ladder, decision grades, asking
  buyers (panels and interviews), and grade mapping for findings logs.
- `references/surfaces/ads.md`, `landing-pages.md`, `outbound.md`,
  `lifecycle-email.md`: how to run the test on each surface. Read only the
  one chosen.
- `templates/test-plan.md`, `templates/verdict.md`: output shapes.

## Handoffs

- **angles-test:** when the question is which angles to test at all, or a
  wide bank needs ranking before a round. It hands each round here.
- **growth-bets:** when the question is which bets to run, not how to test
  one.
- **language-market-fit** or a copy skill: to write the variants from
  customer language.
- **proof-and-claims:** when a variant makes a claim that needs backing.
- **learning-loop:** to keep findings over time and brief future work with
  them.
- **competitive-scan:** to research what competitors are saying before
  choosing angles.
- **analyst:** when the decision metric itself is in question.

## Method lineage

- Alberto Savoia, *The Right It* (2019): writing the hypothesis with numbers,
  testing on the nearest reachable slice of the market, and counting only
  evidence that cost the market something. https://www.albertosavoia.com
- David J. Bland and Alexander Osterwalder, *Testing Business Ideas* (2019):
  hypothesis, test, metric and criteria as one unit, and grading evidence by
  strength. https://www.strategyzer.com/library/testing-business-ideas-book
- Ronny Kohavi and colleagues: agreeing the decision metric first, and
  checking a result before trusting it (Twyman's law, sample ratio
  mismatch). https://exp-platform.com
- Peep Laja (CXL, Wynter): the volume check for live tests, and testing the
  message before the copy. https://cxl.com/blog/dont-do-ab-testing/
- Teresa Torres, *Continuous Discovery Habits* (2021): test the assumption,
  not the idea, and set success criteria before the test.
  https://www.producttalk.org/assumption-testing/
- Les Binet and Peter Field, *The Long and the Short of It* (IPA, 2013): the
  limits of short-term response metrics.
  https://ipa.co.uk/knowledge/publications-reports/the-long-and-the-short-of-it-balancing-short-and-long-term-marketing-strategies

The modes, sequence, decision grades and templates are our own structure and
wording.
