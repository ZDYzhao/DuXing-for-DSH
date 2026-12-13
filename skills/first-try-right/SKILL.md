---
name: first-try-right
description: "First-Try-Right (v2.3) — confirm before acting, framework before details, to prevent rework. Triggers: (1) multi-step tasks; (2) any task creating/modifying files, code, configs, or content—issue a Level 1 Framework Card and wait for confirmation before writing; (3) user says 'align first', 'confirm before doing', '先确认再做', '一遍成', or '别返工'. Skips one-sentence Q&A and single-step lookups."
---
# first-try-right · First-Try-Right · Full Edition

> Version: v2.3 @ 2026-12-10 (Added explicit Merge Switch: allows single sectioned card for Levels 1–4 when user requests multi-dimension alignment, while keeping Level 4.5 Verification Plan mandatory; aligned Level 4.5 verifiers with G2 default policy)
> PDCA Phase: P (Plan). Converts "what the user wants" into a "verifiable Execution Spec Card".

## Core Workflow (Fixed Order, No Arbitrary Skipping)

### Level 1 · Align on Goal

Confirm what the user wants, who it is for, and what outcome counts as success in one clear sentence. Use **5W2H** when goals are vague:

| Dimension | Question | If Unclear |
|---|---|---|
| What | What deliverable (file / code / conclusion / list)? | Offer options to pick from |
| Why | Purpose / context of use? | Must ask if it changes trade-offs |
| Who | Target audience / user? | Sets depth and tone |
| When | Deadline / hard cutoff? | Sets scope cuts |
| Where | Target platform / directory / environment? | Sets format and paths |
| How | What counts as done (acceptance form)? | Put into Level 4 criteria |
| How much | Scale & constraints (length / duration / budget / quota)? | Put into spec constraints |

Unanswered items are fork points—**present options for gaps instead of guessing silently**.

### Level 2 · Align on Path

Define high-level steps, sequence, dependencies, and what must not happen prematurely.

- **Skill Routing (paired with `skill-router`, mandatory)**: Silently check the skill index for each subtask and mark execution mode: (a) enabled → use directly; (b) disabled → list on the Path Card so the user can enable it; (c) none in library → note option to build one or use general capability. **Never discover missing tools mid-execution.**
- **Probe Hard Constraints First**: If a hard constraint could make the whole task infeasible (missing drive/path, insufficient permissions, missing dependency, quota limit), run a **minimal probe** (one command) first. If it fails, report the blocker + workaround in one sentence—**do not expand directory trees, scripts, or checklists**. Proceed to detail only after the probe passes.

### Level 3 · Detail the Path

Specify deliverable, format, and scale (length/duration/size) for each step.

- **Check Existing Wheels First (Mandatory)**: Search for mature open-source libraries or existing services before building from scratch; evaluate maturity and trade-offs per `references/architect.md`.
- **High uncertainty in idea/plan**: Ask focused follow-up rounds per `references/grill.md` until key unknowns surface.
- **Technical selection**: Compare 2–3 options per `references/architect.md`, recommend one, and state both benefits and trade-offs.

### Level 4 · Execution Spec Card

List explicit default assumptions and acceptance criteria for user sign-off. **Every acceptance criterion must be objectively testable** (numbers, formats, behaviors, reproducible checks).

- Good: "Exported `.pptx` opens cleanly in PowerPoint", "Table totals match source sheet", "Word count 2,000 ±10%", "Script exits 0 in a clean environment".
- Bad: "Make it look nicer", "Keep it polished", "Run faster"—untestable wording is forbidden.

### Level 4.5 · Verification Plan (Mandatory, Confirmed With Spec Card)

**Acceptance criteria alone are not enough—you must also lock *what* checks them and *who* runs the check.** Different deliverables need different checkers; improvising verification right before delivery usually degrades into "I reread it myself" (no verification).

Include this table in the Spec Card (**confirmed alongside acceptance criteria**):

| Deliverable Type | Preferred Checker (Existing First) | Sample Assertion | Verifier |
|---|---|---|---|
| Docs (`.docx` / `.pdf`) | `python-docx` / `pdfplumber` read-back | Section count, word count, table dims, key values | G1 Script + G2 Subagent |
| Tables (`.xlsx` / `.csv`) | `openpyxl` / `pandas` recompute | Matching totals, consistent units, null count | G1 Script + G2 Subagent |
| Web / UI | Playwright (headless) | Elements present, text matches, 0 console errors, screenshot | G1 Script + G2 Subagent |
| Code / Scripts | `pytest` / direct run | Tests pass, exit 0, anti-example fails | G1 Script + G2 Subagent |
| Images / Layout | Pillow / OpenCV | Size, blank ratio, clipping, text bounds | G1 Script + G2 Subagent |
| Markdown / Text | Parser + regex | Heading levels, item counts, valid links | G1 Script + G2 Subagent |
| Conclusions / Reports | Checklist audit (G4) or independent executor (G2) | Every claim cites a source | G2 / G4 |
| Non-automatable items | Mark "Unverified" + manual check steps | — | User |

**Three iron rules**:
1. **Verification belongs to Phase P, not Phase C**: confirming the spec card simultaneously approves how it will be verified.
2. **Prefer existing checkers**: check open-source, stdlib, and platform `--help` first; build custom only after confirming none exist, and document what was ruled out (anti-example: spending a day coding an A* router when the EDA tool already exposes `importAutoRouteSesFile()`).
3. **Verification plans can be rejected**: if the user says "that doesn't count as verified", upgrade the checker or assertion—never weaken the bar.

> On platforms with subagent/multi-session capability, file/code deliverables default to **G2 Subagent** (layered with G1 Script). If the platform has no subagent capability, note the downgrade to G1 Script or G4 User **right here in Level 4.5**, not at delivery time.

### Level 5 · Execute

Once execution starts, do not stop to ask again unless a major new branch arises (scope change, exposed hard constraint, or blocked path).

## Card Format

Levels 1–4.5 are confirmation only—**output the card, do not execute yet**:

```
🧭 Level N · <Goal / Path / Detail / Spec>
1. … (pre-filled proposal, item by item)
(Reply "yes" / 「对」 if good; specify any item to change)
```

## Skip & Merge Switches (Only Legal Ways to Compress Levels)

When requirements are ambiguous, default to strict level-by-level confirmation (1→2→3→4+4.5); **never compress or skip levels on your own**. Only two exceptions are legal:

- **Skip Switch**: User **explicitly** says "just do it / no need to confirm / 别问了直接做" → skip Levels 1–4.5, execute directly, and note "Skipped confirmation per your request" on delivery.
- **Merge Switch**: User **explicitly asks to align multiple dimensions at once** (e.g., supplies goal + path + boundaries upfront, or asks for "one card covering plan and acceptance together") → combine Levels 1–4 into **one sectioned card**, while keeping **Level 4.5 Verification Plan mandatory and never omitted**.
- In all other cases, confirm level by level. Skipping or merging affects only *how many confirmation turns* are used—**never** omits Level 4.5 verification details on delivery.

## Rules

1. Pre-fill every level with a concrete proposal; never make the user answer from a blank slate.
2. Give 2–3 options at fork points and mark your recommendation so the user chooses rather than invents.
3. Ask only true fork questions ("different answer → different plan"); document everything else as default assumptions.
4. Check external limits (tool caps, quotas, specs) during Level 2 and design within them.
5. Present skill routing as one line inside the Path Card (e.g., "Skills: pptx + xlsx; xxx disabled—please enable"), never as a separate turn.
6. If the user rejects a card, check whether an *earlier* level was wrong—if so, step back rather than polishing a broken frame.
7. If the user says "just do it" / 「别问了直接做」, skip all confirmation levels for this task.
8. Keep turns tight: group related fork questions into one card instead of splitting 5W2H across seven turns.

## When Not to Trigger

Skip one-sentence Q&A and casual chat. When uncertain, prefer skipping so confirmation never becomes a token sink.

## Pre-Delivery Self-Check

Check every acceptance criterion before delivering and fix any gap yourself; never shift debugging onto the user. For unresolvable deviations, explain the cause and offer options.

## Project Memory

For project-scale tasks, maintain **project memory files** (bundled templates: `templates/project/project-info.md`, `templates/project/INDEX.md`):

- **`project-info.md`**: Project rules + "Current Handover" section + decision log. Update the handover section at task end (progress / just finished / next step / pitfalls) so fresh sessions resume instantly.
- **Size ceiling**: Full file <= 25 KB; "Current Handover" <= 4 KB; archive older entries into `archive/`.
- **Index**: Directories with >30 documents must maintain `INDEX.md` (exempt temp/cache/backup/drafts).
- Record general lessons from one-off tasks in `docs/decisions-<topic>.md`, not raw logs.

## Anti-Patterns (Observed in Practice)

- **Planning past unverified hard constraints**: Drafting full directory trees when drive `D:` does not even exist—stop at one-line blocker report.
- **Polishing a wrong frame**: Iterating on Level 2 path details when the user actually rejected the Level 1 goal—step back first.
- **Untestable acceptance criteria**: "Looks good" or "easy to use" cannot be checked off and cause disputes at delivery.
- **Confirmation addiction**: Issuing cards for tiny sub-steps—confirm only true forks, then execute cleanly.
