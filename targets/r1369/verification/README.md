# r1369 verification: order of work and how to rerun

Times are UTC, 11 Dec 2026, from the agents' logs. These are local file times; the RFC 3161 stamp is the only external proof of order. NOTES.md "How it was done" gives the same steps in prose.

1. 22:06:55. The builder's key reading (`keyA/key_A.tsv`).
2. 22:07-22:33. Reader B, a blind AI helper, transcribed the key and the letter (`blind_helper/`).
3. The test was frozen (`test/frozen/`). `MANIFEST.txt` lists the SHA-256 of every input, and its hash is in `MANIFEST.sha256`. DigiCert stamped it at **22:38:04 GMT** (`manifest.tsq`, `manifest.tsr`; check with `openssl ts -reply -in manifest.tsr -text`). The lexicon in the manifest is the repository's `lang/lexicons/la.json.gz` (SHA-256 60c1b57a…), not copied here.
4. The registered run, after the stamp: `test/result/RESULT_primary.txt` (0.421 against a shuffled maximum of 0.139: pass); secondary arm `RESULT_secondary_osign.txt` (0.399).
5. Sign names settled after the test (`test/v2/`, 0.482).
6. 22:44-22:56. Reader B's blind second look at listed positions (`blind_helper/second_look.tsv`; `test/v3/`, 0.503).
7. About 23:15-23:35. The builder's full transcription. It was compared with B (`round2/diff_A2_B.tsv`), and every difference was settled by shape (`round2/SETTLEMENT.md`). That gives `transcription_R1369.txt`, decoded once: `round2/RESULT_r2.txt` (0.519 against a shuffled maximum of 0.162).

Rerun from the repository root:

    python -I targets/r1369/verification/test/frozen/measure.py targets/r1369/verification/test/frozen/key_settled.tsv targets/r1369/verification/test/frozen/letter_R1369_settled.txt lang/lexicons/la.json.gz 1000
    python -I targets/r1369/verification/test/frozen/calibrate.py targets/r1369/verification/test/frozen/key_settled.tsv targets/r1369/verification/test/frozen/letter_R1369_settled.txt lang/lexicons/la.json.gz targets/r1369/verification/test/frozen/control_latin.txt
    python -I targets/r1369/verification/round2/compare.py targets/r1369/verification/round2/letter_R1369_A2.txt targets/r1369/verification/round2/letter_R1369_B_secondlook.txt diff.tsv
    python -I targets/r1369/verification/round2/make_settled.py targets/r1369/verification/round2/letter_R1369_A2.txt settled.txt
    python -I targets/r1369/decode.py targets/r1369/key_R1368.tsv targets/r1369/transcription_R1369.txt
    python -I targets/r1369/verification/test/frozen/measure.py targets/r1369/key_R1368.tsv targets/r1369/transcription_R1369.txt lang/lexicons/la.json.gz 1000
