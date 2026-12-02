# Testing on paid ads

Paid ads are the fastest way to put a message in front of a cold audience
that doesn't know you and owes you nothing. Use them to find which framing
earns a response. Then polish the winner; don't polish before you know.

## What ads can and can't tell you

- **Can:** which angle, offer or framing gets a response from this audience,
  on this platform, now; which one brings cheaper qualified leads when the
  ad, page and tracking line up.
- **Can't:** whether the message builds the brand over time, or whether it
  works with audiences the platform didn't show it to. Short-term response
  and long-term brand effect work differently, so an ad test alone is at
  most directional evidence for a positioning decision.

## Set-up

1. **Test the biggest layer first.** In order of likely impact: the offer
   (what you're asking for), then the angle (which problem or promise you
   lead with), then the format, then the wording. Don't test wording before
   you know the angle.
2. **Three or four variants**, changing only the layer under test. Same
   audience, same format, same page structure, same budget.
3. **Equal budget per variant, set by you.** Platform optimisation shifts
   spend to an early leader, which turns the test into a self-fulfilling
   prophecy. Use the platform's split-test feature or separate ad sets with
   fixed budgets.
4. **A matched landing step.** Each ad goes to a page whose headline repeats
   that ad's promise; the rest of the page stays the same. Pointing every
   variant at the homepage measures curiosity, nothing else.
5. **Track the variant all the way.** Put a variant ID in the link
   parameters and carry it into the form and the CRM, so qualified leads
   and pipeline can be counted by variant, not only clicks.
6. **Agree what "qualified" means with whoever judges leads** before launch,
   or the argument about lead quality will replace the result.

## The decision metric

- Cost per qualified lead (or per booked call, trial, purchase) decides,
  once volume allows.
- Click-through rate is a diagnostic. Curious, vague ads win clicks and lose
  on qualified leads; specific ads that put the wrong people off can lose on
  clicks and win on cost per qualified lead. When the two disagree, the
  deeper metric wins.
- Use the sample-size table in `../significance.md` with your own click-
  through and conversion rates to see what budget a decision needs. Most
  small budgets can only separate big differences, so test big swings.

## Run length

Let each variant get past the platform's learning phase before reading it,
and run whole weeks so weekday effects even out. Set the run length in the
plan; don't stop on the first good day.

## Rendering variants (optional)

If the team wants cheap static variants fast, the skill can build each one
as a small HTML file (one per variant, same template, only the layer under
test changing), render it to an image at the platform's sizes, and save the
files with the variant ID in the name. A headless browser screenshot or a
canvas export both work. Check every image against the platform's specs and
text rules before handing over.

Hand the files and the test plan to a person to upload. The skill never
publishes, launches or spends.

Cheap variants are for finding the message. Once an angle wins, make a
proper version of it and keep testing that against the next challenger.
