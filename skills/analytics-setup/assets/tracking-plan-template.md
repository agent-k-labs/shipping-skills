# Tracking Plan — [Product Name]

Use scoped pseudonymous actor keys only. No email, raw prompts, document content, full URL parameters, card data, secrets, or session replay by default. Date and version event definitions; keep history and explicitly deprecate obsolete mappings (do not backfill checkout as first payment).

## Scope

- Experiment / cohort ID; observation window UTC:
- Existing event schema and provider; verified environment/account (non-sensitive alias):
- Core useful-result receipt (success only):
- Test/founder/friend exclusion rule and prior payment qualification:
- Owner / consent / approval boundaries:

## Events

| Name | Fires when | Minimal properties | Evidence/check |
|---|---|---|---|
| user_signed_up | Successful unique account creation, server-known | actor key, cohort, time | unknown |
| useful_result_completed | Real core deliverable succeeded, once per result | stable result key, actor key, cohort, time | unknown |
| useful_result_repeated | Derived second/later useful result in agreed window; distinct | cohort, window | unknown |
| first_paid | First confirmed positive provider-backed live settlement per qualifying actor, durable receipt, actual settlement date | scoped actor key, canonical provider payment/invoice key, positive amount minor/currency, time, cohort | unknown |
| subscription_ended | Actual subscription termination, not cancellation request | scope, time | unknown |
| refund_settled | Verified refund once per stable refund identity tied to payment | refund key, payment key, amount minor/currency, time | unknown |

Diagnostics (never payment): checkout_started, checkout_completed, checkout_returned, trial_started/zero invoice, payment_pending/payment_failed. Track only needed stages already consented.

## Receipt contract and exclusions

- Input is verified provider state, matching configured live account, actor and offer, not a browser callback. One-off checkout can complete unpaid; delayed success must be verified against the canonical positive settlement. A zero-dollar trial, `checkout.session.completed` alone, `invoice.paid` alone, no-payment-required, return, unsupported out-of-band record, test/sandbox, fake, or failed attempt never establishes provider-verified positive payment.
- Stripe one-offs: authoritative positive settlement from verified PaymentIntent/checkout underlying payment; map aliases to one canonical PaymentIntent/settlement key. Subscription: authoritative positive paid invoice with actual provider-backed money (exclude zero/out-of-band unverified); map aliases to one canonical invoice/settlement key, excluding subscription payment intents from independent one-off events. Confirm current provider SDK before implementation.
- Verify signature and authoritative state; durable idempotency per scoped provider+canonical payment identity; once-per-account first-paid marker committed before analytics. Existing fulfillment/credit/refund rules stay intact. No constant amount, client-authoritative event, or recharging on analytics failure.
- First paying stranger is a qualified unrelated buyer's first payment, with matching experiment and actual observed date. Exclude founder, friends, employees, test and uncertain affiliation; exclude prior/different sprint events. If not verifiable, mark unknown or separate labeled founder-attestation (never count as provider proof). Do not infer payment day from closing.
- Refund receipts are separate, idempotent by canonical refund ID and original payment; gross and net by currency, full refund visible. Never sum incompatible currencies.
- Do not upload receipt content or use session replay for defaults. Use existing lawful, consented analytics only; data stays local unless explicitly approved.

## Derived metrics

- Activation: distinct actors with successful useful result / distinct eligible signups in same cohort/window.
- Repeat: distinct activated actors with a subsequent useful result / distinct activated actors.
- Conversion: distinct first-positive-settlement actors / eligible signups; diagnose checkout completion separately.
- First-paying-stranger outcome: qualified unrelated real first-positive payer(s), scoped experiment dates, exclusions explicit.
- Refund/net: separate refund receipts, net gross minus verified refunds by same currency; label mixed windows/checks. Churn: actual ended accounts / eligible active account cohort.
- Unknown data is unknown; 0 only after verified complete observation. List denominator and uncertainty, do not claim rates from tiny unknown samples.

## Weekly review

| Metric | Numerator / denominator | Cohort window | Source/check & date | Verified/partial/unverified | Next check/owner |
|---|---|---|---|---|---|
| ... | unknown | ... | ... | unverified | ... |

Compare pre-registered threshold, give one reversible fix and re-check. Contact/publication/payment activation stays founder-approved.
