# Surfaces

Round size follows what the surface and budget can feed, not the size of
the bank. Detailed test design and reading is `hypothesis-test`'s job;
this file is for choosing executions and sizing the round.

| Surface | What it tells you | Format | Round size | Decision metric |
| :------ | :---------------- | :----- | :--------- | :-------------- |
| Google Search | Which promise or offer earns a click from people already looking | Headlines and descriptions, copy only | 3 to 4 concepts | Qualified conversions, then click rate |
| LinkedIn | Which angle lands with a buyer role | Copy, single image, document | 3 to 4 concepts; run at least two weeks | Cost per qualified lead, then click rate |
| Meta | Broad read of concepts at volume | Copy, static, short video script | About 10 concepts with hook variants, only when the budget can feed them | Conversion per concept |
| YouTube | Whether the opening seconds hold attention | Script and storyboard (v1) | 2 to 3 concepts | Hold rate, then conversion |
| X, Reddit | Cheap reach, blunt reactions | Copy, static | 3 to 4 | Click rate, comments |
| Website | Whether the angle survives detail | Headline and section changes | One change at a time, sequential unless traffic allows a split | Conversion on the page's main action |
| Lifecycle email | Which message moves people already known | Subject and body | 2 to 3 | Reply or click to the next step |
| Newsletter | Which angle earns the open and the read | Subject line or issue opening | One angle per issue | Open rate, then click rate |
| Outbound | Which angle gets replies from named buyers | First line and ask | 2 to 3 | Positive reply rate |
| Organic posts | Cheap, early read through people already posting | Post copy, static | 3 angles per round, each posted at least twice | Engagement rate |

## Organic

- Three angles per round. Post each at least twice, alternating angles
  across slots, so one lucky or unlucky post doesn't decide it.
- Hold the rest constant: format, body length, posting days and times, no
  tagging or asking colleagues to boost.
- Decide on engagement rate (reactions, comments and shares divided by
  impressions). Before the round, take the account's median impressions
  over its last ten posts as the baseline. Only compare posts that landed
  between half and double that baseline.
- Organic results grade as a hunch or a signal, never as a decision on
  their own. A winner earns a paid or site test when budget allows.
- Don't mix a newsletter into a LinkedIn round: its metric is different.
  Run it as its own round.

## Creative scope

Copy for every surface. Static images rendered from HTML where the surface
needs them (see `hypothesis-test` references). Video as scripts only.
Never publish, send or spend: a person launches every test.
