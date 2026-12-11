AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# DEPARTURE note, SIGNCHECK v1.0: judge runner on the Windows PC (5 Dec 2026)

Written by the Windows PC session on 5 Dec 2026 (Brisbane), after freeze 2 was verified and before any judge has run. Under PREREG_SIGNCHECK v1.0 (sha256 00035992...c47e), section "any departure is written in a dated DEPARTURE note". Items, crops, judge folders, prompts, thresholds and scoring are unchanged.

## What was checked first

- Parts joined; whole-zip sha256 equal to the list Malcolm gave: p_crops 66769610..., p_judge_a 13529fb6..., p_judge_b c46981d5..., p_judge_c 6918fede....
- FREEZE_CROPSET_SIGNCHECK_v1.0.txt sha256 3d2ffcec...b1b9e (as posted on #1023, issuecomment-7426451944).
- Every file listed in that freeze matched its sha256: 1,128 files, 0 mismatches (the 777 judge-folder crops are byte-identical to the 259 freeze-2 crops).
- Judge folders placed at C:\home\claude\sj2_a, sj2_b, sj2_c, so the frozen INSTRUCTIONS.md paths (/home/claude/sj2_x/setN) resolve unchanged on this PC (tested with a throwaway folder C:\home\claude\t_pathtest; no judge folder touched).

## The departure

1. **Runner.** `run_judge.sh` (headless `claude -p --model opus` with Read and Write only) cannot run here: the Claude Code CLI on this PC is not signed in, and the job forbids sign-ins. Each judge run is instead a fresh Claude Code subagent (Agent tool, model opus, general-purpose type), started with nothing but the set folder's INSTRUCTIONS.md text, verbatim, as its prompt. One run per set per judge: 24 runs, as in the prereg. The downloaded run_judge.sh is not executed.
2. **Tool limits.** The subagent type cannot be limited to Read and Write by configuration. The limit rests on the prompt's own words ("do not open any other file or path, do not search the web, and do not run any code..."). The isolation audit (prereg section 4) is run on each subagent transcript by script: every tool call is listed with its tool name and path. A run that used any tool other than Read or Write, or touched any path outside its set folder, is struck and replaced once by a fresh run on the same folder, as the prereg says.
3. **Context.** A subagent may carry the user's general instructions file (no word of this manuscript, key or reading). It is told nothing about the task beyond INSTRUCTIONS.md.
4. **Order and concurrency.** Judges run set by set (J1, J2, J3 for set1, then set2, ...). Runs within a set may overlap; each writes only its own folder's ANSWERS.tsv.

Everything else follows PREREG_SIGNCHECK v1.0: scoring by the frozen score_signcheck.py rule (section 5), applied by a fresh script written on this PC that reads the sealed id map only after all 24 answer files are frozen and stamped (the downloaded score_signcheck.py is read as data, not run).

The checks were done with AI tools and no person checked each record by hand.
