# Berlin code in 1796-1798 (NA 2.01.08 inv. 252, 253, 254): pre-registered identity tests

Contributed by Brice Dudout (L'Europe chiffrée), 7 Dec 2026. **The transcriptions and measurements were made by AI (a Claude Fable 5.2
session and the Claude agents it started: Claude Opus 5.5 agents for inv. 253; the Fable session itself for the
inv. 254 cipher and clear copy; the model of the inv. 252 agents is not recorded in the files), run by Brice Dudout.
No person has checked them.** No image and no crop of the Nationaal Archief scans is in this folder: the scans stay private.

## What this adds to `bourdeaux1799`

The Berlin table of `../berlin-table/` (`TABLE-BERLIN-H.tsv`, 436 HIGH codes, rebuilt on 1799-1800) was applied, unchanged,
to single letters of the same legation (Bourdeaux at Berlin to the Batavian authorities) from three earlier volumes, each
time with a pre-registered rule, one run, and the period clear copy of the letter as the reference. These are **identity
tests of the code, not readings**: every letter tested has its clear copy in the volume, so its content was already
readable in the period.

Nothing here changes `../../key.tsv` or `../berlin-table/TABLE-BERLIN-H.tsv`. The table and the measuring script used
are byte-identical to `../berlin-table/TABLE-BERLIN-H.tsv` (sha256 c6d91053...71d8) and
`../berlin-table/scripts/mesure_berlin.py` (sha256 7b1943e1...cb48); they are not copied again here. The transcription
rules are `../berlin-table/validation/CONSIGNE-PASSE-BERLIN.md` (sha256 0c1c4b64...acfdd) and
`CONSIGNE-CLAIR-BERLIN.md` (sha256 254a2ad1...a9d7), also identical.

## Results

Score = LCS of the decoded words against the words of the clear copy, divided by the number of decoded words; 200
controls with the table's values permuted (seed = the year). Bars, the same in every pre-registration: **same code** if
score >= 0.85 **and** gap over the best control >= +0.30 **and** >= 40 decoded words; **different code** (or wrong
pairing, or unusable transcription) if the gap is < +0.10; otherwise **indeterminate** (and always indeterminate under
40 decoded words). One run each; nothing was changed after a run.

| test | letter | groups | decoded words | score | best control (mean) | gap | verdict by the bar |
|---|---|---|---|---|---|---|---|
| 252 | inv. 252, N° 34, Berlin 23 Apr 1796 | 171 | 51 | 0.7647 | 0.4200 (0.2562) | +0.3447 | **indeterminate** (score under 0.85) |
| 252b | inv. 252, N° 78, Berlin 15 Oct 1796 | 300 | 77 | 0.8701 | 0.3143 (0.2247) | +0.5558 | **same code** |
| 253 | inv. 253, N° 13, Berlin 25 Feb 1797 | 355 | 101 | 0.9208 | 0.3103 (0.2100) | +0.6104 | **same code** |
| 254b | inv. 254, N° 3 (end of the cipher), Berlin 16 Jan 1798 | 265 | 79 | 0.8861 | 0.3418 (0.2559) | +0.5443 | **same code** |

N° 34 stays **indeterminate at 0.765**. PREREG-252 had fixed in advance that a score between 0.70 and 0.85 with a gap of
at least +0.30 would be reported as "indeterminate by the bar, same code very probable", without changing the formal
verdict; that is the case. PREREG-252b then fixed that "same code in 1796" is established only if N° 78 reaches the
bar, and that no further letter of inv. 252 would be measured whatever the result. N° 78 reached it.

Reading of the four tests together with `../berlin-table/` (N° 26, inv. 256, 4 Mar 1800, passed barely) and the R4 test of
`../../` (L0198, 18 Feb 1800): the same Berlin code was in use from **October 1796 to 1800**.

## Pre-registrations, freezes and timestamps (all 7 Dec 2026, RFC 3161, DigiCert)

The `.tsr` replies stamp the sha256 of the file named in the "imprint" column; check with
`openssl ts -reply -in <file>.tsr -text` and `shasum -a 256 <file>`.

| step | file stamped | imprint (sha256) | time (GMT) |
|---|---|---|---|
| PREREG-252 (N° 34) | `inv252/validation/PREREG-252.md` | 17127eb7...0a59 | 20:56:34 |
| freeze N° 34 (both transcriptions, the note, table, script) | `inv252/validation/GEL-252.sha256` | d4b29840...d245 | 21:03:14 |
| result N° 34 | `inv252/validation/RESULTAT-252.txt` | 04e02bd7...383f | 21:03:44 |
| PREREG-252b (N° 78) | `inv252/validation/PREREG-252b.md` | 685cb098...2a83 | 21:09:33 |
| freeze N° 78 (both transcriptions, table, script) | `inv252/validation/GEL-252b.sha256` | 6a706c7f...be37 | 21:15:49 |
| result N° 78 | `inv252/validation/RESULTAT-252b.txt` | a4a8389b...63bc | 21:15:50 |
| PREREG-253 | `inv253/validation/PREREG-253.md` | 313dec20...c96f | 16:21:36 |
| freeze clear copy N° 13 | `inv253/clairs/L253-N13-clair.txt` | 7990f83f...c3ca | 16:25:51 |
| freeze cipher N° 13 (with clear copy, table, script) | `inv253/validation/GEL-253-chiffre.sha256` | 408197a6...ece8 | 16:30:58 |
| result 253 | `inv253/validation/RESULTAT-253.txt` | a8454308...a897 (hash only, not timestamped) | - |
| PREREG-254 (cancelled, see below) | `inv254/validation/PREREG-254.sha256` | 0331b52e...7bfe | 15:44:19 |
| freeze cipher N° 3 | `inv254/validation/GEL-254-chiffre.sha256` | 6ab382b7...947a | 15:45:40 |
| PREREG-254b | `inv254/validation/PREREG-254b.sha256` | cb7abad7...7478 | 15:46:56 |
| freeze clear copy N° 3 | `inv254/clairs/L254-N03-clair.txt` | c04e21fd...2bfa | 15:48:58 |
| result 254b | `inv254/validation/RESULTAT-254b.txt` | not timestamped | - |

The results of 253 and 254b were not timestamped; their order rests on the freezes that precede them.

## Departures and declarations (stated in full)

What the transcribers saw:
- inv. 252 and 253: cipher and clear copy were transcribed by **two separate agents** (not two blind passes and an
  arbiter as in inv. 363; the inv. 253 cipher agent made two internal passes of its own). The cipher agent worked blind,
  without the table and without the clear copy; the cropping script refused the pages of the copy in the "cipher" phase.
  The clear-copy agent had no table.
- inv. 254 (254b): **one pass, by the session that ran the test**, cipher first (frozen 15:45:40), then the clear copy
  (frozen 15:48:58), never with the table. While transcribing the cipher it saw, at the edge of its crops, a few word
  beginnings of the facing page (which turned out to be the end of the original in clear, not the copy); they are listed
  in the header of `L254-0036-chiffre.txt`. That header still names the letter "N° 4, 20 Jan. 1798": it was written
  before PREREG-254b established that these lines are the end of N° 3 (16 Jan. 1798); the frozen file was not edited.
- N° 78: at the top of the first cipher page, the cipher agent saw the heading and the start of the first line of the sheet
  slipped underneath (the clear copy). It did not transcribe it and had neither table nor clear copy. It also says it
  did not re-read each strip twice in fresh crops.
- N° 34: the cipher agent also transcribed, as a separate annex (prefix `0052d`), the end of **another** letter lying on
  the page (49 groups, no date). It was excluded before any decoding (`inv252/validation/PREREG-252.md.note`, frozen in
  `GEL-252.sha256` at 21:03:14). The measured file is `L252-N34-chiffre.txt` (171 groups);
  `L252-chiffre.txt` is the agent's full file with the annex, kept because it is in the freeze.
- Pairing was checked before each measurement: original and copy carry the same number and date (N° 34 is dated 23 April
  1796 on both; the finding aid said 26 April. N° 78 cites "myne Depeche N° 76" in its body, hence the initial doubt).
- What the person running the tests saw: nothing of inv. 252 before the measurements; for 253, views 43 and 45 at 1000 px
  (groups mostly unreadable at that size, the first words of the copy readable); for 254b, the pages of copy N° 3 at
  1000 px after the cipher was frozen. The table was never opened during the transcriptions.

Clear parts and incomplete pieces, outside the measure:
- N° 78: the last 11 lines of the original are written **in clear** in the original itself, and the copy stops at
  "Het Schynt &c. &c."; that part is not in the measure.
- N° 34: the original stops at the foot of its second page without a closing formula; the cipher may be incomplete (the
  rest was not photographed or lies under the copy).
- 254b: PREREG-254 was cancelled without any measurement by its own clause: the page expected to be the copy was the end
  of the original in clear. PREREG-254b (written after the cipher was frozen) measures the 23 transcribed lines, which are
  the **end** of the cipher of N° 3, against the whole copy N° 3; the start of the cipher (6 + 13 lines) was not
  transcribed. The controls are under the same condition.
- Headings, addresses, closing formulas and signatures are excluded from the clear copies.

Limits of the score:
- Only groups that have a value in `TABLE-BERLIN-H.tsv` count. The score says nothing about the groups the table does not
  cover (in 254b, 79 decoded words for 265 groups).
- Short letters give noisy controls: the best control is 0.42 on N° 34 (171 groups, 365 words of clear copy).
- Doubtful groups are marked `?` in the transcriptions (N° 34: 10 of 171; N° 78: 4 of 300; N° 13: 5, plus 5 marks outside
  the notation, `*`) and were not corrected after the measurements.

## Extension of the table by inv. 254: not validated (PREREG-254c), then abandoned (PREREG-254d)

Reported for completeness; **nothing from it is in `key.tsv` or in any measured table here**.
- PREREG-254c (15:53:46 GMT; addenda 15:54:36 and 16:06:54; extended table frozen 16:07:30; held-out clear copy frozen
  16:11:08, cipher 16:13:34): 80 additions from nine training letters, measured once on the held-out N° 76 (Berlin, 4 Sep
  1798): score **0.7867**, best control 0.2976, gap +0.489, 75 decoded words, coverage 0.301 -> 0.417. The score bar
  (0.85) was missed: **extension not validated**. Not repeated, additions not touched.
- PREREG-254d (16:15:36 GMT; table frozen 16:27:46): stricter rule, 11 training letters (5,238 groups), **5 additions** only;
  in-sample coverage gain +1.5 points against a bar of +5 points on the held-out letter. The measurement was **not run**
  and the extension was abandoned; the held-out letter (inv. 254, views 68-70) was never opened.
- The five codes are kept, unchanged, in `inv254/CANDIDATES-NOT-VALIDATED-254d.tsv` (byte-identical to the frozen
  working file, sha256 3c69f61c...9985). **Candidates, not validated.**
- Not a test, stated as an observation: the 11 training letters of inv. 254 (Dec 1797 - Sep 1798) all align on their
  clear copies with the base table at 0.79 to 0.91, gaps over +0.5. Their transcriptions are not in this folder.

## Related code: Weiler 1775 (NA 1.02.20 inv. 686)

The cipher book "Chiffre pour l'Ambassadeur de Weiler 1775" of the Dutch legation at Constantinople was transcribed (5,603
entries) and tested against the Berlin table under a pre-registration (DigiCert 17:52:12 GMT, book frozen 17:51:23): 104
predictions, 53 right, best of 200 permuted books 1. Verdict by its bar: indeterminate (rate 0.51, bar 0.70). Reading:
**same dictionary, different edition (53 agreements against 1), not validated as a basis for extending the table.** The
book itself is not in this repository.

## Reproduce

From the repository root:

    B=targets/bourdeaux1799/dudout/berlin-table
    D=targets/bourdeaux1799/dudout/berlin-1796-1798
    /usr/bin/python3 -I $B/scripts/mesure_berlin.py $B/TABLE-BERLIN-H.tsv $D/inv252/transcriptions/L252-N34-chiffre.txt $D/inv252/clairs/L252-clair.txt 1796 200
    # score=0.7647 mots_decodes=51 groupes=171 mots_clair=365 ctrl_max=0.4200 ctrl_moy=0.2562 ecart=0.3447
    /usr/bin/python3 -I $B/scripts/mesure_berlin.py $B/TABLE-BERLIN-H.tsv $D/inv252/transcriptions/L252b-chiffre.txt $D/inv252/clairs/L252b-clair.txt 1796 200
    # score=0.8701 mots_decodes=77 groupes=300 mots_clair=299 ctrl_max=0.3143 ctrl_moy=0.2247 ecart=0.5558
    /usr/bin/python3 -I $B/scripts/mesure_berlin.py $B/TABLE-BERLIN-H.tsv $D/inv253/transcriptions/L253-N13-chiffre.txt $D/inv253/clairs/L253-N13-clair.txt 1797 200
    # score=0.9208 mots_decodes=101 groupes=355 mots_clair=303 ctrl_max=0.3103 ctrl_moy=0.2100 ecart=0.6104
    /usr/bin/python3 -I $B/scripts/mesure_berlin.py $B/TABLE-BERLIN-H.tsv $D/inv254/transcriptions/L254-0036-chiffre.txt $D/inv254/clairs/L254-N03-clair.txt 1798 200
    # score=0.8861 mots_decodes=79 groupes=265 mots_clair=378 ctrl_max=0.3418 ctrl_moy=0.2559 ecart=0.5443

The paths inside the `.sha256` freeze files are those of the working folders (`transcriptions/`, `clairs/`,
`validation/`), relative to each `invNNN/` folder; the table and script they list are the `../berlin-table/` files above.

## Files

- `inv252/`, `inv253/`, `inv254/`: `transcriptions/` (cipher, text only), `clairs/` (period clear copies, text only),
  `validation/` (pre-registrations, notes, `.sha256`, `.tsq`/`.tsr`, raw results).
- `inv254/`: also the PREREG-254c files (with both addenda), PREREG-254d, their freezes and timestamps, the held-out
  N° 76 texts (`transcriptions/L254-N76-chiffre.txt`, `clairs/L254-N76-clair.txt`) and `RESULTAT-254c.txt`. The
  extended tables measured or frozen in 254c/254d (`TABLE-BERLIN-H-plus254*.tsv`, 80 and 5 additions) are deliberately
  **not** included, since neither extension was validated; their hashes stay in `GEL-254c-table.sha256` and
  `GEL-254d-table.sha256`. The 254c result therefore cannot be replayed from this repository.
- `inv254/CANDIDATES-NOT-VALIDATED-254d.tsv`: the five candidate codes of PREREG-254d, not validated.

All files except this README are in French, as written during the work.
