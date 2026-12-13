---
name: mistake-notebook
description: "[Mandatory] Mistake Notebook (v7.2): read references/MISTAKES.md before running commands/scripts, browser automation, batch file ops, or publishing—and while planning—then re-check before reporting. Log confirmed pitfalls immediately (or append copy-pasteable entries when read-only) and verified practices as experience. Recurrence >=2 must be hardened into runnable checks; a note alone is not a fix. '按规矩来' makes the pre-check mandatory."
---
# mistake-notebook · Mistake Notebook · Full Edition

> Version: v7.2 @ 2026-12-10 (Promoted mandatory read-only/cloud fallback to Logging Workflow; forbids silent skipping)
> PDCA Phase: A (Act). Ensures each pitfall is hit only once and proven practices accumulate.

Record mistakes so you check them before the next run; record wins so you repeat them reliably. Distills **confirmed execution problems and verified effective practices** into a reusable knowledge base for continuous improvement.

## Five Trigger Moments

### Trigger 1: Log a Mistake (Immediately Upon Confirmation)

Log only when **all three** conditions hold:

1. **Specific problem**: A concrete execution error, not a vague impression.
2. **Confirmed**: Backed by raw error output, reproducible steps, or verified user correction (at least one).
3. **Likely to recur**: Applicable to future similar tasks (skip one-off transient glitches).

Do not log: play-by-play diaries, guesses, or unverified hypotheses.

### Trigger 2: Log an Experience (After Verified Success)

When a technique, tool trick, or workflow is empirically verified and worth reusing, log it using the same template with **Type** set to `Experience`. Same bar as mistakes: specific, verified, reusable—never log lucky one-offs.

### Trigger 3: Consult Before Acting (Mandatory, Cannot Skip)

Before running any CLI/script (`uv`, `python`, `git`, `ffmpeg`, `npm`, `pip`, etc.), browser automation, batch file processing, or platform publishing, **search `references/MISTAKES.md` first** for relevant entries and avoid matched pitfalls. **Also consult before planning such tasks** and write matched pitfalls into the plan as constraints—consulting after the plan is locked bakes pitfalls into the plan (2026-10-17 incident: pure planning queries skipped consultation).

How to consult: Load this skill via the platform's skill loader and read `references/MISTAKES.md`; if a workspace-root `MISTAKES.md` exists, read it directly (cost: one file read).

Never skip because the user did not mention it or the task feels urgent—"small task / in a hurry / I already know a few pitfalls" are documented rationalizations and are invalid (2026-10-17 v4 behavioral test).

**Override phrase**: When the user says "follow the rules" / 「按规矩来」, consulting `references/MISTAKES.md` becomes mandatory before **any** task regardless of category.

### Trigger 5: Harden (Mandatory When Recurrence >= 2, Cannot Skip)

**Logging is not resolution.** The second time the same pitfall occurs, convert it from a text reminder into a **runnable check**, or it will happen a third time.

| Level | Form | When to Use | Command / Location |
|---|---|---|---|
| **L1 Guard** | `guard_*.py` + manifest; auto-run, blocks on FAIL | Checkable from file/env state & recurrence >=2 | `~/.dsh/guards/` |
| **L2 Check Script** | Standalone `check_*.py` with documented trigger | Requires running code, slower, or has side effects | Project `scripts/` |
| **L3 Template / Snippet** | Fixed wording, required fields, checklists | Behavioral habit ("remember to ask/state X") | Skill `templates/` |

**Selection rule**: State-checkable → L1; must execute to know → L2; purely phrasing/habit → L3 (and **do not pretend L3 is foolproof**—behavioral errors respond better to external checks than templates).

**Five mandatory steps**: (1) Identify recurrence → (2) Write check (`check() -> (ok, detail)`, with fix instructions in `detail`) → (3) **Verify it FAILS on a real anti-example** → (4) Register in `guard_manifest.json` (`id / why / recur / when`) → (5) Hook into run point (pre-task / pre-delivery / pre-write).

**Three iron rules**: Must be able to FAIL (anti-example verified) | Error includes fix | Guard crash counts as FAIL.
**Anti-rot**: `registry` guard verifies manifest ↔ script alignment; guards green for 6 months with zero recurrence may be retired (archive before deleting).

See `references/hardening-reusable-checks.md` for details and minimal skeletons.

### Trigger 4: Pre-Report Self-Check (Mandatory Safety Net Before Delivery)

Before reporting results to the user, quickly re-check `references/MISTAKES.md` entries for the current scenario: did this run hit any known pitfall? If so, fix it before reporting. **Pre-action consultation is the frontline; pre-report self-check is the safety net—neither may be skipped.**

## High-Frequency Pitfalls Quick Reference

Even before reading the full `references/MISTAKES.md`, hold these six lines:

1. **Never insert `python` after `uv run`**: Pass the script directly (`uv run script.py`); `uv run python script.py` disables PEP 723 inline dependency headers and breaks imports.
2. **PowerShell 5.1 syntax only**: No `&&`, `||`, ternary operators, or PS7-only flags; set `$ErrorActionPreference='Stop'`.
3. **Scope every "not found / does not exist" claim**: Tool defaults != everywhere; state "not found within `<scope>`"—"does not exist" and "I didn't find it" are different claims.
4. **Reload after editing skill files**: Some platforms snapshot skills at startup; verify edits by reading disk directly or testing in a fresh session, not via cached list APIs.
5. **Use `.NET ZipFile` for zip overwrite on Windows**: PS5.1 `Compress-Archive -Force` can silently delete existing Chinese-path zips without creating the new one; verify entry count and key files immediately.
6. **Windows UTF-8 console output**: Set `PYTHONIOENCODING=utf-8` before running Python to avoid garbled non-ASCII output.

Invalid skip excuses blacklist: "small task", "in a hurry", "I already know some pitfalls", "don't know where the file is".

## Logging Workflow

1. **Deduplicate**: Search all of `references/MISTAKES.md` first. Do not duplicate existing entries; amend incomplete ones instead.
2. **Increment count**: On recurrence (mistake) or reuse (experience), increment the existing entry's `Recurrence / Reuse` count by +1 rather than adding a duplicate. High-count entries are prioritized for promotion into rules.
3. **Insertion position**: Insert new entries **right after the Category Index, at the top of the entries section** (newest first), and register keywords in the Category Index.
4. **Local receipt**: After writing to local disk, tell the user "Logged to mistake notebook" with a one-sentence summary.
5. **Read-Only / Cloud Environment Fallback (Mandatory, No Silent Skipping)**: If the runtime skill directory is read-only, inside a cloud sandbox, or cannot write directly to `references/MISTAKES.md`, **never skip logging**. You MUST append a copy-pasteable Markdown block in the standard Entry Template at the end of your reply for the user to merge, and mark `New mistakes(Appended)` in `🛡️ Process Audit` (never claim "Logged to mistake notebook").

## Entry Template

```markdown
### YYYY-MM-DD · One-sentence title
- **Type**: Mistake / Experience
- **Scenario**: What operation was being performed
- **Issue / Practice**: What went wrong (Mistake) or worked well (Experience)
- **Correct Approach**: What to do next time (must be verified)
- **Recurrence / Reuse**: 1 (increment +1 on each repeat)
- **Evidence**: Raw error / reproduction steps / verified run
```

Keep each entry <= 7 lines. Focus on *what to do next time* rather than how bad the failure was. The `Correct Approach` field itself must be verified—unverified "fixes" bake false root causes into the notebook (2026-10-17 false-root-cause incident).

## Division of Responsibilities

- **`evidence-first`**: Handles conclusion errors (hallucinations, unsupported assertions, unverified citations). If an incident spans both (e.g., incomplete search scope), cross-reference both.
- **`first-try-right`**: Handles upstream process prevention (confirm framework before acting). `mistake-notebook` handles downstream institutional memory.
- **Long-term memory**: Scarce capacity (~4,000-char ceiling). Confirmed bugs belong in `references/MISTAKES.md` (file storage, zero quota cost); reserve long-term memory for cross-project user preferences.

## File Layout

- `references/MISTAKES.md`: Single authoritative copy; keep repo copy and runtime skill copy in sync.
- Primary repo path: `duxing-repo/skills/mistake-notebook/references/`. When the runtime skill directory is read-only, follow Workflow Step 5 and output copy-pasteable entries for the user to merge.
- **Index & Archive**: Maintain a top Category Index by topic; mark obsolete entries `Obsolete · YYYY-MM-DD` and move to `references/archive/` to keep the active file under 200 lines.

## Maintenance Rules (5S Loop)

- **Sort**: Deduplicate before writing; amend rather than duplicate.
- **Set in order**: Use the 6-field template consistently, newest first (below Category Index).
- **Shine**: Review periodically; mark fixed entries `Obsolete · YYYY-MM-DD` instead of deleting so regression history remains traceable.
- **Standardize**: Promote entries with Recurrence/Reuse >= 3 into general rules inside `SKILL.md` ("entry → rule" evolution).
- **Sustain**: Pre-action consult + pre-report self-check are dual non-optional habits; "follow the rules" / 「按规矩来」 triggers pre-action consult for every task.
