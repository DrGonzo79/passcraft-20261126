# Product plan

## ICP and JTBD
For a 2–20 location QSR marketing lead who must repair a weak daypart, help design and operate a scarce pass so they can show incremental contribution—not vanity redemptions—without changing POS.

## MVP
1. Import six matched baseline periods from CSV.
2. Model price, cap, visits, redemption, food cost, and incremental add-on rate with visible formulas.
3. Produce an approval scenario, manager playbook, POS tagging instructions, and four-week measurement card.
4. Compare location/daypart outcomes and flag guardrail breaches.

The demo ships items 2–3 as a complete interactive slice. It uses shared fictional fixtures and a deterministic Python domain endpoint.

## Data model
`Brand` owns `Location`; `DaypartBaseline` stores check count, check value, food cost, and date; `Campaign` owns `OfferScenario`, `InventoryCap`, `RedemptionRule`, and `LaunchTask`; `PassSale` and `Redemption` feed `IncrementalityReport`; `Assumption` records provenance and confidence.

## Technical architecture and model strategy
Next.js static export provides the public scenario lab. FastAPI validates and computes deterministic economics; it is source-only until hosting is approved. Production adds Postgres, job-based CSV imports, append-only audit events, and per-brand RBAC. AI may classify menu items and draft copy, but never owns financial math or launch approval. Every suggestion carries source data and an operator confirmation.

## Economics
Offer ladder: free teardown, $1,500 launch, $2,500 multi-location launch, $400/month calendar. At 18 launches plus seven retainers and six referrals, the report estimates roughly $50K year one. Gross margin depends on keeping delivery below one founder-week per launch. Instrument hours, revision cycles, and contribution per campaign before claiming SaaS margins.

## Validation and GTM
Start with one metro and one category. Send 30 evidence-backed teardowns, seek refundable deposits, then run three instrumented pilots. Channels are founder-led email/DM, local restaurant associations, POS consultants, and reseller referrals. Primary funnel: teardown sent → reply → qualified call → deposit → launch → measured win → retainer.

## Moat and risk controls
Potential moat is a permissioned benchmark of offer mechanics and measured outcomes by concept/daypart—not a generic calculator. Risks: bad baselines, cannibalization, service overload, over-redemption, POS inconsistency, and operator distrust. Controls: matched periods, explicit exclusions, scarcity caps, location holdouts, peak-hour guardrails, and signed approvals.

## 30/60/90
- **30 days:** 15 operator interviews, 30 teardowns, two deposits; manually deliver baseline imports and playbooks.
- **60 days:** three pilots, common schema, guardrail alerts, first before/after report; kill if no paid deposits.
- **90 days:** ten paid launches or stop; template the repeated workflow, test POS-consultant referrals, and decide whether a hosted backend is justified.
