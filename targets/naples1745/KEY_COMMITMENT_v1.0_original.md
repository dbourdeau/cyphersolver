# KEY_WITHHELD: naples1745 (BL Add MS 20620), v1.0, 23 Dec 2026

INTERNAL DRAFT. Nothing here has been pushed, posted, uploaded or sent.

## 1. What is withheld

1. The values of both keys (system A v1.0 and v1.1, system B/C v1.0 and its v1.1 proposal) and the evidence line for each value. Project rule: keys are not disclosed until the target is finished, unless filing the key is what gets priority on it.
2. The files that state values outright: the four key JSON files, the partial keys written while system B/C was built, the solver keys (true and shuffled text), the S2-04 R8101 name-group note, and the key-proposal sections of two readings files. They are in `pkg/naples1745/PRIVATE_KEY/`, outside this folder. `SOURCES_v1.0.tsv` (package root) lists every file and where it went.
3. In this folder, `key_A_v1.0.KEY_WITHHELD.tsv`, `key_A_v1.1.KEY_WITHHELD.tsv` and `key_BC_v1.0.KEY_WITHHELD.tsv` keep one row per key value (group kind and confidence) with group, value and evidence replaced by WITHHELD. They show the size of each key and nothing more.

## 2. Hash commitment (SHA-256)

These hashes are inside this package's stamp, so the withheld files can be shown later to have existed, unchanged, at the stamp time.

| File (in PRIVATE_KEY) | SHA-256 |
|---|---|
| work/S2_01/K1_key/S2_01 key INTERNAL v1.0 22Dec2026.json (key A v1.0, frozen 22 Dec 2026 12:38:34 UTC) | a7ba600eaad1ac05c276b688553e57a69d3748418cc727479d32ebd4a1cc3b21 |
| work/S2_02/K2_key_v1.1_proposal/S2_02 key INTERNAL v1.1 PROPOSAL 22Dec2026.json (key A v1.1, frozen 13:25:04 UTC) | 24779a62a8c19153f6cfc650dbfc018bcc48026f66f6f82a3fc2bf0d28251003 |
| work/S2_BC/K2_key_frozen/S2_BC key INTERNAL v1.0 23Dec2026.json (key B/C v1.0, frozen 15:42:47 UTC) | 552b06a6750cbae644f78c5f16df4a795fa90e67471ac058988154cf868284e0 |
| work/S2_BC/K3_key_v1.1_proposal/S2_BC key INTERNAL v1.1 PROPOSAL 23Dec2026.json (not applied to any figure) | 1e2ebcf5f6ac848dc7b8c82c14a50567ce25d1f2b0b7107a822a84ed01d65f68 |
| key_A_v1.0_FULL_v1.0.tsv (values with evidence per value) | a785cc51e5c14571816d7724ac241e0338186591eaa0ab7e31eccbe2ca10c704 |
| key_A_v1.1_FULL_v1.0.tsv | 651569c7ea514f010a843ec776b9ed68ac7cb347e033b84f88e1bc6ad497af10 |
| key_BC_v1.0_FULL_v1.0.tsv | 51ab4637f371e427dcaec0a87b7e5dbee8512d52415f752408aa1df9eb0fbaef |

The three key JSON hashes also appear in the stage stamp manifests listed in `timestamps/STAMP_MANIFESTS_v1.0.md`, stamped on 22 Dec 2026 (UTC).

## 3. Evidence per value (how the private TSVs were made)

1. Made by `scripts_pkgnaples/ledger_keys_stamps_v1.0.py` (lead workspace) from the frozen key files. Each row gives the group, the value, and the evidence: the evidence line written in the key file, where there is one (A v1.0: 43 of 57 values; A v1.1: 82 of 96, counting the v1.0 lines carried over), plus a measured line for every value: its uses in the training text and up to two decoded words that hold it.
2. Key B/C v1.0 has no written evidence lines in its key file. Its rows carry only the measured line, plus the solver note for single-letter groups.
3. Training text used for the measured lines: A v1.0, the S2-01 training transcription (R8142 to R8145); A v1.1, that plus the S2-02 transcription; B/C v1.0, the five training records.

## 4. Read this before filing: the key can be rebuilt from what is NOT withheld

1. [derived] This folder holds the frozen transcriptions AND the first-pass decodes, the score scripts (whose word lists quote decoded words) and the readings. Lined up group by group, a transcription and its decode give the key. Withholding the key files alone does not keep the key private.
2. [measured] A scan of this folder for explicit group-to-value statements found two lines in `work/S2_SENSE_B` (sense_blind_v1.0.txt and sense_v1.0.py, an emendation note of the form "group -> group gives word"). No other explicit statements were found (patterns: group = letter, group -> group, "group": "value", pair/pair letter).
3. So, at filing, one of these must be chosen, and the choice is Malcolm's:
   1. The target is finished and the keys may be disclosed: file the folder as it is, with the private key files added.
   2. The keys are still withheld: file only the transcriptions, the per-letter ledger, the controls and the hash commitment, and keep `work/*/D*`, `readings/`, `translations/` and the score scripts back.
   3. Filing the key is what gets priority: file everything, keys included.

AI-checked; no person has checked this by hand.
