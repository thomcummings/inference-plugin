---
name: think-big
description: >-
  Generate bold, genuinely different options when the goal is a step change (10x
  or 100x) rather than a 10% improvement. Names the number to multiply, inverts
  first (how this never gets to 10x), fans out to independent lenses working from
  a deliberately thin brief so they can't anchor on current plans, re-grounds the
  bets against the real context and flags convergence the brief seeded, then
  gives each bet what would have to be true, what it kills, and its cheapest
  30-day test with a kill rule. Use on "think big", "how do we 10x this", "what
  would 100x look like", "get me out of local optimisation", "we're stuck
  tinkering, show me bigger options", "blue-sky this", "what are we not seeing",
  even when no multiple is named. Not for a go/no-go on one move (pressure-test),
  grilling a written plan (sharpen-strategy), a persona debate on a set question
  (debate-room), ranking near-term growth experiments (growth-bets), lists of
  marketing tactics or content ideas, or naming and copy.
---

# Think Big

Most planning is local optimisation: the next 10% on the machine you already run.
This skill is for when someone wants to see a different machine. It produces a
handful of bold, distinct bets, each honest about what it would take and what it
would cost in focus, and each with a cheap way to find out within a month.

It sits upstream of the other thinking tools. `think-big` widens the options;
`pressure-test` judges the one you pick; `sharpen-strategy` tightens the plan you
write around it; `debate-room` argues a defined question.

Two ideas shape the method. Ideas generated together converge: people in a room
anchor on each other, and a single model run anchors on whatever it was told
first. So generation happens in separate, sealed passes from a brief with the
current plans removed. And big goals are reached by subtraction as much as
addition: people reliably overlook removing things, so every bet must name what
it kills.

## Intake

- **Required:** the subject (a business, product, team, channel or personal
  practice) and enough context to describe it. Read what's already available
  first: a context store (`evergreen/`, `active/`, `memory/decisions/`), plan
  documents, earlier write-ups. Don't ask for what's on disk.
- **Per-run questions**, only if the context doesn't answer them. Ask as
  multiple choice with a recommended option, one to three at a time:
  1. *What are we multiplying?* Offer two to four candidate numbers with a
     recommendation (see step 1).
  2. *Which constraints are fixed?* List the ones you've inferred and ask which
     are truly hard.
  3. *Horizon?* Recommended: three years, so 10x is reachable and 100x is
     uncomfortable.

If the request is really a list of tactics, a single move to judge, or a plan to
tighten, say so and hand it on (see Handoffs) instead of running the method.

## Method

### 1. Name the number

Write down the one number to multiply, its value today, and its 10x and 100x
versions, before any ideas. Prefer a ratio of output to the scarcest input
(revenue per engineer, active users per support hour, qualified pipeline per
marketing pound, members per volunteer hour)
over a raw total: if the scarce input is capped, the total is capped too, and a
plan that just adds more input isn't a different machine. Say which number you
chose and why, and offer the alternative. If today's value isn't known, ask for
it as a multiple-choice range; if there's still no answer, use a labelled
estimate and show the assumptions behind it (for example headcount and margin).

Then sort the constraints into three kinds: **real** (law, physics, money you
don't have), **chosen** (the person's stated limits, such as a budget ceiling,
staying independent or no new markets; respect these) and **inherited** (habits that look like rules). Inherited
constraints are fair game for the lenses.

### 2. Invert first

Ask: how does this reliably *never* get to 10x? List the causes plainly (for
example: effort spread across too many things, growth that needs proportional
headcount, nothing that compounds, a market too small for the target). Turn each into a removal. Mark each cause structural or temporary
(a busy quarter that ends next month is not why the subject can't multiply),
and carry only the structural ones forward. Inversion narrows where brainstorming only
widens, and it produces the first entries for the subtraction ledger.

Keep the list away from the other lenses. Handed to every lens, it becomes a
shared direction and they converge on its mirror image, five versions of
the same fix. It goes to the inversion lens, to re-grounding in step 5 and to the
ledger in step 7.

### 3. Write the thin brief

Write a bare fact sheet of 8 to 15 lines: the capabilities (what the people and
the business can do), the chosen constraints, the number and its targets.
Withhold current offers, plans, product and project names, recent decisions and
anyone's favourite idea: a lens that sees today's offers redesigns them instead
of finding new ones. Then
audit it for pointers: any specific fact that points at an answer (a strong
relationship with one kind of partner, an asset, a recent win, a channel). A
single pointer in a short brief pulls every lens toward it, so decide for each:

- **generalise it** in the shared brief ("relationships with several
  kinds of partner", not just the one that excites you);
- **route it** to the one lens it belongs to (a relationship goes to
  distribution, an asset to ownership); or
- **drop it** if it is a current plan in disguise.

Record every pointer and what you did with it: this list is what step 5 checks
convergence against. When the subject has one dominant pointer, also run one
lens on a bare brief with all pointers removed, as a control.

### 4. Fan out to independent lenses

Brief four to six lenses, each in its own sealed pass with only the thin brief,
its lens and its territory (the inversion lens also gets the inversion list).
Give every lens a different territory to search in (a customer type, a market, a
business shape, a field to borrow from) so their bets can't pile into the same
corner; no two lenses share one. Where subagents
are available, run each lens as a separate subagent in parallel: this is what
makes the lenses independent. Where they aren't, run the lenses one after
another and write each lens's option list before reading back any other. Be
honest that this fallback gives range but not independence, since earlier output
stays in view. Say in the write-up which mode ran, and in fallback mode treat any
convergence as weak evidence. Lens briefs, the default set and how to pick are in
`references/lenses.md`.

**Reruns.** When a first round converged or came back anchored, run again with a
ban list: every first-round bet as a one-line name, handed to every lens with
the instruction to find options outside it. Include the forced-connections lens
in any rerun.

Each lens first lists many short options, then picks its two or three most
different, and returns each in the bet shape from `references/lenses.md`. Never
judge feasibility inside the fan-out; that happens next. Keep one "dark horse"
from each lens even if it looks unreasonable.

### 5. Re-ground

Now read every bet against the full context, including the plans you stripped
out. For each, note: already in the current plan, contradicts a current plan or
decision, or new. Merge duplicates. Where several lenses converge, check it
against the seeded facts from step 3 and against the inversion list, and say
plainly whether the convergence is independent or seeded. Seeded convergence is a hypothesis to test, not a
conclusion.

Then check each bet against reality for the people it serves (customers,
users, members or funders): what do they already expect from anything in this
role (service level, proof, support, how much it knows about them), and what do
they already pay or give up for the nearest alternative? A bet that offers less
than they expect, or is priced well away from that alternative without a
reason, needs that fixed or flagged. A bet that depends on something being
proven first (a method, a technology, demand) names that proof as a condition
in step 6.

Drop bets that break a real or chosen constraint, unless breaking it is the
point, in which case keep it and label it "breaks the constraints".

### 6. What would have to be true, and the honest maths

Cut to three to six bets. Keep bets that differ in who they serve, who pays
or how the work gets done, not just in packaging; keep at least one with a credible path past
10x if any lens found one; move the rest to wildcards with a line each. Then,
for each surviving bet, write the three to five
conditions that would have to be true for it to work, and say which multiple it
can honestly reach: about 2x, about 10x, or a real path to 100x. Show the
illustrative arithmetic and label it as illustrative. If no bet reaches 100x, say so plainly
rather than stretching the maths.

### 7. Keep the subtraction ledger

Every bet names what it kills, reduces or freezes to make room (eliminate,
reduce, freeze), in concrete terms: a product line, a channel, a customer segment,
a feature, a recurring commitment. A bet that kills nothing is either small or dishonest
about cost. Add the removals from step 2.

### 8. Cheapest 30-day test and kill rule

For each bet, design the cheapest test that resolves its riskiest condition from
step 6, run in 30 days or less, that produces outside proof: someone pays,
signs, commits time, or refuses. A prototype nobody commits to is not proof.
The 30 days start at the first full working week after the write-up. Write the
kill rule in advance as a state and a date ("if fewer than three of the ten
customers we ask have signed a paid pilot by 31 January, drop it"). Go at the hardest part
first, not the easiest.

### 9. Fit and hand off

Show how the bets relate: which depend on each other, which could run
together, which are later moves the others would pay for, and which compete.
Recommend one bet to test first, and at most one more in flight alongside it.
Hand the top one to three to `pressure-test`.

## Output

Write the result as one document using `references/output-template.md`. Save it
where the person keeps strategy work (a context store's `active/` folder, or
the working folder). Mark it exploratory: nothing in it is decided. Record no
decision until the person makes one.

## Self-check

Before handing over, check the output against these. Fix anything that fails.

- [ ] The number, today's value, 10x and 100x are written before any idea.
- [ ] Inversion ran before the fan-out and fed the ledger.
- [ ] The thin brief is shown, with current plans stripped and every pointer
      listed as generalised, routed or dropped.
- [ ] Each bet was checked against what its buyer already expects and pays.
- [ ] Every lens had its own territory; on a rerun, every lens had the ban list.
- [ ] Lenses ran as separate subagents, or the fallback is declared and its
      convergence treated as weak evidence.
- [ ] The inversion list went only to the inversion lens, re-grounding and the
      ledger.
- [ ] Each bet says whether it is in the current plan, contradicts it, or is new.
- [ ] Convergence is labelled independent or seeded (by the brief or the
      inversion list).
- [ ] The bets differ in who pays or how the work is done, and at least one
      reaches 10x, or the write-up says none does.
- [ ] Each bet has conditions, an honest multiple and labelled illustrative numbers.
- [ ] Each bet names what it kills, reduces or freezes.
- [ ] Each bet has a 30-day test producing outside proof and a dated kill rule.
- [ ] One bet is recommended first, and the top bets are handed to pressure-test.
- [ ] Nothing is presented as a decision, and no output recommends hiring a
      consultant or buying a service.
- [ ] Every question asked was multiple choice with a recommendation.

## Pitfalls

1. **Tuning the current machine.** If most bets are in the current plan, the brief
   was too rich or the lenses weren't sealed. Rewrite the brief and rerun.
2. **Judging during generation.** Feasibility comments inside the fan-out shrink
   the range before it exists.
3. **Seeded consensus.** Five lenses agreeing on what the brief hinted at is one
   data point, not five.
4. **Addition only.** Bets that add without killing anything quietly assume
   unlimited attention.
5. **Fake precision.** Illustrative numbers must look illustrative. No forecasts.
6. **Proof that isn't.** Waitlists, likes and prototypes are not commitment.
7. **Running it on small questions.** A blog calendar doesn't need a 100x
   exercise. Hand it on.

## Method lineage

Use as lineage, not as copy:

- Stanford d.school and Stanford HCI teaching: separate generation from
  evaluation, reframe the question, keep a dark horse when selecting.
- X, the moonshot factory (Astro Teller): aim for 10x rather than 10%, agree
  kill signals at the start, go at the hardest part first.
- Roger Martin: ask what would have to be true before arguing about what is true.
- W. Chan Kim and Renée Mauborgne: the eliminate and reduce questions of the four
  actions framework.
- Adams, Converse, Hales and Klotz (Nature, 2021): people systematically overlook
  subtractive changes.
- Diehl and Stroebe (1987): independent generation beats interacting groups.
- Meincke, Mollick and Terwiesch (2024): AI idea pools converge unless prompted
  to range.
- Annie Duke (kill criteria set in advance), Edward de Bono (provocation),
  Synectics (analogy from other fields), Alberto Savoia (test commitment before
  building).

## Handoffs

- `pressure-test`: go/no-go on the bet you want to run first.
- `sharpen-strategy`: tighten the plan once a bet is chosen.
- `debate-room`: argue a defined either/or that the bets surface.
- `growth-bets` and `growth-model`: near-term experiments inside the chosen bet.
- `agentic-opportunity`: when a bet turns on what agents could take over.
