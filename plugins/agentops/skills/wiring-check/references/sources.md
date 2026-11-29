# Sources

What each source holds and how to read it. Read only what the person
confirmed at intake.

## Individual mode

| Source | Where it lives | What it shows | How to read it |
| :----- | :------------- | :------------ | :------------- |
| Claude Code sessions | `~/.claude/projects/<project>/*.jsonl` | Every prompt, every skill loaded, corrections mid-task | `scripts/harvest_prompts.py ~/.claude/projects --since <date>` |
| claude.ai history | A data export (Settings, Privacy, Export data): `conversations.json` | Prompts across chats and projects | Same script, pointed at the export folder |
| ChatGPT history | A data export: `conversations.json` | Same | Same script |
| Project threads and chats with no export | A tool's own read access (a project's threads, a workspace chat) | Prompts, corrections and reminders across workstreams; usually no record of which skill loaded | Copy the person's own messages into a `.jsonl` of `{"date", "text"}` lines, then run the same script. With no skill loads recorded, infer drift from work done by hand next to an installed skill |
| Project instructions | Claude project instructions, `CLAUDE.md`, `AGENTS.md`, custom GPT instructions | Rules the person has already written down; duplicates across projects | Read directly; compare across projects |
| Saved prompts and snippets | Text expanders, notes apps, a prompts folder | Procedures already half-encoded | Read directly |
| Installed skills | The skill library, with descriptions | What exists, so candidates are checked against it | List names and descriptions |

Where a platform keeps no local history and the person has no export, ask
them to export it, or work from what they can paste. Don't guess at history
you haven't seen.

## Team mode

| Source | What to read | What it shows |
| :----- | :----------- | :------------ |
| Slack (public channels named at intake) | Threads with questions and requests; pinned messages; recurring bot posts | The same question from different people; requests that always go to one person; weekly rituals |
| Notion or a wiki | Recently edited pages, templates, databases with repeated page shapes | Docs rebuilt from scratch by different people; templates nobody uses |
| Claude projects | Project instructions and attached files across the team's projects | Instructions copied between projects; the same context uploaded many times |
| Shared drives | Recently created documents by type (briefs, reports, decks) | The same artifact made by hand each cycle |
| Trackers (Linear, Jira, Asana) | Recurring tasks, templates, issues with the same shape | Procedures that run on a cadence or a trigger |
| Meeting notes | Action items and recurring agenda items | Work that repeats after every meeting of a kind |

Search for shapes, not people: "every week", "same as last time", "template",
"can someone", "how do we", "who knows", "again". Read the threads that
surface; skim the rest.

Leave out private messages, private channels and personal drives, even if a
connector can reach them, unless the person who owns them provides them
directly for their own individual check.
