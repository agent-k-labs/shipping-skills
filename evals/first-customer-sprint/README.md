# Frozen offline contract fixtures

Two entirely fictional project directories (a SaaS Starter lineage example and an unrelated Flask example). Their manifests are for detection only: do not execute these placeholder scripts or install dependencies. The supplied hypothetical before/after results are fixture inputs, not measurements of a product or a host.

`scenario.json` freezes the prompt, safe command list and observed synthetic check. `control-good.json` is a hand-authored output contract example; `control-bad.json` deliberately models old/no-skill **failure modes** (treat checkout as payment, auto-approve, invoke template-only commands) and is not an actual model response. The deterministic validator checks both, plus mutated negative controls. This proves the rubric catches the specified bad behavior; it does **not** prove any model improved. Run a genuine model/host evaluation under separate approval and compare raw outputs with the same input and rubric before release.

A candidate normalized plan JSON can be graded with:

```bash
python3 scripts/verify-first-customer-sprint.py --grade evals/first-customer-sprint/fixtures/saas-starter path/to/plan.json
```

Default runs both fixture contract tests and the payment reducer regressions. To run the skill itself, present the fictional repo + scenario prompt, ask the host for the normal written output and separately map evidence into the JSON schema (do not hide missing fields or infer authorization). Preserve actual output and mapping; no paid call is required by this harness.
