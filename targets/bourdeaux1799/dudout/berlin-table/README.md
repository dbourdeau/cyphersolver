# Berlin code table, 1799-1800 (NA 2.01.08 inv. 255, 256, 363): one pre-registered held-out test, passed barely

Contributed by Brice Dudout (L'Europe chiffrée), 7 Dec 2026. **The transcriptions, alignments, table and measurements were
made by AI agents (Claude Opus 5.5) run by Brice Dudout. No person has checked them.** No image and no crop of the
Nationaal Archief scans is in this folder (licence not checked on the inventory pages; the scans stay private).

## What this adds to `bourdeaux1799`

The key in `../../key.tsv` was built on inv. 363 only and validated on one short letter (L0198). This folder extends it
with seven new cipher / clear-copy pairs from two further volumes of the same correspondence, Bourdeaux (Berlin) to
Van der Goes:

- inv. 255 (1799): letters N° 1, 4, 28, 30, 41;
- inv. 256 (1800): N° 60 (7 Jun 1800) and N° 98 (18 Nov 1800);

and tests the resulting table on a letter of 1800 that was never opened before the table was frozen.

## Result

| | value | threshold |
|---|---|---|
| score (LCS of decoded words against the clear copy / decoded words) | **0.875** (35/40) | >= 0.85 |
| best of 200 permuted-key controls (seed 1800) | 0.392 (mean 0.258) | |
| gap | **+0.483** | >= +0.30 |
| decoded words | **40** | >= 40 |
| groups measured | 188 | |

Held-out letter: **N° 26, Berlyn 4 March 1800** (inv. 256, cipher scans 0327 right + 0328 left, clear copy 0328 right -
0329 left). Raw output: `validation/RESULTAT-BERLIN.txt` (single run, 7 Dec 2026 08:57:53 UTC).

**Passed barely.** The word count is exactly at the minimum (40) and one wrong word more gives 34/40 = 0.85, still at the
bar; two more fail. One short letter only. Reading: the code used in 1799 (inv. 255, 363) is still the one used in
March 1800 (inv. 256).

## Departures from the protocol (stated in full)

1. **Addendum "HIGH only", chosen after seeing development results.** `PREREG-BERLIN.md` named the HIGH+MED table
   (`TABLE-BERLIN-HM.tsv`) as the one to measure. In the leave-one-letter-out check on the seven development pairs,
   HIGH+MED gave 0.69-0.82 (under the bar) and HIGH alone 0.84-0.92. The addendum (`PREREG-BERLIN-ADDENDUM.md`) switched
   the measured table to HIGH only (`TABLE-BERLIN-H.tsv`). The addendum was hashed and timestamped (08:41:40 GMT)
   **before** the table was frozen and **before** any half-page of the held-out letter was opened, and nothing else
   changed (letter, thresholds, script, seed, number of controls). It is a stricter table, not a looser bar, and the same
   choice as the R4 test of `bourdeaux1799`; but it is a choice made after looking at development scores.
2. **Timestamps by DigiCert, not freetsa.** freetsa.org refused both requests ("Error during serial number generation",
   `validation/freetsa-essais.log`, the refused replies are kept as `*-freetsa-REJETE.tsr`). RFC 3161 timestamps from
   DigiCert instead: `PREREG-BERLIN.md` (sha256 ccb3d1ec...c5f2) at **08:19:53 GMT**, the addendum (a9c71cb3...f6b6) at
   **08:41:40 GMT**, 7 Dec 2026. Check with `openssl ts -reply -in <file>.tsr -text`.
3. **Development clear copies in one pass only.** The clear copies of the seven development pairs (`clairs/N41`, `P1-P4`,
   `Q1`, `Q3`) were transcribed once, not twice. Their cipher pages had two blind passes and an arbiter (25
   disagreements, `transcriptions/arbitrage-dev.tsv`). The held-out letter had two passes for the cipher (616/629 groups
   agree on the six half-pages, 13 settled by the arbiter, `transcriptions/arbitrage-B256.tsv`) and two passes for the
   clear copy (`clairs/B256-copie-26-passe1.txt`, `-passe2.txt`; 11 differences, one settled on the image).
4. **Cut of the held-out letter.** The six cipher half-pages chosen held the end of an earlier letter (0325R-0327L, its
   heading outside the zone, no clear copy found) and then N° 26. By the rule fixed in the pre-registration, only N° 26
   was kept: hence 188 groups and the 40-word margin. One composite mark (`786=*`) is skipped by the script.
5. P4 (N° 30): two lines of cipher on 0132R were not transcribed. A possible duplicate between inv. 256 and the 1800
   letters of inv. 363 was not checked; it would not change the verdict.

## Table

`TABLE-BERLIN.tsv`: **1,103 codes** (436 HIGH, 530 MED, 137 LOW), columns code, value, class, n (attestations of the
value kept), N (attestations of the code), letters, conflicts. Rule (fixed in the pre-registration): HIGH = n >= 2 in at
least two letters and n/N >= 0.8; MED = n/N > 0.5; LOW = the rest, never measured. The validated table of `bourdeaux1799`
(`validation/TABLE-fusion-v3-fable.tsv`) counts as one attestation "T363". 24 codes are attested only in inv. 255/256.
`TABLE-BERLIN-H.tsv` (HIGH, measured) and `TABLE-BERLIN-HM.tsv` (HIGH+MED, frozen, not measured) are extracts.

## Hint on R1944 (inv. 257, 31 Jan 1801): a hint, not a reading

Outside the protocol (not pre-registered), the HIGH table was applied to the code groups of `targets/R1944`
(Daniel's transcription, mark ^ read as v) and compared with the period clear copy of that letter:
**0.769 on 26 decoded words**; best control 0.28-0.33 depending on the seed (gap +0.44 to +0.51; +0.46 with seed 1800,
+0.49 with seed 1801); most of the 115 groups stay undecoded. Distinctive words come out where the clear copy
has them (veronder- stelt, nieuw, over te, worden). This suggests R1944 is in the same Berlin code, but the measure is short,
was not pre-registered, and rests on a single AI transcription that no person has checked. Files: `r1944-hint/`.

**Counter-check, unsettled.** R1946 (Bourdeaux, 7 Feb 1801), aligned group by group in `targets/toulon1803`
(`R1946_alignment.tsv`), does not agree with this table: of the 26 HIGH codes that stand in that alignment with
confidence "high", 2 have the same value and 24 differ. A decode-against-clear score is 0.76 on 29 words (gap +0.34),
0.79 on 42 words if their double mark is read as our two dots, but it rests on frequent short words. Either R1946 is in
another code, or one of the two alignments is wrong on those codes. `r1944-hint/RESULT-R1946-check.txt`.

## Reproduce

From the repository root:

    B=targets/bourdeaux1799/dudout/berlin-table
    /usr/bin/python3 -I $B/scripts/mesure_berlin.py $B/TABLE-BERLIN-H.tsv $B/transcriptions/B256-0325-chiffre.txt $B/clairs/B256-0325-clair.txt 1800 200
    # score=0.8750 mots_decodes=40 groupes=188 mots_clair=298 ctrl_max=0.3922 ctrl_moy=0.2575 ecart=0.4828

    # rebuild the table (sha256 7a91ca2f...10b7, as frozen in validation/GELS-BERLIN.sha256)
    /usr/bin/python3 -I $B/scripts/construit_table.py /tmp/T.tsv targets/bourdeaux1799/validation/TABLE-fusion-v3-fable.tsv targets/bourdeaux1799/alignements/*-align.tsv $B/alignements/*-align.tsv

    # R1944 hint
    /usr/bin/python3 -I $B/scripts/mesure_berlin.py $B/TABLE-BERLIN-H.tsv $B/r1944-hint/R1944-groups-caret-as-v.txt $B/r1944-hint/R1944-clear-copy.txt 1800 200

`scripts/table_v3.py` and `scripts/outil.py` are copies of `../../validation/scripts/` (same hashes), so that
`construit_table.py` runs from here; in `GELS-BERLIN.sha256` they are listed as `../scripts/table_v3.py`. The
image-cropping scripts (`crop_berlin.py`) are kept for their frozen hashes; the images are not here.

## Files

- `validation/`: pre-registration, addendum, `.sha256`, `.tsq`/`.tsr` (DigiCert; freetsa refusals kept), freeze list
  `GELS-BERLIN.sha256`, raw result, the transcription and arbitration rules, and `BILAN-BERLIN.md` (full report, French).
- `transcriptions/`: cipher of the held-out letter (`B256-0325-chiffre.txt`, frozen before the clear copy was opened),
  the six half-pages, the seven development ciphers, passes A and B, disagreements and arbitrations.
- `clairs/`: clear copies (text only). `alignements/`: the seven development alignments (same format as `../../alignements/`).
- `scripts/`: table construction, extracts, automatic alignment, pass fusion, measurement.
- `r1944-hint/`: R1944 groups and clear copy as used, decode, results; R1946 counter-check.

All files except this README are in French, as written during the work.
