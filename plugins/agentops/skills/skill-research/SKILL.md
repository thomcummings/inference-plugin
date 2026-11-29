---
name: skill-research
description: >-
  Use before building, rebuilding or refreshing a skill in a discipline where
  real expertise exists. Finds the practitioners worth learning from, extracts
  how they actually work (sequence, decision rules, edge cases, when not to
  apply the method), maps where they disagree, captures what the skill's owner
  knows that none of them wrote down, and produces a source-traced research
  brief with a lineage section and seed tests, ready for skill-design. Use on
  "research this before we build the skill", "who are the best people on X",
  "what should a skill on X be built on", "this skill is too close to one
  book", "refresh the sources on this skill", "the field has moved since we
  built this", even when the word research is not used. Not for writing or
  shaping the skill itself (skill-design), general topic or market research
  (deep-research), competitor research (competitive-scan), a company's own
  knowledge such as its customers, voice or proof (context-layer), or filing a
  source into a wiki (llm-wiki).
---

# Skill Research

Research the judgement, not the topic.

> Writing a skill file takes minutes. What makes a skill better than the
> generic version is what it encodes: whose judgement, in what order, with
> which exceptions. This skill finds that material and hands it to
> skill-design as a research brief.

A generic skill knows the named frameworks. A good one knows the order a
practitioner applies them in, what they do when the framework says "it
depends", and when they would not use it at all. That layer is rarely on the
page, so the method is built to dig for it, to triangulate across several
practitioners rather than paraphrase one, and to ask the skill's owner for the
part nobody published.

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **new** | A skill in this discipline does not exist yet |
| **rebuild** | A skill exists but leans too hard on one source: it walks through one book's structure, repeats one author's wording, or carries a coined name in its trigger |
| **refresh** | A skill exists and is broadly sound, but the field or its sources have moved since it was built |

Rebuild and refresh start by reading the existing skill in full and listing
what it currently draws on. Refresh keeps the existing brief's structure and
records only what changed.

## Intake

- **Required:** the target in one line: a discipline ("B2B pricing and
  packaging") or an existing skill to rebuild or refresh. Ask for it if it is
  missing, and do nothing else until it is given.
- **Optional, none required:** sources the owner supplies (books, paid course
  notes, internal playbooks, talks they rate), the existing skill, a taxonomy
  or list of planned skills, an earlier brief.
- **One per-run question.** Ask: "Have you done this work yourself, enough to
  say where you'd overrule the books? (If yes, I'll ask you five to eight
  questions. If not, that's fine: I'll dig harder for practitioners'
  unpublished judgement and only ask about how the skill will be used.)"
  Many owners commission a skill precisely because they are not experts in
  the discipline, so a no is a normal answer, not a gap to apologise for.

Depth is not a question. The default is three or four core practitioners
drawn from a long list of six to ten, and eight to fifteen sources.

## Method

Work through these in order. Each step's detail is in the file it names.

1. **Frame the decisions.** Draft the eventual skill's job in one line
   ("every time X happens, produce Y"), its likely exclusions, and the three
   to six decisions it must help someone make. Research targets those
   decisions, not the topic in general; without them the brief turns into a
   literature review. If an installed skill already owns the job, say so and
   switch to **rebuild** or **refresh** of that skill.
2. **Map the practitioners.** Long-list six to ten, judge each on credibility
   and access, and shortlist three or four with complementary angles, one of
   whom disagrees with the mainstream. Read `references/judging-sources.md`.
3. **Extract the judgement layer.** For each shortlisted practitioner, pull
   the sequence, decision rules, definitions, failure modes and limits of use,
   each with a locator. Read `references/extraction.md`.
4. **Triangulate.** Where they agree, that becomes a default. Where they
   disagree, write a decision rule: "when X, follow A; when Y, follow B". If
   the evidence cannot settle which applies, mark it `[NEEDS DECISION]`. List
   the gaps nobody covers.
5. **Ask the owner.** If the owner practises the discipline, put the
   practitioner questions in `references/extraction.md` to them, one to three
   at a time, and record the answers as owner rules attributed to them. If
   not, ask only the context questions (who will use the skill, on what kind
   of company, and what a good result would let them do), and make up for the
   missing owner layer by mining practitioners' Q&A, case write-ups and
   critiques of each other, where unpublished judgement surfaces. Say in the
   brief which route was taken.
6. **Recommend a synthesis.** Name the backbone, the supporting sources, the
   sequence the skill should follow, its decision rules and its exclusions.
   Mark every load-bearing choice `[NEEDS DECISION]`, and write each one so
   the owner can answer in a word: the recommended answer, one line of
   reasoning, and the alternative. The brief recommends a point of view; the
   owner chooses it, and an owner who isn't a practitioner should be able to
   choose by agreeing or not with the reasoning.
7. **Check lineage and originality.** Draft the lineage section. Flag
   anywhere the recommended synthesis follows one source's structure step by
   step, reuses its wording, puts a person's name, coined term or trademark in
   the proposed trigger, or depends on paywalled material quoted at length. A
   method cannot be owned; wording, structure, coined names and trademarks
   can. The skill should have its own structure and its own words, with
   credit given.
8. **Seed the tests.** Write three to five scenarios: a happy path, sparse
   input, a brief that misdescribes its own problem, and a request the skill
   should decline and hand on. Each gets expected characteristics and failure
   signals. These become skill-design's three trial tests and the start of an
   eval set.
9. **Write the brief** using `references/brief-template.md`, run the self-check
   below, and hand it to the owner as `draft`.

## Output and handoff

One research brief, saved as `research/<skill-slug>.md` beside the skills
source, or wherever the owner keeps research. Never save it inside the skill
folder: a run of the eventual skill does not use it. Keep it after the skill
is built; it is what the next refresh starts from.

The brief stays `status: draft` until the owner approves it. Do not mark a
brief approved, and do not start building the skill from a draft: the
synthesis choices in it are the owner's to make. Once approved, hand it to
**skill-design**, which reads it at Intake and Method and uses its seed tests
for the trial. If the owner later wants the brief's sources kept in a
maintained wiki, that is **llm-wiki**.

## Self-check

Run this against the brief before handing it over. Fix anything that fails.

- [ ] Every extracted claim has a locator (page, chapter, timestamp, URL) or
      is marked `unverified`. Nothing is invented: no practitioner, quote,
      framework or citation that was not found.
- [ ] At least three independent sources, and no single source supplies the
      recommended sequence on its own.
- [ ] Every disagreement is a decision rule or a `[NEEDS DECISION]`.
- [ ] The owner layer is present, or the brief says the owner isn't a
      practitioner and shows where the judgement came from instead.
- [ ] Every `[NEEDS DECISION]` has a recommended answer the owner can accept
      in a word.
- [ ] The lineage section credits every practitioner the synthesis draws on,
      with links, and the proposed trigger names no person, coined term or
      trademark.
- [ ] The seed tests include one request the skill should decline.
- [ ] The decisions from step 1 are each answered by a default, a decision
      rule or a `[NEEDS DECISION]`.
- [ ] The brief recommends people's work and its own skills only; it does not
      recommend hiring anyone or buying a service.
- [ ] Status is `draft`.

## Pitfalls

1. **Fame over judgement.** The best-known author is often the best
   explainer, not the best practitioner. Credibility is about having done the
   work.
2. **One guru, paraphrased.** A skill that walks through one book is a
   summary with a licence problem. Use one source as a backbone if it earns
   it, but cross-check its sequence and give the skill its own shape.
3. **Collecting frameworks instead of decisions.** A list of named models is
   not a method. If an extraction does not change what the skill would do in
   some situation, it does not belong in the brief.
4. **Smoothing over disagreement.** Disagreement between good practitioners
   is where the decision logic lives. Keep it visible until it is resolved.
5. **Inventing the citation.** A plausible quote with no locator is worse than
   a gap, because it will graduate into the skill and nobody will check it.
6. **Skipping the owner.** Without the owner layer the brief can only produce
   the generic version, however well sourced.

## Reference files

- `references/judging-sources.md`: how to long-list, judge credibility and
  access, and pick a complementary shortlist. Read at step 2.
- `references/extraction.md`: what to pull from each source, how to record
  it, and the owner questions. Read at steps 3 and 5.
- `references/brief-template.md`: the brief's structure. Read at step 9, and
  at the start of a refresh.
