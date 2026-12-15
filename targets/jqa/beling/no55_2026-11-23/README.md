# No. 55 (22 June 1811): working records, 23 Nov 2026

Contributed by Andrew Beling, with AI agents. The original test records were made by AI agents on 23 November 2026 between 00:05 and 01:00 US Eastern; no person has checked it. The manuscript evidence, conjecture, and published 1998 reading are compared in [the source note](SOURCES.md).

Images: National Archives Catalog, record 188725601 (microfilm M35 roll 3), frames 0100-0106; public domain, not committed. No. 55's code is on frames 0101 left, 0103 (two blocks) and 0104 left; the Department's decyphered copy is on frames 0101 right and 0102.

| File | What it is |
|---|---|
| `trans_A/`, `trans_B/` | Two blind transcriptions of every code group on frame 0103 (block 1, 15 lines; block 2, 2 lines) and frame 0104 left (9 lines), made 00:26-00:31 from crops of the film. The two agents saw neither each other's work, nor the sheet, nor this repository's transcriptions, nor the clerk's copy, nor any print. Their notes list every doubtful digit. (An earlier pair, made 00:13-00:21, was lost from a scratch folder before anyone read it; these are fresh runs by new agents.) |
| `trans_C/` | A third agent's blind reading of 0104 left line 8 only (00:23-00:25), from a crop of that line: the half line. |
| `clerk/` | The Department's decyphered copy (frame 0102), transcribed by the agent running the task. Words cut by the page edge are bracketed and taken from Ford. |
| `TEST_PLAN.md` | The test, written before any number of this despatch was looked up in the code sheet, with its amendment (written before the run). |
| `pilot_synthetic_key.txt` | The script run on a synthetic key of random letters before the run (no sheet value used), to check speed and the control tolerance. |
| `SHA256_before_run.txt` | sha256 of the plan, the script, the four transcriptions and the clerk's text, taken at 00:34:26, before the run (local paths; the script was then at `scripts/run_test.py`). |
| `run_test.py` | The test script (repository copy: two path lines changed so that it runs in this folder against `../../../morris1813/beling/key/codebook_M97_13_transcription.csv`; sha256 of the frozen script 1d25a95c528e7846189f737b87b66794df7ebc8a9070995730b9225f9cd499d8). `python run_test.py > TEST_RESULT.txt` reproduces the result and the four detail files line for line (checked). |
| `TEST_RESULT.txt`, `TEST_DETAIL_part*.tsv` | The one run (00:34:31-00:35:19). |
| `decode_gap.py`, `GAP_DECODE.txt` | The seven target groups decoded once with the sheet, as read by each reader and as copied by the clerk (00:35:26). |

The order of plan, run and decode rests on the local file times and the checksum file above; nothing here was published or timestamped outside this machine before the run.

The unchanged, originally hashed script is also included at `scripts/run_test.py`. From the repository root, `python3 -I targets/jqa/beling/no55_2026-11-23/verify.py` verifies the seven recorded hashes, reruns the original scorer in a temporary directory, compares all four detail files and replays the decoding of the seven groups.

## Test result

The code sheet, unchanged, against the clerk's decyphered copy; a number is scored only where both transcribers read it the same and neither doubted it; pass mark 0.85 on both transcribers' readings; control: the sheet's values shuffled among its numbers 1,000 times.

| Part | Scored | Base A | Base B | Largest control | |
|---|---|---|---|---|---|
| 1. Block 2 (0103 foot and 0104 left), the passage round the half line; the seven target groups left out | 135 | 119 = 0.881 | 119 = 0.881 | 0.133 | PASS (the verdict) |
| 2. Block 1 (0103 top) | 234 | 216 = 0.923 | 216 = 0.923 | 0.150 | PASS (supporting) |

After the run (analysis only): the plan turns j into i and v into u but does not count the sheet value "I.J." as "i", so 1401 (the clerk's "I") misses twice in part 1; the other misses were not gone through one by one.
