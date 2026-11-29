# Signals and homes

## Repeat signals

| Signal | What it looks like | Usually means |
| :----- | :----------------- | :------------ |
| **Repeated procedure** | The same multi-step ask, worded differently each time: "pull the numbers, compare to last month, write three bullets" | A skill, or a mode of an existing one |
| **Repeated correction** | The same fix to outputs: "shorter", "in our voice", "you forgot X", "don't use Y" | A rule missing from an existing skill or from project instructions |
| **Repeated context** | The same block pasted into new chats: the company description, the ICP, the style guide | A context note or the context layer, not a skill |
| **Cadence** | The same request every Monday, every month-end, after every launch | A routine |
| **Hand-off** | Output from one person or chat pasted into another for the next stage; review loops | A workflow |
| **Same question, different people** (team) | "How do we...?" and "Where's the...?" asked in channels by several people | A context note; if the answer needs judgement, a skill or an agent |
| **Same artifact by hand** (team) | Briefs, reports or decks rebuilt from scratch by different people each cycle | A skill with a template |
| **Copied instructions** (team) | The same instructions pasted into several projects or GPTs | Shared project instructions or a skill, kept in one place |
| **Re-explained context** | The person explains the same background, constraint or preference again because the agent didn't have it | Missing context: a context note, or a line in project instructions |
| **Rule broken after it was set** | A correction the person already gave once, given again later, often with frustration | The rule lives somewhere too weak (memory, one chat): move it to project instructions or the skill that keeps breaking it |
| **Lost track** | "Where was that?", "did we already do this?", "remind me", "what have I missed?" | A routine that surfaces open loops, or a better home for decisions |
| **Never loaded** | An installed skill with no loads in the window | Retire it, or fix its description if the work it covers did happen |
| **Loaded, then corrected** | A skill whose output is edited the same way after most runs | A revision to that skill (skill-design review mode) |
| **Asked for, missing** | "Do we have a skill for...?", or work done by hand next to a skill that should have fired | A trigger problem in an existing skill, or a real gap |

Three occurrences in the window is the minimum for a candidate. Two is a
watch-list item.

## Proposed homes

Propose exactly one home per candidate, using skill-design's gate:

| The repeat is really | Home | Next skill |
| :------------------- | :--- | :--------- |
| A method with judgement and a checkable output | New skill | skill-design (skill-research first if it needs outside expertise) |
| A missing branch, rule or trigger in a skill that exists | Edit to that skill | skill-design |
| A rule that applies to everything in a project | Project instructions (a mode) | none: write the line |
| Facts or context pasted repeatedly | Context note or context layer | context-layer |
| Recurring work on a schedule or trigger | Routine | routine-design |
| Several passes or people in sequence, with sign-offs | Workflow | workflow-design |
| A standing role holding judgement across many tasks | Agent | agent-design |
| Deterministic steps with no judgement | Script | none: write the script |
| Done a few times and unlikely to repeat | Nothing | none |
