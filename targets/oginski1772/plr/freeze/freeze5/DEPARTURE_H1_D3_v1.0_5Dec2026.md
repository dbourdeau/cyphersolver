AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# DEPARTURE_H1_D3 v1.0 5Dec2026: three Fable solver runs on training data, in place of runner-only analysis

**What changes.** PREREG_H1 s 3.2 says the runner (Claude Opus) does the analysis. Under this departure, three Fable runs also attempt the key, each on its own, from training data only. Malcolm McBratney decided this on 5 December 2026 at 14:26 AEST ("do c and use fable"), choosing option C of the 14:30 status email: up to 3 of the 6 approved Fable runs as independent solvers.

**What does not change.** The held-out sheets (s98R, s70R, s76L, s289L; scans 70, 76, 90-101 and 289 excluded), the seeds (20261112 and 7), the 120-group window, the 65% bar, the controls and the single blind test of PREREG_H1 s 4 all stay as they are. No held-out scan or image is given to any solver.

## The runs

- **Who.** Three Fable runs, F1, F2 and F3, started at the same time with the same brief and inputs (BRIEF.md, frozen with this file).
- **Inputs, training only.** The 11,680 training groups (groups.txt, written from lines_dedup.json, which was frozen in D2), the No I word list (ZbPop 453, a crib, disclosed), anchors v1.1, status v1.2 and public French texts. INPUTS_SHA256.txt lists them all.
- **Limits, by audit.** A solver works only in its own folder, runs only its own Python scripts (`python -I -B -X utf8`), installs nothing and uses no web tool. Every transcript is checked afterwards for any path outside its folder and any web tool. A run that breaks a rule is dropped before its output is used, and Malcolm is told.
- **Outputs.** KEY_CANDIDATE.tsv (S or P per value), READING.md (the decode of training groups 1000-1099 and a self-assessment), and NOTES.md.

## What follows

- **The freeze gate stays.** I (the runner) compare the three outputs and build KEY_FR_v1 only if the training text then reads as connected French. The test is the D2 standard: at least 60 of the 100 groups in training groups 1000-1099 give connected sense, with the decode saved in full.
- **If it reads:** KEY_FR_v1.tsv is frozen, stamped and posted on #1023 before any held-out block is transcribed. The blind test then uses the remaining three Fable runs (readers A and B, then the judge).
- **If it does not read:** no freeze and no test. It is reported as a failure to break the key, as PREREG_H1 s 3.4 requires.
- **Fable runs.** 3 of 6 are used by this departure, and 3 are kept for the test. Malcolm is emailed before any further run.

The checks were done with AI tools and no person checked each record by hand.
