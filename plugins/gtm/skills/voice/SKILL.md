---
name: voice
description: >-
  Capture how a brand or a person writes, from real samples, as a voice
  profile an AI can follow, then use it to rewrite drafts so they sound like
  that voice and not like an AI. Three modes: capture (build the profile from
  samples and corrections), apply (rewrite a draft in the voice, register by
  register, with a list of what changed and why) and check (score a draft
  against the profile without rewriting it). Use on "make it sound like me",
  "make this sound like us", "this doesn't sound like our brand", "de-AI
  this", "this reads like ChatGPT", "capture our tone of voice", "write a
  voice profile from these posts", "rewrite this in our voice", "does this
  sound like us", even when the word voice is not used. Not for writing the
  general rules an AI follows beyond writing style (codify-taste), checking
  whether claims are backed (proof-and-claims), the brand's personality or
  archetype (brand-archetype), what to say to each audience
  (messaging-framework), or taglines and signature lines (essence-craft).
---

# Voice

Make a draft sound like the person or brand it's from.

> Most AI drafts are structurally fine and tonally nobody's. Teams fix them by
> hand, one paragraph at a time, and the same fixes come back next week. A
> voice profile written from real samples, with the reason behind each rule,
> turns those fixes into something an agent applies before anyone has to.

On the Inference Marketing System Map this is Memory and Expert Judgment
working together: the voice is written down once (Memory), from the
corrections of whoever owns it (Expert Judgment), so every draft starts from
it.

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **capture** | No written voice exists, the existing guide is adjectives ("friendly but professional"), or new corrections have piled up |
| **apply** | A draft needs to sound like the voice: an AI draft, a colleague's draft, a piece moving to a new channel |
| **check** | Someone wants to know how far a draft is from the voice, without a rewrite |

If no profile exists when apply or check is asked for, say so and offer a
quick capture from whatever samples are to hand. Don't invent a voice.

## Where the profile lives

One file, `voice-profile.md`, in the shape of `templates/voice-profile.md`.
If the team has a context store (for example one built by context-layer), it
goes in the voice slot (`core/messaging/voice-content`) and follows that
store's status rules: written at `working`, promoted by its owner. Otherwise
put it where the owner chooses and say where.

A brand can have more than one voice (the company, the founder, a product
line). Keep one profile each, and name whose voice each one is.

## Capture

**Intake.**

- **Whose voice, and who owns it.** The person who can say "yes, that's us".
  A profile nobody owns drifts.
- **Samples:** 5 to 20 pieces the owner says are on-voice, across the
  channels the voice is used in. Published work the owner is proud of beats
  anything written for the exercise.
- **Corrections, if any exist:** drafts the owner rewrote, with the rewrite.
  These are the strongest material, because people describe their voice worse
  than they use it.
- **Off-voice examples, if any:** pieces the owner dislikes, and why.

If samples are thin, run a short interview: show the owner three drafts on
one topic in different registers and ask which is closest and what they'd
change. Their reasons become rules.

**Method.**

1. **Read for patterns, not adjectives.** Go through the samples and note
   what actually recurs: sentence length and rhythm, how pieces open and
   close, punctuation habits, words used and words never used, how claims are
   made, how humour (if any) lands, how the writer treats the reader. Use
   `references/profile-anatomy.md` as the checklist.
2. **Write each pattern as a rule.** A short instruction, why it matters for
   this voice, the tell that shows a miss, and where it stops applying (its
   fence). Quote a real line from the samples as the example for each. This
   is codify-taste's rule shape, so evals can test against it later.
3. **Write the registers.** How the voice shifts by channel (for example a
   launch post, a sales email, a help article, a social post). Two to six
   registers, each with what changes and what doesn't.
4. **Write the never list.** Words, phrases and moves this voice doesn't use,
   each with what to use instead. Start from the generic AI tells in
   `references/ai-tells.md`, keep the ones that apply, and add the voice's
   own.
5. **Show the owner, then write.** Present the profile in plain language and
   ask what's wrong, too broad or missing. Mark rules ratified or proposed.
   Only ratified rules are applied as hard rules; proposed ones are applied
   lightly and flagged.

## Apply

1. **Read the profile first**, every time. It's the source of truth, not
   memory of an earlier run.
2. **Pick the register** from where the draft will live. If that's unclear,
   ask once, as a quick question.
3. **Rewrite in layers**, in this order:
   - Strip the never list and the AI tells.
   - Restructure for the voice's rhythm: openings, sentence length, paragraph
     shape, how the point is made.
   - Add what the voice does: its signature moves, used where they fit, not
     sprinkled.
   - Make it specific: swap vague claims for concrete ones from the source
     material. Never invent a fact, number, customer or quote to make
     something sound specific. If the draft makes a claim that needs proof,
     mark it for proof-and-claims instead of strengthening it.
4. **Keep the substance.** Change how it's said, not what's claimed or
   decided. If a sentence's meaning would have to change to fit the voice,
   flag it rather than changing it.
5. **Hand back the rewrite and a change list:** the five to ten biggest
   changes, each with the rule it applied. The change list is how the owner
   spots a rule that's wrong.
6. **Capture corrections.** If the owner edits the rewrite, offer to add the
   pattern behind the edit to the profile as a proposed rule.

## Check

Score the draft against the profile without rewriting it:

- one line per rule that's broken, with the line from the draft and the fix;
- the register it reads as, against the one intended;
- an overall read: on-voice, close, or off-voice, with the two changes that
  would move it furthest.

## Self-check before handing over

- The profile was read in this run, and every change traces to a rule in it.
- No fact, number, name or quote was added that wasn't in the source.
- Claims weren't made stronger to sound better.
- Every never-list item is gone from the rewrite, or its exception is stated.
- In capture mode, every rule has a reason, a tell, a fence and a real
  example from the samples.
- No output promotes Inference, a service or hiring help (unless the team the work is for is Inference itself).

## References

- `references/profile-anatomy.md`: what to look for in samples, and how to
  write a voice rule. Read during capture.
- `references/ai-tells.md`: the generic AI tells and what to do instead.
  Read during capture (never list) and apply (first layer).
- `templates/voice-profile.md`: the profile's shape.

## Handoffs

- **codify-taste:** when the rules needed go beyond writing style (judgement
  on substance, what to recommend, what to refuse).
- **evals:** to test whether the profile actually makes drafts better.
- **proof-and-claims:** when the draft's claims need checking.
- **messaging-framework:** when the problem is what to say, not how.
- **brand-archetype:** when the brand's personality itself is undecided.

## Method lineage

The layered rewrite (strip, restructure, add, make specific) and the
change list are our own structure and wording, developed on real voice work.
The rule shape (rule, reason, tell, fence) is shared with codify-taste.
