AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# DEPARTURE note, SIGNCHECK v1.2: the z call's third judge (5 Dec 2026)

Written by the Windows PC session on 5 Dec 2026 (Brisbane). It follows Malcolm McBratney's decision "B", given in the project chat at 10:42 AEST. It comes before the run it describes and before any scoring; the sealed id map is unopened. It amends departure v1.1 section 3 for one run only. Everything else in PREREG_SIGNCHECK v1.0 and departures v1.0 and v1.1 stands.

## 1. Why

The J2 set2 re-run under v1.1 wrote no answers (re-run freeze 279fb0fe...0f8cb1, #1023 issuecomment-7428441599). Its shell could not find the folder at the Unix-style path in its prompt (/home/claude/sj2_b/set2): on this PC that path resolves for the file tools but not for Git Bash. Set2 is the z call. With only two judges, every item where they disagree is a split and scores as wrong, so the call's test is harsher than pre-registered.

## 2. The change

1. **The 7 other calls (y, q, k, x, u, p, s) are scored now**, once, by PREREG_SIGNCHECK v1.0 section 5, on the 21 round-1 runs that passed the audit and the 2 re-runs that passed (J1 set1, J3 set5). The per-call rule never pools calls, so scoring them apart from z changes nothing in how they are scored.
2. **J2 set2 gets one more run, the last.** It is a fresh Opus subagent started with that folder's INSTRUCTIONS.md text, word for word, except that each folder path is written as the Windows path `C:/home/claude/sj2_b/set2` instead of `/home/claude/sj2_b/set2`. The exact prompt is in this freeze (`PROMPT_J2_set2_v1.2.txt`). The crops, candidates, order and task are unchanged, and nothing about the task is added.
3. That run is audited by the v1.1 test. If it fails or writes nothing, J2's set2 answers count as missing. Either way, **the z call is then scored once** and posted.

## 3. The judges' blindness is unchanged

The path is the only change. The judge still sees only its own folder's crops and candidate list.

The checks were done with AI tools and no person checked each record by hand.
