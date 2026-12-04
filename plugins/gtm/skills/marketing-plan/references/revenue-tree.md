# Revenue tree

The affordability check (Step 1) written as a tree, so every target in the Numbers lane
traces to the revenue goal and every number says how far it can be trusted.

## Shape

```
Revenue goal for the period            [value]   [trust]
├─ Growth from existing customers      [value]   at current expansion / net retention
└─ New revenue needed                  [goal − existing growth]
   ├─ Motion A (e.g. self-serve)       [value]
   │  └─ new customers                 [value / revenue per customer]
   │     └─ activated or trial accounts [÷ conversion to paid]
   │        └─ sign-ups (ICP only)      [÷ activation rate]
   └─ Motion B (e.g. sales-led)        [value]
      └─ new customers                 [value / average contract value]
         └─ opportunities              [÷ win rate]
            └─ qualified leads / target accounts engaged [÷ stage conversion]
```

Compare each bottom node with today's run rate. The difference is the gap, and the gap is
what the Numbers lane exists to close.

Adapt the stages to the business's real funnel. Use the stages the team already reports
on; if two documents describe different funnels, flag it before building the tree.

## Summary table

| Motion | Revenue needed | Customers needed | Volume needed at current conversion | Run rate today | Gap |
|---|---|---|---|---|---|
| Existing customers | | n/a | | | |
| Motion A | | | | | |
| Motion B | | | | | |

## Trust labels

Every node carries one:

- **Measured**: read from a system the team agrees is authoritative for that number.
- **Estimated**: derived from partial data, a short period or a proxy. Say which.
- **Assumed**: no data; a stated assumption with what would confirm it.

## Range rule

Where a baseline is estimated or assumed (attribution broken, definitions disputed, too
few periods), the node gets a range, not a point, and everything below it inherits the
range. Fixing that measurement goes into the plan as an early move in the Numbers lane,
and the target is confirmed at the re-plan. Never fill a missing baseline with an industry
benchmark presented as the team's own.

## Verdict

Read the tree and state one verdict (Step 1): buyable, buyable with a thesis (name the
node that has to improve, the workstream that owns it and the early signal), or not
buyable (show the trade-off: smaller goal, more budget, longer timeline, different motion).

## Commitments and bets

Commitments that move a node (a launch expected to lift sign-ups) are linked to that node
so their effect isn't counted twice. Bets sit outside the tree unless they have a credible
effect inside the period; if they do, show it as a separate, labelled upside, never baked
into the base case.
