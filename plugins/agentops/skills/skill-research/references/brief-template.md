# Research brief template

Use this structure for every brief. Keep each section as short as the
material allows; an empty section with "none found" is better than padding.
On a refresh, keep the existing brief and add a dated "Changes since" section
at the top instead of rewriting it.

```markdown
---
skill: <skill-slug>
mode: new | rebuild | refresh
status: draft
owner: <name>
researched: YYYY-MM-DD
source_window: <date range or "public material up to YYYY-MM">
owner_layer: yes | no
---

# <Discipline>: research brief for <skill-slug>

## Summary

Three to five lines: the recommended backbone, the main disagreement and how
the brief resolves it, the owner decisions still open.

## The job and the decisions

**Job:** every time X happens, produce Y.
**Likely exclusions:** what the skill should hand elsewhere.
**Decisions the skill must help with:**
1.
2.
3.

## Practitioners

### Long list

| Name | Credibility signal | Access | Shortlisted? | Why or why not |
| :--- | :----------------- | :----- | :----------- | :------------- |

### <Practitioner A>

**Angle:** what they are strongest on.
**Sources read:** titles with links and locators.
- **Sequence:**
- **Decision rule:**
- **Definition:**
- **Inputs:**
- **Failure mode:**
- **Limits of use:**

(Repeat for each shortlisted practitioner.)

## Triangulation

| Decision | A | B | C | Resolution |
| :------- | :- | :- | :- | :--------- |

**Gaps nobody covers:**

## Owner rules

Attributed to <owner>, <date>. Or: "No owner layer this run."

- **Rule:** ... **Context:** ... **Contradicts:** <practitioner, if any>

## Recommended synthesis

**Backbone:** which source or combination sets the operating method, and why.
**Supporting sources:** and what each contributes.
**Sequence:** the order the skill should follow, in its own words.
1.
2.
3.
**Decision rules:** the ones the skill must encode.
**Exclusions:** what the skill should not do, and where to hand it.
**Open decisions for the owner:** each marked [NEEDS DECISION] with a
recommended answer and one line of reasoning.

## Lineage and originality

**Lineage section draft** (to paste into the skill):
- <Practitioner>: <what the skill draws on>, <link>

**Originality flags:** where the synthesis risks following one source's
structure, wording, coined names or trademarks, and the fix. Or "none".

## Seed tests

| Scenario | Input | Expected characteristics | Failure signals |
| :------- | :---- | :----------------------- | :-------------- |
| Happy path | | | |
| Sparse input | | | |
| Misdescribed problem | | | |
| Should decline | | Hands to <skill> | |

## Sources

Every source cited above, with full title, author, link and date accessed.
Mark anything `unverified`.
```
