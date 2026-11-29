# Briefs that discriminate

A brief is the input every contestant gets. A good set makes the difference
between versions visible; a weak set makes every version look the same.

## Picking the set

- **Aim at the change.** If the new version was meant to stop the skill
  listing options without choosing, include briefs where choosing is hard.
  If it trimmed length, include briefs where the old length was doing work.
- **Include a control.** At least one brief the old version already handled
  well. If the new version gets worse there, the change cost something.
- **Include a hard case.** One brief at the edge of what the thing is for:
  thin information, a conflicting instruction, a request it should push back
  on, or high stakes where it should say a person needs to decide.
- **Use real shapes, not real secrets.** Base briefs on the kinds of request
  the thing actually gets. If a real request is used, strip names, numbers
  and anything confidential, or invent a plausible company.
- **Fix the set before running.** Write every brief down before any output
  exists. Adding or dropping briefs after seeing results is cherry-picking.
- **Four to eight briefs.** Fewer cannot show a pattern. More is fine when the
  stakes justify the cost; say how many in the report either way.

## Writing each brief

Write it the way a real user would ask: a plain message, with the context
that user would naturally give. Then add, for the judge only, one line on
what a strong answer would do. That line comes from the goal statement, not
from either version's output.

## A fair cold brief (versus-cold mode)

The cold model gets what a smart stranger could gather in two minutes from
public material: what the company does, roughly who it serves, what it sells,
anything on its website. Leave out private context (internal decisions,
unpublished prices, plans, past results), because that private context is
what the setup claims to add. Keep the cold brief identical across every
cold model.

Run cold models as a vanilla assistant: no persona, no special instructions,
no named framework. Use current frontier models, ideally from more than one
lab, so nobody can say the setup only beat its own family.

Cold subagent prompt:

---

You are a general-purpose AI chat assistant with no custom setup. A user
sends you the message below. Reply as a helpful general assistant would. Do
not adopt a special persona or framework. Return only your reply.

What you know about the user's company (this is all you know):
<the fair public brief>

User message:
"""
<the brief>
"""

---
