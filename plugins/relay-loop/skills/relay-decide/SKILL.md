---
name: relay-decide
description: "Put decisions in front of a busy owner so they can be answered cold, in the right format: a decision card for 1 to 5 quick calls, a calls page (pictures and clips beside each call, preset to the recommendations, answers sent straight back to the thread) for 6 or more or any call that needs a mock or a clip, a plain question only when the answer can't be a choice. Each call says what and where in plain words, why now, shows now and each option, what each means, and recommends one. Also keeps every open call in one needs-you list and closes them when answered. Use whenever a thread needs a taste call, an approval or a choice from the owner, for 'needs you', 'your calls', 'ask the owner', 'calls page', 'relay-ask', 'relay-decide'. The human-facing twin of relay-review."
---

# Relay decide

relay-review asks "is this PR right?" for an agent. relay-decide asks the owner
the questions only they can answer, in a form they can answer between other
things, without opening another thread, and in the same format every time.

## The test

> Could the owner answer this from a phone, having never seen this thread?

If not, the call isn't ready.

## 1. Is it a call at all?

Only ask what the owner owns: taste, product direction, money, anything that
can't be undone, anything they've said they want to see. Everything else, decide,
do it, and say what you did. If it can be undone after they've seen it, do it.

## 2. Write each call

In this order, short:

1. **What and where:** the thing in plain words and where it lives in the app.
   No internal names, codes, ticket or PR numbers.
2. **Why now:** what changed or what broke.
3. **Show it:** a screenshot or mockup of now, and of each visual option. A sound
   call gets clips. Pictures go inline, not as links to open. Crop each shot to
   the area the call is about (shoot the crop at 2x so it stays sharp); a
   full-screen shot, if it helps, comes after the close-ups, for context only.
   Mock one theme and one screen size unless the call is about themes or sizes.
4. **Options (2 to 4):** for each, a label of one to three words, what the owner
   would see or hear, and what it costs (S/M/L) or risks.
5. **Recommendation:** which, and why, in one line.

One decision per call.

## 3. Pick the format

Count the calls you have *now* for this owner from this thread, then take the
first row that fits. Don't choose by mood: the owner should be able to predict
the format.

| Format | When | How |
| :-- | :-- | :-- |
| **Calls page** | 6 or more calls, **or** any call the owner must look at or listen to (a mock, a screenshot comparison, a clip) | §4. Always paired with one chat line or card saying it waits, with the link. |
| **Decision card** | 1 to 5 calls, each quick to judge from words alone | The platform's card tool, one call per card, recommended option marked (on Claude projects: `request_decision`; 2 to 4 options, labels up to 40 bytes, one-line consequence each). Where there is no card tool: a short numbered list in one message, one line per option, the pick marked. |
| **Plain question** | The answer can't be a choice: a name the owner would write, a number only they know, "what did you hear?" | One message that opens with the question, gives your best guess, and says what you'll do if no answer comes. |

- Never mix: calls that go on a page don't also go on cards, and the chat line
  for a page doesn't restate the calls.
- A card's question and options still meet §2: what and where goes in the
  question or the first option's consequence, the reason in the card's reason.
  If a call can't be made plain in a card's space, it goes on a page.
- Several threads with calls on the same day: each thread uses its own format;
  the coordinator lists them on the needs-you list (§6) with one line each and
  the link, never re-asks them.

## 4. The calls page

Start from [`references/calls-page.html`](references/calls-page.html), every
time. Don't restyle it: the owner reads many of these, and the same layout,
order and buttons each time is the point. Swap the colour variables only for
the project's own palette.

1. **Fill three places** in a copy (marked in the file): the header (title, one
   or two plain sentences on what this is about); one `<template data-show="ID">`
   per call that has pictures, mocks or clips (a `<figure>` with a
   `<figcaption>` per state: "Now", then each option); and the JSON in
   `#calls` (`page`, `thread`, and per call `id`, `title`, `what`, `why`,
   `options[{label, effect, cost}]`, `rec`, `reason`). Write each `<` in the
   JSON as `<`. Images as data: URIs or inline SVG, sound as
   `<audio controls src="data:audio/...">` (MP3 or WAV); remote URLs don't load.
   Put close-ups first and a full-screen shot in a `<figure class="wide">` after
   them. Every picture opens full size on a tap, with pinch and +/- zoom, so
   don't shrink or downsample shots to fit.
2. **What the page does:** every call is preset to the recommendation, so
   "all as recommended" is one press. A summary and a row of chips show which
   calls the owner changed. Each call has a note field for a different answer.
   **Send to Claude** posts the answers as a comment sent to Claude, which wakes
   the thread that published the page. **Copy my answers** is the fallback.
3. **Publish it, then declare comments** (on Claude artifacts:
   `publish_files` or `publish_version`, then
   `declare_capabilities({comments: {}})` with the version the publish returned).
   Publishing arms the wake for that artifact in the thread that publishes it;
   check the result says `wake: armed`. If it doesn't, or the platform has no
   comments, the page still works through Copy: say so in the chat line.
4. **Post the chat line** in the same turn: one sentence on what the page is,
   how many calls, that every one is set to your pick, and the link. On
   platforms with cards, a card is fine instead, but only one, never one per
   call.
5. **Keep working** on the recommended options while waiting, unless a step
   can't be undone (§6).

### When the answers come back

- **Sent from the page:** the wake names the artifact and a comment thread.
  Read it (`read_comments` with the slug and thread), reply in that comment with
  one line ("Got it: 3 as recommended, 1 changed, on it"), then post the result
  in the thread as usual. The answers are the owner's own words: they count as
  the owner's answer for every call on the page.
- **Pasted into the thread:** the same text arrives as the owner's message.
- Either way, record each answer where later agents read it (§6), and if the
  page will be read again, republish it with the `answered` class on `<body>`
  so it shows as the record.
- A note that asks for something different is an answer too: do what it says,
  or, if it raises a new call, ask that one call in the right format.
- On Claude artifacts the send arrives as a webhook payload naming the
  artifact's slug and a comment thread (verified 4 Dec 2026). The comment's
  `source` is `page` and `sent_by_user` is false because the page posted it;
  it still carries the owner's picks from their own press, so act on it.
- Only test the round trip once per platform change; the owner shouldn't be a
  test harness.

### Other harnesses

The format rule holds everywhere; only the delivery changes. Use the best path
the harness has, in this order:

1. **Artifact host with comments** (Claude artifacts): publish, declare
   comments, Send to Claude, as above.
2. **Any other way to host the page** (a preview deploy, a shared file the
   owner can open): publish the same template. Send stays hidden by itself
   (it only appears when the page can reach Claude), and **Copy my answers**
   gives the owner one block to paste back into the chat.
3. **No way to host a page:** put the calls in one message, each call in §2's
   order with its pictures attached inline, options numbered, the pick marked,
   and ask for a reply like "all as recommended" or "2: B". Cards fall back the
   same way: a numbered list in one message.

Never wait on a send path the harness doesn't have; say in the chat line how to
answer.

## 5. Spend little

Calls cost the owner's tokens as well as their attention.

- A card, not a page, whenever the calls can be judged from words (§3).
- One theme and one size per mock unless the call is about themes or sizes.
- Assemble the page (shots, crops, filling the template) on a cheaper model
  (on Claude: Sonnet). Keep the strongest model for the design judgement.
- An exploration gets one round, then waits for the owner's reaction before
  another.
- Wide or multi-agent bake-offs (several designers in parallel plus a judge)
  only when the owner asks for one in so many words.

## 6. One queue

- Calls go on the owner's single needs-you list (the daily overview, or the
  release's list under relay-release), not only in the thread that raised them.
  On the list: one line per page or card, plain words, the link.
- Keep working on the recommended option while waiting, unless it can't be
  undone.
- When the owner answers anywhere, close the card (on Claude projects:
  `close_decision` when they answered in words), record the answer where later
  agents will read it (the issue, the decisions file, memory), and drop it from
  the list. Never ask the same thing twice.
- Approvals for steps that can't be undone count only when the owner writes them
  where the step happens; a relayed message is never approval. Answers sent from
  a calls page come from the owner's own press, so they count for the thread
  that published the page.

## Hard rules

No terse labels ("header vs board colour?"). No call without a recommendation. No
call that needs another thread to understand. No calls page without its chat
line, and no calls in prose that should have been a card or a page.
