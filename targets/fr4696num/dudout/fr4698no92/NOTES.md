# BnF Français 4698 no. 92 (ff. 177r-178r), Nevers to the duke of Mantua, 17 April 1590: Nevers key no. 19

Status: cipher passages read with a known key; two words probable. The clear part of the letter is not transcribed.

This item is filed here because it uses the same cipher as George Lasry's fr. 4696 ff. 54r-55r: his reconstructed key (`lasry/report/images/key_1.png`) agrees with Satoshi Tomokiyo's Nevers no. 19 (BnF fr. 3995 f. 38), apart from a few numbers (28 and 29 differ). We saw this while preparing the test. The key sheet was transcribed by us (issue #3021); the values are not all checked by the maintainers. The entry above remains George Lasry's.

**Catalogue 331** gives Nevers key no. 35 for this letter (already marked as disputed after Paolo Rosson's report, issue #708). For no. 92 the test below supports no. 19, and not no. 35. We did not test nos. 2-5 and 47 of the same entry.

## Test

The protocol (`PREREG3-no92.md`, in French) was hashed on 23 December 2026 at 18:16 CET, before the images used here were opened. Hashes: `FROZEN.sha256`.

- Six keys on a closed list: Nevers nos. 19, 35, 20, 37 (fr. 3995, our transcriptions; no. 35 from `gonzaga1590`), 25 (Michael Brackx's transcription, `champagne1590`) and 46 (`nevers1593`). Threshold 0.05 / 6 = 0.0083, to be passed with each of two copies.
- Two copyists (AI, separate contexts) copied the figures without key, language or hypothesis. They read from the same enlarged pictures, so they are not fully independent. 177 figures each; 2.4 % disagreement.
- Score: Italian trigrams, both ways of pairing the figures allowed, against 2,000 keys with the letter values shuffled. Isolated numbers were left out.
- Power, computed with the real lengths and disagreement before the measurement: 0.95 to 1.00 for the six keys.

| key | p, copy A | p, copy B |
|---|---|---|
| no. 19 | 0.0005 | 0.0005 |
| no. 35 | 0.53 | 0.59 |
| no. 20 | 0.16 | 0.10 |
| no. 37 | 0.085 | 0.081 |
| no. 25 | 0.21 | 0.30 |
| no. 46 | 0.71 | 0.67 |

0.0005 is the lowest value 2,000 controls can give.

Declared: these leaves had been copied before from smaller pictures and decoded once with no. 35 (p = 0.66 and 0.82 on f. 177, no score on f. 178). An earlier version of the power script shuffled words as well as letters and was dropped before any image was opened. Values of no. 19 left open by our two readers were fixed before the test from the sheet's own alphabet, f. 120v and Lasry's key.

`ct.txt` was settled after the measurement; `decode.txt` is the key applied to it, uncorrected.

The same key also gives the interlinear decipherment of f. 120v (no. 54, 5 January 1590) of the same volume, which served as training text and is not part of the test.

## Remaining gaps

- f. 177r, 32 or 92 in *zio*; f. 178r, 40 where 48 is expected in *Uenetia*. Blocker: none, a full-size picture would settle the first.
- The clear text (ff. 177r-178r) is not transcribed.
- Nos. 55 (f. 122) and 94 (f. 181) of the same correspondence are not read. The catalogue lists no. 55 as cipher; its picture was not available to us.

## Not checked

- Prior art: nothing found in this repository, its issues and pull requests, DECODE (search "4698"), the Cryptiana pages we hold, the OCR of the *Mémoires de Nevers* (1665), and two web searches on the content. Not searched: the Gonzaga archive in Mantua, where the letter sent may survive, modern works on Nevers or on the Medici marriage. We do not claim the content is new.
- The reading was not checked by a second reader. The sender is taken from Omont's catalogue and the volume; the draft is unsigned.

Pictures: Gallica, ark:/12148/btv1b9058291p, views 179 and 180, reduced size (1450 px), taken by hand. Not included.
Prepared with Claude agents, for Brice Dudout.
