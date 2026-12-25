# BnF Français 4698 no. 92 (ff. 177r-178r), Nevers to the duke of Mantua, 17 April 1590: Nevers key no. 19

Status: cipher passages read with a known key (25 cipher words, 2 holes); one phrase ambiguous. The clear part of the letter is not transcribed.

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

- f. 178r, 40 where 48 is expected in *Uenetia*: clearly 40 on the full-size image, so a slip of the writer.
- Settled at the PR review (23 Dec 2026) on the full-size Gallica images: 32 in *zio*, 55 in *catolico*, and the clear word *accioche*. The clear salutation is "Ser.mo S.r Nipote" (nephew), which supports Nevers, the duke's uncle, as the writer and as the *zio*.
- The clear text (ff. 177r-178r) is not transcribed.
- Nos. 55 (f. 122) and 94 (f. 181) of the same correspondence are not read. The catalogue lists no. 55 as cipher; its picture was not available to us.

## What was already known about the marriage (searched 23 December 2026)

The marriage plan is well known from later dates. We found no mention of it as early as April 1590, and no mention of Nevers or the duke of Mantua as its proposer.

- *Dizionario Biografico degli Italiani*, "Maria de' Medici": Ferdinando I sought a husband for his niece from the late 1580s, and thought of a French marriage from about 1592. History Today also gives 1592, with a French envoy asking for a million crowns.
- Desjardins and Canestrini, *Négociations diplomatiques de la France avec la Toscane*, vol. V (archive.org gri_33125017126877), p. 378, Giovannini to the grand duke, 16 December 1599: Cardinal Gondi recalls that when he was in Florence it was often said that if the king became Catholic the grand duke would give him his niece, with a million. This is the same condition as in our letter. The visit is not dated there.
- The same volume, pp. 335-337 (April 1597 or 1598, year not checked): the legate and Gondi discuss the marriage; the editors call it the legate's first mention. P. 54: an earlier plan to marry Maria to a prince of Lorraine.
- B. Zeller, *Henri IV et Marie de Médicis* (1877, archive.org henri4etmariedem00zell): says the grand duke urged the king through Girolamo Gondi to become Catholic; the word search found no 1590 marriage plan.
- A. Boltanski, *Les ducs de Nevers et l'État royal* (2006): only a review was read (Mélanges de la Casa de Velázquez); it does not mention such a plan.

Both archive.org volumes were searched by word in OCR text, not read through.

## Not checked

- Prior art: nothing found in this repository, its issues and pull requests, DECODE (search "4698"), the Cryptiana pages we hold, the OCR of the *Mémoires de Nevers* (1665), and two web searches on the content. Not searched: the Gonzaga archive in Mantua, where the letter sent may survive, modern works on Nevers or on the Medici marriage. We do not claim the content is new.
- Not read: Boltanski's book itself, J.-F. Dubost, *Marie de Médicis* (2009), and a thesis on Maria seen by Italian observers (dumas-00713161), whose site refused our access. No edition of Nevers's letters to Vincenzo Gonzaga was found.
- The reading was not checked by a person. The sender is taken from Omont's catalogue and the volume; the draft is unsigned.

Pictures: Gallica, ark:/12148/btv1b9058291p, views 179 and 180, reduced size (1450 px), taken by hand. Not included.
Prepared with Claude agents, for Brice Dudout.
