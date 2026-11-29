---
name: wiring-check
description: >-
  Find what is missing from how a person or a team already works with AI:
  the skill, rule, context note, routine, workflow or script that would stop
  the same work being done by hand. Reads chat and session history, saved
  prompts and the installed skill library (individual mode), or shared tools
  such as Slack, Notion, Claude projects, drives and trackers (team mode),
  infers repeated intent however it is worded, and spots repeated
  procedures, corrections, re-explained context, broken rules, lost track
  and library drift. Returns a ranked wiring report where every finding has
  its evidence and one proposed home. Use whenever someone shares or points
  to their chat history or a ChatGPT or claude.ai export (conversations.json)
  and asks what the patterns are, and on "what should I turn into skills",
  "what do I keep doing by hand", "look at my chats and tell me what to
  automate", "which of my skills never get used", "what's missing from my
  setup", "where is the team repeating itself", "audit how we use Claude",
  even when the word skill is not used. Not for building what it finds
  (skill-design, workflow-design, routine-design, agent-design), researching
  a discipline (skill-research), mapping where AI could change a team's
  marketing work (agentic-opportunity), auditing a team's shared knowledge
  (context-layer), or reviewing one skill (skill-design review mode). Never
  for assessing individual people's performance.
---

# Wiring Check

Look at what is already being done, not at what could be. The parts of a
setup are usually there: skills, notes, projects, tools. What breaks is the
wiring between them: a rule that lives in one chat, context that has to be
re-explained, a hand-off done by hand, a skill that never fires. Most of what
a check finds is not a new skill: it is a missing rule, missing context, a
routine, a workflow or a script.

> skill-research works outside in: it finds the expertise a skill should
> encode. This works inside out: it finds the work that already repeats, in
> the trail people leave while working with AI, and proposes what each
> repeat should become.

The evidence is in the trail: the prompt retyped every Monday, the same
correction made to every draft, the context block pasted into every new chat,
the question five people asked in Slack, the instructions copied into four
projects, the skill that never fires. The skill finds those repeats, counts
them, and runs each through the same gate skill-design uses, so most
candidates come back as an edit or a note rather than a new skill.

## Modes

| Mode | Reads | The signal |
| :--- | :---- | :--------- |
| **individual** | One person's chat and session history, saved prompts, project instructions, their installed skills | "You keep doing this" |
| **team** | Shared tools: public Slack channels, Notion, Claude projects, shared drives, trackers, meeting notes | "Several of you do this" |

If it isn't clear which, ask once. Both modes also check the installed skill
library for drift.

## Intake

- **Required:** the mode, and the sources it may read. List what is
  connected or provided, say what each holds and roughly how much, and read
  nothing until the person confirms the list.
- **Team mode, also required:** confirmation that the person can approve
  reading those shared sources for this purpose (an admin or the team lead).
  Without it, stop and say why: reading colleagues' work without that
  approval is a trust problem, whatever the tools allow.
- **One per-run question:** the window. Recommend the last 90 days, long
  enough to see a monthly cadence, short enough that the work still looks
  like it does now.

Private messages are out of scope in team mode, even if a connector can read
them. Say so up front.

## Method

1. **Inventory.** List the sources and the installed skill library (names and
   descriptions). Confirm the list, the window and, in team mode, the
   approval. Read `references/sources.md` for what each source holds and how
   to read it.
2. **Read the trail.** For chat and session history, run
   `scripts/harvest_prompts.py` over the files: it extracts the person's own
   prompts, groups near-duplicates, counts signal phrases (reminders, lost
   track, corrections, captured ideas) and counts how often each skill was
   loaded. Then read every prompt, or a large sample, yourself: the script
   finds repeated wording, not repeated intent, and someone who words each
   request fresh will show no clusters at all. For shared tools,
   search and read as `references/sources.md` describes.
3. **Find the repeats.** Look for the signals in `references/signals.md`:
   repeated procedures, repeated corrections, repeated context, a cadence,
   hand-offs between people, the same question from different people, and
   library drift. Note each occurrence with its date and source.
4. **Cluster into candidates.** Group occurrences that are the same job, even
   when the wording differs. A candidate needs at least three occurrences in
   the window; fewer goes on a watch list. Record the count, the date span,
   and in team mode how many people, never who.
5. **Gate each candidate.** Ask skill-design's four questions: does it
   repeat, does it carry judgement, does it have an output someone can check,
   can its boundary be stated? Then propose one home from the table in
   `references/signals.md`. Check the installed library by purpose first: the
   most common right answer is an edit to a skill that already exists, and
   the second is a context note.
6. **Rank.** Order by how often it happens × how long it takes × how much
   judgement it carries × how much the results vary today. Keep the top five
   to ten; list the rest in a line each.
7. **Write the report** using `references/report-template.md`, run the
   self-check, and hand it over. Build nothing.

## Output and handoff

One wiring report. For each candidate: what repeats, the evidence, the
proposed home, and the next skill to run:

- a new skill or an edit to one → **skill-design**
- a new skill in a discipline that needs outside expertise → **skill-research**
  first, then skill-design
- several passes or people in sequence → **workflow-design**
- a cadence or trigger → **routine-design**
- a standing role → **agent-design**
- repeated facts or pasted context → **context-layer**, or a context note

Save the report where the person keeps working notes, and keep it: the next
check compares against it, which is how you see whether the last one
changed anything.

## Handling what you read

People's chats and a team's channels contain things that were never meant
for a report. Paraphrase rather than quote; where a short quote is needed,
strip names, clients, figures and anything confidential. Never copy secrets,
credentials or personal details into the report. In team mode, report
patterns across people, not about people: no names, no counts per person, no
comparisons between colleagues. If asked to use the check to judge who is
productive or who uses AI well, decline and explain that it would turn a tool
people trust into surveillance.

## Self-check

- [ ] The sources, window and (team mode) approval were confirmed before
      reading
- [ ] Every candidate has at least three dated occurrences, or is on the
      watch list
- [ ] Every candidate has one proposed home and a named next skill
- [ ] Edits to existing skills name the skill and the specific change
- [ ] Library drift is reported: skills never loaded in the window, and
      skills whose output is corrected the same way repeatedly
- [ ] No names, clients, secrets or confidential figures in the report; in
      team mode, nothing attributable to a person
- [ ] Nothing was built
- [ ] The report recommends skills and changes only; it does not recommend
      hiring anyone or buying a service

## Pitfalls

1. **Mistaking frequency for value.** A daily one-line lookup repeats more
   than a monthly board pack and matters less. Rank on the full product.
2. **A new skill for everything.** Most repeats are an edit, a note or a line
   in project instructions. The gate exists to say so.
3. **Trusting the script's clusters.** Similar wording can be different jobs,
   and the same job is often worded differently every time. Read the
   sessions.
4. **Ignoring corrections.** "Shorter", "no, in our voice", "you forgot the
   pricing bit": a correction made every time is the clearest sign of a
   missing rule, usually in a skill that already exists.
5. **Reading DMs or reporting on people.** It breaks the trust the check
   depends on, and the patterns that matter show up in shared channels
   anyway.

## Reference files

- `references/sources.md`: what each source holds and how to read it, for
  individual and team mode. Read at steps 1 and 2.
- `references/signals.md`: the repeat signals, and the table mapping each to
  a proposed home. Read at steps 3 and 5.
- `references/report-template.md`: the report's structure. Read at step 7.
- `scripts/harvest_prompts.py`: extracts prompts from Claude Code session
  files and claude.ai or ChatGPT exports, groups near-duplicates and counts
  skill loads. Run at step 2.
