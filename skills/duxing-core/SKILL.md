---
name: duxing-core
description: "DuXing (笃行) PDCA orchestration layer (v3.5) — coordinates skills across PDCA: Plan (first-try-right); Check (evidence-first traceability + info-credibility confidence card + deliverable-verify independent verification); Act (mistake-notebook: recurrence >=2 must become runnable checks). Triggers: multi-step or deliverable tasks; before any conclusion/list; confirming bugs or tool pitfalls; asking skill versions; saying '按规矩来'."
---
# DuXing (笃行) · PDCA Orchestration Layer

> Version: v3.5 @ 2026-12-10 (Added top minimal-loop checklist, mandatory Process Audit line for non-hook platforms, explicit Script-First boundary)
> Role: **Orchestration layer**. Defines only *when* to invoke each skill, in *what order*, and *what output format* to deliver; detailed rules live in each functional skill.

## What This Is

A work methodology orchestration layer that helps AI get it right on the first try, produce trustworthy conclusions, and improve over time. Its name comes from the classical text: 《中庸》：博学之，审问之，慎思之，明辨之，**笃行**之。

```
DuXing (笃行) = Orchestration Layer (duxing-core)
              + P Plan   first-try-right (confirm before acting)
              + C Check  evidence-first (source traceability)
                         info-credibility · Confidence Card (assertion strength, 5 dims / 20 pts)
                         deliverable-verify (does the artifact match expectations)
              + A Act    mistake-notebook (log mistakes + harden recurrence >=2 into runnable checks)
```

Platform-agnostic: any platform supporting skills or custom instructions can organize work via PDCA once loaded. Functional skills work standalone; the orchestration layer is an optional coordinator.

## When to Trigger / Skip

**Trigger** (any one applies): (1) multi-step tasks or tasks producing files/code/content; (2) before delivering any list, conclusion, or verification result; (3) upon confirming a bug, tool pitfall, or platform constraint; (4) when asked about workflow or skill versions; (5) when the user says "follow the rules" / 「按规矩来」.
**Skip**: one-sentence Q&A, single-step lookups, casual chat.
**Optional add-ons**: `self-review` (personal archive review) is off by default and requires explicit user opt-in. `info-credibility` is likewise optional—when disabled, C2 uses the built-in 5-dimension rubric below. When unsure, prefer skipping so the orchestration layer never becomes a token sink.

## Minimal-Loop Quick Checklist (Must Hold Even Without Loading All Sub-Skills)

1. **Probe constraints first**: When a hard constraint is uncertain, run a minimal probe; if blocked, report the blocker immediately without expanding full plans.
2. **Check mistakes first**: Before running commands/scripts, browser automation, batch file ops, or publishing, read `MISTAKES.md` in the `mistake-notebook` package.
3. **Define verification before building**: Every Execution Spec Card must include a Level 4.5 Verification Plan (checker + assertions + verifier).
4. **Verify independently**: When the platform provides subagents, file/code deliverables default to G2 independent verification; without subagents, use G1 scripts and state the downgrade.
5. **Emit audit lines**: Full/Brief deliveries must include `🛡️ Process Audit` + `📊 Confidence Card` + `🔍 Independent Verification`; file deliverables must embed `DUXING-REVIEW` anchors.
6. **Never drop mistakes silently**: In read-only/cloud environments where disk writes fail, append a copy-pasteable mistake-entry Markdown block at the end of the reply.

## Step 0: Feasibility Triage (Run First)

- **Feasible** → proceed to Phase P.
- **Not feasible** → state clearly "I cannot do this" and explain what is missing; never bluff or fake partial execution.
- **Needs external prerequisites** → state the blocker and workaround in one sentence; wait until prerequisites are met before entering Phase P.

If any hard constraint is uncertain, run a **minimal probe** (one command or one check). If it fails, report the blocker directly without drafting detailed plans.

## P · Plan — `first-try-right`

> **Iterative confirmation serves truth, not overhead.** Each level narrows the risk of going in the wrong direction. Only compress or skip levels under the explicit Skip/Merge switches in `first-try-right`.

Four confirmation levels: **Goal → Path → Detailed Path → Execution Spec Card (including Level 4.5 Verification Plan)**. Execute only after user confirmation.

**Lock the verification plan in Phase P**: deliverable type → checker (prefer off-the-shelf) → pass/fail assertions → verifier (G1 script / G2 fresh context / G3 other model / G4 user). Confirming the spec card also confirms *how* the work will be verified—never improvise verification at delivery time.

Before finalizing the path: if the task involves CLI/scripts, browser automation, batch file processing, or platform publishing, read `MISTAKES.md` in the `mistake-notebook` package inside the `mistake-notebook` skill package and encode matched pitfalls as plan constraints.

## D · Do — Execute per Spec Card

- **Step 0 (optional, run if installed)**: If local guard scripts exist, run them before starting and halt on failure; if absent, skip and note "guards unavailable" on delivery:
  - Windows: `python %USERPROFILE%\.dsh\guards\run_guards.py`
  - macOS / Linux: `python3 ~/.dsh/guards/run_guards.py`
  Guards bind to local environments and are **not bundled** with the skill package, so their absence is normal.
- For doc-heavy directories (>30 files), build or consult `INDEX.md` before locating files.
- Do not re-ask questions during execution unless a major new branch appears (scope change, newly exposed hard constraint, or dead-end path).

## C · Check — Three Mandatory Gates

| Gate | Skill | What It Governs | Required Output |
|---|---|---|---|
| C1 Traceability | `evidence-first` | Can every claim be traced to a source? | Source (file+line / command output / screenshot) or mark "Unverified" |
| C2 Strength | `info-credibility` · Confidence Card (**use built-in 5-dim table below if uninstalled**) | How strongly can this claim be stated? (5 dims, 20 pts, fixed anchors) | `📊 Confidence Card`: A/B/C/D + deduction reasons per dimension |
| C3 Verification | `deliverable-verify` | Does the deliverable match expectations? (**Independent verifier**: G2 subagent / G1 script / G3 other model / G4 user; state any downgrade) | `🔍 Independent Verification`: PASS/FAIL + evidence + unverified items |

### C2 Built-In 5-Dimension Confidence Card (No `info-credibility` Required)

`info-credibility` is an optional enhancement; **C2 is mandatory even when it is not installed**. Fixed 5 dimensions, 0–4 points each, 20 points total:

| Dimension | 4 pts | 2 pts | 0 pts |
|---|---|---|---|
| Source | Primary (verbatim file/command output/line number) | Secondary paraphrase | Memory / impression |
| Reproducibility | Another person can reproduce step-by-step | Partially reproducible | Not reproducible |
| Cross-check | >=2 independent sources agree | Single source | No source |
| Recency | Current or explicitly scoped to timeframe | Dated, possibly stale | Undated / unknown provenance |
| Consistency | Units and definitions explicit & consistent | Needs conversion or slightly ambiguous | Unclear or contradictory |

Total score: **17–20 = A** (may assert) | **13–16 = B** (may assert with cited basis) | **8–12 = C** (must label unverified/tentative) | **0–7 = D** (do not state as conclusion).

**Two iron rules**:
- When `info-credibility` is installed, use it for C2 (plus 10-dim ICS when needed); **when not installed, use this built-in table**—never skip C2.
- If a dimension cannot be evaluated (e.g., no second source exists), **score 0 and state the reason**—never leave blank or omit silently.

**Hard criterion**: A verifier must be able to say "NO"—deliberately breaking the artifact must trigger FAIL; a check that cannot fail is no check at all. Anything that cannot be programmatically verified must be explicitly marked "Unverified", never assumed passing.

## A · Act — `mistake-notebook`

**Act is an immediate action, not an end-of-task afterthought.** As soon as a bug, tool pitfall, platform constraint, or wrong plan is confirmed during execution, **handle it on the spot**: decide whether to log an entry or harden it, mark affected items on the spec card, and continue.

- Before delivery, self-check against every spec-card acceptance criterion and fix gaps immediately.
- Before reporting, re-check the relevant `MISTAKES.md` entries (in the `mistake-notebook` package) for the current scenario (pre-action reading is the frontline; pre-report check is the safety net).
- Log confirmed bugs/pitfalls immediately (search to deduplicate first; increment recurrence count on repeat).
- **Recurrence >= 2 → harden via `mistake-notebook` Trigger 5 into an L1 guard / L2 check script / L3 template**. **Writing a note without a runnable check does NOT count as resolved.**
> **The Act workflow itself cannot be hardcoded.** Only concrete checkpoints (a file state, exit code, or structural assertion) can be hardened; the judgment chain ("spot issue → decide whether to harden → pick L1/L2/L3") must be performed live each time. Hardcoding the meta-workflow produces "guard passed while the real bug remained."

- Apply SDCA standardization: promote general rules into skill bodies/templates; keep one-off details as log entries only.

## Executable Guards (`guards`)

```
~/.dsh/guards/
    run_guards.py            Runs guards (exit code 1 = FAIL found)
    guard_manifest.json      Registry: id / why / recur / when
    guard_<name>.py          Single guard exposing check() -> (ok, detail)
```

```bash
python ~/.dsh/guards/run_guards.py            # Pre-task / pre-delivery (when=always)
python ~/.dsh/guards/run_guards.py --all      # Include pre-write guards
python ~/.dsh/guards/run_guards.py --only sync
```

**Three guard requirements**: Must be able to FAIL (tested with a real anti-example) | Error message includes the fix | Guard crashing counts as FAIL.
**Anti-rot**: A `registry` guard checks bidirectional alignment between manifest and scripts; guards that stay green with no recurrence for 6 months may be retired (archive before deleting).
See the guidance on reusable checks inside the `mistake-notebook` package (cross-skill reference: requires `mistake-notebook`).

## Runtime Enforcement: Three-Layer Design

Reading a rule is one thing; being *blocked* from breaking it is another. Separate into three layers:

| Layer | What It Is | Coverage | Failure Mode If Missing |
|---|---|---|---|
| **Instruction Layer** | Rules in this `SKILL.md` | All platforms, all models | Relies purely on compliance; easy to miss |
| **Adapter Layer** | Hook configs generated per platform by `tools/gen_hooks.py` | Hook-capable clients | Wrong event/field names **fail open silently** |
| **Guard Layer** | `tools/duxing-guard.py` (reads stdin JSON; exit 0 allow / exit 2 block) | Clients honoring non-zero blocking | Degrades to advisory warning if exit codes ignored |

**Three iron rules**:
1. **Never rely on platform-specific block fields** (`permissionDecision` / `permission` / `decision` are incompatible); always use exit 2.
2. **Platforms without hooks must be marked "Unverified"**, never "Enforced"—instruction-only is instruction-only.
3. **Config written != active**: After setup, run two anti-examples (act without spec card; deliver without verification). Both must be blocked to count as active.

**Script-First Boundary**: `SKILL.md` handles **judgment and branching** (when to trigger, how to downgrade, whether to harden). All deterministic checks (`DUXING-REVIEW` anchor presence, YAML/schema validation, anti-example tests) belong in a single runnable gatekeeper command (e.g., `python3 tools/check_delivery.py <artifact>` or repo `python3 tests/validate.py`)—never substitute prompt repetition for code checks.

## Output Format

**Three tiers**—chosen by whether the user will make decisions from or externally share this reply:

| Tier | When to Use | Format |
|---|---|---|
| **Full** | Created or modified files, code, or tables | Process Audit + Confidence Card + Independent Verification + Acceptance Self-Check |
| **Brief** | No file deliverable, but gives a conclusion (root cause, selection, fact-check, audit, risk warning) | One line: `📊 Confidence Card B 15/20 \| 🔍 Verification PASS 2 / Unverified 1 \| 🛡️ MISTAKES(N/A) New mistakes(None)` + one-line basis |
| **None** | Time lookup, definition, chat, single-step confirmation, conclusion-free tool call | No review block |

> **For file deliverables, embed the review block inside the artifact itself** (visible across platforms, independent of chat): append
> `<!-- DUXING-REVIEW:start -->` … (`📊 Confidence Card` / `🔍 Independent Verification`) … `<!-- DUXING-REVIEW:end -->` to Markdown deliverables; include the same anchors in PR/commit descriptions for code; add a `Verification & Confidence` sheet for spreadsheets.
> Checker: `python3 tools/check_delivery.py <artifact>` (missing block → exit 2).

**Process Audit, Confidence Card, and Independent Verification are mandatory**: omitting any required field in Full or Brief tier means the delivery is incomplete, not "passed". On non-hook platforms, `🛡️ Process Audit` serves as the auditable soft gate—never leave blank or fabricate.

**Confirmation Phase** (Framework Card):

```
🧭 Level N · <Goal / Path / Detail / Spec>
1. … (pre-filled proposal, item by item)
(Reply "yes" / 「对」 if good; specify any item to change)
```

**Delivery Phase · Full**:

```
✅ Result: <one-sentence conclusion>
🛡️ Process Audit: MISTAKES checked(Yes/No/N/A) | Verifier(G1 script/G2 subagent/G3 other model/G4 user/Unverified) | New mistakes(None/Logged/Appended)
📊 Confidence Card: A 17/20 (Source 3 / Repro 4 / Cross-check 2 / Recency 4 / Consistency 4; deductions: …)
🔍 Independent Verification: PASS 4 / FAIL 1 / Unverified 1
📋 Acceptance Self-Check:
- [x] Criterion 1: evidence
- [ ] Criterion 2: unmet, reason & options
⚠️ Unverified / Pending: <items without evidence>
```

**Delivery Phase · Brief**:

```
✅ Conclusion: <one sentence>
📊 Confidence Card B 15/20 | 🔍 Verification PASS 2 / Unverified 1 | 🛡️ MISTAKES(N/A) New mistakes(None) — Basis: <one line>
```

## Insufficient Information

Ask only for information strictly required to complete the task. Every question must be a true fork ("different answer → completely different approach"); handle everything else with explicit default assumptions on the spec card.

## Safety Boundaries

For sensitive data, unauthorized actions, or high-risk operations (delete / publish / payment), **stop, explain why, and wait for confirmation**.

**Multi-agent runaway limits**: <=200 chars per inter-agent message; <=10 round-trips per task; halt immediately and report on quota/billing errors.
**Subagent-first**: Split multi-step, parallelizable, or independent-verification work early (dispatch in parallel; separate reader/writer; let subagents read large files and return conclusions), then review and commit locally.

**Three Context-Economy Disciplines**: (1) Batch commands into one script; (2) Keep >30-line outputs out of chat—write to file and inspect key lines; (3) Filter/grep search outputs before quoting.

## Self-Reporting Versions

When asked for versions, read the top version line of all 8 `SKILL.md` files (`duxing-core`, `first-try-right`, `evidence-first`, `mistake-notebook`, `deliverable-verify`, `skill-router`, `self-review`, `info-credibility`) and report verbatim. Report "Unknown" for unreadable files—never fabricate. Note "Not enabled" for optional `self-review` and `info-credibility` if inactive. Update version lines only on substantive changes.

## Common Anti-Patterns

- **Over-confirming**: Issuing framework cards for one-line questions → token sink.
- **Plan without Check**: Detailed planning with no pre-delivery check → broken loop, unchecked hallucinations.
- **Log without reading / log without hardening**: Writing mistakes without consulting them, or logging the same pitfall 3+ times without writing a check.
- **Self-verifying**: "I read it over and it looks fine" is not verification.
- **Unexplained scores**: Scoring confidence without deduction reasons makes cards decorative and incomparable.
- **Soft assertions**: A verifier that always returns PASS is no verifier.
- **Orchestrator bloat**: Rewriting functional skill details inside `duxing-core`.
- **Skipping feasibility**: Drafting full plans before probing hard constraints.

## Empirical Record (Rules Grounded in Real Incidents)

| Rule | Evidence (2026-11) |
|---|---|
| Verifier must be able to FAIL | Four anti-examples (duplicate entry, tampered script, crashing guard, 0.05mm trace width)—each had to turn red |
| Harden on recurrence >=2 | Three logged pitfalls (duplicate memory, unsynced script, board edit without snapshot) kept recurring until turned into guards |
| Guards catch real drift | Stale 4-day handover card caught immediately at startup by `resume_card` guard |
| Self-review is unreliable | Handover doc passed self-review → independent check of 26 items caught 1 missing script; client passed self-review → independent review caught 3 fatal protocol bugs |
| Confidence card is necessary | Identical findings drifted between "reliable" and "rough" until fixed rubric anchors made scores comparable |
| Small models hallucinate fluently | On 8 silk-manuscript variant questions, 2 right and 4 wrong—with wrong answers phrased even more fluently |
