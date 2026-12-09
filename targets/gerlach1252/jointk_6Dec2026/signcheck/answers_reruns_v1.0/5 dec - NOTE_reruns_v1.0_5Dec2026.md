AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# SIGNCHECK re-runs v1.0 5Dec2026: the three empty runs, re-run once (departure v1.1)

- J1 set1: 32 rows written. Audit PASS: 71 tool calls, 4 shell calls inside its own folder, no outside path, no web.
- J3 set5: 38 rows written. Audit PASS: 86 tool calls, 2 shell calls inside its own folder, no outside path, no web.
- J2 set2: **EMPTY again**, after 3 tool calls. Its shell calls tried to list /home/claude/sj2_b/set2, /home/claude and /home. None of those exists under Git Bash on this PC, so nothing was opened. It stopped and asked for a Windows path. It wrote no answers. Under the departure v1.1 test it fails: it named paths outside its folder and wrote nothing. Departure v1.1 says it is not replaced again, so J2's set2 answers count as missing.

The sealed id map is unopened, and nothing is scored. Lesson 4 (binding from 5 Dec 2026) says to stop and ask Malcolm before scoring when any run has broken a rule. Scoring waits for his call.

The checks were done with AI tools and no person checked each record by hand.
