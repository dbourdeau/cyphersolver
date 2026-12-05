# PREREG H3: a third held-out test of the frozen Zabłocki key v8 on the 1793 overlay pairs of AGAD ZbPop 21. v1.0 4Dec2026

Written by an AI agent (Claude Opus 5.5) on 4 Dec 2026 (Brisbane) AFTER the header check of the candidate pieces
(full-size header strips only, HEADER_CHECK_H3.tsv, H3_HEADER_NOTES.md) and BEFORE any H3 pack is built, any H3 cipher or
clear page is copied, and any H3 page is decoded, converted, measured or scored. No person has checked it. PRIVATE
until posted. Frozen with this folder (md5 + sha256 + date -u in one command: FREEZE_PREREG_H3.txt) and stamped
(stamps/: RFC 3161 and OpenTimestamps). Its sha256 is to be posted on #1023 before any pack is built.

## 1. What is tested, and what is not changed

- **Key**: key v8, frozen: freeze_v8/key_v8.tsv sha256 f90fb1b2c1577a71cc610aa2164e5175afbe45acda89417d21a38df68f57cf82
  (md5 faef795c...), key freeze manifest SHA-256 da1f35c4f172ff7d8e870f059218a0c336580bef88fb0e22c673df7e1683d53b
  (RFC 3161 2026-12-04T00:57:42Z). For measure.py: key_v8_SP.tsv (export_key.py v1.0, md5 103fe87b08e55ac33dd585a7fdb521ff,
  1,415 S/P codes). Key v8 is the last key version the protocol allows (PROTOCOL_v7_prereg.md section 1). H3 builds no
  key and changes no key value; nothing learnt from H3 enters any key.
- **Standing**: PROTOCOL_v7_prereg.md (md5 ce7dc92f926b15f95f66f4e946bbb183, sha256 79b18097...41ca3f; frozen in
  MANIFEST_v7_prereg.sha256 d5513523...) planned two sets (H1, H2) and "no new draw". H3 is not a draw and not a key
  round: it is an extra held-out test of the same frozen key on every eligible piece of a new source, written after the
  H2 result was known. It is reported as its own set, beside H1 and H2, and changes neither.
- **Second question**: whether Zabłocki's System A (as key v8 has it) is still in use after March 1793. Every despatch
  so far tested in 1793 is of Jan-Mar 1793 (Nos 302, 303, 309, 312). H3 runs from 2 Mar to 15 Oct 1793 (section 7).

## 2. The pieces (fixed list; no swap, no replacement, no addition)

Source: ZABLOCKI_MORE_SURVEY_v1.0_4Dec2026.md, section A, grade A (Nos 308, 310, 311, 316, 317, 318, 319, 324, 328,
334, 337, 338, 339, 340, 344). Header check: HEADER_CHECK_H3.tsv (md5 in FREEZE_PREREG_H3.txt).

| No | date (both headers) | header check | eligibility E1 | H3 |
|---|---|---|---|---|
| 311 | 2 Mar 1793 | PASS | ok | **yes** |
| 316 | 23 Mar 1793 | PASS | ok | **yes** |
| 317 | 26 Mar 1793 | PASS | ok | **yes** |
| 318 | 30 Mar 1793 | PASS | ok | **yes** |
| 324 | 20 Apr 1793 | PASS | ok | **yes** |
| 325 | 23 Apr 1793 | PASS | ok | **yes** (added, see below) |
| 328 | 18 May 1793 | PASS | ok | **yes** |
| 334 | 11 Jun 1793 | PASS | ok | **yes** |
| 337 | 2 Jul 1793 | PASS | ok | **yes** |
| 338 | 16 Jul 1793 | PASS | ok | **yes** |
| 339 | 24 Aug 1793 | PASS (no number written on either side; identified by order and folio) | ok | **yes** |
| 340 | Aug 1793, day blank on both | PASS | ok | **yes** |
| 344 | 15 Oct 1793 | PASS | ok | **yes** |
| 308 | 16 Feb 1793 | PASS | FAIL | no |
| 310 | 26 Feb 1793 | FAIL (clear sheet has no heading) | FAIL | no |
| 319 | 2 Apr 1793 | FAIL (no clear sheet found) | ok | no |

H3 = **13 despatches**: 311, 316, 317, 318, 324, 325, 328, 334, 337, 338, 339, 340, 344.

- **E1 (eligibility, carried over from HELDOUT_H1_H2.md candidate rules (1) and (5))**: a piece is out if its text, or the
  text of a number-neighbour (No +-1), is in key v8's training. The 1793 despatches in key v8's lineage are Nos 302 and 303
  (tests now in the key, POOL_ALL.tsv) and No 309 (treated as training by HELDOUT_H1_H2 rule (5)). So 308 and 310 (neighbours of 309) are out; HELDOUT_H1_H2 rule (3) already named both.
  No 311 is in: its neighbour No 312 is the H1 test, whose ledger was not entered in key v8 (freeze_v8/BUILD_COMMAND.txt,
  "H1 ledgers not entered"), and No 310 is not in training. Rule (3) lists 311 among neighbours kept out of training
  because of No 312; that is a training bar and does not bear on a test of a frozen key. No 307 (tranche 5) is not in
  key v8 (the v8 build aligned the T3+T4 pairs only); no H3 piece neighbours it.
- **No 325 added**: the survey's grade A row "No 324" (cipher s97-99, clear s100-104, "strip reads N° 325, 20 Avril")
  held two despatches. No 324 (cipher s97-99) has its own clear sheet (folio 85) and passes; the clear sheet the survey
  saw on s100-104 is mostly No 325's (folio 88), and No 325's original is on s100R/s104R. No 325 is taken in because it is
  the other half of a grade A row, its header check was made by the same key-blind method, and nothing about its text was
  known when it was taken in. If this addition is not accepted, No 325 is dropped before posting (re-freeze as v1.1);
  it is never dropped or swapped after posting.
- Neighbours inside H3 (316-318, 324-325, 337-340) are each scored alone, never pooled (as H1 Nos 240/241).
- A piece that turns out, at pack time or in copying, not to be what the header check says (wrong pages, no cipher
  groups at all, clear copy of another despatch) is reported as FAILED with the reason. It is not replaced.

## 3. Pack rules (one side per pack; crops at the overlay boundary)

Packs are built by a key-naive packing agent with a copy of h2/scripts/make_packs_h2.py (md5 59b1ee5f...) as
make_packs_h3.py: same gutter cut, same templates (templates/BRIEF_CIPHER.md md5 e87a92105b09da38f8ea8d59ff614c49,
BRIEF_CLEAR.md md5 df75a4d0de9e731a0fbc4f71df65c35d) with the H2 added Rules bullet (crop_*.png scratch files), the
H1 No 312 wording for ZbPop 21 (volume, prefix z21_), same zips, index packs/PACKS_H3.tsv (source and file sha256).

- **P1 One side per pack.** A cipher pack holds only images of the cipher original; a clear pack only images of the
  Warsaw clear sheet(s). No image in a pack may show a written line of the other side.
- **P2 Overlay crop.** On a scan where a clear sheet lies on a cipher page, the clear pack gets a crop cut inside the
  sheet's own edges (box set on a 300 px layout, inset at least 1% of scan width from each sheet edge). Any cipher group
  or line of the page underneath that still shows inside the box (e.g. where the sheet is narrower than the page, or at
  a corner) is painted out in white; each painted box is logged in PACKS_H3.tsv. The cipher pack never uses an overlay
  scan: it uses the next scan(s) where the original page is uncovered. If a stretch of a cipher page is never seen
  uncovered, the uncovered part is given and the brief says which part is covered; nothing is restored.
- **P3 Pages fixed by folio before packing.** The provisional page plans in HEADER_CHECK_H3.tsv are fixed by the pencil
  folio numbers (top right, header band only) and the layout images, and written into PACKS_H3.tsv before any copy:
  cipher pack = the uncovered pages of the original from its header to the page before the next despatch's header (left
  page of the next header's scan given if it is not blank at layout scale, as H2); clear pack = the headed sheet (front
  and back) plus every headless continuation sheet whose folio lies between that sheet and the next despatch's
  original, wherever it was photographed (No 316: folio 52 on s65R; No 317: folio 56 on s69R; No 318: folio 62 on s75R;
  Nos 324/325: folios 85-88 on s100-s103). Sheets with their own heading of another kind (German news, "Auszug", slips,
  folios 58-59 and 64-67) are not given. PACKS_H3.tsv and the packs are stamped before any copy is made.
- **P4 Briefs.** Templates verbatim except: the z21 wording of H1 No 312; for a clear pack, a crop note "This image is
  cut from a scan on which the sheet lay on another page; text outside the sheet was cut or painted out"; for Nos 339
  and 340, the header as written (number blank / day blank), not the inferred value.

## 4. Blind copy method (= H1/H2)

- Each despatch: a key-naive cipher copyist and a separate clear copyist, each in an empty working folder with only its
  pack and self-contained brief: no key, no other pair, no H3 notes. Each copy frozen by the copyist with one command
  (`(md5sum FILE; date -u) > FREEZE_...txt`) and the returns stamped before conversion.
- Doubts are marked; a third key-naive reader may settle them on the image BEFORE the freeze. After the freeze nothing
  is re-read (A13); a group ending in '?' is no value.
- A blind second cipher copy may be made and scored once beside the first; the first is the figure of record.

## 5. Input rules

H2-1 to H2-6 (H2_INPUT_RULES_v1.0_4Dec2026.md, md5 e3d76c4ec3403e67faee5129656e834a, sha256 c4a1333f...41ca3f) carry
over unchanged with the H3 facts filled in at conversion: H2-1 clear copy = the numbered despatch only, by cut_clear.py
v1.0 (md5 a2edcbea2d4b63624d51d1376c067c11); H2-2 no further cut on either side, clear passages of the cipher copy stay
in the reference; H2-3 A12 glimpse specs = first two written lines of every clear scan after the heading scan; H2-4 key
files; H2-5 converter to_holdout.py v1.0 (md5 6e08954287ccba71a27a7ef3114c9826) as written, interlinear lines kept
where placed, splits as frozen, A8/A9/A10/A11/A13 as before; H2-6 a ' #' inside a clear line is cut by the converter as
written, reported, not compensated. New rules, fixed now:

- **H3-7 Overlay crops.** The clear and cipher inputs come only from packs made under P1-P3. A painted-out box or a
  covered stretch is not text; nothing is supplied for it. Covered cipher that is never seen uncovered is a gap in the
  cipher copy (no groups), reported per despatch.
- **H3-8 Continuation sheets.** A headless continuation sheet given by P3 is part of its despatch's clear copy and goes
  into its reference and clear stream; A12 treats each such sheet's scan as a continuation page ('[s<scan>]:2').
- **H3-9 Clear copy may be partial.** The Warsaw sheets may be full clear copies or decipherments of the cipher
  passages only. Either way the reference is the whole clear copy after H2-1, as written; no matching against the cipher
  copy (H2-2). A sheet that is plainly a different despatch is a FAIL (section 2), not a cut.
- **H3-10 Mixed pages.** Clear French on the cipher original (common in 1793: headings, opening and closing paragraphs,
  braced inserts) is handled as H2-2: '#' summary lines or breaks, no cut, flagged where the char figure carries a loss.
- **H3-11 Blank number or day.** Nos 339 and 340 are named by the number fixed here; the blank in the header is copied as
  blank and changes nothing in scoring.
- **H3-12 Exposure.** H3_HEADER_NOTES.md lists what the packing agent saw beyond header strips. Clear lines seen on
  continuation pages are covered by A12; lines seen on heading pages (Nos 324, 325 and 340, items 8-10) are reported, not
  compensated (as H2-3). Cipher lines seen (items 1-3) do not touch the clear stream and are noted only. Any further
  exposure at pack time is logged in the pack notes before the copies are made.

## 6. The measure (binding rule = PROTOCOL_v7_prereg.md section 4, unchanged)

- **Pass, per despatch**: scorer A (scorer_A.py md5 f6159b86220f9c0ecd87148df6452108, zcommon.py md5
  25d9573304d72c2ea995f12d47f30295, rules A1-A16 of FREEZE_v6_2.txt md5 eb6116b999f58a4d03b4a31ebd233001) R = S+P
  strict hit rate (A15) >= 65%, AND rank 1 of 5,001 (no shuffle at or above the real key) in all four A14 runs: key
  shuffles and ciphertext shuffles at random.seed(20261112) and random.seed(7). Scorer A uses key_v8.tsv (status column).
- **Reported beside it**: measure.py (tools/holdout at upstream 64a0ad9f3, sha256 ab658a55...a0909d), metric char,
  threshold 0.50, margin 0.25, 1,000 controls, seed 20261112, one PROTOCOL_v8_H3_No<N>.json per despatch (13 files in
  verification/, frozen now with this file). VALIDATED = score >= 0.50 and >= best control + 0.25.
- If scorer A's pass and the measure.py verdict disagree for a despatch, the despatch is reported as **SPLIT**, not as
  passed. Never pooled: no set-level hit rate is a claim. 90% is a target, not a gate.
- Also reported per despatch (all lines, as PROTOCOL section 4): R strict; R with A12 lines removed; short values out
  (A6); S+P+T (never the claim); precision; K; the miss table classes of MISS_TABLE.md; the size of any H3-7 gap.
- Order: convert all 13 (H3 input notes written before conversion); freeze.py manifest MANIFEST_v8_H3.sha256; post its
  sha256 on #1023 as its own comment; then one measure.py run (`--issue-comment=<URL>`) and one scorer A run per
  despatch; `check.py --online` must print `result: valid`. No re-run, no re-copy after a result is seen.

## 7. System A after March 1793 (stated now, read from the per-despatch results only)

- Each despatch tells only about its own date. A PASS at date D = key v8's System A in use at D.
- A despatch that fails rank 1 in any A14 run is "key v8 does not fit at D". It is not, on its own, evidence of a new
  system: a short or badly covered cipher can fail.
- "System A runs to at least D" is said for the latest D with a PASS. "A change of system between D1 and D2" is said
  only if every H3 despatch after D1 fails rank 1 while those up to D1 pass, and the cipher copies after D1 hold at
  least as many groups as the median of those before (so shortness does not explain it). Otherwise the result is
  reported as mixed, despatch by despatch, with no claim of a change. The Grodno Sejm (from June 1793) is context only.

## 8. Limits

- The header check rests on full-size header strips and 180-300 px layouts; page plans are fixed at pack time by P3.
- No 339's number and No 340's day are blank on both sides; the pairing rests on order, folio and the received notes.
- Some exposure of cipher and clear lines occurred during the header check (H3_HEADER_NOTES.md); the key is frozen, so
  it cannot have shaped the key, but A12 covers only part of the clear-side exposure.
- H3 was designed after the H2 result was known. It tests the same frozen key; it cannot change H1 or H2.
- Everything here is an AI agent's work; no person has checked it.
