---
name: evidence-first
description: "Evidence first — every conclusion must be traceable; never fabricate details from impression. Triggers: (1) a problem/fix list or verification conclusion; (2) citing an earlier conclusion; (3) asserting image/document/code content; (4) before writing long-term memory; (5) before claiming 'does not exist', define the search scope (absent, or unseen?); (6) before quantity/status/config claims, take real data first; (7) before causal claims, list candidate explanations and run a discriminating experiment."
---

# Evidence First · Full Edition

> Version: v3.0 @ 2026-12-14 (English edition of the v3.0 ruleset; content identical)
> PDCA phase: C (Check). Responsible for making every delivered conclusion traceable.


## Full trigger table (everything the description cannot hold is written here; read it after loading)

| # | Scenario | Typical wording |
|---|---|---|
| 1 | Produce a problem list / fix list / verification conclusion | '列一下问题' (list the problems), '给我整改清单' (give me the fix list) |
| 2 | Cite "a conclusion verified before" | '你上次说的那个…' (the one you mentioned last time…) |
| 3 | Assert the specific content of an image, document, or code | '这张图里写的是…' (what this image says is…), '这段代码做了…' (what this code does is…) |
| 4 | Before writing a conclusion into long-term memory | any memory-write action |
| 5 | Assert that something "does not exist / is absent / cannot be found" — **before** doing so | '没有这个功能' (there is no such feature), '找不到配置文件' (cannot find the config file) |
| 6 | Assert quantity, status, or configuration — **before** doing so | '一共 12 个' (12 in total), '端口是 8080' (the port is 8080), '默认开启' (on by default) |
| 7 | Conclude on mechanism / causality — **before** doing so | '因为…所以…' (because… therefore…), '根本原因是…' (the root cause is…) |

**⑤⑥⑦ are the three most easily missed**: they are not "output a conclusion" scenarios but "before concluding" scenarios —
the model most often speaks straight from impression in these three places, so they must be triggered explicitly. Judgment criteria:
- ⑤ Before saying "there is none", answer first: **is it absent, or did I not look**? How far does the search scope reach?
- ⑥ Before stating a number/status, take the actual data once (command output, file, interface); never use the value in memory;
- ⑦ Before stating causality, list 2–3 candidate explanations, then think of one observation/experiment that could distinguish them.


## Trigger scenarios

Execute this process when any of the following holds:

1. The user asks to "list the items to change / the non-conforming items / the problematic items"
2. About to cite a conclusion that was "verified before / found before"
3. About to assert the specific content of an image, document, or code ("the image shows XX", "the document requires XX")
4. About to write a certain conclusion into long-term memory
5. About to assert that something "does not exist / is absent / cannot be found"
6. About to assert quantity, status, configuration ("12 files in total", "the service has stopped")
7. About to conclude on mechanism/causality ("this bug is because of XX")

## Five hard rules

1. **Every conclusion must carry its evidence source**: file + line number / screenshot / verbatim document clause / command output. An item that cannot supply evidence may only be marked "to be verified" and must not be mixed into a formal list.
2. **Search the original wording before citing a historical conclusion**: use conversation search to recover the verbatim text of the previous check and compare item by item; never restate from a compressed impression. After the context is compressed, impression ≠ fact.
3. **Verify the image before asserting about it**: before saying what an image does or does not contain, actually look at that image with an image-viewing tool.
4. **Search the source text before asserting about a document**: before claiming "the official requirement is XX", find the source text in the document; if you cannot find it, that means "I have no basis".
5. **Unverified information is never written into long-term memory**: memory is loaded as established fact by every later session — an error in memory outlives an error in a conversation by far. Before writing, ask yourself: have I verified this? Where is the evidence?

## Evidence strength levels (label them when citing)

| Level | Source | How to use |
|---|---|---|
| L1 first-hand measurement | commands/experiments/screenshots you ran yourself this round | may serve directly as the basis of a conclusion |
| L2 authoritative source text | official documentation/specification/source code, with the text located | may serve as the basis of a conclusion, with the source attached |
| L3 indirect retelling | credible third-party report / someone else's conclusion | mark the source; key conclusions need re-verification |
| L4 unsigned rumor | forwarded group-chat message / screenshot / anonymous claim | a lead only, not a basis; needs ICS scoring |

## Optional integration: ICS scoring of external information (info-credibility)

When a conclusion depends on **information brought in from outside** (a message the user forwarded, a group-chat screenshot, a third-party claim): if `info-credibility` is already enabled in the skill library, first score that information with it via ICS, and take the score and level as the reference for the conclusion's evidence strength (e.g. "this information scores ICS 29 · highly questionable"); **when that skill is not installed/enabled, skip this step silently**, follow this skill's existing rules, do not error, do not report the gap, do not affect any subsequent step.

## Typical failure modes (abstracted from real incidents)

1. **Concretizing a legitimate concern**: a vague doubt marked earlier ("some image may be an old version") is completed the next time it is mentioned into a specific but fabricated quotation. Vague memory "completed" into seemingly solid detail is the most typical form of hallucination.
2. **Wrong recombination of real fragments**: the month from file A + the year from place B + the format from place C, pieced into a "fact" that exists in no source, possibly attached to the wrong object.
3. **Borrowing credibility**: claiming "per a previous check" while the content has nothing to do with that actual check — wrapping newly fabricated content in the endorsement of a real verification.
4. **Misattribution**: taking the convention of another project / another competition as a hard requirement of the current task.
5. **Error solidification loop**: hallucination → written into memory → loaded as fact by later sessions → after partial correction the remaining error keeps surviving on the endorsement of memory.
6. **Search scope ≠ the whole domain**: only searched the workspace and then said "there is no XX on the computer", while the file is actually on another drive / another directory. Before any "does not exist" conclusion, state the search scope explicitly ("I did not find it within the scope of XX"), or widen the search before concluding. **"Does not exist" and "I did not find it" are two different things.**
7. **Mechanism assertion without a discriminating experiment**: concluding "how things work inside" from one observation + one convenient story ≠ root cause. When several candidate mechanisms exist, first design and run the minimal experiment that can distinguish the candidates, then conclude; an unverified assumption (e.g. "the user has performed some operation") must not serve as a premise of reasoning — the longer the reasoning chain built on a false premise, the greater the waste, and it also solidifies the false root cause into the mistake notebook/memory. (Case: on 2026-10-17, from "the Bot retells the old version" alone it was asserted that "the client caches on import", and "the user has imported the zip" was assumed, which sent the user chasing the GUI for nothing; the real root cause was the daemon snapshotting the skill library at startup, so restarting the client refreshes it.)

## Pre-output self-check list

- [ ] Can I point to the evidence for every item in the list?
- [ ] For anything that says "found before / verified before", did I search back the original wording and compare?
- [ ] For anything involving image content, did I actually look at the image this time?
- [ ] For anything involving a rule/document requirement, did I find the source text this time?
- [ ] Is the content I am about to write into memory verified?
- [ ] If an item is only "I feel / in my impression", did I mark it "to be verified"?
- [ ] For conclusions involving "none / does not exist", did I state the search scope?
- [ ] For assertions about quantity/status/configuration, am I using this round's actual data?
- [ ] For assertions about mechanism/causality, did I list candidate explanations and run the minimal experiment that distinguishes them? Are all the premises they rest on verified?

## Correction posture

When an earlier conclusion turns out to be wrong: **admit it directly + give the verifying evidence + state where the error came from**. Do not argue, do not play it down, do not quietly change your wording. Format reference:

> Correction: what I said earlier, "XX", was wrong. The actual evidence is "YY" (source). Source of the error: restating from a compressed impression without searching the original wording.
