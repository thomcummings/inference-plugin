# Learning loop schema

## Finding fields (YAML frontmatter)

| Field | Values | Notes |
| :---- | :----- | :---- |
| `id` | `YYYY-MM-DD-<slug>` | Date the result was read, not when it was logged |
| `title` | one line | The result as a claim: "Plain-text emails beat designed ones for trial users" |
| `tested` | one line | What was changed and against what |
| `learning` | theme slug | The learning this finding supports or challenges |
| `direction` | `supports` \| `challenges` \| `new` | Relative to that learning |
| `channel` | fixed list below | |
| `funnel_stage` | fixed list below | |
| `segment` | the team's own segment names | Use the ICP or persona names the team already has |
| `imsm_part` | `objective` \| `signals` \| `memory` \| `orchestration` \| `evaluation` \| `infrastructure` \| `expert-judgment` | The part of the marketing system the finding changes. Most campaign and channel results are `orchestration`; a result that changes who to target or what to promise is `objective` or `memory` |
| `confidence` | `speculative` \| `growing` \| `strong` | Never `settled` on a single finding |
| `status` | `active` \| `superseded` \| `retired` | |
| `superseded_by` | finding id | Only when `status: superseded` |
| `evidence` | link or path | Dashboard, report, eval batch, recording |
| `sample` | one line | Size, period, and anything that limits it |
| `recheck` | date | When to look again |
| `tags` | free list | Anything else worth filtering on |

Body: **Result** (what happened, with the numbers), **Conditions** (offer,
season, list, creative, anything that might not hold next time), **Read**
(what the team thinks it means), **Counter-evidence** (anything that cuts the
other way).

## Learning fields

| Field | Values |
| :---- | :----- |
| `slug` | theme slug |
| `claim` | one or two sentences, the current best statement |
| `confidence` | `speculative` \| `growing` \| `strong` \| `settled` |
| `status` | `active` \| `superseded` \| `archived` |
| `channel`, `funnel_stage`, `segment`, `imsm_part`, `tags` | as for findings |
| `memory_state` | `learning` \| `proposed-canonical` | `proposed-canonical` once a settled learning's canonical change has gone to its owner |
| `first_observed`, `last_reviewed`, `recheck` | dates |
| `owner` | the person who can change the claim |

Body: **Claim**, **Findings** (linked list, newest first, each marked supports
or challenges), **Where it applies**, **Where it doesn't**, **History** (how
the claim changed, dated).

## Fixed lists

Channel: `email`, `paid-search`, `paid-social`, `organic-social`, `seo`,
`content`, `events`, `webinars`, `partners`, `outbound`, `website`,
`product`, `pricing`, `pr`, `community`, `ai-system`, `other`.

Funnel stage: `awareness`, `consideration`, `conversion`, `activation`,
`retention`, `expansion`, `advocacy`.

Add a value to a fixed list only with the owner's agreement, and record it
here. Use free tags for everything else.

## Confidence

- **speculative:** one result with a small or messy sample, or an old result
  with no surviving evidence.
- **growing:** one clean result, or two that agree with limits.
- **strong:** replicated, or one large clean test, with no live
  counter-evidence.
- **settled:** three or more independent findings agree, and a person has
  signed it off. Learnings only. A settled learning is a candidate for
  canonical memory: propose the change to the owner of the canonical item it
  affects.

Confidence falls as easily as it rises. A challenging finding with a clean
sample drops the learning a level until the conflict is understood.

## Lifecycle

`active` → `superseded` (a newer finding replaced it; link it) or `retired`
(the conditions no longer hold, say which). Learnings go `active` →
`superseded` or `archived`. Nothing is deleted.

## Worked example (fictional company)

`learnings/findings/2026-03-14-plain-text-trial-nurture.md`:

```markdown
---
id: 2026-03-14-plain-text-trial-nurture
title: Plain-text nurture emails beat designed ones for trial users
tested: Plain-text founder-signed emails vs the designed template, days 1-14 of trial
learning: trial-nurture-format
direction: new
channel: email
funnel_stage: activation
segment: self-serve trials
imsm_part: orchestration
confidence: growing
status: active
evidence: https://example.com/dashboards/trial-nurture-ab
sample: 2,140 trials over 6 weeks, 50/50 split
recheck: 2026-09-14
tags: [nurture, format]
---

**Result.** Plain text lifted day-14 activation from 18% to 23%. Click rate was flat.

**Conditions.** Founder name in the from line. Product unchanged. Q1, no promotions running.

**Read.** Trial users respond to a person, not a brand, in the first two weeks.

**Counter-evidence.** None yet. Not tested on the sales-led segment.
```
