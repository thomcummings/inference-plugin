# Extraction and the owner layer

What to pull from each source, how to record it, and what to ask the owner.

## What to extract

A skill needs to know what to do, in what order, and when not to. Extract
those, not summaries. For each shortlisted practitioner, look for:

| Extract | The question it answers | Where it usually hides |
| :------ | :---------------------- | :--------------------- |
| **Sequence** | What do they do first, and what must be true before the next step? | Course outlines, workshop agendas, "the first thing I do is" in talks |
| **Decision rules** | When they face a choice, what tips it? Look for if-then and thresholds. | Q&A sections, case write-ups, interviews |
| **Definitions** | What do they mean by the key terms, exactly? Where do they differ from common usage? | Early chapters, glossaries, arguments with other practitioners |
| **Inputs** | What do they insist on knowing before they start? What do they do when it is missing? | Intake forms, "before you begin" sections |
| **Failure modes** | What do they say goes wrong, and what does it look like early? | "Common mistakes", post-mortems, critiques of others |
| **Limits of use** | When do they say not to use the method, or use something else? | Rarely stated; look for exceptions in cases and in Q&A |

Skip anything that would not change what the skill does in some situation.
Anecdotes, origin stories and motivational framing rarely survive this test.

## How to record it

Record each item in your own words, with a locator, in the practitioner's
section of the brief:

```markdown
- **Decision rule:** when the buyer can't name an alternative, start from what
  they did last time the problem came up, not from competitors.
  Source: [title], ch. 4 / [talk] 23:10 / [URL]. Confidence: stated | inferred.
```

- **Locators are mandatory.** Page or chapter, timestamp, or URL. If you
  cannot give one, mark the item `unverified`.
- **Stated or inferred.** Mark whether the practitioner says it, or you are
  inferring it from their cases. Inferred rules are useful; they are also the
  ones most likely to be wrong.
- **Paraphrase, do not transcribe.** Quote only a short phrase where the exact
  wording matters, in quotation marks, with its locator. Long quotation and
  close paraphrase are what make a skill a copy of its source.
- **Keep coined terms visible as coined.** If a practitioner has named
  something, record the name with credit and describe the idea plainly too,
  so the eventual skill can use the idea without depending on the name.

## Triangulation table

After extracting, line the practitioners up against the decisions from the
framing step:

```markdown
| Decision | A says | B says | C says | Resolution |
| :------- | :----- | :----- | :----- | :--------- |
| Where to start | alternatives first | customer evidence first | agrees with A | Default: alternatives first; if there are no customers yet, B's route |
```

Resolution is one of: **default** (they agree), **decision rule** (they
disagree, and the context tells you which applies), **`[NEEDS DECISION]`**
(they disagree and only the owner can choose), or **gap** (none of them
covers it).

## The owner questions

Ask the practitioner questions only of an owner who does this work. For an
owner who doesn't, ask the context questions instead.

**Context questions (every owner):**

- Who will run this skill, and on what kind of company or situation?
- What should a good result let them do that they can't do now?
- Is there anything the skill must never do, for your business or your
  clients?

**Practitioner questions (owners who do the work).** Ask these one to three at
a time, recommending nothing; the point is the owner's own judgement. Adapt the wording to the discipline. Record each
answer as an owner rule, attributed to the owner, with the date.

When the owner isn't a practitioner, the same questions point at where to dig
in the sources: practitioners answer them in Q&A sessions, case write-ups,
post-mortems and arguments with each other.

1. When you do this work, where do you overrule the standard frameworks?
2. What does the brief or the client usually get wrong about their own
   problem when they ask for this?
3. What do you do first that the books don't tell you to?
4. When the inputs are thin, what do you do instead of stopping?
5. When would you not do this work at all, or do something else instead?
6. What does a good result look like, in a way a reviewer could check?
7. What is the mistake you see most often in other people's versions of this?
8. Is there a case you would hold up as the best example of this done well?

If an owner answer contradicts every practitioner, keep it. It is often the
most valuable line in the brief. Note the contradiction so the owner sees it
was deliberate.
