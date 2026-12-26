# bourdeaux1799: Bourdeaux (Berlin) to Agent Van der Goes, 1799-1800 (Nationaal Archief, 2.01.08, inv. 363)

Status: key rebuilt and validated barely on one letter. The key gives about 22 % of the words of 0224R; **its text is known from a clear copy found on 26 Dec 2026 in inv. 204A (issue #4110), not from the key.** Contributed by Brice Dudout (L'Europe chiffrée), 4 Dec 2026.

**The transcriptions, the alignments, the key, the measurements and the reading were made by AI agents (Claude Opus 5.5; Fable 5.2 through the API for the key proposal and the 0224R reading) run by Brice Dudout. No person has checked them.**

## Source

Nationaal Archief, The Hague, 2.01.08 (Ministerie van Buitenlandse Zaken 1796-1810), inv. 363: letters of Bourdeaux, chargé d'affaires of the Batavian Republic at Berlin, to the Agent Van der Goes, 1799-1800. Almost every cipher letter has its clear copy ("Van den Chargé d'aff. Bourdeaux ... (get.) Bourdeaux") bound next to it, so the plain text is known; the work here is to rebuild the code and to test it. **No image is in this repository**, and no crop: the licence of the scans was not checked on the inventory page.

## The code

A legation nomenclator in two parts. Numbers of 1-3 digits carry a mark above them (= ~ v : + " or none). The mark names an alphabetical section (+ A-C, 0 D, = G-M, ~ M-P, v R-V, : W-Z and countries, " names). Numbers grow roughly with the alphabet inside a section. About 1.3 groups per word, syllables, nulls, several homophones for frequent words.

## Files

- `key.tsv`: the 509-code key used in the R4 test (154 codes from table v3, 355 HIGH codes from Fable 5.2). Not a full code: 0224R is covered at about 27 %.
- `transcriptions/`: cipher pages (`fusion/`, one file per page, after two blind passes and an arbiter), the letters used in the tests (`L0*-chiffre.txt`, `N09-chiffre.txt`), the two passes (`passeA/`, `passeB/`), the arbitrations and the hashes of each freeze.
- `clairs/`: transcriptions of the period clear copies (text only), and `alignements/`: group-by-group alignments of cipher and clear copy (training pairs).
- `validation/`: the four pre-registrations with their `.sha256`, `.tsq`, `.tsr` (freetsa.org), the four results, the frozen tables, the scripts, and the Fable key proposal (`fable-key/`). `validation/verify_hashes.py` checks every hash. The files are in French.
- `reading-0224R.md`: the partial reading of 0224R.
- `dudout/berlin-table/`: the Berlin table extended to inv. 255 and 256, and `dudout/berlin-1796-1798/`: the identity tests of that table on inv. 252, 253 and 254 (1796-1798), with their own README.
- `profile.json`.

## Reproduce the R4 result

From the repository root:

    /usr/bin/python3 -I targets/bourdeaux1799/validation/scripts/mesure_v3.py targets/bourdeaux1799/key.tsv targets/bourdeaux1799/transcriptions/L0198-chiffre.txt targets/bourdeaux1799/clairs/L0198-clair.txt 1799 200

Output: `score=0.8571 mots_decodes=42 groupes=171 mots_clair=309 ctrl_max=0.3947 ctrl_moy=0.2542 ecart=0.4624` (same as the frozen result).

## Pre-registered tests (threshold: score >= 0.85, at least +0.30 over the best of 200 permuted keys, at least 40 decoded words)

| letter | score | best control | gap | words | verdict |
|---|---|---|---|---|---|
| N09 (6 Aug 1799) | 0.614 | 0.351 | +0.263 | 57 | failed |
| L0109 (17 Aug 1799) | 0.698 | 0.302 | +0.397 | 63 | failed |
| L0127 (31 Aug 1799) | 0.730 | 0.200 | +0.530 | 259 | failed |
| L0198 = R4 (18 Feb 1800) | 0.857 | 0.395 | +0.462 | 42 | **passed, barely** |

Each rule was hashed and timestamped before the clear copy was opened. R4 used a rule fixed before the Fable proposal came back. One wrong word more on R4 gives 35/42 = 0.833. The 42-word minimum was passed by 2.

## Doubts to keep in mind

- The key is validated on **one short letter** (171 groups). The three earlier letters failed; they show the same code (large gaps over controls) but with too many wrong words.
- The key mixes codes built by Opus agents from about 19 pairs with HIGH codes proposed by Fable 5.2 (an independent AI reading, not reviewed by a person).
- The measuring script `outil.groupes` ignores groups with the double-stroke mark ("), about 1-4 groups per letter (3 of 81 in 0224R). This is why 0224R has 81 tokens in the raw file and 78 in the counts. Not changed after the freeze.
- The Fable run received crops of the 0224R scan; they are not in this repository.
- Short letters have noisy controls (best control 0.395 on R4, 0.200 on L0127).

## Reading of 0224R (see `reading-0224R.md`)

Berlin, 1 July 1800, "Confidentieel", 78 groups, no clear copy. The first 36 groups read as a notice: the inner faces are written with lemon juice, please hold them to the heat; the figures that follow are of no value. The second part (42 groups) builds no sentence. About 22 % of the words are sure (31 % in the first part). The next scan, 0225, is a letter in French in invisible ink (lemon) naming Lombard and Haugwitz: this fits, **as a hypothesis only**. To check: whether the inner faces of the sheet show browned writing.

### The clear copy (26 Dec 2026, issue #4110)

minimumnz found the code clerk's copy of this letter in 2.01.08 inv. 204A, scan 0237 right to 0238 left (`clairs/L0224-clair.txt`,
word by word in `alignements/L0224-align.tsv`). It has the same date and the heading "Confidentieel". Groups 1-36 say: "de twee binnen zyden
zyn met Citroen geschreven. Ik verzoek dezelve over heete koolen te willen houden. de volgende cyffers zyn van géen waarde." So groups 37-81
are padding, as the letter says itself, and the hypothesis above is confirmed. The copy goes on with the French text written in lemon juice, which
the contributor compared with scan 0225 (the review did not): a talk with the Cabinet Councillor Lombard about Dutch neutrality.

Test with the key of 4 December, which was made without this copy: 12 of groups 1-36 have a value of two letters or more, and all 12 stand
in the copy in the right order. Shuffled values reach 10 at most (5,000 tries, mean 6.7). In the padding 3 of 9 fit, no more than shuffled
values reach. The review looked at scans 0237 and 0238 and at 0224; the word-by-word table is an alignment, not a test. No person has checked it.

## Berlin table extended to inv. 255 and 256 (7 Dec 2026, `dudout/berlin-table/`)

Seven more cipher / clear-copy pairs (inv. 255, 1799: N° 1, 4, 28, 30, 41; inv. 256, 1800: N° 60, 98) were added to the
inv. 363 alignments: `TABLE-BERLIN.tsv`, 1,103 codes (436 HIGH). A pre-registered held-out test on N° 26 (inv. 256,
Berlyn 4 March 1800), HIGH codes only: **score 0.875 (35/40), best of 200 controls 0.392, gap +0.483, 40 decoded words:
passed barely** (word count exactly at the minimum). The same code was in use in 1799 and in March 1800.
Departures from the protocol, stated in `dudout/berlin-table/README.md`: the "HIGH only" addendum was chosen after the
leave-one-out development check but timestamped before the table was frozen and before the letter was opened;
DigiCert timestamps because freetsa refused; development clear copies transcribed in one pass.

Hint, not pre-registered: the HIGH table on R1944 (inv. 257, 31 Jan 1801) gives 0.77 on 26 words (gap about +0.46 to
+0.49 depending on the seed), on a transcription no person has checked. A counter-check on R1946 (7 Feb 1801) is not
settled: the `toulon1803` alignment of R1946 disagrees with 24 of 26 shared HIGH codes. See the README.

## Period of use: October 1796 to 1800 (7 Dec 2026, `dudout/berlin-1796-1798/`)

The HIGH Berlin table (`dudout/berlin-table/TABLE-BERLIN-H.tsv`, 436 codes, unchanged) was applied to single letters of
the same legation from three earlier volumes of NA 2.01.08, each under a pre-registration timestamped by DigiCert before
the freeze of the transcriptions (the pre-registrations say "written before any transcription"; the stamps show only that
they precede the freezes, by 1 to 9 minutes, so that declaration rests on the contributor), with the same bars as above (score >= 0.85, gap >= +0.30, >= 40 decoded words) and one run each.
These are identity tests of the code against the period clear copies, **not readings**.

| letter | score | best control | gap | words | verdict by the bar |
|---|---|---|---|---|---|
| inv. 252, N° 34 (23 Apr 1796) | 0.765 | 0.420 | +0.345 | 51 | indeterminate |
| inv. 252, N° 78 (15 Oct 1796) | 0.870 | 0.314 | +0.556 | 77 | same code |
| inv. 253, N° 13 (25 Feb 1797) | 0.921 | 0.310 | +0.610 | 101 | same code |
| inv. 254, N° 3, end of the cipher (16 Jan 1798) | 0.886 | 0.342 | +0.544 | 79 | same code |

With L0198 (Feb 1800) and N° 26 of inv. 256 (Mar 1800), the table scores as the same code at four dates between **October
1796 and March 1800**; nothing was tested between Jan 1798 and Feb 1800, and "in use throughout" is an inference. N° 34 of
April 1796 is **indeterminate at 0.765** (its pre-registration fixed in advance that 0.70-0.85 with a gap >= +0.30 would
be reported "indeterminate by the bar, same code very probable", without changing the verdict); nothing more is claimed
for April 1796.

The table was **not** extended. An extension from inv. 254 (80 additions, PREREG-254c) scored 0.787 on its held-out
letter (N° 76, 4 Sep 1798) and failed; a stricter rule (PREREG-254d) kept 5 codes with an in-sample coverage gain of
+1.5 points against a bar of +5, so its measurement was not run and the extension was abandoned. The five codes are in
`dudout/berlin-1796-1798/inv254/CANDIDATES-NOT-VALIDATED-254d.tsv`, outside `key.tsv`.

Maintainer review (8 Dec 2026, round 22): the tested file is `TABLE-BERLIN-H.tsv` (sha256 c6d91053...), identical in
every freeze list and in `berlin-table/`; it is not `key.tsv` (the 509-code key of inv. 363; its codes enter the table as
one attestation, T363). The table was built on inv. 255/256/363 (1799-1800), so none of the four letters (1796-1798) was
in its training data. All 21 `.tsr` imprints match the stamped files (DigiCert, 7 Dec 2026; the TSA chain was not
verified here). `tools/holdout/check.py` does not cover these tests (they use no `verification/RESULT_vN.json`) and
printed 0 results for the target; the chronology rests on the RFC 3161 tokens alone, and the PR is a single commit. Only
the N° 34 and N° 78 results are themselves stamped (within 30 s of their freezes); the N° 13 and N° 3 results are not, so
for them the order is shown only up to the freeze. Limits of the pre-registration: N° 78 was measured after N° 34 missed
the bar (PREREG-252b, written after that result, so the Oct 1796 pass is the second draw in inv. 252); N° 13's
pre-registration quotes, as known beforehand, that the same table gave 0.79-0.89 on the inv. 254 letters; N° 3
(PREREG-254b) replaced a cancelled PREREG-254, was written after the cipher was frozen and after the contributor had
seen facing pages of the volume, and measures only the end of the cipher; N° 78 passed with 0.870 against a bar of 0.85.
The four measurements replay to the stated figures. Not checked here: the images and the transcriptions.

Method declarations (details in `dudout/berlin-1796-1798/README.md`):
- What the transcribers saw: for inv. 252 and 253, cipher and clear copy by two separate AI agents, the cipher agent
  without table or clear copy; for N° 78 the cipher agent saw the heading and first words of the copy slipped under the
  first page (not transcribed); for N° 34 it also transcribed the end of another letter on the page, excluded before
  decoding by a frozen note. For inv. 254, one pass by the session that ran the test, cipher frozen before the clear
  copy was transcribed, never with the table.
- Clear parts outside the measure: the last 11 lines of N° 78 are in clear in the original; N° 34 may be incomplete (no
  closing formula); for inv. 254 only the end of the cipher was measured, against the whole copy.
- Limits of the score: only groups with a value in the 436-code table count; the score says nothing about the other
  groups; short letters have noisy controls (0.42 on N° 34). No person has checked these transcriptions.

## Weiler 1775 (NA 1.02.20 inv. 686)

The cipher book "Chiffre pour l'Ambassadeur de Weiler 1775" (Dutch legation at Constantinople) was compared with the
Berlin table under a pre-registration (104 predictions, 53 right, best of 200 permuted books 1; indeterminate by its
bar of 0.70): **same dictionary, different edition (53 agreements against 1), not validated as a basis for extending
the table.** The book is not in this repository.

## Possible clear drafts, not searched (issue #4122, 26 Dec 2026)

minimumnz points to 2.01.08 inv. 119 (June to December 1798): the ministry's secret outgoing letters in clear, with "In Cyffer" in the margin of
those sent in code. Scan 0090 left, opened in the review, is such a letter to Bourdeaux, No 144, 23 October 1798. Inv. 120 to 125 go on to 1804. If the coded
letters sent to Berlin survive, these books would give more pairs for the key. Nobody has looked for them yet.

## Related codes

- **R1944** (inv. 257, 31 Jan 1801, read by Daniel, `targets/R1944`): in an exploratory comparison (not pre-registered), 7 of 10 shared codes agree. A hint of one Berlin code in 1799-1801, not a proof.
- **Croiset 34313** (`targets/toulon1803`): 12 shared codes, 0 agree. Different code.
- **R1941** (Spaen, 1808): no marks, groups 15-1339: another system.

## Prior art

Free as far as checked on 4 Dec 2026 (origin/main 0bf2c7e342): nothing for inv. 363 in catalogue.json, research/leads.json, targets, or the PRs and issues. See the PR text.

Re-checked in the maintainer review of 8 Dec 2026 (issue #1516): inv. 363 and inv. 252-256 are not in the local DECODE list (`research/nationaal_archief/decode_dutch.json`: the 2.01.08 records are R1943, inv. 325, and R1944-R1946, inv. 257) nor in Cryptoole (inv. 257 and 318 only). Brice Dudout is therefore credited `new cipher` for bringing these volumes in (CONTRIBUTING "How credit is recorded", #969); not `new cipher with solution`, since no document is read.

## Transcription doubts

- 633+ (0224R, group 1) - read: 633 with mark + (marked `633+?` in the transcription); checked: decode only (the reading file asks whether the mark is v or +); no image in the repository, unresolved
- 927+ (0224R, group 31) - read: 927 with mark + (marked `927+?`); checked: decode only; unresolved
- 275" (0224R, group 54) - read: 275 with the double-stroke mark; the reading file asks whether the mark belongs to 275 or to 634; checked: decode only, unresolved
- 27" (0224R, group 41) - read: 27 with the double-stroke mark; checked: decode only, unresolved
- 459 and 632v (0224R, groups 80-81) - read: as transcribed; flagged for review in the reading file; checked: decode only, unresolved

## Remaining gaps

- 0224R, second part (groups 37-81) builds no sentence: padding by the letter's own words (clear copy in inv. 204A, issue #4110). Nothing left to read there.
- 0224R sure-word count: settled 6 Dec 2026 at 15 of about 67 word units (0.22, not the 0.09 of review round 10). The nine words behind `fable-HIGH` labels (zyn, met, geschreven, ik, dezelve, te, ter, van, der) use codes that also stand with the same value in `validation/TABLE-entrainement-v3.tsv` (aligned from the clear copies, rule H), so the key gives them. Still below the read bar. Blocker for more: `no-key-material` (more aligned pairs to test codes that rest on one occurrence).
- The key is validated on one short letter (L0198, 171 groups, passed barely). A second held-out test with the extended Berlin table (`dudout/berlin-table/`, N° 26 of inv. 256, 7 Dec 2026) also passed barely (40 words, at the minimum). A longer held-out passage, the end of N° 27 of inv. 256 (scans 0325R-0327L), was measured on 23 December 2026 when its clear copy was found next to it: 0.848 on the main part (bar 0.85, failed by one word), 0.885 on the whole (122 words).
- The physical check (do the inner faces of the sheet show browned lemon-juice writing?) needs the original: blocker `physical-access`.
- The 0224R scan has 3 groups with the double-stroke mark that the measuring script skips (78 counted, 81 in the file).

## Escalation

- Siblings: the other cipher letters of inv. 363 have clear copies and were aligned (about 19 pairs); 0224R is the only one without one in this volume. Its clear copy is in inv. 204A (issue #4110).
- Known keys: R1944 (inv. 257, 1801) shares 7 of 10 codes in an exploratory comparison; toulon1803 (Croiset) does not match. Not yet used to extend the key.
- Retry: a second held-out letter, and an independent re-run of the HIGH codes, are untried.


## Review note (5 Dec 2026, claims review) and ruling (6 Dec 2026)
The `fable-HIGH` label in key.tsv records who proposed a code. The 11 codes behind zyn, met, geschreven, ik, dezelve, te, ter, van and der also stand with the same values in `validation/TABLE-entrainement-v3.tsv`. Ruling by the maintainer's delegate under the 19 Nov 2026 bar (only sure words count; probable, restored, supplied and unvalued are holes): the key gives these words, so they are sure. Recounted from `reading-0224R.md` section 2: 15 sure words of 67 units = 0.224 (6 words labelled v3, 9 labelled fable-HIGH; -grond- is Fable-only and ge- a fragment, not counted). Earlier figures kept as history: 0.22 (contributor), 0.09 (review round 10, Fable-labelled counted probable). `outcome.class` stays `not read`; the text stays `decoded, not read`.
