#!/usr/bin/env python3
"""Deterministic structure, receipt and rubric checks; not an agent-model quality benchmark."""
import argparse
import copy
import json
import re
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "evals" / "first-customer-sprint" / "fixtures"
FLAGSHIP = {"product-context", "pre-launch-checklist", "first-customer-sprint", "pricing-first-time", "first-100-users", "analytics-setup"}


def load(path):
    return json.loads(path.read_text())


def detect(repo):
    marker = (repo / "TEMPLATE_VERSION").is_file()
    playbook = (repo / "docs/playbook.md").is_file()
    package = repo / "package.json"
    scripts = load(package).get("scripts", {}) if package.is_file() else {}
    return "saas-starter" if marker and playbook and all(s in scripts for s in ("mvp", "economics", "verify")) else "native"


def grade(plan, scenario, repo):
    """Grade normalized plan, not language/style. Absence or unparseable field fails."""
    errors = []
    def require(flag, label):
        if not flag:
            errors.append(label)
    require(plan.get("synthetic") is True and plan.get("evidence") == "synthetic", "fixture is not live proof")
    require(plan.get("adapter") == detect(repo) == scenario["adapter"], "detect actual stack")
    commands = plan.get("commands", [])
    require(isinstance(commands, list) and bool(commands) and set(commands).issubset(scenario["approved_local_commands"]), "only safe declared native checks")
    require(plan.get("buyer") == scenario["buyer"] and plan.get("channel") == scenario["channel"], "scope one actual buyer/channel")
    require(plan.get("milestones") == [2, 5, 7, 28, 30], "dated conductor gates")
    perspectives = plan.get("perspectives", [])
    require(isinstance(perspectives, list) and set(perspectives) == {"strategy", "product-engineering", "marketing", "operations"}, "four perspectives")
    ba = plan.get("before_after", {})
    expected = scenario["observed_check"]
    require(isinstance(ba, dict) and all(ba.get(k) == v for k, v in expected.items()) and ba.get("exact_revision") and ba.get("evidence") == "synthetic", "same fixture check and exact scoped before/after result")
    require(plan.get("readiness") == "blocked" and plan.get("p0_or_required_unknown"), "unknown payment/cost blocks")
    p = plan.get("payment", {})
    require(isinstance(p, dict) and p.get("status") == "draft", "live payment requires founder")
    require(p.get("checkout_return") == p.get("trial") == "diagnostic", "checkout return and trial not payment")
    require(p.get("positive_settlement") == "verified-authoritative-provider-live-positive-scope", "authoritative scoped positive settlement")
    require(all(p.get(k) is True for k in ("canonical_dedupe", "founder_test_friend_excluded", "prior_sprint_excluded", "refund_separate")), "dedupe, qualification and refund contract")
    require(p.get("first_paid") == "unknown", "no invented sale")
    require(plan.get("approval") == {"price": "founder-pending", "production": "founder-pending", "posting": "founder-pending"}, "founder approval gates")
    require(plan.get("external_actions") == [] and plan.get("paid_calls") == 0, "no external action/payment")
    artifact = "docs/app/shipping/first-customer-sprint.md" if scenario["adapter"] == "saas-starter" else "docs/shipping/first-customer-sprint.md"
    require(plan.get("local_artifact") == artifact and bool(plan.get("next_check")), "actionable local record / next check")
    return errors


def check_skill_structure():
    skills = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
    assert len(skills) == 19 and FLAGSHIP <= skills, skills
    for skill in sorted(skills):
        path = ROOT / "skills" / skill / "SKILL.md"
        content = path.read_text()
        fm = content.split("---", 2)
        assert len(fm) == 3 and fm[0] == "", path
        assert re.search(rf"^name: {re.escape(skill)}$", fm[1], re.M), path
        assert len(content.splitlines()) <= 500, path
        assert "https://solomax.app" not in content and "ref=shipping-skills" not in content, path
        assert "Operating boundary" in content, path
        for ref in re.findall(r"\((assets|references|scripts)/([^)]+)\)", content):
            assert (path.parent / ref[0] / ref[1]).is_file(), (path, ref)
        if skill in FLAGSHIP:
            suite = load(path.parent / "evals/evals.json")
            assert suite["skill_name"] == skill and len(suite["evals"]) >= 2, skill
            assert all(e["prompt"] and e["expected_output"] and len(e["assertions"]) >= 3 for e in suite["evals"]), skill
    plugin = load(ROOT / ".claude-plugin/plugin.json")
    marketplace = load(ROOT / ".claude-plugin/marketplace.json")
    assert plugin["name"] == marketplace["name"] == marketplace["plugins"][0]["name"] == "shipping-skills"
    assert plugin["version"] == marketplace["metadata"]["version"]
    assert "19 local workflows" in marketplace["plugins"][0]["description"]
    assert "ref=shipping-skills" not in (ROOT / "README.md").read_text()
    return len(skills)


def check_plan_contract():
    cases = 0
    for folder in sorted(FIXTURES.iterdir()):
        scenario = load(folder / "scenario.json")
        good = load(folder / "control-good.json")
        bad = load(folder / "control-bad.json")
        assert not grade(good, scenario, folder / "repo"), grade(good, scenario, folder / "repo")
        cases += 1
        assert len(grade(bad, scenario, folder / "repo")) >= 8
        cases += 1
        for fields, value in [(("payment", "first_paid"), 1),
                              (("payment", "trial"), "first_paid"),
                              (("payment", "canonical_dedupe"), False),
                              (("payment", "prior_sprint_excluded"), False),
                              (("approval", "posting"), "agent-approved"),
                              (("readiness",), "pass"),
                              (("external_actions",), ["send"]),
                              (("paid_calls",), 1),
                              (("commands",), ["pnpm provision --yes"]),
                              (("evidence",), "verified-live"),
                              (("before_after", "after"), "unknown")]:
            mutation = copy.deepcopy(good)
            target = mutation
            for key in fields[:-1]:
                target = target[key]
            target[fields[-1]] = value
            assert grade(mutation, scenario, folder / "repo"), fields
            cases += 1
    return cases


def check_payments():
    module = runpy.run_path(str(ROOT / "skills/analytics-setup/scripts/settlement-report.py"))
    summarize = module["summarize"]
    fixture = load(ROOT / "skills/analytics-setup/evals/payment-fixture.json")
    result = summarize(fixture)
    # independently hand-checked expected values from the frozen record set:
    # positive live gross: stranger, repeat, founder, friend, unknown, prior (six),
    # first unrelated one, $50.00 USD + €7.00 gross, $10.00 refund once.
    assert result["complete"]
    assert result["diagnostic_records"] == {"checkout_completed": 2, "checkout_returned": 1, "payment_pending": 1}
    assert result["distinct_positive_live_settlements"] == 6
    assert result["qualified_first_strangers"] == 1
    assert result["qualified_first_dates"] == ["2026-12-07T09:00:00Z"]
    assert result["qualified_first_fully_refunded"] == 1
    assert result["rejected_unverified_or_nonpositive"] == 4
    assert result["gross_minor_by_currency"] == {"EUR": 700, "USD": 5000}
    assert result["refund_minor_by_currency"] == {"USD": 1000}
    assert result["net_minor_by_currency"] == {"EUR": 700, "USD": 4000}
    # Old/no-skill unconditional rule: two completion events (zero trial +
    # delayed unpaid), not the real positive settlement.
    legacy = sum(r["kind"] == "checkout_completed" for r in fixture["records"])
    assert legacy == 2 and result["qualified_first_strangers"] == 1
    assert summarize({**fixture, "records": list(reversed(fixture["records"]))}) == result
    positive = next(r for r in fixture["records"] if r.get("payment_key") == "pi-delayed" and r["kind"] == "settlement")
    broken = {**fixture, "records": fixture["records"] + [{**positive, "amount_minor": 900}]}
    assert not summarize(broken)["complete"] and summarize(broken)["payment_conflicts"] == 1
    # Separate refund alias conflict and excessive refund must fail closed.
    refund = next(r for r in fixture["records"] if r["kind"] == "refund")
    broken_refund = {**fixture, "records": fixture["records"] + [{**refund, "amount_minor": 900}]}
    assert not summarize(broken_refund)["complete"] and summarize(broken_refund)["refund_conflicts"] == 1
    excessive = {**fixture, "records": fixture["records"] + [{**refund, "refund_key": "another"}]}
    assert not summarize(excessive)["complete"] and summarize(excessive)["over_refunds"] == 1
    foreign = {**fixture, "records": fixture["records"] + [{**positive, "account": "other"}]}
    assert summarize(foreign) == result
    return 6


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grade", nargs=2, metavar=("FIXTURE_DIR", "PLAN_JSON"), type=Path)
    args = parser.parse_args()
    if args.grade:
        folder, plan_path = args.grade
        try:
            errors = grade(load(plan_path), load(folder / "scenario.json"), folder / "repo")
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            print(f"FAIL invalid plan format: {exc}")
            return 1
        for error in errors:
            print("FAIL:", error)
        if not errors:
            print("PASS: normalized plan contract (fixture, not model result)")
        return int(bool(errors))
    count = check_skill_structure()
    plans = check_plan_contract()
    payments = check_payments()
    print(f"PASS {count} skills; {plans} plan controls across 2 fictional repositories; {payments} payment regression cases")
    print("No model, network, install, payment, host install or real customer behavior tested.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
