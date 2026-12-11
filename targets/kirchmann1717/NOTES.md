# kirchmann1717: Kirchmann and Manteuffel, The Hague and Berlin, Dec 1716 - Jan 1717, in Flemming's key with Kirchmann (DECODE R5075)

Status: in progress. Split off `targets/flemming1716` at review (round 31, 9 Dec 2026): these letters are in another
key, so they take their own folder (one key, one target). Work by Andrew Beling (ajbeling), with AI agents, PR #1618;
`README.md` here is his account, unchanged. The cipher items of "131" in
HStA Dresden 10026 Geheimes Kabinett Loc. 00695/05, listed as an unread gap in `flemming1716`, are in the key
catalogued in DECODE as record R5075 (Loc. 03233/02, about f. 135: "Chiffre de Monsr. Pultenay et Loss, Kirchmann,
Watzdorff"), in which 131 is Kirchmann and 126 Loss. The key's note on struck numbers ("Un chiffre raié d'une seule
ligne ... est signifiant, et annulle le precedent") is what makes the pages decode: a struck number is a letter or a
name from a second table and cancels the number before it.

## Documents

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/05 (digital copy guid
0df87c58-2e33-4bd0-957d-31250bfd8d9b, `fullsize/NNNN.jpg`). Groups counted in `transcriptions/*_settled.tsv`.

| Item | Frames | Groups | Clear of the time | Test (pass mark 0.80 and above every null, fixed before decoding) |
|---|---|---|---|---|
| G1 Kirchmann to Manteuffel, 26 Dec 1716, copy, items 1-2 | 0046R-0047L | 604 | office decipherment 0048R-0049L | 0.842 (null max 0.069), pass |
| G3 the same letter, items 3-10 and P.S. | 0050R-0051R | 463 | summary decipherment 0049L-0049R | 0.806 (0.101), pass |
| G2 Manteuffel to Kirchmann, 5 Jan 1717, copy | 0052R | 257 | 0054R, a free version | **0.658 (0.127), a miss** |
| N1 Kirchmann to Manteuffel, The Hague, 3 Jan 1717, copy | 0059R-0062R | 296 + 2,141 | none (short interlinear glosses over some words) | language test 0.862 and 0.894 (null maxima 0.713 and 0.678), pass |
| G4 Manteuffel to Kirchmann, mid-Jan 1717 | 0063R-0064L | 816 | 0065R-0067R | 0.805 (0.083), pass |
| G5 Manteuffel, *Pro memoria pour 126* [Loss], right column | 0080R | 162 | left column of 0080R | 0.821 (0.128), pass |

The ground-truth score is the share of decoded letters in matching blocks of three or more against the clear of the
time; the language score is the strict French word cover used in `flemming1716`. With struck numbers dropped as nulls,
the same pages score 0.21-0.61 against their clears. Details, receipts and limits: `README.md`.

No image is included. Credit: Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden. The key table is included in `keys/` since 11 Dec 2026
(see "Key table" below); `verify.py --key keys/R5075_key.tsv` rebuilds every decode and test.

## Review (round 31, 9 Dec 2026)

- `python3 -I verify.py` (no key): every merged settled file is rebuilt from its two readings. The decodes and scores need
  the R5075 table, now in `keys/` (see "Key table" below).
- RFC 3161 receipts checked with `openssl ts -reply -text`: the message imprints of `manifest.tsr` (10:10:23),
  `addendum.tsr` (10:17:11), `addendum2b.tsr` (11:33:04) and `addendum3.tsr` (11:38:14 GMT, 9 Dec 2026) are the SHA-256
  of `MANIFEST.sha256`, `MANIFEST_addendum.sha256`, `MANIFEST_addendum2.sha256` and `MANIFEST_addendum3.sha256` as
  committed; `addendum2.tsr` (10:57:49) imprints an earlier, overwritten manifest, as the README says. A rebase merge
  loses git ancestry, so these receipts are the proof of order for the frozen files; that each test ran after its stamp
  rests on local file times only.
- Outcome method: read after matching with a key from external sources. The key is a period key filed elsewhere
  (Loc. 03233/02) and catalogued in DECODE; nobody had connected it with these letters. The ground-truth items are
  checks of that match against the office's own clear versions, not new readings; N1, which has no full decipherment of
  the time, is the new reading.
- **N1 is read in part, not "in full".** `READING_0059R.md` and `READING_0059R-0062R.md` give the cipher passages with
  their lead-in and elide stretches with "..." (about 43 elisions); they mark 27 restored words and 4 doubtful codes,
  and 65 doubtful groups of 0060L-0062R and 13 of 0059R were left unsettled. The read-bar count (cipher words read of
  cipher words in all) has not been made: the reading files do not yet give every cipher word. Owed before a write-up.
- Not a held-out test of a recovered key: the key was identified, not fitted, and the pass marks were fixed first.

## Key table (added 11 Dec 2026)
- `keys/R5075_key.tsv` is our settled transcription of the key on DECODE record R5075 (images 29251, the letter table,
  and 29252, *Chiffres raiez*; title page 29250), made on 9 Dec 2026. `keys/R5075_readingA.tsv` is the first reading
  and `blindB/R5075_readingB.tsv` the second, by a reader who had not decoded anything; every letter value agrees. The
  larger table on images 29253-29254 (codes to about 800) is not transcribed.
- DECODE's director, Beáta Megyesi, wrote on 10 Dec 2026 that our transcription may be shared and that DECODE's
  transcriptions are open access. No image is included. Credit the DECODE record R5075 and the Sächsisches
  Staatsarchiv, Hauptstaatsarchiv Dresden (10026 Loc. 03233/02, about f. 135).
- The three files are byte-identical to those hashed in the freeze: `MANIFEST.sha256` (reading A, 243ca2ce...) and
  `MANIFEST_addendum.sha256` (settled key e73d8e3c..., reading B dcd6a2a3...), whose RFC 3161 receipts are in `freeze/`.
  The manifests name them by the same relative paths.
- `python3 -I verify.py --key keys/R5075_key.tsv`, run on 11 Dec 2026 on main 60df7c7: every settled file is rebuilt,
  every decode in `decode/` is identical, and the five ground-truth scores are as recorded above (G1 0.842, G2 0.658,
  G3 0.806, G4 0.805, G5 0.821; null maxima 0.069, 0.127, 0.101, 0.083, 0.128). The language tests need the lexicon
  and were not rerun here.

## Escalation

- [x] siblings: the volume's other items in this key are listed under Remaining gaps; `flemming1716` holds the 1716
  letters in key v1; the 1717-18 items of Loc. 00695/05-07 are in the period table Loc. 00675/10 file 0080 (a third key).
- [x] clear-pages: the office's clear versions of G1-G5 found and used as ground truth.
- [x] known-keys: DECODE R5075 identified and applied (the larger table on its images 29253-29254 not transcribed).
- [ ] print: no edition or modern reading found by the contributor; not searched further here.
- [ ] key-rebuild: not needed; the period key is applied unchanged.
- [ ] retry: the doubtful groups of N1 and G3-G5 were not settled on the image.

## Remaining gaps

- 695/05 items in this key not attempted: 0053-0054L (rest of G2), 0056-0058, 0068-0069, the rest of the *Pro memoria*
  (0081-0096), Manteuffel's letters with cipher at 0027-0033 and 0104-0110, and the covering letter 0045R - blocker:
  not-attempted; the key reads every item tried.
- N1: 65 + 13 doubtful groups not settled on enlarged crops, and the elided stretches of the reading - blocker:
  not-attempted; the images are online.
- The read-bar count for N1 - blocker: not-attempted.
- DECODE R5075 images 29253-29254 (codes to about 800) not transcribed - blocker: not-attempted.
- The interlinear glosses of the time on N1 were not transcribed or compared systematically - blocker: not-attempted.

## Transcription doubts

- Every doubtful group is kept as `{a|b}` (both readings) in `transcriptions/*_settled.tsv` and decodes as `?` in
  `decode/`; 65 in N1 0060L-0062R and 57 in G3-G5 were merged by the frozen rule and not settled on crops; those of
  0046R-0059R were settled on enlarged crops. Struck numbers are the weakest call: both readers missed some, which
  gives false names in the decode ([la Reine] for struck 200 a); the readings mark these.
- 0046R run 6: settled 61 (one reader); both cold readers read 67 ("je le vis hier" for "je le sis hier"). The frozen
  file is not changed.
- 0061L run 8: {4|x11|x4}, 4 or struck 4; both give the King of Poland ("[le Roy] est entré"); the reading is corrected.
- 0046R run 11 group 1 (24, under the ruled line) and 0061R run 4 (68; both cold readers 66): not decided by the image.

## Files

- `README.md` (the contributor's account), `READING_0059R.md`, `READING_0059R-0062R.md` (N1, with English summaries).
- `transcriptions/` (A and B readings and the settled files), `decode/` (unedited decodes), `clear/` (the office's clear
  versions as read once), `freeze/` (protocol, manifests, RFC 3161 receipts), `verify.py`.

Text and tables CC BY 4.0, code MIT, as the repository. Andrew Beling (ajbeling), with AI agents; split into this
folder at review.
