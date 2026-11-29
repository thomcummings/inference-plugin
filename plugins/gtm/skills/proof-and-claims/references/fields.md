# Proof bank fields

| Field | Values | Notes |
| :---- | :----- | :---- |
| `id` | `type/short-name`, e.g. `stat/onboarding-time-acme` | Stable; used to cite the entry |
| `type` | case-study, customer-result, testimonial, logo, stat-own-data, stat-third-party, benchmark, award, analyst-mention, review-rating | |
| `supports` | Plain-words claim this proves | One claim per entry |
| `approved_wording` | The exact wording the team may use | The ceiling, not a suggestion |
| `not_to_say` | Wording it must not be stretched to | e.g. "customers" when it's one customer |
| `evidence` | What the evidence is | e.g. "customer email, 12 Mar", "product analytics export, Q2" |
| `location` | Link or path to the evidence | A claim with no location is unbacked |
| `evidence_date` | YYYY-MM-DD | When the evidence is from, not when it was logged |
| `grade` | A, B, C, D | See `evidence-grades.md` |
| `permission` | published, internal-only, pending | Customer names, quotes and logos need a recorded yes |
| `permission_record` | Where the yes is recorded | e.g. "signed case study release", "email from customer, 3 Apr" |
| `expires` | YYYY-MM-DD | Default: evidence_date + 12 months for results and stats, + 6 months for competitor comparisons |
| `customer_status` | current, former, n/a | A former customer's logo or quote implies a current relationship |
| `owner` | Person | Who refreshes it |
| `status` | working, canonical, retired | Only canonical + published entries are safe to use externally |

## Worked example

```
id: customer-result/onboarding-time-northwind
type: customer-result
supports: Northwind cut new-hire onboarding from 10 days to 6 after rollout
approved_wording: "Northwind cut onboarding from 10 days to 6."
not_to_say: "Cuts onboarding by 40%", "Customers onboard 40% faster"
evidence: Northwind ops lead, case study interview, figures from their HR system
location: drive/case-studies/northwind/interview-notes.md
evidence_date: 2026-03-12
grade: B
permission: published
permission_record: signed case study release, 2026-04-02
expires: 2027-03-12
customer_status: current
owner: Head of customer marketing
status: canonical
```
