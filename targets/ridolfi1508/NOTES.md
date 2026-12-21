# ridolfi1508: Giovanni Ridolfi to Piero Soderini, Blois, 20 January 1508 (catalogue lead 11291)

Status: **in progress.** Key identified; decoded, not read. BNCF, Ginori Conti 29.111, cc. 3r-4r (Manus 610820). Images: [BNCF Teca](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003826827) (public, no login; no image is reproduced here).

Contributed by Brice Dudout. The key work, test, decode and 3r lines 1-9 were made by an AI agent (Claude Opus 5.5, Anthropic) on 19 December 2026; the transcription of 3r line 10 to 4r was made the same day by Claude Fable 5.2 (Anthropic, via API). Brice Dudout answered one review plate of 18 doubtful signs (two controls, both right). No person has compared the decode with the manuscript.

## The key
The sister letter in the same file, cc. 1r-2r (Ridolfi to Soderini, Blois, 25 November 1507), carries a contemporary interlinear decipherment in another hand, written above each cipher line. Its glosses decode with the Florentine chancery key of BNCF Carte Machiavelli VI/82 c. 2r ("Cifera a li Oratori di Francia et Roma", see `targets/machiavelli1510v134/key/KEY.tsv`). Examples, sign labels as in that key:
`oo aa c phi r pi B phi` = mi di s pi a ce be ne (gloss "ma mi dispiace bene"); `pp B 8 te n` = Ru be r te t (Robertet); `d s cs b0 q` = in du bi o; `w qq q p e` = da nn o a l; `a0 e X f tt X` = de l le pa ro le.
So the 1510 key of the orators in France was already in use in November 1507. Two additions come from the glosses: a large crossed X = le, a large loop = tt (`key/KEY_1508.tsv`). For cc. 1-2 the reading is the contemporary decipherment (existing). For cc. 3r-4r no gloss and no printed text was found (Desjardins II has no Ridolfi dispatch of Nov 1507-Jan 1508).

## The test (one measurement, pre-registered)
The French pre-registration (SHA-256 40956e5c…, `protocol/PREREG.sha256`, original kept byte for byte in `protocol/PREREG.md`; English summary in `protocol/PREREG_en.md`) was hashed before any key work; key and held-out cipher were frozen (`protocol/GEL-1.sha256`) before the held-out glosses were read. Held out: the last cipher block of c. 1v and the cipher lines of c. 2r, 379 letters of gloss. Result (`protocol/MESURE_H.txt`): **character agreement 0.546; 200 permuted-key controls max 0.314, mean 0.175. The pre-set bar (0.85 and best control + 0.30) is not met.** 6 of 58 gloss words of three letters or more come out whole. Departures: one transcription pass only; the held-out crops showed part of the neighbouring gloss; the freeze was not published before the measurement (local hashes only). The held-out portion is spent.
After the measurement three labelling errors were found and are corrected only in `key/KEY_1508b.tsv` (not measured): the barred Ʒ is pe, not pu; the 8 of the "vostra" group is uo; d + large X is le.

## The target letter
About 50 cipher lines (3r 22 lines; 3v 8 lines and a copy of the letter of 17 January, 5 lines; 4r 14 lines).
- 3r lines 1-9: one pass by an AI agent (Claude Opus 5.5), with the review plate (`transcription/C_3r_l1-9.txt`). Of about 95 words, 6 are sure and 7 probable (`reading/3r_l1-9_reading_in_part.md`).
- 3r lines 10-22, 3v, the Copia and 4r (added 19 Dec 2026): one pass by Claude Fable 5.2 (Anthropic, via API) from line strips of the public images (`transcription/C_3r_l10-4r_fable.txt`). Fable proposed the signs from the shape labels only; the decode with `key/KEY_1508b.tsv` is ours, unchanged (`reading/3r_l10-4r_decoded_raw.txt`). Agreement with our own pass on 3r lines 6-9: 0.80 of 175 signs. Of about 523 words, 137 are sure and 21 probable, about 30 % (`reading/3r_l10-4r_reading_in_part.md`, per-line counts in `reading/3r_l10-4r_word_counts.tsv`). These are mostly function words and the "vostra Excellentia" formula; a few phrases come out ("et in particolare", "generali", "che io spero", "et di vostra Excellentia et di … la casa", "per lettere", "circa"). No sentence reads.
- Whole letter, about 618 words: 143 sure and 28 probable, about 23 % sure and 28 % with probables. Status unchanged: decoded, not read.
- No new measurement was made: H is spent and no fresh portion had been reserved before the Fable run.

## Remaining gaps
- The 1507-08 key table differs from VI/82 in many entries; rebuild it entry by entry from the glossed letter cc. 1r-2r, then test it once on a fresh, reserved portion of that letter (e.g. c. 1r lines 15-21) - blocker: workable; not yet attempted beyond the three post-test label corrections of `key/KEY_1508b.tsv`
- 3r line 10 to 4r: a single machine transcription pass (about one sign in five may differ); signs told apart only by a small circle, dot or bar at the public resolution (821-865 px): n/pi, q/q0/9, 3/30/Ʒ/barred Ʒ, d/a0, C/G, g/q, the crossed strokes, th/con - blocker: illegible; a second, blind pass would help but the images stay at 821-865 px
- Shapes with no label yet (y + raised 9 about 12 cases, y + circle, g + circle, a bar with two circles at 4r l5, l9 and 3v C02) and the value of 9 with a raised circle (3r l2), which is not in VI/82 - blocker: open-codes; no gloss or printed text for cc. 3r-4r

## Escalation
- [x] siblings: the sister letter cc. 1r-2r (Ridolfi to Soderini, 25 Nov 1507) in the same file carries a contemporary interlinear decipherment and gave the key; the sibling key `targets/machiavelli1510v134` applied
- [x] clear-pages: no gloss or clear copy found for cc. 3r-4r; only cc. 1r-2r are glossed
- [x] known-keys: Carte Machiavelli VI/82 c. 2r ("Cifera a li Oratori di Francia et Roma") fits the glosses and is applied; no other key of the series tried
- [x] print: Desjardins II has no Ridolfi dispatch of Nov 1507-Jan 1508; no other edition searched
- [ ] key-rebuild: not done; see the first gap (rebuild from the glosses of cc. 1r-2r, test on a fresh reserved portion)
- [ ] retry: not done; to follow the key rebuild

## Files
Frozen files are kept byte for byte, so their comment lines stay in French: `key/KEY_1508.tsv`, `transcription/H_chiffre.txt` (hashes in `protocol/GEL-1.sha256`, paths relative to `protocol/`; `transcription/LEGENDE.md` is the French frozen legend and `transcription/C_3r_l1-4.txt` the first four-line pass, both hashed before the test), and, added after the test, `transcription/H_glose.txt` and `protocol/MESURE_H.txt`. `key/KEY_1508b.tsv` = the frozen key plus the corrections made after the test. `transcription/LEGEND.md` is the English version of the frozen legend. Decoder: `python3 key/decode.py key/KEY_1508b.tsv transcription/C_3r_l1-9.txt` (same for `transcription/C_3r_l10-4r_fable.txt`). A key replay (docs/_replay.py) does not apply: there is no reading to replay.
