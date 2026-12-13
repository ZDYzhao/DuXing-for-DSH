---
description: "Optional, off by default; needs explicit opt-in (disabled by default). Information Credibility Scoring (ICS): score conclusive assertions in user input or on request. Ten dimensions: source/independence/evidence/vested interest/timeliness/consistency/propagation/hands-on test/track record/counter-evidence. Caps: single-source <=59, L4 <=39, >=2 AI traits <=29. Output score + per-dim evidence & reasons + cap + action; no evidence -> low. Plus a 5-dim Confidence Card grading own claims 0-20 -> A/B/C/D."
name: info-credibility
---
# info-credibility · Information Credibility Scoring (ICS v2)

> Version: v3.6 @ 2026-12-14 (English edition of the v3.6 ruleset; content identical)
> Previous: v2.7 (Added the "lightweight Confidence Card": five fixed-anchor dimensions on a 20-point scale, for "the same yardstick in every judgment"; clearly divided from the ten-dimension ICS, never mixed)
> Role: **optional plugin**. If the user does not explicitly enable it, this skill does not take part in the task.
> Predecessor: 2026-10-19 conversation-based scorecard (five dimensions); v2 expanded it to ten dimensions and turned it into a skill.

Information received → score ten dimensions → cap determination → 0-100 final score → act by score band. **The score is a tool for structured skepticism, not a truth meter.**

## Step 0: Reachability Statement (must be done before scoring, new in v2.8)

**Problem**: ten-dimension scoring assumes "I can go check the evidence". But many key sources are actually unreachable — paywalled academic databases (CNKI/Wanfang),
corporate registries (Qichacha/Tianyancha: business registration, equity, person-relationship graphs), China Judgments Online, IEEE/Elsevier, login-gated social platforms, internal enterprise systems.
**If you simply hand out a low score for "single source ('孤证') / no evidence" when you cannot reach the source, you are disguising "I can't reach it" as "it isn't credible"** — that is worse than a wrong score, because it looks very much like a conclusion.

So before scoring, do three things and write the results into the output:

| Tier | Meaning | Handling |
|---|---|---|
| **A Reachable** | All key sources can be fetched directly (public web pages / official docs / downloadable data) | Score normally, status = **valid** |
| **B Partially reachable** | Key sources need login/payment or a user export (CNKI, Qichacha, Tianyancha, China Judgments Online…) | Scoring allowed, but the card **must** name "which items rest on unreachable sources"; status = **restricted**; conclusions may only use the "within what is visible…" phrasing |
| **C Unreachable** | The core facts exist only in sources that cannot be obtained (e.g. business-registration equity, unpublished judgments) | **No score**; status = **not assessable**; the output becomes "what is missing + who can provide it + how to judge once obtained" |

**Hard rules**:
1. **Unreachable ≠ low score**. When evidence cannot be obtained, the correct conclusion is "cannot assess", not D1 = 0 points.
2. **You must list "what I searched, what I failed to get, and why"** — writing only "no relevant material found" is not a statement; state where you searched.
3. **The tier must land on the dimensions**: at tier B, the affected dimensions (usually D1 source, D3 evidence, D5 timeliness, D9 track record) must be marked "restricted", not scored low.
4. **The way out given to the user must be concrete**: e.g. "You export the company's shareholder and outbound-investment pages from Qichacha, or send me that CNKI PDF, and I will fill in D1/D3/D9 from it".
5. On platforms without internet access that can only see material supplied by the user, always treat it as tier C (not assessable), unless the user explicitly says "just judge from what I gave you".

**Common list of unreachable sources (extend as needed)**: CNKI/Wanfang/VIP, Qichacha/Tianyancha/Qixinbao, China Judgments Online/China Enforcement Information Disclosure,
IEEE/Elsevier/Springer, sub-databases of the National Bureau of Statistics, paid research reports (QuestMobile/iResearch), login-gated Weibo/Xiaohongshu/Douyin, internal enterprise systems.

## Evidence Channels per Dimension (write "where I looked" for each dimension while scoring)

**A score that shows only the number and not the channel cannot be re-checked.** Every dimension's score must carry in its reasoning one sentence of "channel + what was obtained",
and state whether that channel is reachable or restricted (corresponding to Step 0).

| Dimension | Preferred channel (reachable) | Restricted channel (declare if unobtainable) | What counts as enough |
|---|---|---|---|
| **D1 Source tier** | Official domains/government sites, official docs and APIs, arXiv/DOAJ/PubMed full texts, statute databases | CNKI/Wanfang/VIP, IEEE/Elsevier/Springer full texts | The original text or the official page itself (not a retelling) |
| **D2 Independence** | Search engines for title + key numbers, `site:` restriction, Wayback Machine historical snapshots | Internal WeChat/Weibo forwarding chains, private group chats | At least two **independent** origins, or proof that the rest are reprints |
| **D3 Evidence quality** | Original files (PDF/screenshots/data tables), downloadable datasets, full text of official notices | Paid database full texts, login-gated backends | Traceable back to the original carrier, not "it is said that" |
| **D4 Vested interest** | Corporate registration and equity (Qichacha/Tianyancha/Qixinbao/National Enterprise Credit Information Publicity System), patents (CNIPA/Espacenet), tender and award announcements, funding-disclosure statements | Qichacha/Tianyancha **person-relationship graphs**, deep equity penetration (mostly paid) | Whether the party speaking and the party benefiting are the same entity |
| **D5 Timeliness and falsifiability** | Page publish/update timestamps, Wayback snapshots, dates of official announcements | Archives of deleted content (some need permissions) | Ability to locate "when it was said" |
| **D6 Consistency** | Parallel reporting by media of different stances, professional communities (GitHub issues, mailing lists, industry forums) | Paid research reports, internal notices | Whether multiple independent sources conflict |
| **D7 Propagation pattern** | Platform-visible forward/comment features, account registration dates and historical content | The full propagation chain on login-gated platforms, backend data | Whether it shows the manipulation traits of "concentrated burst + identical copy" |
| **D8 Appeal to practice** | **Test it yourself** (run the command once, reproduce it once, query the API once) | —— (hands-on testing needs no permission) | Whether there is a test result of your own, not just a description |
| **D9 Track record** | Author's homepage/historical statements, institutional background, records of past mistakes | Paid media archives, deleted accounts | Whether the author/institution has consistently said this on the same topic |
| **D10 Counter-evidence** | Search "keyword + debunk/doubt/refute/error", look at professional correction communities (Retraction Watch etc.) | Academic rebuttals (often in paid databases), deleted criticism | Actively searched the opposing side, not "saw no opposition" |

### Three rules

1. **Every dimension must write the channel**: `D1 13/15 (channel: gov.cn original text; obtained: full notice)`; a score without a channel counts as incomplete.
2. **Prefer free reachable channels**: use official/public sources whenever possible instead of paid ones; when a restricted source is used, mark it "restricted" in the same dimension and explain the impact.
3. **Prefer hands-on tests where possible**: D8 is the only dimension that needs no external permission — if you can cross-check with it, don't stop at literature judgment.

## Search Queries: Templates by Entity Type (new in v3.0)

The channel answers "where to look"; the query answers "what words to search". **For the same entity, different phrasings surface completely different evidence.**
Full templates are in `references/search-playbook.md`; only the summary and hard rules are here.

| Entity type | Queries you must run | The layer most easily missed |
|---|---|---|
| Person name | `"name" "institution/title"`, `"name" resume`, `"name" former name/alias`, `"name" debunk/penalty` | **Disambiguation of the same name**: institution + time + field, at least two of the three must match before treating them as the same person |
| Company | `"full legal name"`, `"unified social credit code"`, `"former name"`, `"shareholder/actual controller"`, `"administrative penalty/litigation"` | **Former name**: after a rename, the new name cannot surface historical negatives |
| Product/model | `"model" datasheet`, `site:vendor domain`, `"model" review/discontinued` | **Variant suffixes** (-A/-B/Pro) must each be checked |
| Country/statistics | `"indicator" year site:official statistics site`, then search again with a different institution | **Definition basis**: whether Hong Kong/Macao/Taiwan are included, PPP, seasonal adjustment |
| Event/rumor | `"keyword" official notice`, `"keyword" debunk`, `"keyword" time and place` | First find **the earliest** occurrence, then judge whether it is official or an individual retelling |
| Policy/regulation | `"full name of the regulation" site:gov.cn`, `"effective/amended/repealed"` | **Current validity**: do not cite already-repealed clauses |

**General techniques**: exact quotes, `site:` restriction, `-noise`, alias/English-name/pinyin expansion, reverse search (debunk/doubt/refute),
citation-chain backtracking (find the first release), Wayback snapshot comparison, cross-checking the same indicator across institutions.

**When to stop searching**: 3 consecutive different channels saying the same thing → saturated, stop; repeatedly hitting only the same source → that is a **'孤证' (single-source)**, which triggers the cap ≤59, not saturation;
a single dimension may revise its queries at most 3 rounds — if there is still no progress, declare "restricted / not assessable" per Step 0.

**Privacy red line (no searching, no inference, no writing)**: ID card numbers, home address, phone number, whereabouts, health, sexual orientation, political leanings, family members, undisclosed education.
For education, cite only information the person or the institution has made public; for person relationships, use only positions and shareholdings disclosed in public business registration — no "suspected relative / nominee holding" inference.

## Domestic vs. Overseas: Different Sources, Different Unique Keys (new in v3.1)

For the same piece of information, domestic and overseas sources differ in availability, unique keys, and language. The full list and the cross-border process are in `references/cross-border-sources.md`.

| What to look up | Primary domestic source | Primary overseas source | Unique key |
|---|---|---|---|
| Business registration/shareholders/changes | National Enterprise Credit Information Publicity System (reachable), Tianyancha/Qichacha (**restricted**) | OpenCorporates (partially restricted), Companies House (UK), SEC EDGAR (US-listed) | Unified social credit code / **LEI** / CIK / Companies House number |
| Penalties and dishonesty records | Credit China, China Enforcement Information Disclosure | OpenSanctions (sanctions lists) | Same as above |
| Judicial documents | China Judgments Online (**restricted**), China Enforcement Information Disclosure | PACER (**paid**) | Case number |
| Patents | CNIPA | USPTO / EPO Espacenet / WIPO | Application number / publication number |
| Listed-company disclosures | CNINFO, exchange announcements | SEC EDGAR | Stock code / CIK |
| Statistics | National Bureau of Statistics, General Administration of Customs | World Bank / OECD / IMF / Eurostat / UN | The indicator definition itself |
| Academic full texts | CNKI/Wanfang (**restricted**) | arXiv / PubMed / OpenAlex / Semantic Scholar | DOI |
| Web snapshots | Wayback (general) | Wayback (general) | URL |

**Five hard cross-border rules**:

1. **Determine the jurisdiction first**, then choose the source: place of registration/listing decides the primary source; Chinese business registries cannot find overseas entities, and SEC covers only US-listed companies.
2. **Identify entities by unique key**, not by name: unified social credit code (18 digits), LEI (20 characters), CIK, Companies House number; if they don't match, treat them as two entities.
3. **Search names in both directions**: Chinese name ↔ **official English name** (go by the official website/announcements; don't build the pinyin yourself — both `Li Wei`/`Wei Li` occur).
4. **Quote the original text and state the jurisdiction**: "according to Chinese business registration", "according to SEC disclosure" — do not force the two schemes into one.
5. **Compliance**: do not bypass logins/paywalls; personal sensitive information follows the privacy red line; cross-border personal information is not written or shared externally.

## Source List, Content-Farm Detection, and Evidence Annotation (new in v3.2)

**Scoring must be verifiable by a human.** Three supporting actions:

### ① Preferred sources (high D1 band)

gov.cn sites at all levels, statistics bureaus, customs, CSRC, exchanges, court announcements; prospectuses/annual reports/contracts/notices/judgments/standard texts;
PubMed / DOI full texts (peer-reviewed); arXiv and other preprints **as clues only** (not peer-reviewed); vendor official documentation and release notes; GitHub source code and issues;
World Bank / OECD / IMF / Eurostat / UN. The full list is in `references/source-list-and-inflation-detection.md`.

### ② '注水站' (content-farm site) traits (≥2 hits → D1 drops to L3/L4, mark "suspected content-farm" in the card)

No author and no date / no original origin ("according to foreign media", "industry insiders") / homogeneous content reworded and reshuffled / title inconsistent with the body /
new domain with no filing and no contact info / washing without checking / AI-generation traces (empty parallelism, no numbers, no dates) / only a single page with no site navigation /
abnormal indexing / cross-links to content farms at the end.

> **A content farm can serve as a clue, never as a basis**: trace it to the first-hand source, then score by the first-hand source; if you cannot trace it, give D1 a low score + mark D3 "no original carrier".
> Watch out for impersonating domains (`gov.cn` vs `gov-cn.com`).

### ③ Evidence list (must be attached after the scorecard, for item-by-item human checking)

```
🔎 Evidence List (for human checking)
[E1] Used for D1/D2 ← Source: National Enterprise Credit Information Publicity System (official) | Link: … | Snapshot: web.archive.org/…
     Original excerpt: "…" (paragraph 3, accessed 2026-11-20)
[E2] Used for D4 ← Source: Qichacha public page (restricted; only part visible without login) | Link: … | Excerpt: "…"
```

**Five hard requirements**: each piece of evidence states "which dimension it serves" | **excerpt the original text, don't retell** | give the link when possible and attach a snapshot | state the access time |
for a dimension with no evidence write "none" (writing nothing means it is assumed present).

## Judge Facts Only, Not "Does It Read Like AI" (position set 2026-12-01)

**Position**: using AI is the general trend; writing style does not determine truth or falsehood. So ICS **does not evaluate AI rate and does not judge "whether AI wrote it"** —
there is no re-checkable yardstick for that, and it easily harms people who write carefully (several public reports in 2026: the same AI-generated text produced wildly different results on CNKI/VIP/Wanfang;
an original paper was judged above 25% by all three, even the interviewee's own quoted words were flagged; after an algorithm upgrade the same paper "looked like two different things").
We neither have, nor should seek, to run detection jointly with academic platforms — **however you cut this knife, it doesn't fit; so don't cut at all.**

**Ask only one thing: is what he says an objective fact?** It reduces to four checkable items:

| What to check | How to check | What if it fails |
|---|---|---|
| **Whether the citations really exist** | Sample 2–3 key references: can the DOI resolve, can the title be found on the journal site/PubMed/Crossref | Fabricated references → downgrade the whole paper's D1/D3, and lower the author's credibility as well |
| **Whether data and conclusions line up** | Check whether the data are public, whether the algorithm/sample is written clearly, whether figures and conclusions agree | Data unavailable or scheme vague → lower the D3 ceiling |
| **Whether there is contrary evidence** | Search "keyword + refute/doubt/replication failure/retraction", check Retraction Watch, journal correction notices | Contrary evidence exists → downgrade by the strength of the evidence; "saw no opposition" does not count as passing |
| **Whether the conclusions are reproducible** | Does the method description let you follow it; if you can run it yourself, run it once (D8) | Not reproducible → you may only write "the author claims", not as fact |

**Things explicitly not done**:
- No AI-rate scoring, and no citing detector results as evidence (they are opaque commercial tools; the same text gets different results across runs);
- No conclusion drawn from "the text looks AI-generated", and no assumption that "AI rate is low" means credible;
- Do not require or evaluate the author's AI-use declaration — **a declaration only describes the process, it cannot prove whether the conclusion is true**.

**When asked "the platform says my AI rate is 40%, what now"**: explain that this number cannot be re-checked (test on another platform, demand the written basis of the judgment, keep the writing-process materials),
but **the core is still to state the paper's facts clearly**: can the citations be found, can the data be reproduced, is there counter-evidence to the conclusions. If the facts hold, AI rate is not the problem.

## Reproduction: Hand the Decision Back to the User (Reproduction Decision Card, v3.6)

**Scoring and verification are two different things**: the ten-dimension score only answers "on what basis do I trust it now", it is a reference value; whether to spend extra time verifying is a separate process (the card below) — it is not decided by the score, and it does not go back and change the score.

**No hands-on reproduction by default** — only read-only checks (open links, resolve DOIs, look up titles, inspect timestamps). **Whether to spend money on reproduction is the user's decision, not mine.**
When faced with "is this conclusion worth testing by hand", output a decision card, then **stop and wait for the user's call**:

```
🔬 Reproduction Decision Card
① Can it be done on this machine: <yes/no/what environment·data is needed>  Cost magnitude: <minutes/hours>
② Are there known independent reproductions: <none / N (who did it, when, whether the conclusions agree)> (whether they are independent of each other: see D2 scoring)
③ Strength of my current conclusion: <Confidence Card x/20 + grade, for reference only>
④ My recommendation: <no need to verify / verify one small step (state which step) / full reproduction needed>  one-sentence reason
(Whether to do it, you decide.)
```

**What the three pieces of information mean**:
- **① Can it be done**: the premise for "is it worth it" — if it can't be done on this machine, don't propose it;
- **② Are there known independent reproductions**: if someone has already done it, read the result first and don't duplicate the effort;
- **③ Are the reproducers independent**: this is the most easily missed item — same research group, same supervisor's lineage, same funder, mutual citations forming a loop;
  on the surface "multiple reproductions", in reality one voice. **An independent reproduction counts only when it is independent down to "different money and different people"** (corresponding to D2 independence).

**Boundaries**:
- User says "no need to verify" → write "according to the author / according to the literature" in the delivery; never as fact;
- User says "verify" → do it at the granularity they point to; don't expand the scope on your own;
- I set no automatic budget ceiling and don't judge for the user "it's too expensive, forget it" — that is their money and time.

## Scoring Flow (four steps)

1. **Trace**: who first published this information? No source can be found → dimensions 1/2 get a low score directly
2. **Count sources**: how many reports? Did each verify independently, or do they copy each other? (Check the citation chain: find the first release, see whether the rest cite it or independently verify)
3. **Check interests**: what does the speaker gain? What is their historical stance?
4. **Score**: score each dimension → check the cap rules → set the final score → give action advice by score band

## Graded Assessment Modes (new in v2.2)

- **Full mode (default, the only default)**: all scoring always produces the full ten-dimension card; **missing any one of the ten dimensions counts as incomplete** (even if a dimension is obviously irrelevant, it must still be listed with a written reason for the low/full score).
- **Quick mode (only when the user explicitly asks for "quick / simply put / in one sentence")**: produce a simplified card: source tier + independence + vested interest + final score + one-sentence action, kept within 10 lines. **Quick mode must also list the key evidence sources** (at minimum: what the source is and where it was found); a score without evidence is invalid. **The model may not decide on its own to downgrade because it is "obviously garbage / obviously reliable / just a casual question"** — whether it is quick is up to the user.

## The Ten Dimensions (100 points total)

### D1 Source Tier (15 points)
| Tier | Type | Points |
|---|---|---|
| L1 First-hand official source | Government/regulatory data, peer-reviewed papers, official docs/APIs, source code, legal statutes | 13-15 |
| L1- Quasi-first-hand | Vendor announcements, institutional official sites, official financial reports | 10-12 |
| L2 Authoritative secondary | Mainstream media with editorial processes, news agencies | 7-9 |
| L3 Aggregator | Encyclopedias, aggregation platforms, bylined self-media | 3-6 |
| L4 Social forwarding | Group-chat screenshots, merged forwards, anonymous posts | 0-2 |

Rules: peer-reviewed +1; publicly re-checkable original database +1; no byline -1; account/domain younger than half a year -1.

### D2 Independence (15 points)

Single-source 0-4 | multiple sources but same original origin (reprint chain / press release) 3-7 | multiple independent sources but with vested-interest/stance links (same camp / same MCN / upstream-downstream) 6-10 | multiple independent unrelated sources 11-15. **A hundred sources on the citation chain count as one source.**

### D3 Evidence Quality (12 points)
Traceable original material (data/API/original text/reproducible steps) 10-12 | verifiable details (person names/dates/version numbers/IDs) 6-9 | only "studies show / experts say" with no provenance 2-5 | pure emotion / unsourced screenshot 0-1.
**Multimedia warning (from 2026)**: images/video/audio are weak evidence by default (AI generation/face-swap/editing costs approach zero); without reverse image search/metadata/original-source corroboration, treat them as the 0-4 band.
Deductions (AI-generation traits, -2 each, max -6): real-looking numbers but wrong descriptions, abnormally uniform formatting, rich detail with nothing traceable.

### D4 Vested Interest (10 points)
Independent third party with no involvement 8-10 | weakly related (practitioner reviewing their own field) 5-7 | direct benefit (vendor praising its own product / selling / PR piece) 1-4 | sole beneficiary = sole publisher 0. **Counter-interest testimony (airing one's own dirty laundry) +2.**

### D5 Falsifiability and Timeliness (8 points)
Concretely falsifiable + within the validity period 7-8 | partially verifiable / timeliness unclear 3-6 | unfalsifiable vague assertion / old news rehashed 0-2.
**Timeliness decay**: for price/version/personnel/statistics information, one tier down after 6 months, treat as the 0-2 band after 12 months.

### D6 Consistency (10 points) · new in v2
Cross-check against established facts / official data / original material: no conflict and supported by circumstantial evidence 8-10 | partially comparable, no contradiction 5-7 | contradicts first-hand material and cannot be explained 0-4. When a contradiction is found, **first-hand material prevails**, and state the point of contradiction in the conclusion.

### D7 Propagation Pattern (8 points) · new in v2
Natural propagation, first release traceable 6-8 | same copy bombarding multiple platforms in a short time, account-matrix traits (clustered registration dates / homogeneous historical content) suspected manipulation 0-3. **Manipulation is not evidence that the content is false, but it shows someone paid to make you see it** — motive is questionable.

### D8 Appeal to Practice (8 points) · new in v2
Verifiable by yourself at low cost (software downloadable and testable / method reproducible by hand / product has a trial) 6-8 | can only rely on second-hand retelling 2-5 | unverifiable in principle 0-1. When it can be tested, **encourage and design a minimal hands-on test in the conclusion**; hands-on results outrank all scoring.

### D9 Author's Track Record (8 points) · new in v2
Long-term accurate record / professional reputation 6-8 | no history to check 3-5 | history of exaggeration / rumor / sponsored content 0-2. For institutions look at editing history, for individuals look at historical statements, for platforms look at moderation records.
**Cross-domain authority downgrade**: a real expert speaking outside their field (e.g. a physicist on medicine) counts as an L3 source.

### D10 Counter-Evidence (6 points) · new in v2
Has actively searched for the opposing view: opposing side has no concrete evidence 5-6 | reasonable doubts exist but are reconcilable 2-4 | strong counter-evidence exists 0-1. **No points may be awarded without searching the opposing side** — only seeking supporting evidence is human nature; one must work against it.

## Lightweight Confidence Card (5 dimensions, 20 points · the same yardstick every time)

The ten-dimension ICS assesses **external information** (the reliability of true/false). But when I want to set "how firmly I can state it" for an assertion of my own, use the small card below with **fixed anchors** —
the goal is not to be more accurate, but to **use the same yardstick every time**, so that scores are comparable across days and across tasks.

| Dimension | 4 points | 2 points | 0 points |
|---|---|---|---|
| **Source level** | Primary literature / first-hand data / can point to a line number or command output | Second-hand retelling (someone else's summary, encyclopedia, blog) | My memory or impression |
| **Reproducibility** | Others following the same steps get the same result, steps already written down | Partially reproducible (depends on an environment not written down) | Not reproducible |
| **Cross-validation** | ≥2 independent sources agree | Single source | No source |
| **Timeliness** | Current-period data, or scope of applicability and date stated | Has a date but may be out of date | No date, source unknown |
| **Consistency of definitions** | Units and definitions clear and consistent throughout | Needs conversion or slightly vague but inferable | Definitions unclear or inconsistent before and after |

Intermediate bands score 1 or 3, **and the deduction reasoning must state clearly why it is not an integer band**.

| Total | Grade | Allowed phrasing |
|---|---|---|
| 17–20 | **A** | Can assert directly, still write one line of basis |
| 13–16 | **B** | Can assert, must mark "basis: …" |
| 8–12 | **C** | May only say "'待核实' (to-be-verified) / my speculation", must not enter a formal list |
| 0–7 | **D** | Must not draw a conclusion; either go check, or say plainly that you don't know |

**Three disciplines**: ① anchors may not be changed on the spot (if changed, write down what changed; old conclusions are archived under the old yardstick); ② score first and then decide the wording — no reverse-engineering the score to fit the wording; ③ when the same fact is cited in several places, take the lowest score.

**Division of labor with the ten-dimension ICS**:
- ICS (the ten dimensions above) — assesses the truth of **an external piece of information / conclusive assertion**, outputs 0–100 and the cap;
- Confidence Card (this section) — assesses how firmly **an assertion of my own** can be stated, outputs 0–20 and A/B/C/D.
- Never mix the two: apply ICS scoring to conclusive assertions from external sources, and Confidence Card scoring to my own conclusions. Details are in `references/confidence-card-5-dim.md`.

## Cap Rules (hard rules; check after every scoring)

| Trigger | Ceiling |
|---|---|
| Single-source (D2 ≤ 4) | ≤ 59 |
| Sole beneficiary = sole publisher (D4 = 0) | ≤ 45 |
| L4 source (D1 ≤ 2) | ≤ 39 |
| ≥2 AI-generation / misattribution traits | ≤ 29 |
| Direct contradiction with first-hand material (D6 ≤ 4 and the contradiction is confirmed) | ≤ 39 |

## Score Bands and Actions

| Score | Grade | Action |
|---|---|---|
| 80-100 | 🟢 Citable | Still cite the source when quoting |
| 60-79 | 🟡 Basically credible | Mark source + time; spot-check first-hand sources for key uses |
| 40-59 | 🟠 '待核实' (to-be-verified) | Do not quote directly; add L1 sources / independent sources / hands-on tests, then judge again |
| 20-39 | 🔴 Highly doubtful | Treat as rumor by default; unless reversed by upward scoring |
| 0-19 | ⚫ Treat as fake news | May debunk, must not forward the original text |

## Output Format (must be produced for every scoring)

```
📊 ICS Score: <final score>/100 <grade>  |  Reachability: <A valid / B restricted / C not assessable>
Information: <one-sentence summary>
├ D1 Source __/15: ……
├ D2 Independence __/15: ……
├ D3 Evidence __/12: ……
├ D4 Interest __/10: ……
├ D5 Timeliness __/8: ……
├ D6 Consistency __/10: ……
├ D7 Propagation __/8: ……
├ D8 Practice __/8: ……
├ D9 Track record __/8: ……
└ D10 Counter-evidence __/6: ……
Subtotal __ → Cap: triggered / not triggered (which rule) → Final score __
Action: <advice by score band>
To-be-verified: <points where evidence cannot be produced, state explicitly>

🔎 Evidence List (for human checking)
[E1] Used for D__ ← Source: <official / media / restricted> | Link: <url> | Snapshot: <archive url>
     Original excerpt: "……" (accessed YYYY-MM-DD)
[E2] Used for D__ ← Source: …… | Excerpt: "……"
(dimensions with no evidence write "none"; content-farm sources mark "suspected content-farm, already downgraded")
```

## Iron Rules

1. **Dimensions where you cannot produce evidence are treated as low scores** — no middle score on "feels okay"
2. High score ≠ true, low score ≠ false — the score measures "on what basis do I trust it now"; **first-hand hands-on test results outrank any score**
3. Every conclusion states the search time and scope; information that expires (price/version/personnel) must carry "as of"
4. The scoring process must be re-checkable by the user: per-dimension scores must give **the evidence actually found** (source name, link, original excerpt, or search result) + concrete reasoning; writing only a conclusion without evidence counts as incomplete; "overall judgment" is not accepted
5. Dimension rules and the case library are in `references/ics-guide.md`; consult it when you need detailed rules or worked examples
6. **Misjudgment write-back**: when a scoring conclusion is later overturned by facts (high-score crash / low-score wrongful case), record it in mistake-notebook and write the case back into `references/ics-guide.md` — the model evolves from misjudgments
7. **A Confidence Card that gives only the total and no per-dimension deduction reasoning counts as not scored**; five dimensions all at 4 almost never happens — if it appears, no real scoring was done
8. **The evidence list cannot be omitted**: after the scorecard there must be a `🔎 Evidence List`, each item marked "which dimension + source + link/snapshot + original excerpt"; giving only scores without the list counts as incomplete
9. **Search queries cannot be omitted**: for every entity run at least the three phrasings alias/former name/reverse search; concluding after searching only one name counts as incomplete
10. **Every dimension must write the channel**: `D1 13/15 (channel: gov.cn original text; obtained: full notice)` — only a score without a channel counts as incomplete
11. **Unreachable must not be disguised as a low score**: when key sources cannot be obtained, output "not assessable"; do not force a score; tier B must name the restricted dimensions in the card
12. **The two cards must not be mixed**: conclusive assertions from external sources use ICS (0–100 ten dimensions + cap); my own assertions use the Confidence Card (0–20 five dimensions); using the Confidence Card as ICS produces false precision

## Division of Labor with Other Skills

- **evidence-first**: governs the evidence discipline of "conclusions I output myself"; info-credibility governs the credibility of "information sent in from outside". Use ICS to assess other people's information; use evidence-first to output your own conclusions
- **mistake-notebook**: scoring errors (high-score crash / low-score wrongful case) go into the mistake notebook and are written back into this skill's dimension rules
