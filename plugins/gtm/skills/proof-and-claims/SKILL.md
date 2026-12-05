---
name: proof-and-claims
description: >-
  Make sure every claim in B2B marketing is backed, allowed and current. Two
  jobs: build a proof bank (each customer result, stat, quote, award or
  benchmark with its source, date, permission to use and expiry), and check
  any asset (a web page, deck, ad, case study, launch post, sales email)
  claim by claim against it, marking each backed, overstated, unbacked,
  stale or needs permission, with a fix. Use on "check the claims on this
  page", "can we say this", "is this stat still true", "do we have proof
  for this", "fact-check this deck before it goes out", "build our proof
  library", "what customer results can we use", "which testimonials are we
  allowed to publish", "our sales team keeps quoting old numbers", even when
  the words proof or claims are not used. Not for regulated health, finance
  or legal claims, which need a qualified reviewer; writing the copy itself
  (voice, messaging-framework); finding new stories (news-angles); or
  building the wider context store (context-layer).
---

# Proof and claims

Say only what you can back, and back it with something you're allowed to use.

> Marketing claims decay. A stat from a two-year-old survey stays on the
> homepage, a customer quote gets used after the customer has left, "the
> leading platform" goes in because nobody asked "says who?". Each one is
> small until a buyer, a competitor or a journalist checks. A proof bank
> with dates and permissions, and a claim check before anything ships,
> stops the decay.

On the Inference Marketing System Map this sits in Memory (the proof bank)
and Evaluation (the check before an asset ships).

## Scope

v1 covers **B2B marketing claims**: customer results, product capability,
performance and benchmark numbers, market statistics, comparisons with
competitors, rankings and awards, testimonials and logos.

It does **not** cover claims in regulated categories (health and medical,
financial returns or advice, legal outcomes, environmental "green" claims in
detail, claims to children). Flag those as "check with a qualified reviewer"
and don't judge them. This skill never gives legal advice; it checks that a
claim has evidence and permission, which is a marketing job.

## Modes

| Mode | Reach for it when |
| :--- | :---------------- |
| **bank** | No proof bank exists, or proof is scattered across decks, case studies, review sites and people's heads |
| **check** | An asset is about to ship, or someone asks "can we say this?" |
| **review** | On a schedule, or before a launch: what in the bank has expired or lost permission |

## Where the bank lives

If the team has a context store (for example one built by context-layer), the
bank is its Proof area (`core/proof/[type]/[name]`), and approved wording
goes in Standards as approved claims. Use that store's fields and status
rules. Otherwise use one `proof-bank.md` in the shape of
`templates/proof-bank.md`, kept where the owner chooses.

## Bank

1. **Collect.** Gather proof from wherever it lives: case studies, customer
   emails and reviews, review sites, sales decks, analyst or press coverage,
   product analytics, survey reports, award pages. Ask the owner where
   customer permissions are recorded.
2. **One entry per proof point**, with the fields in `references/fields.md`:
   the claim it supports in plain words, the evidence and its location, the
   date the evidence is from, permission (published, internal only, pending),
   expiry, and who owns it.
3. **Grade the evidence** using `references/evidence-grades.md`. A number from
   your own product data is different from a number from a customer's
   mouth, which is different from a number from a third-party study.
4. **Write the approved wording.** For each proof point, the exact claim the
   team may make and the wording it must not stretch to. "Cut onboarding
   time by 40% for one customer" and "cuts onboarding time by 40%" are
   different claims.
5. **Show the owner, then write.** Nothing is marked usable externally until
   a person confirms the permission.

## Check

1. **List every claim** in the asset. A claim is anything a sceptical buyer
   could ask "says who?" about: numbers, comparisons, superlatives
   ("leading", "fastest", "only", "number one"), customer names and logos,
   quotes, "trusted by", capability statements ("works with any CRM"), and
   implied claims (a logo wall implies those companies are customers now).
2. **Match each one to the bank** and give it one verdict:

   | Verdict | Means |
   | :------ | :---- |
   | **Backed** | Proof exists, is current, is allowed for this use, and the wording matches |
   | **Overstated** | Proof exists but the wording goes further (one customer made into "customers", a range made into its top end, "up to" dropped) |
   | **Unbacked** | No proof found |
   | **Stale** | Proof exists but is past its expiry or older than the team's freshness rule |
   | **Needs permission** | Proof exists but isn't cleared for this use (internal only, pending, or the customer hasn't agreed to be named) |
   | **Reviewer** | A regulated claim type: route to a qualified reviewer |

3. **Give a fix for each non-backed claim:** the backed wording, a weaker
   claim the evidence supports, the proof that would back it and who could
   get it, or "cut".
4. **Flag the risky types** listed in `references/risky-claims.md` even when
   they look backed: comparisons with a named competitor, superlatives,
   "only", stats with no date or sample, testimonials with no consent record,
   logos of former customers.
5. **Return the claim table** from `templates/claim-check.md`, ordered by
   risk: most visible and least backed first. Headlines and the first screen
   get checked hardest, because they're what people quote.

Never strengthen a claim to make it pass, and never invent evidence. If the
honest fix makes the copy weaker, say so; the owner decides.

## Review

1. List bank entries past their expiry, older than the freshness rule
   (default 12 months for customer results and stats, 6 months for
   competitor comparisons), or whose customer has churned.
2. For each, propose: refresh (and who to ask), re-date, downgrade to
   internal only, or retire.
3. List live assets that use a retired or expiring proof point, if the team
   can say where proof is used.

## Self-check before handing over

- Every claim in the asset is in the table; none skipped because it seemed
  obviously true.
- Every verdict cites the bank entry it relied on, or says none was found.
- No claim was marked backed on the strength of the asset itself (the page
  saying it is not evidence).
- Regulated claims are routed to a reviewer, not judged.
- No evidence, customer, number or quote was invented.
- No output promotes Inference, a service or hiring help (unless the team the work is for is Inference itself).

## References

- `references/fields.md`: the proof bank fields and allowed values.
- `references/evidence-grades.md`: how strong each kind of evidence is.
- `references/risky-claims.md`: claim types to flag every time, and why.
- `templates/proof-bank.md`, `templates/claim-check.md`: output shapes.

## Handoffs

- **voice:** to rewrite the copy once the claims are fixed.
- **news-angles:** when the proof bank shows a result strong enough to pitch.
- **context-layer:** to set up the wider store the bank lives in.
- **learning-loop:** when a claim is really a test result the team should
  log as a finding.
- **A qualified reviewer:** for regulated claims and anything a lawyer
  should see.

## Method lineage

The claim types draw on common advertising-standards practice (for example
the UK CAP Code's rules on substantiation and comparisons, and the US FTC's
guidance on endorsements), used here as a checklist of what buyers and
regulators question, not as legal guidance. The verdicts, evidence grades
and bank fields are our own structure and wording.
