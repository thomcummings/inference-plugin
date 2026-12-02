# Testing on outbound

Outbound tests an angle on named buyers who didn't ask to hear from you. A
reply is behaviour, and a positive reply costs the buyer time, so it's
strong evidence for its size.

## What outbound can tell you

Which problem, promise or offer gets the target buyer to respond. It's
especially useful in B2B when site traffic is too low for page tests,
because you choose the volume.

## Set-up

1. **Fix the list first.** Same segment, same seniority, same data source
   for every variant, assigned at random. If one variant gets the better
   accounts, the list wins the test, not the angle.
2. **Change one thing:** usually the opening line or the offer. Keep the
   sender, send times, sequence length and follow-ups the same.
3. **Check deliverability before reading anything.** Low open or reply rates
   across every variant usually mean emails aren't arriving, not that every
   angle failed. Warm the sending domains, check bounce and spam rates, and
   pause if they're poor.
4. **Decide on positive replies** (interested, asks a question, books a
   call) or meetings booked. Total replies count "not interested" and
   "unsubscribe me", which tells you the email was read, not that it worked.
   Open rates are unreliable because of privacy features in email clients,
   so treat them as a diagnostic at most.
5. **Agree the reply categories in advance** and have one person (or one
   rule set) categorise them, blind to the variant if possible.

## Sample size

Positive reply rates are often low, so outbound tests need more sends than
teams expect. Use your own past positive-reply rate as the baseline and the
table in `../significance.md`. At low rates, only big differences can be
separated within a few hundred sends per variant; treat anything smaller as
directional.

## Reading it

- Read the replies as well as counting them. The objections in "not
  interested" replies often tell you more about the angle than the count.
- An angle that wins replies from the wrong people (too junior, wrong
  segment) lost.
- Keep the compliance and consent rules for the regions you send to; they
  apply to tests too.
