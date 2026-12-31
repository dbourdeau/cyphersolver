# ridolfi1508: Giovanni Ridolfi to Piero Soderini, Blois, 20 January 1508 (catalogue lead 11291)

Status: **read.** 730 of 743 cipher words (98.3 %) by the key alone, in one letter of 49 cipher lines with its copy of the letter of 17 January.
Key state: known period key (BNCF, Carte Machiavelli VI/82), matched to this letter by its glossed sister letter, with values added.

BNCF, Ginori Conti 29.111, cc. 3r-4r (Manus 610820). Images: [BNCF Teca](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003826827) (public, no login; no image is reproduced here). Page: docs/ridolfi1508.html.

Who did what: Brice Dudout matched the key and tested it; KubaFracek had read the same key sheets for other letters just before; twocool transcribed and read the letter (PR #3371); Mikael Hammarlind made an independent transcription that serves as a check (PRs #3546, #5556).

The sections on the key, the tests and the first passes were written before the letter was read and are kept as they were. The reading has its own section below and its files in `twocool/`.

Contributed by Brice Dudout. The key work, test, decode and 3r lines 1-9 were made by an AI agent (Claude Opus 5.5, Anthropic) on 19 December 2026; the transcription of 3r line 10 to 4r was made the same day by Claude Fable 5.2 (Anthropic, via API). Brice Dudout answered one review plate of 18 doubtful signs (two controls, both right). No person has compared the decode with the manuscript.

## The key
The sister letter in the same file, cc. 1r-2r (Ridolfi to Soderini, Blois, 25 November 1507), carries a contemporary interlinear decipherment in another hand, written above each cipher line. Its glosses decode with the Florentine chancery key of BNCF Carte Machiavelli VI/82 c. 2r ("Cifera a li Oratori di Francia et Roma", see `targets/machiavelli1510v134/key/KEY.tsv`). Examples, sign labels as in that key:
`oo aa c phi r pi B phi` = mi di s pi a ce be ne (gloss "ma mi dispiace bene"); `pp B 8 te n` = Ru be r te t (Robertet); `d s cs b0 q` = in du bi o; `w qq q p e` = da nn o a l; `a0 e X f tt X` = de l le pa ro le.
So the 1510 key of the orators in France was already in use in November 1507. Two additions come from the glosses: a large crossed X = le, a large loop = tt (`key/KEY_1508.tsv`). For cc. 1-2 the reading is the contemporary decipherment (existing). For cc. 3r-4r no gloss and no printed text was found (Desjardins II has no Ridolfi dispatch of Nov 1507-Jan 1508).

## The test (one measurement, pre-registered)
The French pre-registration (SHA-256 40956e5c…, `protocol/PREREG.sha256`, original kept byte for byte in `protocol/PREREG.md`; English summary in `protocol/PREREG_en.md`) was hashed before any key work; key and held-out cipher were frozen (`protocol/GEL-1.sha256`) before the held-out glosses were read. Held out: the last cipher block of c. 1v and the cipher lines of c. 2r, 379 letters of gloss. Result (`protocol/MESURE_H.txt`): **character agreement 0.546; 200 permuted-key controls max 0.314, mean 0.175. The pre-set bar (0.85 and best control + 0.30) is not met.** 6 of 58 gloss words of three letters or more come out whole. Departures: one transcription pass only; the held-out crops showed part of the neighbouring gloss; the freeze was not published before the measurement (local hashes only). The held-out portion is spent.
After the measurement three labelling errors were found and are corrected only in `key/KEY_1508b.tsv` (not measured): the barred Ʒ is pe, not pu; the 8 of the "vostra" group is uo; d + large X is le.

## The target letter: first passes (19 December 2026, superseded)
About 50 cipher lines (3r 22 lines; 3v 8 lines and a copy of the letter of 17 January, 5 lines; 4r 14 lines).
- 3r lines 1-9: one pass by an AI agent (Claude Opus 5.5), with the review plate (`transcription/C_3r_l1-9.txt`). Of about 95 words, 6 are sure and 7 probable (`reading/3r_l1-9_reading_in_part.md`).
- 3r lines 10-22, 3v, the Copia and 4r (added 19 Dec 2026): one pass by Claude Fable 5.2 (Anthropic, via API) from line strips of the public images (`transcription/C_3r_l10-4r_fable.txt`). Fable proposed the signs from the shape labels only; the decode with `key/KEY_1508b.tsv` is ours, unchanged (`reading/3r_l10-4r_decoded_raw.txt`). Agreement with our own pass on 3r lines 6-9: 0.80 of 175 signs. Of about 523 words, 137 are sure and 21 probable, about 30 % (`reading/3r_l10-4r_reading_in_part.md`, per-line counts in `reading/3r_l10-4r_word_counts.tsv`). These are mostly function words and the "vostra Excellentia" formula; a few phrases come out ("et in particolare", "generali", "che io spero", "et di vostra Excellentia et di … la casa", "per lettere", "circa"). No sentence reads.
- Whole letter, about 618 words: 143 sure and 28 probable, about 23 % sure and 28 % with probables. Status at that time: decoded, not read.
- No new measurement was made: H is spent and no fresh portion had been reserved before the Fable run.

## Unified key and pre-registered re-test on c. 1v (22 Dec 2026)
Folder `h3/` (see `h3/README.md`). Made by AI agents for Brice Dudout (key, transcription and test: Claude Opus 5.6; no person has checked it against the manuscript).
- Why the first test fell short: the first labels merged signs that the period key keeps apart (theta = la, barred theta = ri; r = a, gamma = g; r with circle = va, gamma with circle = gi; t with raised e = ve), and we had not used the reading table of VI/82 (c. 3v, "Da diciferare").
- Key: `h3/key/KEY_UNIFIED.tsv`, read from the VI/82 sheets (c. 2r, c. 3r, c. 3v) plus five 1507-08 additions: large crossed loop = le, tall loop = tt, a "come" sign, and 32 and 86 of the c. 3r name list. It is a working table, not a full copy of the sheets: the nulls, z, cc and several dictions are missing. It was not measured on the 1510 letters.
- **Result (`h3/protocol/MESURE_H3.txt`): 0.937 (best of 200 controls 0.320) on c. 1v lines 1-6, lines not strictly held out: an earlier agent had read their glosses to build the first key, and the agent of this re-test saw scraps of them while cropping.** Margin 0.617; the pre-set bar (0.85, and best control + 0.30) is met. 257 signs, 428 letters of gloss.
- Post hoc check, not a second test: without the five 1507-08 additions, 0.881 against 0.306.
- Comparison announced in the pre-registration, run at review: KEY_1508b on the same cipher gives 0.743 (best of 200 controls 0.292). It uses the older, merged labels, so the comparison is rough.
- Why this is not a clean held-out test: (1) the six lines belonged to training set A of 19 Dec, and "delle parole" (line 1) had been quoted as evidence for the crossed loop = le; (2) before the freeze the agent saw, at the right margin and between the lines, scraps of the gloss ("di questa M.ta", "essere", "Legato", "mi e parso"), so amendment 2, which mentions only the feet of letters, understates it; (3) the cipher was transcribed once, by an agent who could follow the sense; (4) the portion was changed twice before measuring, because glosses showed in the crops; (5) the freeze was hashed locally and not published first, so it does not meet the repository's rule (`tools/holdout/README.md`). The key is therefore supported, not validated.
- The target letter cc. 3r-4r was not transcribed again. A trial on 3r line 2 suggests "per la prima altra ... pensando di scrivere ... particularmente"; no count is made from it.

### Other work on the same key (KubaFracek)
Two pull requests by KubaFracek (#2986 since merged), both of 21 December 2026, use VI/82 cc. 2r, 3r and 3v before us: #2986 (`machiavelli1510v134`, V/125) and #2990 (`luppi1510`, I/3). We had read the key map of #2986 before building ours; it already gave 32 (king of France), la / ri, ne / pi, ta / su, va and ve as separate signs. Priority for those points is theirs. Our values were then read on the sheets and the glosses; no file of theirs is copied. #2990 was read only after our test. Where `KEY_UNIFIED.tsv` differs (it is frozen and was not changed):

| Sign | Here | #2986 / #2990 | Remark |
|---|---|---|---|
| 32 | maesta | #2986: re | The sheet has "Re di Francia". The glosses give "M.ta" on c. 1r line 21 and c. 1v line 4, but "il Re" on c. 1v line 5: #2986 is the literal value |
| plain y | ma (b noted as second value) | #2990: b; #2986: ma and b as two labels | The sheets show two shapes, y = b and y with a crossed tail = ma; ours merges them |
| 8-shaped diction | benche | #2990: bene | The sheets read "bench(e)" (c. 2r and c. 3v) |
| barred O | nostro | #2990: modo | c. 3v reads "nro" with a bar; to be settled |
| db-like loop | vostro | #2990: nostro | c. 2r reads "vostro" |
| r with circle | va only | #2990: gi or ua | c. 3v separates r with circle (ua) from gamma with circle (gi) |
| omega | da; a when barred | #2990: a or da on one label | same two values, split here |
| r; theta; phi; bb; pi-shapes | one value each | #2990: a/g; ri/la with a separate la; pi/ne; su/ta; sa/ce | same values, split here into separate shapes |
| triangle | d only | #2986: d or cc | cc is missing here |

Labels that only look contradictory (same letters used for different shapes): B, H, O and cc in #2986, q0 in #2990.

## The reading of cc. 3r-4r (twocool, PR #3371) and the check with the other transcription
`twocool/` has a new transcription of the 49 cipher lines (1,859 signs), the key with values added from the VI/82 sheets, the unedited decryption, the reading and an English
translation. Count of the review: 730 of 743 cipher words by the key alone (98.3 %). The 13 others are the ten marked in the reading and three words where a doubled l is
written once (`de l la`, `de l le`). The transcription is not blind.

Mikael Hammarlind's transcription (`transcription2026/`, frozen before he saw a decode; second pass rebuilt in `pass2_rebuilt/`, #5556) was decoded with the same key by script in the
review. It does not build sentences by itself, but 43 of its 49 lines are nearest to their own line of twocool's text, in the right order. This supports that the text is the one on the leaf; it
does not check each sign.

His own test of 22 December (`test2026/`), with the unified key on his transcription and a rule fixed beforehand, did not pass: 0.569, below the best of 200 controls (0.712). The rule looks for common words in a text without word breaks,
and wrong keys score high on it too. It speaks neither for nor against the reading.

The replay (`replay.py`, `docs/_replay.py ridolfi1508`) reproduces the reading from key and transcription with every difference marked.

## What the letter says
Ridolfi tells the gonfaloniere what he keeps vague in his letters to the Ten. The lord of Carpi told him that the Pisan envoy had asked the Legate to have the King take Pisa, and that the Legate had refused. He has put 300 gold crowns
into the hand of a friend at court: by the wording, Robertet, the King's secretary. The money came on letters of Tommaso Guadagni through a merchant of Blois. The Pisans suffer because they cannot sow. The généraux of finance have not yet named a sum.
That the friend is Robertet rests on the syntax of the passage and on the sister letter; the copy of 17 January says only "l'amico". The people were identified by twocool (`twocool/README.md`); not checked in the review.

## Transcription doubts
The signs twocool was unsure of (`twocool/README.md`), as listed there; the review did not open the images.
- 38 (3rL21) - read: Pisa; checked: image, decode; after "alli" the sense is Pisani, 42 on the sheet; a hole
- 92 (3rL20, 3vL01) - read: [92]; checked: image, decode, key sheet; no such number on VI/82 c. 3r; unresolved
- 2 (4rL08) - read: [2]; checked: image, decode; the plain number or the entry "Roano 2" of VI/82 c. 3r; unresolved
- blotted sign after "quel" (3vL01) - read: li; checked: image, decode; [?quelli]
- triangle (3rL16, twice) - read: cc; checked: image, decode; same shape as d, cc is its second value on the sheet; holes
- "a pp ri ss i" (3rL15) - read: app{a}rissi; checked: image, decode; no sign for the second a; a hole
- 14 (4rL11, L12) - read: 14; checked: image, decode; the 4 has the form of the sign for q
- n-like sign with looped tail (3rL07, L15) - read: null; checked: image, decode, key sheet; shape not matched on the sheet
- first sign of 3rL01 - read: null; checked: image, decode, key sheet; be would fit the shape, not the sense
- overwritten signs (4rL07 "intorno") - read: to r; checked: image, decode
- last sign of 3vL06 - read: i, surplus; checked: image, decode; not explained
- struck signs (3vC03, 4rL05) - read: nothing; checked: image, decode; the sense runs on without them

## Remaining gaps
- Code numbers [92] (twice) and [2] - blocker: no-key-material; 92 is not in the name list of VI/82 c. 3r as read by twocool
- Seven words with a letter that the key does not give or with a doubtful sign, and three with a doubled l that the reading writes once - blocker: illegible; slips of the writer or signs with two values, listed in `twocool/README.md`
- Comparison with the manuscript by a person; blotted and struck signs - blocker: needs-physical-access; the public images are about 830 px wide

## Escalation
- [x] siblings: the sister letter cc. 1r-2r (Ridolfi to Soderini, 25 Nov 1507) in the same file carries a contemporary interlinear decipherment and gave the key; the sibling key `targets/machiavelli1510v134` applied
- [x] clear-pages: no gloss or clear copy found for cc. 3r-4r; only cc. 1r-2r are glossed
- [x] known-keys: Carte Machiavelli VI/82 c. 2r ("Cifera a li Oratori di Francia et Roma") fits the glosses and is applied; no other key of the series tried
- [x] print: Desjardins II has no Ridolfi dispatch of Nov 1507-Jan 1508; a web search for the letters (18 Dec 2026) found nothing; no other edition searched
- [x] key-rebuild: done 22 Dec 2026 from all three VI/82 sheets and the glosses of c. 1r; pre-registered re-test: 0.937 (best of 200 controls 0.320) on c. 1v lines 1-6, lines not strictly held out: an earlier agent had read their glosses to build the first key, and the agent of this re-test saw scraps of them while cropping; post hoc check, not a second test: without the five 1507-08 additions, 0.881 against 0.306; see `h3/`
- [x] retry: the letter was transcribed again twice with the new sign distinctions (twocool, Mikael Hammarlind) and read

## Files
Frozen files are kept byte for byte, so their comment lines stay in French: `key/KEY_1508.tsv`, `transcription/H_chiffre.txt` (hashes in `protocol/GEL-1.sha256`, paths relative to `protocol/`; `transcription/LEGENDE.md` is the French frozen legend and `transcription/C_3r_l1-4.txt` the first four-line pass, both hashed before the test), and, added after the test, `transcription/H_glose.txt` and `protocol/MESURE_H.txt`. `key/KEY_1508b.tsv` = the frozen key plus the corrections made after the test. `transcription/LEGEND.md` is the English version of the frozen legend. Decoder: `python3 key/decode.py key/KEY_1508b.tsv transcription/C_3r_l1-9.txt` (same for `transcription/C_3r_l10-4r_fable.txt`). These are the first passes; the reading is replayed by `replay.py`.
