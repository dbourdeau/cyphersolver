AI work (Claude, for Malcolm McBratney), not checked by a person.

# gerlach1252: joint blind k test (JointK) and the SIGNCHECK files, 6 Dec 2026

**JointK result:** 3 label-blind judges (Claude Fable max, GPT-6 Astra max, Gemini max) each scored 101/101.
- **O**, the 21 KCHECK disputed signs: 21/21 judged k, need 17. Its g-controls are 12/12, need 10. **CONFIRMED.**
- **W**, the 20 SIGNCHECK disputed signs: 20/20 judged k, need 16. Its controls are 18/18, need 15. **CONFIRMED.**
- The easy-control gate passed, 30/30, need 25. No crop lacked a majority.

**Consequence:** batch O is restored to 801/832 = 96.27%, against a need of ceil(0.95 × 832) = 791. The F to P4 k words are credited back. P4 (844, need 846) and G (811, need 815) still fail. Nothing is pooled.

Declared on Cyphersolver #1023 at issuecomment-7446849941, before any answers were opened. Result at issuecomment-7447685417, also reported on #1282 at issuecomment-7447692293.

This is the follow-up promised on #1282: the JointK files, plus the SIGNCHECK answers, scorer and judge folders (sealed id map included), so the maintainers can re-measure both.

The checks were done with AI tools and no person checked each record by hand.

## Layout

### `jointk/`: the JointK result bundle

The source is the bundle v1.0 of 6 Dec 2026, sha256 `b031ce28a1eca0833985fd3fbbe8b09e3e7d90259d86be1f22d4faf77b2f5f5d`. Files are byte for byte as in the bundle.

- `README_JointK.md`
- `freeze/`: PREREG_JOINTK v1.0, FREEZE_JOINTK, MANIFEST_JOINTK_v1.0.sha256, SEALED_HASH and the answer freeze.
  - Stamps in `freeze/stamps/`: MANIFEST `7cfa1388ca85…15e3`, with FreeTSA, Sectigo and OTS.
- `result/`: the three answer files, the unsealed IDMAP, `score_jointk_v1.py` and RESULT_JOINTK.
  - The IDMAP is sha256 `c07cfd4950f9…`, which matches the sealed hash posted before unsealing.
  - Stamps in `result/stamps/`: MANIFEST `f34e7a3fda20…82b1`.
- `packet/`: the judge packet, exactly as the judges received it.
  - This is the bundle's `JointK judge packet v1.0 6Dec2026.zip`, sha256 `46f0e1dc6a2f7a57ae69c17206d4dc87db878047c63e318453929991027f8209`, unzipped.
  - It holds INSTRUCTIONS, ORDER, REFERENCE.jpg and 101 crops.

### `signcheck/`: the 5 Dec SIGNCHECK, summarised in #1282

File names keep their `5 dec - ` prefix so that each folder's `stamps/MANIFEST.sha256` checks as it stands.

- `prereg_v1.0/`: PREREG_SIGNCHECK v1.0, its freeze and the selection and consequence scripts and tables.
  - The selection and brief scripts are shown as frozen.
- `judges/sj2_a`, `sj2_b`, `sj2_c`: the three judges' folders, as given.
  - Each holds set1 to set8, with CANDIDATES, INSTRUCTIONS, ORDER and crops.
  - The crops are byte-identical across the three judges. Only INSTRUCTIONS and ORDER differ, because each judge had its own order.
- `answers_round1_v1.0/`: the round 1 answers, with the judge audit and its freeze.
- `answers_reruns_v1.0/`: the two re-runs, sj2_a set1 and sj2_c set5.
- `answers_J2_set2_v1.2/`: the J2 set2 answers, taken under departure v1.2.
- `departure_v1.0/`, `departure_v1.1/`, `departure_v1.2/`: the disclosed departures.
  - v1.0: the runner's tool limits could not be enforced, so they were audited instead.
  - v1.1: the audit was revised.
  - v1.2: the J2 set2 prompt.
- `results_v1.0/`: the result, as below.
  - `5 dec - IDMAP_SIGNCHECK_v1.0_5Dec2026.tsv`, the sealed id map, sha256 `8f34ad590c8d5176df692b9432c8de863342e099721957cc25dd180be179fb7e`.
  - `score_signcheck_v1.1.py`, the scorer.
  - ITEMS_SIGNCHECK and the SIGNCHECK RESULT.

## Checks done for this PR (6 Dec 2026)

- **Bundle:** its sha256 matched the value sent with it. Its packet zip's sha256 matched the value recorded when the judges were sent it.
- **`jointk/freeze/MANIFEST_JOINTK_v1.0.sha256`:** 105/105 files OK. This includes all 101 crops and the packet text files in `jointk/packet/`.
- **`jointk/freeze/stamps` and `jointk/result/stamps`:** every MANIFEST entry is OK.
- **Every `signcheck/*/stamps/MANIFEST.sha256`:** all entries are OK, across 8 folders.
- **Judge folders:** they match, file for file, the working copies held on the PC that scored SIGNCHECK.
- **Left out:** `*.ots.bak` (backup copies of OTS proofs), as they are not part of any manifest.

## Re-measuring

- **JointK:** `score_jointk_v1.py` reads `answers/jointk_{fable,astra,gemini}.tsv` and `sealed/IDMAP_JOINTK_v1.0_6Dec2026.tsv` relative to the working directory. To re-run it:
  1. Copy `result/jointk_*.tsv` into a scratch `answers/` folder.
  2. Copy the IDMAP into a scratch `sealed/` folder.
  3. Run it there.
  This PR's builder did not re-run it, because its standing rules bar it from running scripts it did not write. The figures above come from RESULT_JOINTK, as stamped.
- **SIGNCHECK:** `score_signcheck_v1.1.py` takes `IDMAP ANSWERDIR OUTDIR`. It also has the as-run absolute paths of the answer files written into it (Windows, OneDrive). Point those at `answers_*` here to re-run it.
  - The verdict is the letter given by at least 2 of the 3 judges.
  - A call is CONFIRMED if A ≥ ceil(0.8 × n_d) and C ≥ ceil(0.9 × n_c), as in PREREG_SIGNCHECK v1.0 section 5.

## Not claimed

- No section changes class here.
- Batch O at 801/832, and the restored F to P4 k words, follow the pre-registered JointK rule. Whether any section moves to read remains for the maintainers, as on #1282.
- The figures of record are unchanged by this PR: it adds evidence files only.
