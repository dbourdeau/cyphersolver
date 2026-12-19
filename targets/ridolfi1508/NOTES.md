# ridolfi1508: Giovanni Ridolfi to Piero Soderini, Blois, 20 January 1508 (catalogue lead 11291)

Status: **key identified; decoded, not read.** BNCF, Ginori Conti 29.111, cc. 3r-4r (Manus 610820). Images: [BNCF Teca](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003826827) (public, no login; no image is reproduced here).

Contributed by Brice Dudout. The transcription, test and decode were made by an AI agent (Claude Opus 5.5, Anthropic) on 19 December 2026. Brice Dudout answered one review plate of 18 doubtful signs (two controls, both right). No person has compared the decode with the manuscript.

## The key
The sister letter in the same file, cc. 1r-2r (Ridolfi to Soderini, Blois, 25 November 1507), carries a contemporary interlinear decipherment in another hand, written above each cipher line. Its glosses decode with the Florentine chancery key of BNCF Carte Machiavelli VI/82 c. 2r ("Cifera a li Oratori di Francia et Roma", see `targets/machiavelli1510v134/key/KEY.tsv`). Examples, sign labels as in that key:
`oo aa c phi r pi B phi` = mi di s pi a ce be ne (gloss "ma mi dispiace bene"); `pp B 8 te n` = Ru be r te t (Robertet); `d s cs b0 q` = in du bi o; `w qq q p e` = da nn o a l; `a0 e X f tt X` = de l le pa ro le.
So the 1510 key of the orators in France was already in use in November 1507. Two additions come from the glosses: a large crossed X = le, a large loop = tt (`key/KEY_1508.tsv`). For cc. 1-2 the reading is the contemporary decipherment (existing). For cc. 3r-4r no gloss and no printed text was found (Desjardins II has no Ridolfi dispatch of Nov 1507-Jan 1508).

## The test (one measurement, pre-registered)
The French pre-registration (SHA-256 40956e5c…, `protocol/PREREG.sha256`; English summary in `protocol/PREREG.md`) was hashed before any key work; key and held-out cipher were frozen (`protocol/GEL-1.sha256`) before the held-out glosses were read. Held out: the last cipher block of c. 1v and the cipher lines of c. 2r, 379 letters of gloss. Result (`protocol/MESURE_H.txt`): **character agreement 0.546; 200 permuted-key controls max 0.314, mean 0.175. The pre-set bar (0.85 and best control + 0.30) is not met.** 6 of 58 gloss words of three letters or more come out whole. Departures: one transcription pass only; the held-out crops showed part of the neighbouring gloss; the freeze was not published before the measurement (local hashes only). The held-out portion is spent.
After the measurement three labelling errors were found and are corrected only in `key/KEY_1508b.tsv` (not measured): the barred Ʒ is pe, not pu; the 8 of the "vostra" group is uo; d + large X is le.

## The target letter
About 50 cipher lines (3r 22 lines; 3v about 9 lines and a copy of the letter of 17 January; 4r about 15 lines). Only 3r lines 1-9 are transcribed (`transcription/C_3r_l1-9.txt`). Of about 95 words there, 6 are sure and 7 probable (`reading/3r_l1-9_reading_in_part.md`). Nothing else is read.

## Remaining gaps
- 3r lines 10-22, 3v and 4r: not transcribed. Blocker: illegible at the public resolution (821-865 px). Signs told apart only by a small circle, dot or bar: n/pi, q/q0/9/9 with circle, 3/30/Ʒ/barred Ʒ, d/a0, C dotted/c, the crossed strokes (con/sa/plain cross).
- The value of 9 with a raised circle (3r l2) is not in VI/82.
- A second, blind transcription pass and a new measurement on a fresh portion of the glossed letter (e.g. c. 1r lines 15-21) are still to do.

## Files
Frozen files are kept byte for byte, so their comment lines stay in French: `key/KEY_1508.tsv`, `transcription/H_chiffre.txt` (hashes in `protocol/GEL-1.sha256`, written with local paths), and, added after the test, `transcription/H_glose.txt` and `protocol/MESURE_H.txt`. `key/KEY_1508b.tsv` = the frozen key plus the corrections made after the test. `transcription/LEGEND.md` is the English version of the frozen legend. Decoder: `python3 key/decode.py key/KEY_1508b.tsv transcription/C_3r_l1-9.txt`. A key replay (docs/_replay.py) does not apply: there is no reading to replay.
