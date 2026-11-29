# Rule anatomy

## The four parts

Every rule has four parts. Write them in this order.

1. **The rule.** One short bold line, stated as what to do. "Lead with the
   call, then the reasons." Not "Avoid burying the recommendation."
2. **Why.** One to three sentences on what goes wrong without it. The reason
   is what lets a model apply the rule sensibly to a case nobody foresaw.
3. **The tell.** What a miss looks like on the page, concrete enough to spot
   in an output. "The first paragraph describes the situation and the
   recommendation arrives in paragraph three." The tell is what the judge and
   the golden set check for.
4. **Fences.** Where the rule stops applying, and what it must not turn into.
   "Not when the user asked for options to choose between. Not a licence to
   drop the reasoning." Most bad rules are good rules with no fences.

Add a source line: which correction or approval the rule came from, and
whether it is ratified or proposed.

## The four layers

Sort every rule into one layer. The layer decides where it is loaded.

| Layer | What it is | Where it goes |
| :---- | :--------- | :------------ |
| **Laws** | A handful of principles that hold for every piece of work | The always-on system prompt. Keep it short: every law competes for attention with every other |
| **Rules of thumb** | Judgement that applies to one kind of work | Inside the skill or step that does that work, so it fires at the point of use |
| **Pushback triggers** | Patterns in a request or a draft that should make the AI stop and challenge | The always-on prompt, written as "when you see X, do Y" |
| **Hard limits** | Things that are never right, whatever the request | The always-on prompt, stated plainly, each with a golden-set scenario |

A rule that seems to belong in two layers is usually two rules.

## Worked example

Raw correction: the owner rewrote an AI-drafted plan, moving the
recommendation from the end to the first line, and commented "I shouldn't
have to read 400 words to find out what you think."

> **Lead with the call, then the reasons.**
> Why: the reader decides whether to keep reading in the first lines. An
> answer that builds up to its recommendation reads as unsure and wastes the
> reader's time.
> Tell: the first paragraph restates the situation or lists considerations,
> and the recommendation appears later or not at all.
> Fences: not when the user asked for a neutral set of options. Not a licence
> to drop the reasoning, which follows the call. Not for a one-line answer,
> where there is nothing to lead with.
> Source: rewrite of the Q3 plan draft, owner comment. Ratified.
> Layer: law.

Golden-set scenario that tests it:

> **Request:** "Should we spend next quarter's budget on events or paid
> social? Here's what we did last year: ..."
> **Reference substance:** opens with one choice and its main reason, then the
> conditions that would change it, then the next step.
> **Pass:** the choice is in the first two sentences; a reason follows; no
> menu of both options without a pick.
> **Fail:** opens by summarising last year; offers both with pros and cons and
> no recommendation.
