---
name: deliverable-verify
description: "Verification (v1.1) — have a checker or an independent executor (subagent / fresh session / other model / user; script fallback when no subagent exists) inspect deliverables: convert expectations into decidable assertions, verify each item, and output PASS/FAIL + evidence + unverified items. Hard criterion: a verifier must be able to say 'NO'; 'I read it over myself' is not verification."
---
# deliverable-verify (Verification)

> Version: v1.1 @ 2026-12-10 (Elevated G2 independent subagent verification to default mandatory for file/code deliverables on subagent-capable platforms; forbids silent downgrade)
> Role: **Final gate before delivery**. Does not decide *what* to build—only verifies whether *what was built* matches expectations.
> Details: `references/verification-checklist-and-checkers.md`

## Why This Exists

Green tests, smooth prose, and clean-looking pages are **producer confidence**, not **delivery verification**.
Empirical record (local, 2026-11):

| Scenario | Self-Check | Independent Verification Result |
|---|---|---|
| Handover doc (26 paths & values) | Read through, looked complete | Caught 1 missing script |
| Protocol client | Believed "it runs" | Caught 3 fatal connection bugs (missing `notifications/initialized`, dropped `Mcp-Session-Id`, swallowed 401) |
| Note proofread | Numbers looked consistent | Small model caught "10 questions" where 2+2+4=8—author arithmetic error |

**Conclusion: Verification must be done by another executor or a program. Reading your own output equals not checking it.**

## Prefer Off-the-Shelf Checkers (Don't Reinvent the Wheel)

**Before writing a custom checker, search in order: (1) stdlib/built-ins; (2) open-source libraries (PyPI/GitHub/Maven); (3) platform tools (check `--help`).**
Write a custom checker only after confirming none fit, and state what you checked and why you rejected it.

| Deliverable | Preferred Existing Tool | Purpose |
|---|---|---|
| `.docx` | `python-docx` | Read paragraphs/tables/styles; verify sections & word counts |
| `.pdf` | `pdfplumber` / `PyMuPDF (fitz)` | Extract text/coordinates, page count, tables |
| `.xlsx` / `.csv` | `openpyxl` / `pandas` | Recompute totals, check nulls, reconcile against source |
| `.pptx` | `python-pptx` | Slide count, text boxes, speaker notes |
| Web / UI | **Playwright** (headless Chromium) | Open → screenshot → check console errors → assert selectors |
| Images | `Pillow` (basic) / `OpenCV` (structural) | Dimensions, blank ratio, clipping, contrast |
| Code | `pytest` / `unittest` / direct run | Test cases, exit codes, anti-example must fail |
| JSON / YAML | Stdlib `json` / `PyYAML` | Schema validation, required keys |
| Markdown | `markdown-it-py` / `mistune` / regex | Heading hierarchy, item counts, links |
| Gerber / PCB | `gerbonara` (locally verified) | Layer count, trace width, clearance, drills |
| 3D / STEP | `trimesh` / `cadquery` (optional) | Dimensions, interference, face count |
| Audio / Video | `ffmpeg` / `ffprobe` | Duration, frame count, loudness, black frames |

**Two rules**:
- If a library only returns True/False without diagnostics, wrap it to report *which* assertion failed.
- **Every referenced checker must be reproducible**: state dependencies and the minimal rerun command in the delivery.

## Four-Step Workflow (Skip Any Step = Not Verified)

1. **Write an Acceptance Checklist**: Convert expectations into **decidable yes/no assertions**, one per line.
   - Bad: "Report looks professional" (undecidable).
   - Good: "Report has 5 sections with exact required titles; every claim cites a source; total word count >= 800."
2. **Select Checkers**: Use programs for every deterministic check; use a second pair of eyes (subagent / other model / user) for semantics and cross-consistency.
3. **Run**: Preserve raw outputs (screenshots, stdout, parser results) as evidence.
4. **Report Verdict**: `PASS` / `FAIL` + evidence per assertion + mark uncheckable items `Unverified (reason)`.

## Choosing Checkers by Deliverable Type

| Deliverable | Checker | Minimal Practice |
|---|---|---|
| Web / UI | Headless browser | Open → screenshot → inspect console errors → assert DOM elements & text |
| Docs (`.docx`/`.pdf`/`.md`) | Independent parser read-back | Parse headings/tables/counts and diff against checklist |
| Tables / Data | Recomputation | Verify totals, units, nulls, extremes against raw data |
| Code / Scripts | Tests + anti-example | Normal tests + **deliberately broken case that MUST fail**; check exit code |
| Images / Layout | Pixel inspection | Blank ratio, clipping, contrast, text overflow |
| Conclusions / Reports | Source traceability | Every claim maps to a source; unsourced items marked "Unverified" |

## Independent Verifiers: Five Levels & Platform-Agnostic Fallback

**Core principle: The verifier must NOT share the same execution context as the producer.** It is not merely "running a script", it is having a separate executor inspect the artifact. Because platform capabilities vary, use the highest available tier and **explicitly report any downgrade**:

| Level | Verifier | How | What It Catches | Blind Spots |
|---|---|---|---|---|
| **G1 Script** | Check script | Encode assertions in code (counts/hashes/exit codes/pixels) | Deterministic hard facts; infinitely repeatable | Semantics, tone, intent |
| **G2 Fresh Context** | Subagent / fresh session / isolated call | **Pass ONLY the artifact + checklist, never your reasoning** | Contradictions, omissions, mismatched numbers | Shared model-family blind spots |
| **G3 Other Model** | Different model / platform | Send artifact + checklist to another model | Single-model biases | Systematic domain gaps |
| **G4 User** | Human review | Provide a **decidable checklist** for box-ticking | Whether true intent was met | High cost, not batchable |
| **G0 Self-Reread** | Re-reading own output | — | **Virtually nothing** | Everything |

**G0 is not verification**: Your context already holds "I just wrote this, so it's probably right." Rereading only reinforces confirmation bias.

### Platform Fallback Rules (Default to G2 When Available; Downgrade Only When Necessary)

- Platform **has** subagent / multi-session capability, and the task produces files, code, or structured deliverables → **G2 is the default mandatory check** (may be combined with G1 scripts; never silently skip G2 by claiming "unit tests passed" or "I checked it"). Spawn an independent executor and pass **ONLY the artifact + acceptance checklist**—never pass your reasoning (doing so degrades G2 into G0).
- Platform **lacks** subagents, or user explicitly asks to save time / quota restricts subagents → fall back in order: **G1 script** (preferred, works anywhere) → **G3 other model** → **G4 user**, and **state the downgrade level and reason in both the verification report and `🛡️ Process Audit`**. If none are possible, write `Unverified (reason: no independent verifier on this platform)`.
- Single-session, single-model, cannot bother user → still do two low-cost checks:
  1. **Cold read**: Read ONLY the artifact against the checklist without consulting your generation trace (mark explicitly as `Self-read (G0.5)`, never as verified).
  2. **Script fallback**: Automate every code-checkable assertion (counts, totals, structure)—this achieves full G1 regardless of platform.
- **Never disguise a downgrade as a full pass**: Always state *which level* verified *which items*; claiming "verified" without naming the verifier counts as fabrication.

### One-Line Criterion

**"I looked at it" is not verification; "a separate executor checked it against the checklist and returned item-by-item verdicts" is.**

## Anti-Example Testing (Mandatory for Every New Checker)

For every newly written checker:
1. Run on the **valid artifact** → must `PASS`.
2. Deliberately break the artifact (delete a section, corrupt a number, shrink an image) → rerun → **must `FAIL`**.
3. Restore → must `PASS`.

If Step 2 does not fail, report "checker invalid"—**never treat it as passing**.

## Output Format (Fixed)

```
🔍 Independent Verification
- [PASS] Five section titles match spec verbatim (parser found 5 H1s)
- [PASS] Every claim cites a source (sampled 12/12 with line numbers)
- [FAIL] Total word count 612 < 800 → expand Section 3
- [Unverified] Image sharpness (no local checker; requires human eye)
Verdict: FAIL (1 FAIL item)
```

## Iron Rules

1. **Self-checking is not verification**—"I reviewed it and it's fine" is self-certification.
2. **Checking only easy items = fabrication**—mark hard-to-check items `Unverified`, never `Confirmed`.
3. **Never relax criteria on the fly**—when a check fails, fix the artifact, not the bar.
4. **A surfaced FAIL is worth more than a fake PASS**—reported failures are assets; hidden failures are debt.
5. **A verifier must be able to say NO**—a checker with no failing anti-example is a placebo.
6. **No silent downgrade when subagents exist**—skipping G2 on file/code deliverables on a subagent-capable platform without stating a valid downgrade reason counts as missed verification.

## Division of Responsibilities

- **`duxing-core`**: Invokes this skill in Phase C—it orchestrates, this skill verifies.
- **`evidence-first`**: Checks whether claims trace to sources; this skill checks whether the artifact meets delivery expectations.
- **`info-credibility`**: Scores how trustworthy information is; this skill checks whether the deliverable is complete and correct.
- **`mistake-notebook`**: Repeated verification failures get hardened into guards (automate what keeps failing).

## Propose a Verification Plan First for Heavy Checks

Verification itself can be expensive (full assertions, multiple anti-examples, cross-environment reruns). **When depth is a real trade-off, offer a plan card first:**

```
🧪 Verification Plan
A Minimal: structure present + key numbers right (minutes)
B Standard: full assertions + 1 anti-example test (must fail when broken)
C Strict: B + second environment / independent executor pass
Recommendation: <A/B/C>, Reason: <where this deliverable will be used>
```

Running B/C without asking wastes user time; running A while claiming "fully verified" misleads the user.
