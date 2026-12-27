---
name: domain-name
description: Choose and validate a product domain name — generate candidates, use separately authorized registry lookups for availability, and sanity-check trademarks and social handles. Use when the user asks "help me pick a domain," "is X.com available," "what should I name my product," "check domain availability," or is choosing a name before launch.
license: MIT
metadata:
  author: agent-k-labs
  version: "1.0"
---

# Domain Name

## Operating boundary

The former network helper is a disabled compatibility stub; this skill never reads or uses registrar credentials. Suggest candidate names locally; use an explicitly authorized public availability lookup or have the founder confirm availability and renewal price through their registrar. Pricing lookup using account credentials is a separate human gate.

Local work and draft-only by default. No account or paid API is required for core value. Respect repository/host rules; do not read secrets, private customer records, or submit the project's context to a third party. Verify platform rules using approved public sources; no scraping private contacts, hidden telemetry, mass posting, bought/swapped links or votes, impersonation, fake metrics, unsolicited automated follow-up, or manipulating model output. Marketing, outreach, signup, purchasing, billing, installation, deployment, directory submission and publishing are proposals, not authorization to execute. Ask the founder before any external or paid action; a person sends and posts. Use local fixtures or expressly approved test-mode resources; treat skipped/unknown checks as unknown, not pass. References below never grant permission by themselves.

On a confirmed SaaS Starter clone, respect its actual ownership map. If a root `product-context.md` is not app-owned, use existing approved `PRODUCT.md` and app-owned `docs/app/shipping/product-context.md` instead; put new shipping receipts in `docs/app/shipping/` or existing approved app-owned records. Never modify the ownership map or write product artifacts into template-owned paths just to run this skill. For other projects use the root context and native local paths.

Naming stalls more launches than code does. This skill turns it into a one-session decision: generate candidates against real criteria, check what's actually available (not guessed — checked), and pick.


## Context

Read `product-context.md` if present. Otherwise ask for:
1. What the product does (one sentence) and 2–3 words users associate with it
2. Whether the product already has a working name, or naming is open too
3. Budget tolerance: standard registration (~$10–20/yr) only, or premium domains in play

## Process

### 1. Generate candidates

Produce 12–20 candidates across these patterns (aim for 3–4 per pattern, skip patterns that don't fit):

- **Literal**: what it does (`invoicefast`, `launchvideo`)
- **Compound**: two short words (`shipfast`, `solomax`)
- **Modified real word**: drop/swap letters, add-a-suffix (`shiply`, `launchr` — use sparingly, dated fast)
- **Invented but pronounceable**: 2–3 syllables, spellable after hearing it once
- **Verb-able**: could a user say "just [name] it"?

Score each candidate against the say-spell-remember test:
- Say it aloud — does it survive "what's the site called?" in conversation?
- Spell it from hearing — no ambiguous letters (no "is that -ly or -ley?")
- Remember it tomorrow — distinct from incumbents in the space

### 2. TLD strategy for indie products

Pick target TLDs before checking. Defaults for a vibe-coded product:

- **`.com`** — still the trust default; check it first even if you won't buy it (a taken .com with an active competitor product is a rename signal)
- **`.app` / `.dev`** — good for products/tools; both force HTTPS (preloaded HSTS), fine
- **`.io` / `.co`** — accepted for SaaS; `.io` renewals are pricier
- **`.ai`** — only if AI is the product, not just the implementation; expensive (~$70–100/yr)

Avoid for a first product: hyphens, numbers, obscure TLDs users have never seen (`.xyz` is borderline), and any name where you'd have to say "no, spelled…"

### 3. Check availability (plan → validate → decide)

Do not assume availability from intuition. Prepare a bounded shortlist. If the founder authorizes public availability checks, use an approved registry/registrar lookup with public-only destinations and report observed availability, source and time; otherwise mark availability unknown. A registry lookup alone is not a purchase quote or guaranteed availability. Have the founder verify actual first-year and renewal price, including premium status, in the registrar. Do not use existing account credentials or buy/reserve a name.

Present results as a shortlist table: only candidates with at least one good TLD available, with price where known.

### 4. Collision checks (before buying)

For the top 2–3 candidates:
1. **Trademark**: search the name at tmsearch.uspto.gov (and EUIPO if selling in the EU) in the software/SaaS classes. An exact live mark in your category kills the candidate — a lawyer letter after launch costs more than a rename now.
2. **Active competitor**: Google `"[name]" software` and `"[name]" app`. A dead domain squatter is fine; an active product with users is not.
3. **Social handles**: check X/Twitter, GitHub, and the one platform your audience lives on. Exact match not required — `get[name]`, `[name]app`, `[name]hq` are accepted conventions.

### 5. Decide and register

Recommend one name with a one-paragraph rationale (memorability, availability, collision-free, price). Tell the user to register it today — good names available at standard price disappear, and re-running this process next week costs more than $12.

## Gotchas

- RDAP `404` means unregistered, not necessarily buyable at standard price — premium names show as available but cost 10–100×. The Cloudflare pricing path exposes this via the `tier` field.
- Registry coverage varies. DNS records or NXDOMAIN do not establish registration availability; confirm the exact domain with a registrar and label unknown if unavailable.
- Don't batch more than ~30 domains per run out of courtesy to rdap.org; use a bounded authorized lookup.

## Output

1. **Candidate table** — all generated names with say-spell-remember scores
2. **Availability results** — observed registry/registrar results for viable candidates with pricing when verified, unknown otherwise
3. **Collision check summary** — trademark / competitor / handle status for the top 2–3
4. **Recommendation** — one name, one paragraph of rationale, and the registrar action to take today
