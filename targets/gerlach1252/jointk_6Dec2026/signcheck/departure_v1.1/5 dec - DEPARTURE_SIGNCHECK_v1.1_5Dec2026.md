AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# DEPARTURE note, SIGNCHECK v1.1: audit test and the three empty runs (5 Dec 2026)

Written by the Windows PC session on 5 Dec 2026 (Brisbane). This follows Malcolm McBratney's decision by email at 10:23 AEST (option A), and it comes before the three re-runs and before any scoring. The sealed id map is unopened. It amends departure v1.0 (manifest 7e55733c...42231) item 2 only. Items, crops, judge folders, prompts, candidates, thresholds and the scoring rule (PREREG_SIGNCHECK v1.0 section 5) are unchanged.

## 1. What went wrong (disclosed)

PREREG_SIGNCHECK v1.0 section 4 named a judge runner with the Read and Write tools only. Departure v1.0 replaced it with fresh Opus subagents. It said that any tool other than Read or Write would strike a run, but the subagent type cannot be limited to Read and Write here. **20 of the 24 round-1 judges used shell commands (ls, cat, Test-Path) inside their own set folders.** That departs from the stamped departure v1.0 and from the prereg's "tools Read and Write only". Only 4 runs used Read and Write alone. 3 runs (J1 set1, J2 set2, J3 set5) wrote no answers.

## 2. The audit test from now on (Malcolm's option A)

A run passes the isolation audit by the prompt's own test. It must not open or name any path outside its own set folder with any tool (shell commands included), must not use a web tool, and must write ANSWERS.tsv. Shell use inside its own folder is listed and disclosed, but does not strike a run. The script is `audit_judges_v1_1.py`.

Round-1 result (`AUDIT_round1_v1.1_5Dec2026.tsv`): 21 runs PASS and are kept as frozen (answers manifest 6716ce0c...200c). 3 runs are EMPTY. No run opened or named a path outside its own folder, and no run used the web.

## 3. The three empty runs

They are re-run once each, on the same folders: J1 set1 (/home/claude/sj2_a/set1), J2 set2 (sj2_b/set2) and J3 set5 (sj2_c/set5). Each is a fresh Opus subagent started with nothing but that folder's INSTRUCTIONS.md, verbatim, as in departure v1.0. Each re-run is audited by the section 2 test before its answers are frozen. A re-run that is empty again, or fails the audit, is not replaced again. That judge's answers for that set then count as missing, which the frozen rule scores through the 2-of-3 verdict.

**Runner check (before this freeze).** I tried to give the re-runs a judge type limited by configuration to Read and Write (an agent definition with `tools: Read, Write`). This Claude Code session does not load a new agent type while it is running, so the limit could not be enforced. The tool limit therefore stays a prompt instruction, checked by the section 2 audit. This note does not claim more than that.

## 4. Order

1. Freeze, stamp and post this note on #1023.
2. Run the 3 re-runs, audit them, then freeze, stamp and post their answers.
3. Open the sealed id map and score once by PREREG_SIGNCHECK v1.0 section 5 (per call and per section, never pooled), with a fresh script written on this PC. Freeze, stamp and post the result. The result will say plainly that 20 of 24 judges used shell commands inside their own folders.

## 5. Files

This note; `audit_judges_v1_1.py`; `AUDIT_round1_v1.1_5Dec2026.tsv`.

The checks were done with AI tools and no person checked each record by hand.
