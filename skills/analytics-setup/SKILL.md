---
name: analytics-setup
description: "Create or repair a minimal local tracking plan for signup, useful result, retention, actual positive payment, refunds and first paying strangers. Use when measuring conversions, Stripe events, first customer, funnels, early analytics or cleaning up event names without treating checkout completion as payment."
license: MIT
metadata:
  author: agent-k-labs
  version: "1.1"
---

# Analytics Setup

## Operating boundary

Local and evidence-first. Use the existing analytics stack if it has useful data; no account, paid API, hidden telemetry or tracking install required. Inspect repo instructions and non-sensitive manifests, not secrets, customer records/raw prompts/payment details. Do not upload local context. No network call or package install unless separately approved; no production event writes, customer contact, payment or billing changes. Public research is optional, consented and verified. Label verified, partial or unverified with date/source; fixture results are not live customer proof.

On a confirmed SaaS Starter clone, respect its actual ownership map. If a root `product-context.md` is not app-owned, use existing approved `PRODUCT.md` and app-owned `docs/app/shipping/product-context.md` instead; put new shipping receipts in `docs/app/shipping/` or existing approved app-owned records. Never modify the ownership map or write product artifacts into template-owned paths just to run this skill. For other projects use the root context and native local paths.

## 1. Minimal funnel


Read product-context, chosen buyer, first useful action, test/experiment ID, live/test environment and current analytics plan. If no stack exists, offer a local event ledger/report plan first. Prefer existing native server-side actions and privacy settings. No session replay, email field, raw prompts, URLs with sensitive query parts, secrets, full receipt/customer content, or fingerprinting by default. Use scoped pseudonymous internal actor keys and minimum event properties. Don't treat capture/identify library defaults as privacy approval.

Use [tracking-plan-template.md](assets/tracking-plan-template.md) as the single source for event definitions. Keep legacy events for historical interpretation, deprecate unsafe names with a version/cutover date instead of relabeling past checkout completions as revenue.

| Stage | Core event/rule |
|---|---|
| Signup | user_signed_up after successful auth (unique account, test excluded) |
| Activation | useful_result_completed only after confirmed successful core deliverable; not a failed attempt or discovery |
| Repeat | useful result in later session/window, computed from completed events |
| First paying | first_paid for unique qualifying account only after verified positive settlement, not a return or an attempt; first paying stranger is a separate qualified cohort |
| Churn/refund | subscription_ended for actual end (not requested cancellation); refund_settled separately keyed, amount/currency, gross and net reported separately |

Optional diagnostic checkout_started/completed/returned, trial_started, payment_pending/failed indicate intent/friction, never settlement. Unknowns and unrelated cohort membership remain unknown. Use explicit cohort, start/end UTC and distinct denominator for signup → actual first result → repeat → positive settlement → first paying stranger. Do not promise rates or conflate stage counts.

## 2. Correct payment evidence (critical)

The provider's signed event is an input to verification, not the entire truth. Verify signature, configured account/tenant and live mode, look up authoritative provider object/receipt with the approved SDK, and check paid/settled state, positive amount received, currency, event time and correct scoped actor/offer. Do not record full evidence payload in analytics. Never trust a client or success-page callback.

Stripe examples (adapt to the repository's SDK/current provider contract; no live calls to implement the draft):
- `checkout.session.completed` can be a no-payment-required/zero-dollar trial, unpaid delayed method or already-completed checkout. Do not emit first_paid simply because this event arrived. For one-time checkout, only emit normalized settlement after provider-backed positive payment is verified (including a delayed success via `checkout.session.async_payment_succeeded` or the underlying `payment_intent.succeeded`). Map all aliases to **one canonical PaymentIntent/settlement identity**, not both events or session plus intent.
- Subscription: first positive paid invoice (`invoice.paid` may also be zero or marked paid out-of-band). Verify actual positive provider-backed settlement associated with the invoice, not status alone; no zero trial or unsupported out-of-band payment as provider-verified. Use stable invoice/settlement identity and do not count that subscription's underlying payment intent as an extra one-off settlement. A manually attested off-platform payment is labeled attested separately.
- On retries and concurrent events use existing durable idempotency/unique constraint for account+provider+canonical payment identity. Commit verified receipt and atomic once-per-account first-paid marker with the order/entitlement/ledger as appropriate before sending analytics; existing charge/refund boundaries must remain. Analytics failure doesn't mean charge again. Conflicting identity data blocks classification pending reconciliation; no random receipt ID, hard-coded amount, or client double emit.
- For first paying stranger, require an unrelated qualifying live buyer (founder, friends, employees, test accounts and unknown affiliation excluded or unknown). Verify this is a first payment for the buyer within the declared first-payment metric and experiment, not a prior or different sprint payment. Retain original actual settlement date, never closing date.
- Record verified refunds by stable refund ID and canonical original payment identity, actual refunded amount/currency/time. Duplicate refund deliveries don't reduce net twice. Show gross historical settlements and refunded/net separately, identify fully refunded outcomes. Do not call a trial paid or invent a conversion after refund.

Pseudocode (adapter contract; do not paste as a complete production webhook):

```text
provider event -> verify signature/account -> re-read authoritative state
  -> normalize one evidence record per canonical payment/invoice or refund
  -> validate positive amount, currency, live mode, scoped actor, settlement ID/date
  -> existing durable idempotency + atomic first-paid marker
  -> on successful new durable record emit minimal server-side analytics
  -> repeat/failed/zero/delayed/return/test/unknown: diagnostics only
```

Existing site may already have a ledger, first-paid marker, account event vocabulary and receipt verification. Reuse them, do not add a second collector. A SaaS Starter clone only when template lineage marker, playbook and manifest confirm it: inspect its existing economics/credits, payment handler, event union and local test hooks; use checked local tests (`pnpm economics`/`pnpm verify` only if declared/safe). Otherwise use its native tests. No payment API calls, actual checkout, installing SDKs or production changes just to audit the plan.

## 3. Offline test contract

[settlement-report.py](scripts/settlement-report.py) is a deterministic reference reducer for normalized, sanitized **synthetic** provider evidence, not a webhook or real account reader. The actual adapter still needs route tests. Run it locally only with fixture JSON, no credentials, no network:

```bash
python3 scripts/settlement-report.py evals/payment-fixture.json
```

Run from this skill's directory. Prove zero trial, delayed unpaid completion, return-only, positive settle + duplicate aliases, founder/test/friend/prior or unknown buyer, repeat purchase, separate duplicate refund and different sprint/time. Expect one first unrelated payer in the bundled fixture, not a count of completed checkouts. Check fixture output against manual expectation; model-generated plan grading is separate.

## 4. Weekly review

Use the same cohort/window definitions. Read only permitted aggregates: where did users first reach actual useful outcome, return, and settle? Compare with pre-registered threshold. Record refunds, unknowns and one targeted fix with before/after evidence. No automatic follow-up; prepare one consented founder draft only if useful.

## Output

- Existing-vs-proposed tracking plan, source of truth and version boundary.
- Explicit verified useful-result test and normalized payment evidence contract, privacy-safe properties and idempotency mechanism; fixture/readback evidence.
- Optional native implementation diff/check in a requested local repo, with any missing credentials/config as founder handoff (names only, never values), and no production writes.
- One weekly cohort report template with numerator, denominator, dates, source, unknowns and decision.
