---
name: angles-test
description: >-
  Turn settled positioning into a wide, varied bank of message angles and
  executions, then rank the whole bank into a test-first order with a reason
  for every rank. Crosses angle families from the positioning and proof with
  buyer, buying situation, awareness stage and motive, rewrites every line
  in the team's voice, checks the bank is genuinely varied, flags (never hides) angles that are off positioning,
  unprovable or sound like a competitor, scores with defined ICE, and briefs
  the first round for hypothesis-test.
  After results, refreshes the bank, retires losing angles and records how
  well the ranking predicted the winners. Use on "what should we test",
  "give us ad angles", "messaging angles to test", "divergent creative",
  "what do we say on LinkedIn", "creative is fatiguing", even when the word
  angle is not used. Not for settling positioning (positioning), writing
  final copy (language-market-fit or a copy skill), designing or reading a
  single test (hypothesis-test), or keeping findings (learning-loop).
---

# Angles test

Generating copy is cheap. Choosing what to say, to whom, and what to test
first is the work. This skill builds a wide bank of message angles from the
team's own positioning and proof, ranks all of it so people can see what to
test first and why, and hands a small round to `hypothesis-test`.

Two rules shape everything:

- **Test the angle, not the ad.** An angle is what we claim, to which buyer,
  in which buying situation, at what awareness stage, through which motive.
  Executions are throwaway; results roll up to the angle, and a winning
  angle carries from ads to the site, email and organic posts.
- **The ranking is a guide, not a filter.** Every record stays visible.
  Checks flag problems with a reason; nothing is hidden or deleted. People
  pick the round.

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **map** | No bank yet: build it from the team's context |
| **rank** | A bank exists (ours or the team's own list) and needs a test-first order |
| **brief** | The team has picked; write the round for hypothesis-test |
| **refresh** | Results are in, or creative has fatigued: update the bank, retire angles, re-rank, record calibration |

A first run usually goes map → rank → brief in one pass.

## Intake

Read before asking.

1. **The team's setup.** Agent instructions (CLAUDE.md, AGENTS.md, project
   instructions), the context store, and the tools connected to this run
   (Notion, Google Drive or Sheets, a repo, an artifact or canvas surface).
   These decide where the bank goes (see Output).
2. **The ground.** Positioning (alternatives, differentiators, value, who
   cares most), messaging house, ICP and buyer roles, proof index,
   competitor notes, customer language (calls, reviews, win/loss), past
   test results or findings, and the voice profile for each account that
   will post.

Then ask only for what's missing, in one message, as choices where you can:

- Which surfaces? (LinkedIn, Google Search, Meta, YouTube, X or Reddit,
  website, email or newsletter, outbound, organic posts)
- Budget or posting capacity for the next round.
- Whose account and voice each surface carries (a person's own LinkedIn,
  the company page, a newsletter), and any framing rules (for example,
  "speak as the company, not one person").
- How warm each audience is: mostly strangers, or mostly people who already
  know the team.
- Where the bank should go. Offer the destinations found in step 1,
  recommend one, and keep a CSV as the fallback.
- Any angles already tested, and how they did.

**Stop rule.** Go ahead when there is an approved positioning source and
the team can answer "instead of what?" for its buyers. If not, stop and
hand to `positioning`: a wide bank on unsettled positioning adds noise, not
learning. If the approved source and the live site disagree, work from the
approved source and note the gap in one line.

Mark what's guessed. Motives from interviews are heard; anything else is
guessed, and the bank says so in its header.

## Method (map, rank, brief)

### 1. Choose the buying situations

List the moments that bring a buyer into the category: who, what happened,
when, where, why, with whom. Keep 3 to 5 the team can credibly own:
credible for this product, not already crowded by competitors, common
enough to matter. Every angle ties to one. This keeps a wide bank from
fragmenting the message. See `references/grid.md`.

### 2. Open the angle families

Turn positioning into families: problem, outcome, one displacement family
per real alternative the positioning names (for example do nothing, do it
yourself with AI, hire, an agency, a named rival), reframe, proof-led, why
now, risk and ease, economics, identity and peers. Drop any family the
positioning or proof can't support, with a one-line reason.

### 3. Fill the grid

Cross each family with buyer role, awareness stage and motive (what pushes
them, what pulls them, what makes them anxious, what keeps them where they
are). Sample, don't enumerate (`references/grid.md` gives the defaults and
what to cut when the cap binds). Write 2 to 3 executions per angle to the
surface's format, in the buyer's words.

### 4. Apply the voice

Rewrite every execution through `voice` apply mode, using the profile for
the account that will post it. Do this before any checking or scoring: the
bank is judged on copy someone would actually publish. Keep the substance;
if the voice would change a claim, flag it instead. If there's no profile,
say so in the header, apply the AI-tells list from `voice` at minimum, and
offer `voice` capture as a next step.

### 5. Check the variety

Count concepts, not rows. The same angle in a new format, or with a new
hook, is one concept. Merge near-duplicates and keep the merge visible.
Note any empty family or motive. Most banks lean on outcome and pull; if
there is no anxiety or habit angle, add some.

### 6. Flag (never hide)

Run the checks in `references/ranking.md`: off positioning, claim without
proof (`proof-and-claims`), off voice, breaks surface limits, a competitor
could sign it. A flagged record stays in the bank with its flag and a
one-line reason.

### 7. Rank with defined ICE

Score every record with the exact rules in `references/ranking.md`. Score
the message rubric blind, by a separate clean-context pass where the run
can start one (procedure in the reference); if it can't, say so in the
header and treat Impact as provisional. Optionally put the top of the bank
in front of `customer-panel`. Order the ranked view by concept: each
concept's best execution in score order, its other executions nested under
it. Synthetic scores rank; they are never evidence.

### 8. Brief the round

People pick. If nobody can pick in this run, write the brief as
*proposed*, leave "Picked by" pending and set no record to *in round*. Size
the round to the surface (`references/surfaces.md`), include at least one
anxiety or habit angle in a first round, and say what a response test
can't show: response from people in market now, not memory or brand
effect.

## Output

Lean by default. The reader is busy and scans.

- **Top of the bank:** five lines at most: surface, situations, counts
  (concepts, records, flagged), what's guessed, and the proposed round.
- **Then the tables** from `templates/bank.md`: angles (one row per
  concept) and executions (one row per line). Reasons are one line each.
- **Then the round brief.** Nothing else.
- Notes about the skill itself, long scoring commentary and working are not
  part of the output. If something about the method was unclear, put it in
  a separate run note only when asked.
- Write the bank where the team chose at intake: an artifact or canvas
  table when running on its own in Claude, a Notion database or Google
  Sheet when those are connected, or a CSV (columns in
  `templates/bank.md`) anywhere. Markdown is the fallback, not the default.

## Refresh

After a round is read by `hypothesis-test`:

1. Record each tested record's rank before the round and its result in the
   calibration log. `evals` reads this to judge how far to trust the
   ranking.
2. Mark angles: `won`, `lost`, `fatigued` (won, then decayed) or `retired`
   (lost on two surfaces, or two rounds running). Fatigued is not lost:
   write new executions for it.
3. Give a winning angle a **carries to** list (site, email, outbound,
   organic) and hand findings to `learning-loop` with the angle id.
4. Re-rank. New evidence changes Confidence scores.

## Self-check before handing over

- [ ] Destination offered from what's connected; voice profile and audience warmth asked or found.
- [ ] Positioning was settled, or the run stopped and handed on.
- [ ] 3 to 5 buying situations named; every record ties to one.
- [ ] Every supported family has records; dropped families have a reason.
- [ ] Every execution went through `voice` before scoring, or the header says why not.
- [ ] Concepts counted, near-duplicates merged, anxiety or habit angles present.
- [ ] Every record is visible; flags carry reasons.
- [ ] Every rank has "why here" and "what we'd learn".
- [ ] No claim without proof unflagged; guessed motives marked.
- [ ] Round size matches the surface and budget, not the bank.
- [ ] Output is lean: short header, two tables, the brief; no run commentary.
- [ ] Nothing published, sent or spent: a person launches every test.

## References

- `references/grid.md`: buying situations, families, buyer roles,
  awareness stages, motives and sampling, with examples.
- `references/ranking.md`: the checks and the defined ICE scoring.
- `references/surfaces.md`: round size, format and decision metric per
  surface, including organic.
- `templates/bank.md`: the header, the angle and execution tables, CSV
  columns and the calibration log.
- `templates/round-brief.md`: the handoff to hypothesis-test.

## Handoffs

- **positioning:** positioning is unsettled.
- **messaging-framework**, **language-market-fit:** the messaging house or
  the buyer's own words are missing.
- **hypothesis-test:** to design, run and read each round.
- **voice:** rewrite every execution in step 4; capture a profile if none exists.
- **proof-and-claims:** claim checks in step 6.
- **customer-panel:** objections as ranking notes.
- **learning-loop:** to keep what a round proved, tagged with the angle id.
- **evals:** to judge how well the ranking predicted winners.
- **competitive-scan:** to see what competitors already say.
- **channel-map:** when the question is which channels at all.

## Method lineage

- Eugene Schwartz, *Breakthrough Advertising* (1966): leading with what the
  market already knows, and changing approach once a market has heard every
  similar claim. Notes: https://taylorpearson.me/bookreview/breakthrough-advertising/
- Bob Moesta and Chris Spiek: the forces that drive and block a switch, and
  the rule to lower anxiety and habit as well as raise the pull.
  https://jobstobedone.org/the-four-forces/
- April Dunford, *Obviously Awesome* (2019) and *Sales Pitch* (2023):
  positioning as the source of what you say, with the status quo as a real
  alternative. https://www.lennysnewsletter.com/p/a-step-by-step-guide-to-crafting
- Motion and Caleb Kruse: concept versus variant, and why one angle in
  several formats is not variety.
  https://motionapp.com/library/glossary/creative-concept-vs-variant
- Jenni Romaniuk (Ehrenberg-Bass Institute) with the LinkedIn B2B Institute:
  buying situations, and the cost of fragmenting messages.
  https://business.linkedin.com/advertise/resources/b2b-institute/cep-in-b2b
- CXL and Wynter: ranking test ideas on evidence rather than gut scores, and
  judging a message on clarity, relevance, value and differentiation.
  https://cxl.com/better-way-prioritize-ab-tests/ ·
  https://wynter.com/post/message-testing
- Monica Shukla: matching creative volume to budget.
  https://www.adexchanger.com/data-driven-thinking/what-metas-andromeda-update-actually-changes-and-what-it-doesnt/

The grid, the angle record, the defined ICE scoring, the checks and the
carry-over and retirement rules are our own structure and wording.
