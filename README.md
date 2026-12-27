# SoloMax Shipping Skills

> Free, open-source agent skills for the moment after you build your app: audit → fix → re-check → prove demand.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

You have a working app or preview and need a useful next move, not another generic marketing plan. This pack helps create local evidence, ranked fixes, a bounded offer and founder-led distribution. A first positive payment from an unrelated buyer is stronger proof than a checkout click, trial or idle signup. Results are not guaranteed.

No SoloMax account or paid API is required to run the local skills. Existing project controls, privacy, costs and human approval gates take precedence. Read only needed local context; no hidden telemetry in the skills, no automatic posting, procurement, payment or publishing. A separate installation tool/host may have its own documented telemetry and permissions.

## Start here

| Skill | Result |
|---|---|
| [product-context](skills/product-context/) | Local evidence-based founder brief and next step |
| [pre-launch-checklist](skills/pre-launch-checklist/) | Ranked blockers, before/after readiness receipt |
| [first-customer-sprint](skills/first-customer-sprint/) | One day 2/5/7/28/30 record with decision gates |
| [pricing-first-time](skills/pricing-first-time/) | Cost floor, price hypothesis and payment-test draft |
| [first-100-users](skills/first-100-users/) | One founder-led, allowed channel experiment |
| [analytics-setup](skills/analytics-setup/) | Useful result, true positive settlement and refund evidence |

Other supporting skills (existing names retained): [changelog](skills/changelog/), [churn-basics](skills/churn-basics/), [community-launch](skills/community-launch/), [directory-submissions](skills/directory-submissions/), [domain-name](skills/domain-name/), [founder-outreach](skills/founder-outreach/), [landing-page](skills/landing-page/), [launch-video](skills/launch-video/), [onboarding-activation](skills/onboarding-activation/), [product-hunt-launch](skills/product-hunt-launch/), [referrals](skills/referrals/), [seo-quickstart](skills/seo-quickstart/), [waitlist](skills/waitlist/). Use them on demand; the launch-video skill drafts a script/brief only, with media generation and publication outside this pack's automatic scope.

## Install

Use the published repository via your preferred supported skill host after reviewing its permissions. The plugin and marketplace IDs remain `shipping-skills` for existing users. These are manual commands, not actions the skills perform.

```bash
npx skills add agent-k-labs/shipping-skills --skill first-customer-sprint product-context pre-launch-checklist pricing-first-time first-100-users analytics-setup
```

Explore all skills with `npx skills add agent-k-labs/shipping-skills --list`. For Claude Code, where installed and compatible:

```
/plugin marketplace add agent-k-labs/shipping-skills
/plugin install shipping-skills@shipping-skills
```

Or inspect the repository and copy selected `skills/<name>/` folders into your host's local skills directory yourself. Manual paste of a SKILL.md also works, with referenced assets supplied when needed. Former network helpers are disabled compatibility stubs: the installed skills never run those legacy network/registrar scripts. Original versions remain in repository history; use approved public lookup tools or local evidence instead. The repo follows the [Agent Skills specification](https://agentskills.io/specification); actual host compatibility and clean-install behavior need individual verification. A skill pack is not a claim of marketplace listing or remote connector approval.

## How it works

Start with the product context. The conductor builds a local record of buyer and job, what actually works, the smallest fix, a before/after test, a founder-approved payment test draft, one channel and review. Local fixture tests are labeled; live evidence and approvals are separate. Use native project conventions (optional SaaS Starter adapter only after detecting its lineage, actual scripts and ownership map); no dependency on a framework.

Run the offline structure/fixture checks before contributing:

```bash
bash scripts/validate-skills.sh
python3 scripts/verify-first-customer-sprint.py
```

These are deterministic structure and reference-contract checks, not a measured model performance claim. The skills CLI 1.12.2 clean-install smoke copied all 19 skills into Codex/Cursor and Claude Code project layouts; installed file bytes matched the candidate. This is installation evidence, not a live model performance or official directory approval.

## Maintainer

Maintained by [agent-k-labs](https://github.com/agent-k-labs), the team behind [SoloMax](https://solomax.app/). This is an MIT local skills pack; the maintainer's product is not required, and the skills do not instruct hosts to promote it. Contributions welcome via [CONTRIBUTING.md](CONTRIBUTING.md).

The [launch archive](launch/README.md) is historical, not the current release or submission kit.

[MIT](LICENSE)
