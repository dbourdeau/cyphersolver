# PROTOCOL v7 pre-registration: Zabłocki later Berlin code (System A), key v7 and v8 held-out tests. v1.0 4Dec2026

Written by an AI agent on 4 Dec 2026 (Brisbane) before any new pair was fetched or opened and before key v7 exists. No person has checked it. PRIVATE until filed. Frozen with this folder (MANIFEST_v7_prereg.sha256 by tools/holdout/freeze.py; md5 list + date -u in FREEZE_PROTOCOL.txt; RFC 3161 and OpenTimestamps stamps in stamps/).

## 1. What will be tested

- **Key v7** (one build) on **held-out set H1**: Nos 240, 241, 312, 123, 178, 183 (HELDOUT_H1_H2.md, md5 ad9d44bfc0fa4f0d850fdd180090a7ee, sha256 332bcbcc53d8ee003afd0fba5e0976f45bce1a081bc9e86d212e0767d653441f; its stamp manifest sha256 f308beea367a3dc4ab22a23bc2d4fb220d5906f1568a34f4e7de3327f132f10b).
- **Key v8** only if the miss table of the v7 test shows a fixable cause, tested once on **H2**: Nos 239, 243, 246, 113, 125, 196. Cap: two key versions (v7, v8). No third round, no new draw.
- Each despatch is scored on its own. Nothing is pooled for a claim.

## 2. The key

- Key v7 is built from aligned evidence only: the key v6.3 lineage (key_v6_3.tsv, md5 6a3f58f392b2b6c63acf9ce8f2aa0b04, and its evidence and input files), plus No 301, plus the ledgers of the spent tests now in training, plus the new training pairs of TRANCHES.tsv. The 140 reader-guess values of key v6.4 and the 71 hand rows are NOT in v7; they stay a separate prediction list at grade I.
- Two-context rule unchanged: S and P need two or more agreeing aligned contexts; T one context; N seen without value. Alphabetical audit as in build_v6_3/build_v6_4 (order model syll_init, protect 4), instability reported per build.
- The build script, its flags and every input file are frozen with key v7 and their hashes posted on #1023 before any H1 page is opened.
- For scoring, export_key.py v1.0 (md5 103fe87b08e55ac33dd585a7fdb521ff) writes key_v7_SP.tsv (S and P only).

## 3. Transcriptions of the held-out pages

- Each H1 despatch: a key-naive cipher transcriber and a separate clear transcriber, each in an empty working folder with a self-contained brief (packs: BRIEF_CIPHER.md, BRIEF_CLEAR.md), no key, no other pair. Each file frozen (md5 + date -u in one command) and stamped.
- Header check first (number and date on both sides, header strips only). A failed pair is reported as failed and replaced by the fixed order in HELDOUT_H1_H2.md (seed 20261208).
- Doubts: the transcriber marks them; a third, key-naive reader may settle them on the image BEFORE the transcription is frozen. After the freeze nothing is re-read (A13); a doubtful group counts as no value.
- A blind second cipher transcription may be made and scored once beside the first; the first pass is the figure of record.
- Converter: to_holdout.py v1.0 (md5 6e08954287ccba71a27a7ef3114c9826, sha256 294ba5e957301fe97fe975e742a79b76cbdd7fdd34ee78bf8886264992682041). Mechanical only; it reproduces byte for byte the frozen scorer inputs of the spent tests No 70 (cipher d3ab1aa8..., clear da3410ee...) and No 301 (cipher 927838a5...), checked 4 Dec 2026.

## 4. Scorer of record and the binding claim

- Scorer A: scorer_A.py md5 f6159b86220f9c0ecd87148df6452108 (sha256 09d2d346...0023fcd), with zcommon.py md5 25d9573304d72c2ea995f12d47f30295. Rules A1 to A16 exactly as in FREEZE_v6_2.txt (md5 eb6116b999f58a4d03b4a31ebd233001). A12 applies to each H1/H2 despatch's clear continuation pages (header strips showed their top lines at thumbnail size).
- **Pass, per despatch (binding)**: R = S+P strict hit rate (A15) >= 65%, AND rank 1 of 5,001 (no shuffle at or above the real key) in all four A14 runs: key shuffles and ciphertext shuffles at random.seed(20261112) and random.seed(7). Never pooled.
- 90% is a stated target, not a gate.
- Reported for each despatch, all lines: R strict; R with A12 lines removed; short values out (A6); S+P+T line (never the claim); precision; K (A15); the miss table classes of MISS_TABLE.md (unseen bare, unseen lettered, T right, T wrong, wrong P, wrong S, doubt, null/mark).
- Grade map for the write-up (to be checked against README Conventions before filing): S -> H, P -> C, T -> M, reader guess or alphabetical window -> I. Only S and P count towards R.

## 5. Registry-format measurement (tools/holdout)

- tools/holdout at upstream commit 64a0ad9f3 (3 Dec 2026): measure.py sha256 ab658a5519e3c36bbde73d112c31498e59c8d6bea967ed58eb7dfcbf19a0909d; freeze.py 02cfa0959c712a5e3ebd094d0cbb2ab60268f31ff1ace8ce9a2916c69d7e9a12; gitstate.py 99094c8d463e0b25c3d21243be68a3e2e5d9633e2f83b31d3c170021ad0058bf; check.py 29128d8c0627ef81d9efd15e7f7687351054ae5935751af1b1eeda5ed293ae5b.
- One PROTOCOL_<kv>_<set>_No<N>.json per despatch (12 files in verification/, frozen now; the later MANIFEST_v7_H1.sha256 and MANIFEST_v8_H2.sha256 will name them unchanged).
- Metric **char** (difflib letters against the clear copy as independent plaintext; the "group" metric needs a 1:1 reference built with the key, which would not be independent). threshold 0.50, margin 0.25, 1,000 controls, seed 20261112. Verdict VALIDATED = score >= 0.50 and >= best control + 0.25.
- Calibration, made before this freeze on the eight SPENT tests only (dry runs; CALIBRATION_char_spent.tsv): real keys 0.536 to 0.805; best of 1,000 controls 0.215 to 0.296. The README's usual margin 0.30 would fail No 303 (0.536 against 0.2455 + 0.30 = 0.5455) although its R was 79.3%; hence 0.25. Stated here before any new page is opened.
- Order of steps: freeze.py manifest; post its sha256 as its own never-edited comment on #1023 with the manifest path targets/zablocki1780/verification/MANIFEST_v7_H1.sha256, the exact commands and the hashes of scripts and inputs; then `measure.py PROTOCOL_v7_H1_No<N>.json --issue-comment=<URL>` once per despatch and scorer A once per despatch; `check.py --online` must print `result: valid`.
- If the measure.py verdict and the binding R disagree for a despatch, both are reported and the despatch is reported as split, not as passed.

## 6. Exclusions and fixed choices

- A8 marks (3371, 3373-3375, 3377-3383) counted only. A9/A11 second line only. A10 wavy underline: score with and without. Decoder rules N1 to N12 (key_v6_4_decoder_notes.tsv, md5 92103f6c780233add8568bfafc051690) govern reading files of the 37, not scorer A.
- No H1 or H2 page (beyond header strips) is opened until its key is frozen, stamped and its hash posted. Neighbours (No +-1) of every H1 and H2 despatch are out of training.
- Failed pair: reported, replaced by the fixed order; a failed pair is never re-drawn by another seed.

## 7. Limits

- Calibration used the spent pairs' frozen inputs, so the char threshold is tuned to this nomenclator on those eight tests.
- The held-out pairs rest on thumbnail header strips (No 312 on a 520 px preview).
- Everything here is an AI agent's work; no person has checked it.
