# kirchmann1717: Kirchmann and Manteuffel, The Hague and Berlin, Dec 1716 - Jan 1717, in Flemming's key with Kirchmann (DECODE R5075)

Status: read in part (22 Dec 2026, after check 10 and the maintainers' review of PR #3043). **Seventeen papers: 2,323 of 2,529 cipher words read (0.919); 2,045 by the key alone (0.809).** The 2,323 are the key's words, the clerk's one-digit slips seen on the image, and the words of the office's close texts (decipherment, clear column, glosses, words between the lines). The office's freer clear texts (0054R-0055R, 0065R-0067R) give 104 more, 2,427 (0.960); they are counted as holes, because they are worded differently and the G2 test against 0054R missed its pass mark. By group: the nine papers of 21 Dec 2026, 1,602 of 1,699 (1,487 by the key alone); the four letters M1-M4 (0026R-0036L, 0070R-0079L), 283 of 318 (146); G1, G2, G4 and G5, 438 of 512 (412). Every paper is given whole in French with the cipher in place and in English (`letters/`). Read (0.95 and over), 9: G1 (0.954), G5 (0.976), G5b, L8, L67, L110, C5, M3, M4 (0.963). Read in part, 8: N1 (0.945), G2 (0.712), G4 (0.707), G2b (0.880), P41 (0.934), L68 (0.742), M1 (0.721), M2 (0.902). M2, M3 and M4 rest mostly on the office's words between the lines (key alone 0.268, 0 and 0.426). Each class is marked in the ledgers (`READING_papers_words.md`, `READING_new_words.md`, `READING_g_words.md`). All earlier figures are superseded, among them 2,427 of 2,529 as the headline, 2,428 of 2,529 (after check 7), 2,434 of 2,529 (after check 6), 2,395 of 2,531, 1,919 of 2,019 and 1,656 of 1,699 as a total. Split off `targets/flemming1716` at review (round 31, 9 Dec 2026): these letters are in another
key, so they take their own folder (one key, one target). Work by Andrew Beling (ajbeling), with AI agents, PR #1618;
`README.md` here is the contributor's own account; its figures were brought up to date in December 2026. The cipher items of "131" in
HStA Dresden 10026 Geheimes Kabinett Loc. 00695/05, listed as an unread gap in `flemming1716`, are in the key
catalogued in DECODE as record R5075 (Loc. 03233/02, about f. 135: "Chiffre de Monsr. Pultenay et Loss, Kirchmann,
Watzdorff"), in which 131 is Kirchmann and 126 Loss. The key's note on struck numbers ("Un chiffre raié d'une seule
ligne ... est signifiant, et annulle le precedent") is what makes the pages decode: a struck number is a letter or a
name from a second table and cancels the number before it.

## How the cipher works

Most letters are numbers of two digits, and each letter has several, so that none stands out (*e* is 22, 23, 24 or 86). Numbers above 101 are
mostly names: 339 is Baron Görtz, 199 the King of Prussia. The trick is the struck number. A number with a line through it
is not a mistake: it cancels the number before it and brings its own value from a second table (struck 200 to 225 are *a* to *st*). Read without this rule, the text
comes out as nonsense. The clerks also slip: a wrong digit, a forgotten stroke.

Worked line, frame 0092R, checked on the image (`x` = struck). The clear text before it is "il me", he would ... me:

| Number | x224 | 82 | 19 | x217 | 62 | 22 | 60 | 45 | x213 | 90 | 66 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Letter | ch | a | (cancelled) | s | s | e | r | (cancelled) | o | i | t |

*Il me chasseroit*: "he would drive me out". Further on, `85 23 395` is *d*, *e*, *Berlin*.

## What was happening

Ernst Christoph von Manteuffel was the Saxon envoy in Berlin [1]; Count Flemming was Saxony's field marshal and first minister [2]. Their master Augustus II was
also King of Poland. In November 1715 Polish nobles had formed the Confederation of Tarnogród against him and his Saxon troops. Russian troops
came in; peace was signed in November 1716; a Diet was called for 1 February 1717 [3]. These letters fall between.

Kirchmann reports talks at The Hague with Görtz, minister of the King of Sweden. Kirchmann is "an old confidant" of Görtz (0045L). In December 1715, at the siege of Stralsund, a letter in cipher from Görtz was found in a packet sent out of the town, addressed to "un nommé Kirchmann Secrétaire du Comte de Flemming"; he was put under arrest, and said that Flemming had the key [6]. The name, the master and the correspondent fit; we take him for the same man. Ilgen was the
King of Prussia's chief adviser on foreign affairs [4]. Löllhöffel, by the letter itself, was Prussia's envoy at Warsaw.

On 8 January Manteuffel tells of an audience with Frederick William I on "the great affair". The letter says only that by this project a king of Poland "would be" sovereign. Flemming had earlier proposed that Prussian troops help Augustus establish his sovereignty in a reduced Poland [5]; that this is the same
project is our guess. The King does not say that he fears Augustus. He fears a later, sovereign king, less his friend than "the present one".

[1] https://de.wikipedia.org/wiki/Ernst_Christoph_von_Manteuffel. [2] https://de.wikipedia.org/wiki/Jacob_Heinrich_von_Flemming.
[3] https://en.wikipedia.org/wiki/Tarnogr%C3%B3d_Confederation. [4] https://de.wikipedia.org/wiki/Heinrich_R%C3%BCdiger_von_Ilgen.
[5] L. R. Lewitter, "Towards Partition", part 1, https://sgecr.co.uk/lewitter/chapter6part1.html. All opened 21 Dec 2026.
[6] A letter from the camp dated 8 December 1715, in the journal of the 1715 campaign printed by J. G. Droysen, *Geschichte der preussischen Politik*, IV.4 (Leipzig 1870), pp. 357-358, https://archive.org/details/p4geschichtederpre04droyuoft (opened 22 Dec 2026; p. 358 read on the page image, p. 357 in machine-read text).

## Documents

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/05 (digital copy guid
0df87c58-2e33-4bd0-957d-31250bfd8d9b, `fullsize/NNNN.jpg`). Groups counted in `transcriptions/*_settled.tsv`.

| Item | Frames | Groups | Plain text of the time (what it is, seen on the image 18 Dec 2026) | Test (pass mark 0.80 and above every null, fixed before decoding) |
|---|---|---|---|---|
| G1 Kirchmann to Manteuffel, 26 Dec 1716, copy, items 1-2 | 0046R-0047L | 604 | the office's decipherment on receipt, 0048R-0049L (headed '131. 26 Xbre', another hand) | 0.842 (null max 0.069), pass |
| G3 the same letter, items 3-10 and P.S. | 0050R-0051R | 463 | the same decipherment, 0049L-0049R, as a summary (each item's opening, then 'etc.') | 0.806 (0.101), pass |
| G2 Manteuffel to Kirchmann, 5 Jan 1717, copy | 0052R | 257 | a clear text in a freer wording, 0054R (taken for Manteuffel's own minute on 18 Dec 2026; more likely the chancery's decipherment, see the section of 21 Dec 2026) | **0.658 (0.127), a miss** |
| N1 Kirchmann to Manteuffel, The Hague, 3 Jan 1717, copy | 0059R-0062R | 296 + 2,141 | none in full; 40 short interlinear glosses (partial decipherments) | language test 0.862 and 0.894 (null maxima 0.713 and 0.678), pass |
| G4 Manteuffel to Kirchmann, mid-Jan 1717 | 0063R-0064L | 816 | a clear text with corrections and underlined words, 0065R-0067R (taken for Manteuffel's minute on 18 Dec 2026; for 0066L-0067R a decipherment is more likely, see the section of 21 Dec 2026) | 0.805 (0.083), pass |
| G5 Manteuffel, *Pro memoria pour 126* [Loss], right column | 0080R | 162 | the clear left column of the same encipherment sheet (the cipher column is struck through with one diagonal line) | 0.821 (0.128), pass |

The eight papers read whole on 21 Dec 2026 (no test: the key had been tested before; groups counted in the files the
count uses, `transcriptions/<page>_p.tsv` or the latest earlier one):

| Item | Frames | Groups | Plain text of the time | Cipher words read (G2b, P41, L68: with the freer text; counted without it) | By the key alone |
|---|---|---|---|---|---|
| G5b end of the *Pro memoria* for Loss, points 3-5 | 0081L-R, right column | 322 | the clear left column of the same sheet | 62 of 62 (1.000) | 50 (0.806) |
| L8 Manteuffel to Flemming, Berlin, 8 Jan 1717, no. 5, first part | 0083R-0087L | 1,866 | the chancery's decipherment, 0099R, 0100L-R, 0101L | 327 of 328 (0.997) | 295 (0.899) |
| L67 the same letter, second part (audience with the King of Prussia) | 0088R-0097L | 1,433 | the same decipherment, 0102R, 0103L; a few glosses | 252 of 254 (0.992) | 228 (0.898) |
| G2b rest of G2 | 0053L | 381 | 0054R (as G2) | 74 of 75 (0.987); counted 66 of 75 (0.880) | 64 (0.853) |
| P41 end of the same letter | 0056R, 0058L | 979 | 0055L-R (as G2) | 210 of 212 (0.991); counted 198 of 212 (0.934) | 191 (0.901) |
| L68 second half of G4, mid-Jan 1717 | 0068R, 0069L-R | 870 | 0066R-0067R (as G4) | 152 of 159 (0.956); counted 118 of 159 (0.742) | 108 (0.679) |
| L110 two letters of an unnamed informant at Berlin to Manteuffel, copies | 0109R-0110R | 414 | none | 80 of 82 (0.976) | 76 (0.927) |
| C5 Manteuffel to Flemming, 5 Jan 1717, and P.S. 2 of 8 Jan 1717 | 0044R-0045L, 0107R-0108L | 55 | glosses on 0107R and 0108L | 18 of 18 (1.000) | 17 (0.944) |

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

## Gloss check, crop settlement and word count (18 Dec 2026)

Work by Claude Opus 5.5 (lead agent) with one blind Claude Opus 5.5 helper for the glosses; local, nothing posted; no
person has checked it.

- **Held-out gloss check of N1: a miss.** Before any gloss was transcribed, the key, the N1 transcriptions (A, B,
  settled) and decodes, `verify.py` and the scorer `scripts/gloss_test.py` were hashed (`freeze/MANIFEST_gloss.sha256`)
  and the manifest's SHA-256 time-stamped by FreeTSA (`freeze/gloss.tsr`, 18 Dec 2026 23:41:21 GMT); the pass mark was
  written first (`freeze/PROTOCOL_gloss.md`). No earlier test had used the glosses. The glosses were then read by the
  lead agent (`glosses/gloss_A.tsv`, not blind: it had seen the decode of 0059R and 0060L) and by a helper given only
  image crops (`glosses/gloss_B_blind.tsv`), and settled on crops (`glosses/gloss_settled.tsv`: 45 marks, 40 letter
  glosses, 2 clear insertions, 2 figures, 1 stray mark). Share of gloss letters found in the frozen decode of the runs
  under them (blocks of 3+): **0.673 (224/333) against the 0.80 mark; null maximum 0.048 over 1,000 shuffled keys**.
  Blind reading alone 0.624, the lead agent's 0.658. Five glosses agree in full, 24 in part, 11 not at all. The
  decode is far above chance but the mark is missed: the glosses stand where the cipher is faulty or doubtful (the
  office's decipherer wrote them where he had trouble), so many short ones (*Le*, *non*, *une*, *ou*) or ones over a
  slip (*reste* over a misread group) cannot match; some long ones are hard to read on the microfilm (*?agre?ena*,
  which is *ma presence* in the decode). After the test the glosses were used as the period's reading of three words.
- **Crop settlement.** 14 groups of N1 were settled on enlarged crops of the archive frames, one line each below and in
  `transcriptions/SETTLE_N1_2026-12-18.tsv`; `scripts/apply_settle.py` writes `transcriptions/<page>_final.tsv` (the
  frozen `*_settled.tsv` are unchanged) and `decode/<page>_final.txt` is the key applied to them. 24 groups one digit
  away from what the word needs were looked at (`reading/CHECKS_N1.tsv`): 18 are the clerk's slips as written (two
  underlined by a hand of the time), 1 was our misreading (0059R run 5, now settled), 5 cannot be told on the
  microfilm (4 or 9; 1 or 4) and count either way.
- **Word count of N1, by script** (`scripts/count_reading.py`, `reading/N1_runs.tsv`, ledger `READING_N1_words.md`,
  output `reading/COUNT_N1.txt`): **449 of 505 cipher words read (0.889)**: 397 given by the key from the groups as
  transcribed, 26 by the read bar's one-digit rule on doubtful groups, 23 by one-digit slips looked at on the image, 3
  only by a gloss of the time (marked); 56 holes. First page 53/59 (0.898), pp. 42v-45 396/446 (0.888). A name or term
  code is one word; a word cut by clear syllables is one word. Our reading of N1 is independent of the office's: the
  key is the period key applied unchanged, and the glosses were compared only after the freeze, apart from the three
  words marked as theirs.
- **G1-G5, plain texts of the time.** Looked at on the frames: G1/G3's clear is the decipherment Manteuffel's office
  made on receipt (0048R-0049R, another hand, items numbered as in the cipher); G2's and G4's are Manteuffel's own clear
  minutes (0054R; 0065R-0067R, a corrected draft with the words to be coded underlined); G5's is the left column of
  the encipherment sheet itself. So G1/G3 are read by the office (our decode checks that decipherment); G2, G4 and G5
  are letters whose plain text survives in the writer's draft. Word counts by alignment with those texts
  (`scripts/count_clear.py`, `reading/COUNT_G*.txt`; estimates, the alignment divides the words): G1 items 1-2 153
  words, 101 given by the key as transcribed, 44 more by the decipherment, 8 not covered; items 3-10 and P.S. 119, 63
  by key, 39 inside the summary's openings, 17 not covered; G2 70, 33 by key (its minute does not give the cipher's
  words); G4 179, 108 by key, 71 by the minute; G5 43, 31 by key, 10 by the clear column, 2 not covered. None of these
  clear texts is listed as our decryption; they stay under `contemporary` and `clear/`.
- **DECODE R5075 images 29253-29254** were looked at: a table of letter pairs (ab ... zu) with two numbers each (about
  15-199 and 579-763), a different system whose numbers clash with the letter table; nothing in these letters uses it.
  The gap is closed. [Corrected 20 Dec 2026, night: 29254 also holds a nomenclator (about 289-578); the two images are a second
  system of the record. No counted page uses it, and 0104R-0105L, tested against it, are in another key.]
- Checks run: `python3 -I verify.py --key keys/R5075_key.tsv` (every merge reproduced, every frozen decode identical,
  the five ground-truth scores as before); `docs/_check_profile.py` valid and `docs/_check_reading.py` run on a scratch
  copy of the repository tree; `docs/_check_writeup.py` not run (it works only inside the repository).

## Three more papers in this key (20 Dec 2026)

Work by Claude Opus 5.5 (lead agent, reader A) with one blind Claude Opus 5.5 helper (reader B, who saw no key, decode
or other reading); local, nothing posted; no person has checked it. Reading, French summaries and the run-by-run text:
`READING_jan1717.md`.

- **What was transcribed.** Files 0081L-0081R (the rest of the *Pro memoria pour 126*, items 3-5: cipher column
  beside the clear column, pp. 60v-61), 0083R-0087L (Manteuffel to Flemming, Berlin, 8 Jan 1717, no. 5, pp. 63-66v)
  and 0088R-0094R (Manteuffel to Flemming, [Berlin, January 1717], his audience with the King of Prussia, pp. 67-71;
  frame 0093 shows the same page as 0094L). 18 pages, 3,443 groups. 0082R (a clear copy of Manteuffel to Nostitz,
  5 Jan 1717), 0090L and 0095-0096 are clear text.
- **Two readings, merged, settled on the image before decoding.** The readers agreed on all but 121 groups; 58 of
  those were settled on enlarged crops under a rule written and time-stamped first (`freeze/SETTLE_RULE_2026-12-20.md`,
  FreeTSA 20 Dec 2026 20:00:30 GMT), 63 stay open and decode as `?`. The raw readings, the merge, the settled files and
  the key were then hashed (`freeze/MANIFEST_jan1717.sha256`, FreeTSA 20:05:44 GMT) before any decoding.
  `python3 -I scripts/rebuild_jan1717.py` rebuilds the merge, the settled files and every decode (all as recorded).
  The manifest names the files by their paths in the working folder: `A/`, `B/` and `merged/` are now under
  `transcriptions/raw_2026-12-20/`, `settled/<page>_settled.tsv` under `transcriptions/`, `settle/SETTLE.tsv` is
  `transcriptions/SETTLE_2026-12-20.tsv`, `freeze/R5075_key.tsv` is `keys/R5075_key.tsv`, and the three working scripts
  are in `scripts/work_2026-12-20/`; all 81 hashes match these copies (checked 20 Dec 2026).
- **Decode and count.** Key R5075 unchanged with its cancel rule; one addition fixed before decoding: a number
  crossed out with heavy strokes by the clerk (a deletion, unlike the key's single thin line) is dropped
  (`~N`). Word count by `scripts/count_reading.py` (the 18 Dec script with three marked additions: `~N` skipped, a
  continuation fragment at the start of a run not counted again, letters after a name code kept in its word):
  **554 of 616 cipher words read (0.899)**: G5's continuation 53/62 (0.855), the letter of 8 Jan 1717 295/327 (0.902),
  the audience letter 206/227 (0.907). 460 by the key alone, 21 by the one-digit rule on doubtful groups, 71 by the
  one-digit rule after a look at the image (`reading/CHECKS_jan1717.tsv`: 72 groups looked at, 70 as the clerk wrote them
  or not told apart on the image, 2 our misreadings), 2 only by an interlinear gloss of the time (`glosses/gloss_jan1717.tsv`).
- **The clerk's struck 260, 264, 402 and 404.** Struck numbers the key lacks stand 14 times where the word wants
  struck 200, 210 or 204; both readers read them alike and the crops show the looped middle digit (260, 264) or a
  first digit shaped like 4 (402, 404). They are counted only through the one-digit rule after the image look.
- **Codes 137, 139, 142 and 192** (open in N1): the key sheet (DECODE image 29251, looked at 20 Dec 2026) leaves
  132-143 and 189-197 blank. The values were never on this sheet; they stay holes (no key material).
- **Not settled toward the sense.** On 0089L the readers wrote 208, 203, 219 and 203, 218 unstruck (B sure, A
  doubtful), and the merge rule kept them so; the decode would read "Printzen de luy demander Audience de ma part" and
  "droit a" if 203, 219 and 218 were struck. Five words stay holes; a person's look at file 0089 would settle them.

## Third batch: rest of G2, pp. 41-41v, file 0110 (20 Dec 2026, evening)

Same readers, merge rule and key as the section above; local, nothing posted, no person has checked it.
- Transcribed twice (B blind): files 0053L (rest of G2, p. 39v), 0056R and 0058L (pp. 41-41v of Manteuffel to
  Kirchmann, 5 Jan 1717: the fold-in the register lists as `kirchmann1717-p41-5jan1717`, read here anew, not from the
  12 Dec package), 0068R, 0069L, 0069R (pp. 50-51v) and 0110L-0110R (p. 80v-81). 2,637 groups; the two readers
  disagreed on 98, all left doubtful (no image settlement this time); everything hashed and stamped before decoding
  (`freeze/MANIFEST_k2.sha256`, FreeTSA 20 Dec 2026 20:41:52 GMT; `freeze/NOTE_k2.md`). Raw readings:
  `transcriptions/raw_2026-12-20b/`; decodes `decode/k2/` (0110L: the same as `decode/c/0110L.txt`).
- Counted (`reading/k2_runs.tsv`, `reading/COUNT_k2.txt`): 0053L 51/79, 0056R 89/113, 0058L 68/99, 0110L 2/3, 0110R
  53/76; **263 of 370 (0.711)**, made before the doubtful groups were settled (superseded: 291 of 370 after the settlement and image looks of the next section). Most holes are struck numbers read as plain by both readers (a plain 200-225 is a name
  code, a struck one a letter), which the one-digit rule cannot repair; 26 one-digit groups are listed for an image
  look (`reading/LOOK_k2.tsv`) and are holes until looked at.
- Not counted: 0068R, 0069L and 0069R decode only in pieces (`decode/k2/`): in this hand the strokes through 2xx are
  mostly not visible to either reader, so names stand where letters are wanted. 0027R-0032R (a copy whose cipher runs
  are crossed out by continuous lines, numbered 5-8, with glosses of the time: V.E. over 110 and over struck 227, Mr
  d'Ilgen over 202, le Czaar, Roy d'Angleterre) were transcribed by reader B only and not decoded: the cancellation line
  hides each number's own stroke.

## Settlement repaired, one-digit looks, covering letter (20 Dec 2026, late)

Work by Claude Opus 5.5 (lead agent) with one blind Claude Opus 5.5 helper (it saw no key, decode, reading or clear
text of these pages); local, nothing posted; no person has checked it.

- **The breach.** The third batch above was decoded and counted with its 98 reader disagreements unsettled (14 words
  counted by the one-digit rule on them). A settlement rule was written and time-stamped first
  (`freeze/SETTLE_RULE_2026-12-20b.md`, FreeTSA 20 Dec 2026 20:50:55 GMT): the blind helper reads each place on the
  frame, given only crops, the neighbours and the readers' options; a place is settled when it is sure or likely and
  its value is one of the options (a third value only if sure); the lead agent applies the calls mechanically
  (`scripts/work_2026-12-20b/apply_settle.py`, log `transcriptions/settle_2026-12-20b/APPLIED.tsv`). The settled
  files and every input were hashed and stamped before the decode was rerun (`freeze/MANIFEST_settle2.sha256`,
  21:31:46 GMT). Two calls were read from the helper's own notes before applying: K057 (value column 204, note
  "written x204") as x204, and 0051R run 9 (one heavy line across the run hides each group's own stroke) left open.
- **Result.** k2: 76 of 98 places settled, 22 left open (under the cancellation lines, blots, the page edge); G3-G5:
  39 of 62 settled, 23 open. New files `transcriptions/<page>_final.tsv` (the frozen `*_settled.tsv` are unchanged;
  the count script prefers `_final`), decodes `decode/k2_final/` (six pages that came out the same as in `decode/c/` are kept only there, see `COPIES.tsv`). **Count before settlement 263 of 370; after
  settlement, reading unchanged, 268** (13 of the 14 doubt-rule words confirmed, one, *donne*, now a hole; six holes
  read); one reading change for a word the key now gives (`reading/k2_READING_CHANGES.tsv`: 0110R run 2 *son <Secret>
  aire*): 269.
- **One-digit looks.** The 28 groups the count lists as one digit from the letter the word needs were read blind (no
  options, `transcriptions/settle_2026-12-20b/LOOKS_k2_read.tsv`) and entered as `reading/CHECKS_k2.tsv` under rule 6:
  15 written as transcribed (the clerk's slip), 5 written as the alternative (our misreading), 2 undecided between the
  two (count either way), 6 another shape or not told (holes). **k2 now 291 of 370 (0.786)**: 267 by key alone, 2 by
  the doubt rule, 22 by the one-digit rule after the look. The six open looks are listed for a person's look.
- **Covering letter, Manteuffel to Flemming, Berlin, 5 Jan 1717** (files 0044R-0045L; the "covering letter 0045R" of
  the README): read twice (B blind), merged, four places settled by the helper (who also wrote B: a second look, not a
  third reader), frozen (`freeze/MANIFEST_cov.sha256`, 21:51:43 GMT), decoded: 15 of 15 cipher words: four name codes
  in the clear text (Kirchmann, Loss), "il y eut quelque mic-mac entre [Görtz] et quelqu'un des alliez", "comme un
  ancien confident de [Görtz] en [Hollande]", "de ce que [Görtz] fait venir une maitresse de Paris". Two short lines
  the same way (`freeze/MANIFEST_small.sha256`, 21:56:07 GMT): 0107R (P.S. 2 of 8 Jan 1717, "un pareil commerce avec
  Mr. W...": one name, its last seven groups under a long cancellation line, a hole) and 0108L ("sa cour", glossed so
  by a hand of the time; the key gives *cour*). `reading/cov_runs.tsv`, `reading/COUNT_cov.txt`: 16 of 18.
- **0104R-0106L** are a copy in another system (three-digit codes up to about 900, with interlinear glosses of the
  time); not this key. **0109L** is a second film frame of 0108L.
- The new manifests name files by their paths in the working folder: `settle/*` is `transcriptions/settle_2026-12-20b/`
  (the rule is `freeze/SETTLE_RULE_2026-12-20b.md`), `settled/k2/` and `settled/G/<page>_settled.tsv` are
  `transcriptions/<page>_final.tsv`, `settle/G/<page>_settled_frozen.tsv` are the frozen `transcriptions/<page>_settled.tsv`,
  `settled/cov/` is `transcriptions/`, `cov/A`, `cov/B`, `cov/merged` are `transcriptions/raw_2026-12-20c/`, and the
  scripts are in `scripts/work_2026-12-20b/`.
- Every count was rerun on 20 Dec 2026 with `scripts/count_reading.py`: N1 449/505 and files 0081-0094 554/616
  reproduce exactly.

## Repair after the independent check: settlements redone blind, strict count, 0068R (20 Dec 2026, night)

Work by Claude Opus 5.5 (kirchmann_fix, output/kirchmann_fix_2026-12-20/) with three Claude Opus 5.5 helpers that saw
no key, decode, reading, clear text of the time or earlier settlement; local, nothing posted; no person has checked it.
The independent check (output/verify_kirchmann_2026-12-20/NOTES.md) found: 49 words counted by the one-digit doubt
rule on disputes nobody had settled on the image; 14 N1 groups settled by the lead agent alone after decoding;
58 places of files 0081-0094 settled by reader A, a party to them; the covering letter's places settled by reader B,
its own transcriber; cov/MERGE_NOTE.md changed after its stamp; and two lines of this file contradicting each other on
0061R run 4. This section repairs all six.

- **Rule first.** `freeze/SETTLE_RULE_2026-12-20c.md` (FreeTSA 20 Dec 2026 22:30:45 GMT) before any settler saw a
  place: a disputed group is read only when a blind reader who is not a party settles it on the frame (sure or likely
  and one of the options, or sure of a third value); otherwise its word is a hole. `scripts/count_reading.py` gains a
  marked switch `--no-doubt-rule` (an unsettled disputed group gives no letter, not even through a one-digit check) and
  stops failing on a part-read option such as `?6`.
- **Reverted** (`scripts/work_2026-12-20c/make_base.py`): N1 to the frozen `*_settled.tsv` (the lead agent's 14 calls
  of 18 Dec undone); files 0081-0094 to the merge of A and B (reader A's settlements undone); 0044R, 0045L, 0107R,
  0108L to their merge (reader B's settlements undone). Measured on that base with the strict rule, before any new
  settlement: N1 417/505, files 0081-0094 502/616, third batch 289/370, covering letter 12/18 (1,220 of 1,509, 0.808).
  (These base counts were run once before the rule's stamp and once after it, to test the switch; no settled file
  existed then.)
- **Settled blind** (`transcriptions/settle_2026-12-20c/`): 236 places listed by script (`gen_places.py`): every
  doubtful group of the reverted N1, January and covering-letter files, the two N1 groups the lead agent had changed
  that were not doubtful (0059R run 5 x211/x241; 0061R run 4 68/66), the checker's places (0087L x204/x404; 0110R
  464/484 twice), and, in look mode with no options, the twelve one-digit checks the lead agent had decided toward the
  word. Settler S1 (N1, covering letter, checker's places) and settler S2 (January; it had transcribed only 0068R) each
  worked from band crops and the full frames with an enhancement sheet (`enhance.py`). Calls applied by
  `scripts/work_2026-12-20c/apply_c.py` (log `APPLIED_c.tsv`), unchanged.
  - Of the lead agent's 14 N1 calls the blind settler agrees with 11 (among them 0059R run 5 struck 241, *le Roy de
    Prusse*), differs on 2 (0059R run 8 {23|73}: 23; 0061R run 4: 68, not 66) and leaves 1 open (0059R run 4).
  - Of reader A's 64 January settlements the blind settler agrees with 34, differs on 17, and leaves 13 open.
  - Covering letter and two lines: B's calls confirmed for 0044R groups 11 and 12, 0045L, 0108L groups 2 and 6; open:
    0044R group 15 (blot), 0107R 80/90 (the settler reads a third value, 30, only likely), 0108L group 5.
  - Looks: 6 written as transcribed (4 of them undecided between the transcribed value and the alternative: counted by
    rule b6, as in the third batch), 5 read as another value (the transcription now carries that value and the word
    counts only if the key gives it: 0060R runs 20 and 23 read 65, not the 64 the word wants; 0081R, 0089R, 0092R as the
    lead had them), 1 neither (0060R run 14: a hole).
  - Result over the 258 choose places (0068R's 34 included): 202 settled, 56 open (31 with the deciding ink absent on
    the film, 20 ambiguous, 4 a value outside the options and only likely, and 0087L, below).
- **The eleven places of the earlier list** (review: output/review_kirchmann_places_2026-12-20/, two blind readers
  under its own stamped rule): its SETTLED calls applied by script, 0089L P3 struck 203 and P5 struck 218. Its SPLIT
  places went to a third blind reader (T01-T05, `CALLS_T.tsv`, which also made the second calls on the checker's places
  and a habit check): L02 struck 214 (agrees with the review's blind helper; the word *peut* is read); L21 struck 268
  (agrees with the review's helper; a value the key lacks, the word *puisse* stays a hole); P2 (0089L 219 unstruck,
  against the helper's struck), L18 (214 against the reviewer's 244) and L19 (262 against the helper's 202) stay open:
  three blind readers, no two agreeing on a definite value. P1 and P4 (0089L 203), L09, L26 stay IMAGE-LIMITED as the
  review classed them. The habit check (T09) found this clerk's bar joining 0 to 3 also in an unstruck 103 (0088R), so
  at P1 the bar is no evidence of a strike.
- **The checker's three places.** 0110R runs 2 and 4: 484 (*Secret*), not 464 (*Armistice*), by both blind calls
  (S1 and T06/T07, likely): SETTLED; the reading now has "affaire <Secret>e sur le tapis" and "a son <Secret> aire"
  (`reading/READING_CHANGES_c.tsv`). 0087L run 4 group 56: three blind calls, three values (S2 x404, T08 x204, a third
  call by S1 x484), all likely; the ink is present, the first digit's head is 4-like and its foot 2-like: open, class
  PERSON-WORTHY, one word (*e*); two of three readers see a first digit 4, which the key lacks.
- **Frozen before decoding.** Settler outputs, place lists, the reverted base, the settled files, scripts, the rule,
  the review's RESULT.tsv and the key hashed in `freeze/MANIFEST_fix.sha256` (280 files; paths are those of the
  working folder output/kirchmann_fix_2026-12-20/: `settled/<page>_final.tsv` = `transcriptions/<page>_c.tsv` here (a new
  suffix, so that the stamped `_final` files of 18 and 20 Dec stay byte for byte as their manifests hash them),
  `settle/S1`, `S2`, `S3`, `S4`, `T` and `private/` = `transcriptions/settle_2026-12-20c/`, `t0068/` =
  `transcriptions/raw_2026-12-20d/`, `scripts/` = `scripts/work_2026-12-20c/`), FreeTSA 20 Dec 2026 23:20:43 GMT
  (`freeze/fix_settled.tsr`). Decodes `decode/c/` came after (local file times).
- **0068R (p. 50) read anew.** The checker found runs 1-6 decoding as French and most strokes visible. Two new blind
  transcriptions (`transcriptions/raw_2026-12-20d/A`, `B`: 39 lines, 414 groups, 21 doubts each), merged by the rule
  of `rebuild_jan1717.py` (34 doubtful), settled by S1 (not a party: 27 settled, 7 open), frozen with the rest, decoded.
  Runs 1-6 read: "... avec [Görtz] qui nous retiennent; sans cela le concert seroit peut-être déjà fait; et en effet si
  nous voyons que l'on continue de nous ...; tant pour rien notre intérêt et la nécessité même nous obligera ... un
  effort pour achever de mettre ... à la raison, surtout depuis que nous [et] la Moscovie n'en sommes plus empêchez par
  les Confédérez" (16 of the page's 30 holes are in runs 1-6). In runs 7-12 (14 holes) both new readers saw unstruck the 2xx groups that the sense would want struck (e.g.
  "1) Que [Tolstoy] a tort s'il croit", "par le ra[le Prince Royal]so...ne[de Creutz]nt qu'il vous a tenu"): the
  copyist wrote them without the stroke, or the stroke does not show on the film; these words are holes. Counted
  (`reading/0068R_runs.tsv`, `reading/COUNT_0068R.txt`): **47 of 77 (0.610)**. 0069L-R, its continuation, not redone.
- **0104R-0106L against DECODE R5075 images 29253-29254** (held locally; no DECODE request): those images are a full
  second system (a syllabary of letter pairs, 15 to about 287 with homophones n+564, and a nomenclator from about 289,
  e.g. Kniphausen 344, le Czaar 355). 0104R uses other codes for the same names (Kniphausen 57.75.44.645.67.499.747,
  le Czaar 918, la Cour d'Angleterre 939: codes above 900, which R5075 lacks). **Not this key**: the letter (Görtz to
  Manteuffel, Hanover, 3 Jan 1717, copy) is in Görtz's own cipher; the glosses of the time give its reading.
  Details: output/kirchmann_fix_2026-12-20/LEAD_0104R.md. The 18 Dec line that 29253-29254 hold only a letter-pair
  table is corrected: they hold a nomenclator as well, which no counted page uses.
- **cov/MERGE_NOTE.md**: `transcriptions/raw_2026-12-20c/merged/MERGE_NOTE.md` is restored byte for byte to the
  version `freeze/MANIFEST_cov.sha256` hashes (63d297df...); the sentence and the section added after that stamp are
  kept unchanged in `MERGE_NOTE_ADDENDUM.md` beside it, hashed in `freeze/MANIFEST_fix.sha256`.
- **0061R run 4**: the 18 Dec settlement file and `0061R_final.tsv` held 66 (the line in the 18 Dec list was right;
  the line under "Transcription doubts", written 9 Dec, was stale). Both lines now say so; under rule c the call is
  68 (blind, likely).
- **Count** (`scripts/count_reading.py ... --no-doubt-rule`, run twice from this folder, same figures; after the freeze
  the script was changed once more, only to read `<page>_c.tsv` before `_final` and `_settled`: the counts are
  identical to those made in the working folder. The earlier counts of 18-20 Dec reproduce from the commit before
  this one, since the script now prefers the `_c` files): N1 **438/505**,
  files 0081-0094 **532/616**, third batch **291/370**, covering letter and two lines **14/18**: **1,275 of 1,509
  (0.845)**; with 0068R **1,322 of 1,586 (0.834)**. For comparison: the 20 Dec package 1,310/1,509 (0.868, with the
  doubt rule and the party settlements); the checker's strict recount 1,261/1,509 (0.836); the reverted base 1,220/1,509
  (0.808). Reading changes after the decode (rule c, point 7): four name codes the key now gives
  (`reading/READING_CHANGES_c.tsv`).
- **What the open places could still give** (`reading/IMPACT_open_c.tsv`, `scripts/work_2026-12-20c/impact.py`,
  triage only, it settles nothing): of the 46 places left open in N1, the January files, the covering letter and
  0068R (46 rows of that file; an earlier version of this line said 59), only 18 have an option that would make a word read, one word each. Even if all 18 went that way the count
  would be 1,293 of 1,509 (0.857). The bar of 0.95 cannot be reached on this film: most holes are the copyist's own
  faults (extra or missing groups, struck numbers written plain, values one digit off that the image confirms as
  written), codes the key sheet leaves blank (137, 139, 142, 192), and strokes lost under the later cancellation lines.
- **Classes of the open places that matter** (18): IMAGE-LIMITED 10, the deciding ink absent on the film or buried
  under overwriting or a heavy deletion (P088, P089, P099, P178, P182, P204 under the vertical cancellation line or a
  blot; P130, P139, P150, P195 overwritten or heavily struck) - blocker: a colour image of the original (archiv.sachsen.de unreachable since 12 Dec
  2026) or a look at it in Dresden. Hand-form questions 6: 0084-0088 x204 against x264 four times (P159, P164, P167,
  P174: "a bowl with a short upward hook", the clerk's 0 or a 6), 0061R x211/x214/x219 (P067) and 0062R x200/x210/x260
  (P083): one blind call each, ambiguous; a second blind call with an exemplar sheet of this clerk's 0, 6, 1 and 4 is
  the next machine step before any of them could go to a person. [Done 20-21 Dec 2026: the four x204/x264 places IMAGE-LIMITED after a population test, P067 given a third blind call (x219) but left open, PERSON-WORTHY, since no two blind calls agree; P083 IMAGE-LIMITED; see the final section.] Rule-bound 1: 0081L P091, where the settler reads a
  deletion ~60 (likely), which decodes like the option ~66, but rule c takes a third value only when sure. PERSON-WORTHY 1: 0087L group 56 (three blind calls,
  three values), one word.

## Final machine steps after the second cold check (20-21 Dec 2026, kirchmann_final)

Work by Claude Opus 5.5 (lead agent, output/kirchmann_final_2026-12-20/) with two Claude Opus 5.5 helpers that saw no
transcription, key, decode, reading or earlier call; local, nothing posted; no person has checked it. Work list: the
second cold check, output/verify_kirchmann2_2026-12-20/NOTES.md.

- **Two wording errors corrected** (here and in `profile.json`): the open places that could still matter were drawn from
  46 open places (the 46 rows of `reading/IMPACT_open_c.tsv`), not 59; and 0068R's 30 holes are not all in runs 7-12:
  16 are in runs 1-6, 14 in runs 7-12.
- **Manifest.** The line for `scripts/count_reading.py` in `freeze/MANIFEST_fix.sha256` fails: the script was edited at
  18:42:47 EST, after the 23:20:43 GMT (18:20:43 EST) stamp, and the frozen copy was not kept; the current script
  (before the change below) still gives the filed counts byte for byte. `freeze/MANIFEST_fix.sha256` is kept unchanged.
  `freeze/MANIFEST_final.sha256` (FreeTSA 21 Dec 2026 00:28:39 GMT) hashes the state with P067 settled, since reverted
  (below); it is kept as a record and is superseded by `freeze/MANIFEST_final2.sha256` (FreeTSA 00:52:03 GMT), which
  hashes the current script and all data and verifies line for line. 12 lines of MANIFEST_final no longer match: the
  3 files removed with the P067 revert and 9 changed after it (the count script, the N1 run file and count, the
  ledgers).
- **Two counts, both shown.** By the read bar's rules: 1,273 of 1,509 (0.844), of which 1,169 by the key alone, 97 by
  the one-digit slip rule after a look at the image (README, Conventions) and 7 only by an interlinear gloss of the time
  (sort, donneroit, une, sentimens, article, ancienne, tout). From the key alone: 1,169 of 1,509 (0.775). With 0068R:
  1,320 of 1,586 (0.832) and 1,216 of 1,586 (0.767). Per part (key alone in brackets): N1 436/505 (412), files 0081 and
  0083-0094 532/616 (475), third batch 291/370 (268), covering letter and two lines 14/18 (14), 0068R 47/77 (47).
- **Two words of N1 wrongly counted as read, now holes** (found while joining the cipher with the clear text, 21 Dec
  2026): 0061R run 8 *de?* (a letter not read: the counter matched the reading's '?' with the decode's '?'; one marked
  line in `scripts/count_reading.py` now makes any word with '?' a hole) and 0061R run 14 *pmmwer* (the letters the key
  gives, written as if they were the word; `reading/N1_runs.tsv` now has *premier*, which the key does not give: a hole).
  N1 438 to 436. A scan of every word counted as read against the repository's French lexicon found no other such word
  (the rest are names, elisions such as *quon*, period spellings, Latin and halves of words cut by clear syllables).
- **Every slip-rule and gloss word marked.** The reading files of 18-20 Dec carried the marks of the superseded counts,
  and the run files of the third batch, the covering letter and 0068R carried none. `scripts/mark_readings.py` writes
  `READING_N1_words.md`, `READING_jan1717_words.md`, `READING_k2_words.md`, `READING_cov_words.md` and
  `READING_0068R_words.md` from the counter's output: a hole `[word]`; a slip-rule word `wo{+r}d`, the letters in
  `{+...}` being those the key does not give from the group as transcribed (found by aligning the word with the decode
  of its run; none had to be marked whole); a gloss word `wordᵍ`. The script stops unless the marked words of each class
  equal the counter's totals; they do (97 slip, 7 gloss). The profile's readings now point to these ledgers;
  `READING_jan1717.md` keeps the English summary and its count table is brought up to date.
- **Population test, P159, P164, P167, P174** (`transcriptions/settle_2026-12-21/`: `PROTOCOL_final.md`, place list,
  tile key, blind brief and calls; FreeTSA 21 Dec 2026 00:18:06 GMT before any call, calls frozen 00:25:52 GMT before
  comparison). Question: does this clerk have a 6-before-4 form that can be told from his 0-before-4 form? A blind
  helper called 31 shuffled tiles: every undisputed x204 on frames 0086 and 0087L (16), every undisputed plain 64 there
  (9), the two undisputed x264 of the letter (calibration) and the four places. Pass mark, fixed first: at least 7 of
  9 plain 64 called 6, at most 1 of 16 x204 called 6, and at least 12 of 16 called 0. Result: 64 called 6 9 of 9; x204
  called 6 3 of 16 (likely), 0 only 2 of 16, cannot tell 11. **Not separable**: in struck groups this clerk's 0 shows
  the same small bowl with a rising stroke as a 6 (the helper: the ink above the strike merges into one mass that "could
  be a squeezed 6 loop or the top half of a 0"). The two undisputed x264 were called 6 (sure); the places were called
  6 (likely) twice and cannot tell twice. So no reading of 0 or 6 at the four places can be told on this film: the four
  are **IMAGE-LIMITED**, blocker a colour image of the original or a look in Dresden. Not re-counted (nothing settled).
  Limit, stated in the protocol: the 64 tiles are unstruck two-digit groups; the failing criterion is the x204 side,
  which that limit does not touch. (Under the README's slip rule, where the image cannot tell the key's group from a
  one-digit slip the word counts either way; rule c excludes the doubt rule for disputed groups, so these four words
  stay holes.)
- **P067, 0061R run 16 group 31, `{x211|x214|x219}`: a third blind call** from a helper given only the frame, the
  coordinates, the options, rule c and an exemplar sheet of eleven undisputed x211, x214 and x219 of the same page:
  **x219, struck, likely**, ink present but ambiguous (three strokes after the 2, the last ending in the hairline tail
  of this clerk's 9; the bowl not closed at the top). It was first applied as settled; the lead of the work then ruled
  that a place is settled only when two blind calls agree, and here no two do (S1 under rule c: x211 or x214, cannot
  tell; this helper: x219; the second cold check's x211 was not a blind call). **Reverted: open, PERSON-WORTHY**, like
  0087L (one word, *sur* if x219). `transcriptions/0061R_d.tsv`, its decode and `scripts/apply_d.py` are removed, and
  the count script is back to the version that made the filed counts (plus the '?' line above).
- **P083, 0062R run 9 group 12**: IMAGE-LIMITED, as the second cold check classed it. **0087L run 4 group 56**: four blind
  calls, four values; PERSON-WORTHY (Remaining gaps).
- **Clear text of N1 transcribed** (`transcriptions/n1_clear/`). Rule written and stamped first
  (`RULE_N1_CLEAR.md`, FreeTSA 21 Dec 2026 00:35:31 GMT). Reader A, the lead agent (not blind), and reader B, a helper that
  saw only the frames and its brief, each transcribed the clear French of the seven pages (one file per page, cipher
  runs as `#`); both frozen (00:43:21 GMT) before `scripts/collate_clear.py` collated them: they differ at 8 places only
  (`collate/PLACES.tsv`). A settler that made neither reading and has seen no decode or reading settled all 8 on the
  frames (`CALLS_S.tsv`, frozen 00:47:23 GMT): *les raisons* is an insertion in the clear text over *suivante, que*, not
  a gloss over cipher (A had left it out); *alleguées*; *put*; *l'obtiendra*; *puisques*; *inconvenients*; *fairoit* (a third
  reading, sure); *nommé*. `scripts/apply_clear.py` writes `settled/`; no word is left illegible: the clear text is on the
  film throughout. `scripts/n1_whole_letter.py` places each cipher run (marked, from `READING_N1_words.md`) in its slot
  of the clear text by the transcribers' anchors (`n1_clear/PLACEMENT.tsv`: three slots are codes standing in the clear
  text, not runs: the heading's 131, the 198 of "point de vüe de 198", a catchword) and writes `N1_LETTER.md`; the English
  translation (AI agent, not checked by a person) is `N1_LETTER_en.md`. The clear text changes no count.
- **Count rerun twice** after every change, identical outputs; files of the third batch, the January files, the
  covering letter and 0068R unchanged; only `reading/COUNT_N1.txt` changes (0061R runs 8 and 14).

## Nine papers read whole, with their clear text (21 Dec 2026)

Work by Claude Opus 5.6 (lead agent, reader A) with four Claude Opus 5.6 helpers (B1, B2, C, H); no person has checked it.
Until now the eight papers other than N1 had only a word ledger and an English summary. Their clear text is now transcribed, the cipher
stands in its place in it, and each has a full English translation: `letters/<paper>.md` and `<paper>_en.md`. The frames
used are the archive's, downloaded on 5 Dec 2026; nothing new was fetched.

| Paper | Cipher words | Key alone | + slips and close texts of the time (slips, ᵈ, ᵍ) | + freer texts (ᵐ) | Holes | State |
|---|---|---|---|---|---|---|
| N1 | 509 | 458 (0.900) | 481 (0.945): 20, 0, 3 | 481 (0.945): 0 | 28 | read in part |
| G5b | 62 | 50 (0.806) | 62 (1.000): 6, 6, 0 | 62 (1.000): 0 | 0 | read |
| L8 | 328 | 295 (0.899) | 327 (0.997): 18, 13, 1 | 327 (0.997): 0 | 1 | read |
| L67 | 254 | 228 (0.898) | 252 (0.992): 12, 9, 3 | 252 (0.992): 0 | 2 | read |
| G2b | 75 | 64 (0.853) | 66 (0.880): 2, 0, 0 | 74 (0.987): 8 | 1 | read in part |
| P41 | 212 | 191 (0.901) | 198 (0.934): 7, 0, 0 | 210 (0.991): 12 | 2 | read in part |
| L68 | 159 | 108 (0.679) | 118 (0.742): 10, 0, 0 | 152 (0.956): 34 | 7 | read in part |
| L110 | 82 | 76 (0.927) | 80 (0.976): 4, 0, 0 | 80 (0.976): 0 | 2 | read |
| C5 | 18 | 17 (0.944) | 18 (1.000): 0, 0, 1 | 18 (1.000): 0 | 0 | read (short-text floor) |
| All | 1,699 | 1,487 (0.875) | 1,602 (0.943): 79, 28, 8 | 1,656 (0.975): 54 | 43 |  |

The counts are in layers. *Close texts*: the chancery's decipherment, the clear column, the glosses. *Freer texts*: 0054R-0055R and
0066R-0067R, which word things more freely (below, "What the plain texts are"). **The freer texts are not counted (maintainers' review, 22 Dec 2026):
G2b, P41 and L68 are read in part** (0.880, 0.934 and 0.742). The Holes column counts what stays open even with the freer texts. N1, at 0.945, stays just under the bar.

- **Third blind reading, 21 Dec 2026.** An independent check found numbers above the line that both our transcriptions had dropped. So a new
  helper, H, transcribed every cipher number of the nine papers (42 pages, 8,766 numbers) from the frames alone, under a rule stamped first; H had no key, clear text,
  transcription or list of doubtful places. H's file was stamped before it was compared. 8,462 of our 8,753 groups agree (96.7%). The lead agent looked at every difference on the
  enlarged frame, and the verdicts were stamped before the changed groups were decoded. This look was not blind: the lead agent knew the key and our earlier readings, and had the key's list of
  struck values on screen shortly before it closed the verdicts. Two verdicts are not applied, the two open places of Remaining gaps; the others stand as stamped. All in `transcriptions/third/`.
- **Nine numbers had been left out**: three in N1 (131 in the heading and 198 in run 7a of 0059R, which our notes had called clear text; 50 above the line in 0060L), six in
  P41 (four in 0056R and one in 0058L above the line, one in 0058L in it). None in L110. Two "numbers" were not there: a flourish (0091R) and the sign NB (0084R). 221 doubtful or wrong
  values were settled. H had the project's general instructions in view, which name no key or reading.
  The rule's second part (doubtful groups; 6 against 0) was written after the first differences had been seen, before any was decoded.
- **What it changed.** N1 rises from 436 to 481 words. Görtz now says that the other allies "would hardly be in a state to take" anything from Prussia "on onerous conditions";
  that he would rather use Vienna than France; that the Tsar will not let the King of Poland out of his dependence. Kirchmann answers that the Tsar would not settle "to our exclusion".
- **Slips.** 24 more words rest on the one-digit slip rule. At each place H, not knowing the word, had read the same value as we had (0094R: 05 or 95), and the lead agent saw it on the frame. For some
  the decipherer of the time wrote the slip out over the line (*fonneroit*, *gacilement*).

- **Clear text** (`transcriptions/papers_clear/`). Rule written and time-stamped before either reading (`RULE_PAPERS.md`,
  FreeTSA 21 Dec 2026 20:49:23 GMT). Reader A, the lead agent, is not blind: it knew the ledgers. B1 and B2 (each half of
  the pages) saw only the frames and a brief. On 49 pages A and B agree on 4,452 of 4,539 words (98.1%); the 53 places
  where they differ were settled on the frame by the helper who had not read that page. 0109R was read by A and B2 afterwards: one
  word differs (*quelquesfois*, kept as A has it). `scripts/papers_letters.py` puts
  the n-th cipher run of a page in the n-th slot of its clear text and stops if the numbers differ.
- **The letter of 8 January 1717 has a decipherment of the time.** 0099R, 0100L-R, 0101L, 0102R and 0103L ("Manteuffel le
  8ten Jan:") give its cipher passages in the chancery's hand. These notes said until today that no decipherment
  existed and that the cipher was the only witness: wrong. Our decode was made before we saw it, so the two are
  independent as far as the key gives the word.
- **L8 and L67 are one letter**, no. 5, Berlin, 8 January 1717: the catchword *V.E.* at the foot of 0087L is taken up on
  0088R, and the signature is on 0097L. L67 was dated "[January 1717]" before. The report of Löllhöffel that it quotes is of 26
  December (codes 20 and 6), not 20 December as our summary had it.
- **G2, G2b and P41 are one letter** (5 January 1717, to Kirchmann), **G4 and L68 another** (mid-January).
- **L110 is not Manteuffel's.** It is the copy of two letters by an unnamed informant at Berlin to Manteuffel; the first
  begins on 0109R, in clear, not listed before. Manteuffel's P.S. 2 of 8 January (0107R) says that he encloses "la copie de 2.
  billets". One group on 0109R, struck out, with "du Czar" above the line, is a hole.
- **C5**: the name on 0107R is glossed *vvithvvort*: Whitworth. "Le tapissier" of 0044R seems a cover name for Görtz (our inference).

**What the plain texts are, and which words come from them.** README, Conventions: a word is read when the key gives it "or the
plain text beside it does, with nothing supplied". A word the key does not give was taken from the clear text of the time only
where that text has the word between the same neighbours; `reading/PLAINTEXT_FILLS.tsv` lists each word with page and line, and
`scripts/papers_count.py` stops if it does not stand there.

- ᵈ (28 words; 29 before the change at 0085R of 22 Dec 2026): the decipherment 0099R-0103L, or the clear column beside the cipher (0081L-R).
- ᵐ (54 words): 0054R-0055R and 0066R-0067R. On 18 Dec 2026 we called these Manteuffel's own minutes. The hand, the place
  among the enclosures (0044R says that copies were sent) and corrections that confuse neighbouring codes (0066L, 0066R)
  make the chancery's decipherment more likely; not proved. The wording is freer than a decipherment letter by letter, as
  is that of 0102R-0103L. So the stricter rule written for minutes was kept: at least half the letters of the word must also
  stand in our decode.
- ᵍ (8 words): glosses between the lines (0059R, 0061R, 0085R, 0094L, 0095L, 0107R; `glosses/gloss_papers.tsv`).
- A word the clear text has in other words stays a hole, and where key and clear text differ on a word the key gives, the key's
  word stands (list below).

**Corrections to the cipher transcription.** Joining the cipher with the clear text showed places where our digits looked
wrong. They were not changed on sense: a helper who had seen no key, code or decode read the numbers on the image, under rules
stamped before (`RULE_NUMBERS.md`, `RULE_0069.md`, `RULE_LOOKS.md`). 67 groups changed (`reading/NUMBERS_papers.tsv`, first and
last value), 32 of them on 0069L-R, which was read anew by reader C (416 of 456 groups equal to the old reading) and the
differences judged by B1. On the control lines reader C agreed with the filed transcription in 376 of 386 groups. One change is
not a reading: 0110R run 2 group 138, a number the clerk deleted, `{~34|~94}`, is now written `~34`; it is dropped either way. New
files `transcriptions/<page>_p.tsv`; the stamped files are unchanged.

- Limit: B1 knew the clear texts of the pages 0083R-0103L, which it had transcribed, when it judged four groups there (0085L run
  3 group 130; 0088R run 3 groups 69, 72 and 75). It was shown only the numbers beside each group.
- Limit: 89 runs were divided into words or worded anew with the clear text at hand (`reading/READING_CHANGES_papers.tsv`). A word
  still counts as the key's only when the key gives its letters.
- Three of the slips rest on a blind look (0088R run 3 group 72; 0110R run 3 groups 43 and 55).
- The disputed groups 0087L run 4 group 56 and 0061R run 16 group 31 stay holes (Remaining gaps).

**New cipher counted.** 0095L, 0095R, 0096L and 0096R (nine short runs, read twice, stamped before decoding), 0069L-R, 0109R.

**Where the clear text of the time and the key differ** (the key's word stands in the French; notes in the English):

- 0084R *lesdits dissidents* / "les droits des dissidents"; 0084L *vetandi* / "votandi"; 0085L *auoit a* / "avoit dit au".
- 0088R *a la Cour de Prusse* / "au Roy de Prusse"; *par quel canal elle m'auroit ete communique en y de rendre* / "en avoit eté
  avertis et elle rendroit par la".
- 0092L *un le Roy* / "un Roy de Pologne"; 0092R code 262, *Danemarck* / "Ilgen" (code 202), which the sense wants; 0094L
  Manteuffel speaks to the King / the same in the third person.
- 0053L *l'auroit on* / "nous auroiton"; *la Suede* / "Roy de Suede"; *l'Empereur* / "vienne". 0058L *hettler* / "Stetteler".
- 0068R *les Etats de Suede* / "le Roy de Suede"; 0069L *me uint uoir hier* / "m'etant venu voir"; *se retablir* / "s'etablir"; 0069R
  *deguise* / "depuis".

**Stamps** (`transcriptions/papers_clear/freeze/`, FreeTSA, 21 Dec 2026, 20:49:23 to 21:42:16 GMT): rules, readings A and B,
places, calls, each before the next step. All 15 receipts verify. A few files the manifests name are not here: image strips and
crops (licensed images) and the four scripts that cut them. `first/` holds `RULE_0069.md` and `RULE_LOOKS.md` as first stamped, with
their manifests and receipts; the second part of each was stamped with its places. `B2/DONE.txt` had a line added for 0109R after
its stamp. That each step came after its stamp rests on local file times. `freeze/MANIFEST_papers.sha256` hashes the counted state.

**Key test on other pages, 21 Dec 2026** (`transcriptions/third/keytest/`). Lines of six pages were transcribed and hashed before the key was applied. The
transcriber was the lead agent, who knew the key and saw the office's words above the line, so this is not a blind test; the hash was not time-stamped; numbers from 200 to 225 were taken as struck. The key fits Manteuffel's
P.S. of 5 January (0070R-0071R), his letter on 0073R and the copy of Loss's letter to him from The Hague (0075R-0079L): 0.866 of the letters the office wrote above the line come
out in order, against at most 0.374 for 200 shuffled keys. It does not fit the copy of Nostitz's letter from Hanover, 27 November 1716 (0040R-0042L: codes up to 918; 0.35, no better than
shuffled keys). The fitting pages hold about 900 numbers (our estimate), all deciphered by the office between the lines.

Stamps of the third reading (`transcriptions/third/freeze/`, FreeTSA, 21 Dec 2026): rule 22:19:12, H's reading 22:33:26, second part of the rule 22:43:50, verdicts
22:44:48 GMT. The new word readings and the looks for slips came after that and are not blind.

**Rebuild:** `python3 scripts/papers_count.py`, then `python3 scripts/papers_letters.py`. The translations are by an AI agent.

## Four more letters in this key: 0026R-0036L and 0070R-0079L (22 Dec 2026)

Work by Claude Opus 5.5 (continuing a job of Claude Opus 5.6 that a model safeguard stopped), with one Claude Opus 5.6 helper (H, blind); no person has checked it.
The independent check of 21 Dec 2026 found that these pages had been called blocked although most digits are legible. They are now transcribed twice, settled,
decoded with the frozen key and counted. Nothing new was fetched.

| Letter | Frames | What it is | Cipher words | Key alone | + slips seen and the office's words | Holes |
|---|---|---|---|---|---|---|
| M1 | 0026R-0036L | Manteuffel to Flemming, Berlin, 2 Jan 1717 (signed; "à S. E. Mgr. le C. de Flemming") | 86 | 55 (0.640) | 62 (0.721): 3, 4 | 24 |
| M2 | 0070R-0071R | Manteuffel to Flemming, Berlin, 5 Jan 1717, P.S. (docket in another hand: "Varsau d 12 Jan") | 41 | 11 (0.268) | 37 (0.902): 0, 26 | 4 |
| M3 | 0072R-0074L | Manteuffel to Flemming, Berlin, 5 Jan 1717, a second letter of that day | 3 | 0 | 3 (1.000): 0, 3 | 0 |
| M4 | 0075R-0079L | Loss to Manteuffel, The Hague, 27 Dec 1716, copy sent on by Manteuffel (M3 encloses it; docket "Loss", over "Manteuffel" struck out, "15 Jan.") | 188 | 80 (0.426) | 181 (0.963): 0, 101 | 7 |
| All four | | | 318 | 146 (0.459) | 283 (0.890): 3, 134 | 35 |

Counts after check 10 (below: all undecided places open); earlier counts of this section (263 of 320; 291 and 285 of 318) are superseded.

**What they say** (our reading; French text with the cipher in place and English translation in `letters/M1.md` to `M4_en.md`; clear text read by A and H, collated and settled, `transcriptions/new_2026-12-22/CLEAR_CHANGES.tsv`):
- **M1, 2 Jan 1717.** The hunt for Steenpflicht's coffer: the commandant of Frankfurt has searched every carriage, so the coffer will have been held back.
  Manteuffel did not tell Nostitz that "les Cours de Prusse et du Czaar" would act for Saxony's claims, for fear of the Court of Hanover; at worst the Tsar
  would not fail them, "ne fut ce que pour en prendre un nouveau pretexte d'allonger le sejour de ses troupes en allemagne". Ilgen sets the courts at odds:
  he misused "l'affaire arrivée entre V.E. et Loelhoefel", rails against Flemming, and told Jablonski that Flemming always had great designs, now "la
  souverainité en Pologne"; that this is why he spares "l'évêque de Cujavie aux dépens des pauvres dissidents", who would catch the cardinal's hat by it, and
  why the Prince Royal must travel so long, to come back Roman Catholic when the project is ripe. Then a copy of a letter of "Sternhoek" from Breslau,
  a "micmac" between the Tsar and the King of Sweden, Luderitz of Cassel, Hattenbach's offer to Prussia of a separate peace and Stettin (told by "Maier"),
  Watzdorff's inquiries at Cassel, Nostitz and Kniphausen, Milkau's march on Warsaw, a letter of Jablonski for Flemming.
- **M2, P.S. of 5 Jan 1717.** Lagnasco is in correspondence with Schulenburg, said to seek service with Venice; Manteuffel bets that he rather has "sous main la
  commission" to bring Schulenburg back into Saxon service, since he knows that Flemming wishes to give up his offices; that would bring new quarrels and faults
  that could again cost them dear, "bataillons quarrez" and all. He has charged Loss and Kirchmann to find out.
- **M3, 5 Jan 1717.** Covering letter for Loss's letter (M4), Loss's copy, the memoir of Havelberg and two letters of Nostitz. In cipher only: Ilgen, who has
  become "Imperialiste" all at once, and the Court of Vienna.
- **M4, Loss, The Hague, 27 Dec 1716.** Loss's talk with the Russian vice-chancellor Shafirov; Tolstoy's report from the King of England; the Tsar's troops in
  Mecklenburg; the triple alliance of France, England and Holland and its plan for the peace of the North; England, having lost its credit at Vienna, will
  attach itself to France; the three powers would make the Tsar, the King of Poland and the King of Prussia accept their terms, or detach Prussia. Remedy: that
  the Tsar, the King of Poland and the King of Prussia agree among themselves and become masters of the negotiation. P.S.: Lagnasco and Schulenburg again.
  In cipher Loss is 126, Mr de Loos; the office glosses him "je", "moi".
- **The office's decipherment.** On M2 and M4 the office wrote its decipherment between the lines over every run; it gives the text already, and our key
  reading agrees with it wherever the key decides. On M1 and M3 it glossed only some names.

**How.** Reader A (the stopped lead agent; it knew the key and saw the office's words, so not blind) and reader H (a helper who saw only the frames and a brief)
transcribed every line; the rule (`RULE_NEW.md`), H's file and A's file were time-stamped in that order (FreeTSA 21 Dec 2026, 23:20:34, 23:42:00, 23:48:47 GMT).
They agree on 1,363 of 1,586 numbers. The lead then settled the differences on the frames, knowing the key; nobody reviewed those verdicts, it left 32 differences
unlooked, and in a sample of five of its calls of a stroke under the long ruled lines we could confirm at most one. So its verdicts are not used
(the folder `lead_verdicts_not_used/` was taken out on 22 Dec 2026, since nothing reads it; it is in the repository's history, merge eb46e85978dc). Under `RULE_C55.md`, written and stamped before any of these pages was decoded, a place stands where A and H agree; elsewhere it takes
our own look on the enlarged frame (`calls.tsv`, 27 places) or else both readers' options, `{a|b}`, which the key does not read. Stamps: 22 Dec 2026 00:14:31 GMT,
and 00:18:37 after a build fault that wrote two small numbers twice on 0071L was mended (note in `RULE_C55.md`). The decode, the readings and the count came after.
- The runs are cut per letter; a run going over a page break stays one run, because the cancel rule works across it (0070R-0071L: *nop* + struck 218 = *not(re)*).
- Three one-digit slips were looked at on the ink (`reading/CHECKS_new.tsv`): 92 for 62 in *depens* (0030L) and 91 for 90 in *amis* twice (0033L).
- A word counts as the office's when its letters stand as a whole word in the office's words over that run in both readers' gloss files (A's and H's; H read
  them only after its numbers were stamped); a name when its key word does.
- Limits: the readings were made by us with the office's words in view; a word counts as the key's only when the key gives its letters. 0078R lines 31-32 were
  read by H after its stamp (`H/0078R_add.tsv`). The image crops of the looks are not included (licensed images).
- If every number from 200 to 225 that the readers could not decide were struck (the rule the earlier key test used), the key alone would have given 216 of the
  320 words of the first count (0.675); that is not counted, and the third look below has since settled most of those places on the image.

**Rebuild:** `python3 scripts/new_count.py`.

## G1, G2, G4 and G5 read (22 Dec 2026)

Work by Claude Opus 5.5 with one blind Claude Opus 5.5 helper (K); no person has checked it. These four papers were "decoded, not read".
The count is the "+ close texts" column (maintainers' review, 22 Dec 2026): G1 and G5 are read, G2 (0.712) and G4 (0.707) read in part. The Holes column counts what stays open even with the freer texts.

| Paper | Frames | What it is | Cipher words | Key alone | + close texts | + freer texts | Holes |
|---|---|---|---|---|---|---|---|
| G1 | 0046R-0047L, 0050R-0051R | Kirchmann to Manteuffel, The Hague, 26 Dec 1716, copy, items 1-10 | 262 | 228 (0.870) | 250 (0.954) | 250 (0.954) | 12 |
| G2 | 0052R | Manteuffel to Kirchmann, Berlin, 5 Jan 1717, copy, first part (goes on as G2b, P41) | 59 | 42 (0.712) | 42 | 53 (0.898) | 6 |
| G4 | 0063R-0064L | Manteuffel to Kirchmann, Berlin, mid-January 1717, first part (goes on as L68) | 150 | 106 (0.707) | 106 | 145 (0.967) | 5 |
| G5 | 0080R, right column | Manteuffel, *Pro memoria* for Loss, points 1-3 (goes on as G5b) | 41 | 36 (0.878) | 40 (0.976) | 40 (0.976) | 1 |
| All four | | | 512 | 412 (0.805) | 438 (0.855) | 488 (0.953) | 24 |

- **Numbers.** Reader 1 is the counted transcription (readers A and B, settled by blind settlers, 18-20 Dec 2026); reader 2 is H, the blind third reading of
  21 Dec 2026. Under `RULE_C55.md` and `RULE_C55_addenda.md` (G part written and stamped before the decode, FreeTSA 22 Dec 2026 00:36:42 GMT) a place stands where they agree and
  takes both options where they differ; the stopped lead's verdicts are not used. The 131 of the two headings, left out before, is added. On 0050R line 2
  readers A and B read "l'Esp.", H and K a number (252, Görtz, which the office's decipherment has there); two looks did not decide it, so it is a run
  of its own and a hole (stamped again 00:48:53 GMT). `transcriptions/g_2026-12-22/`.
- **Clear text.** H read the clear words of the nine pages blind on 21 Dec 2026 (stamped 22 Dec 00:35:34 GMT, before the second reading began); K, a
  second blind helper, read them again (stamped 00:45:23). They differ in 34 places, mostly the spacing of abbreviations; 11 were looked at on the frame,
  of which 3 stay undecided; 11 places were left as `«H|K»`, 2 after K3's word-by-word check (section "Check 6 and the third look") (`clear_settled/PLACES.tsv`; stamped 00:47:45 and 00:50:13 GMT).
- **Words.** Our readings run by run (`reading/g_readings.tsv`), counted by `scripts/count_reading.py`. A hole is read from the plain text of the time
  (`scripts/g_count.py`, as corrected after check 6) when the paper's whole text, aligned with that text, puts it between the same neighbours, when the text's second reading has the word
  too, and, for the freer texts, when half its letters stand in the decode. Close texts: the office's decipherment 0048R-0049R (G1) and the clear left
  column of 0080R (G5), read on 9 Dec 2026 and again by H. Freer texts: 0054R (G2) and 0065R-0067R (G4), as for G2b, P41 and L68. In the first count 13 holes were
  one digit off a value that gives the word; none was looked at as a slip, as the plain texts give those words.
- **What they say.** G1: Kirchmann's night meetings with Görtz at The Hague, in a house Görtz has rented for a mistress brought from Paris; Görtz does
  not want Sweden to negotiate with Prussia but with the Tsar, and doubts that Dresden has credit enough with the Tsar; Görtz's quarrel with Sparre, his
  power to raise money in the King of Sweden's name; Kirchmann's own expenses. G2: Manteuffel suspects a secret negotiation between Sweden and the Tsar,
  "although we were assured of the contrary at Havelberg". G4: Manteuffel answers Görtz point by point: Saxony's engagements do not make it depend on
  the Tsar and Prussia; a landing in Scania could succeed; Poland can still make a diversion. G5: Loss is to watch that the Tsar makes no separate peace,
  to sound the Russian ministers, and to learn the Tsar's terms. In each, the office's clear text gives the gist already; the cipher reading adds the
  wording, and in G1 items 3-10 the passages the office only summarised.
- **Rebuild:** `python3 scripts/g_count.py`. The ground-truth tests of 9-11 Dec 2026 (Documents) stand as filed.

## Check 6 and the third look (22 Dec 2026)

The independent check of 21-22 Dec 2026 (`../kirchmann_check6_2026-12-21/DEFECTS.md`, outside the package) found no misread number in 176 read
blind and supported all 20 sampled settlements; it found the count of the office's words wrong in places, two cancelled numbers read as words, some
translation errors and stale lines. All are mended here.
- **The office's words.** `scripts/new_count.py` and `scripts/g_count.py` now compare words with and without the apostrophe split, join words cut
  at a line end, take reader H's glosses one line either way (H numbers lines between glosses differently; reader A's must stand on the run's own
  line), and align the whole text of a G paper (clear words and cipher words) with the plain text of the time. A word matched alone must have four
  letters or more and stand between its matched neighbours. Two *de* in G2 that had been matched out of place are holes now. For G4 the main plain
  text is now reader H's 0065R and the settled two readings of 0066L-0067R (the reading of 9 Dec 2026 is the check), and `&` counts as *et*.
- **Readings.** M1 run 19 and M4 run 16: the first number is cancelled by the struck number after it, so no word (`reading/new_readings.tsv`).
- **Third look.** 166 places left as `{a|b}` in runs that held a hole (M1-M4 and the G papers) went to a third blind reader, K3
  (`transcriptions/third_2026-12-22/`; rule stamped 22 Dec 2026 01:12:31 GMT, answers 01:48:44). K3 decided 116. Check 7 found K3 unreliable (of 20
  drawn decisions the checker agreed with 6), mostly struck numbers called plain; K3's answers are therefore not used alone any more: see the next
  section, which supersedes the counts and statements of this paragraph.
- **Clear text.** K3 also compared the clear text of M2-M4 and the G pages word by word with the frames (24 remarks). The 20 changes made from
  it were looked at again on the frames after check 7: 13 hold, 7 do not (next section).
- **Translations.** M1, M2, M4, G1, G2, G4, G5 mended; `scripts/holes_compare.py` checks that every page has as many holes in the English as in
  the French (all agree).

## Check 7 and the fourth look (22 Dec 2026)

Check 7 (`../kirchmann_check7_2026-12-21/DEFECTS.md`, outside the package) found the counts, the crediting and the statuses rebuilt identically, but the
third look unreliable, three wrong clear-text changes among eight drawn, and some English and PR lines to mend. Done:
- **Fourth look.** All 166 places went to a fourth blind reader, K4 (frames, brief and list only: no key, decode, office text, earlier calls or check),
  who first made sheets of clearly struck and clearly plain numbers from each page and judged every place on enlarged full-resolution crops. 20 control
  places were mixed in by seed: numbers from 200 to 225 on the G pages that the three blind readers A, B and H had given identically, 10 struck and 10
  plain. The rule (`transcriptions/fourth_2026-12-22/RULE_FOURTH.md`), stamped before K4 began (22 Dec 2026 02:19:53 GMT): if fewer than 18 controls
  are right the look is not used and all 166 places go back to `{a|b}`; otherwise a place is settled only where K4 and K3 give the same option, both
  graded sure or likely, and every other place goes back to `{a|b}`. K4's answers were stamped (02:42:38) before they were compared or applied.
- **Result.** K4 got 20 of the 20 controls right. K3 and K4 agree on 70 of the 166 places, but the 20 controls had no ruled line, and both
  readers lean to plain under the ruled lines (settled 35 plain, 11 struck); check 10 (`../kirchmann_check10_2026-12-22/DEFECTS.md`) saw an own stroke
  at Q020 where both called plain. As the rule allows no other test, all 166 places go back to `{a|b}` (the settlement of `RULE_C55.md`, stamped
  22 Dec 2026 00:18:37 and 00:48:53 GMT). Counts then: by the key alone M1 55, M4 80, G4 106; with the texts of the time M1 62 of 86, M4 181 of 188,
  G4 145 of 150; all seventeen 2,427 of 2,529, 2,045 by the key alone. All statuses stayed as they were then (the headline and four statuses changed at the review of PR #3043, see the Status line). Both looks stay in the package as evidence,
  marked as not used (`transcriptions/third_2026-12-22/NOT_USED.md`, `fourth_2026-12-22/NOT_USED.md`). Their briefs and the working scripts there name
  the agent's local folders; they record the run and are not needed to rebuild anything. The docstring of `apply_fourth.py` still names
  `apply_third.py` (it was copied from it and is stamped as run).
- **Clear text.** The 20 changes made from K3's word-by-word check were looked at again (Claude Opus 5.5, not blind): 13 hold (among them
  *Meklenbourg*, *dificulté*, *diferé*, "5ce", the docket "Loss" over "Manteuffel" struck out on 0077R); 7 do not: 0046R line 18 «le|la»,
  0050R line 15 «se|le» (a long s, as check 7 saw), 0051R line 8 «sa|la», 0063R lines 4, 6 and 37 back to `«a|b»`; 0076L line 29 *l'a* (the *i* is
  the later hand's) and «manimere|maninere»; 0075R line 12 stays *que* (the *quel* of K3 is the later hand's *qu'il* and was never applied).
- **English.** G2, G4, G5 and M4 mended; the holes of French and English agree on every page (`scripts/holes_compare.py`, which now exits with an
  error when a page differs).

## Fixes after the independent check of 21 Dec 2026 (check 5)

`../kirchmann_check5_2026-12-21/DEFECTS.md` (outside the package) listed nine points; all are settled as follows (22 Dec 2026, Claude Opus 5.5).
1. The pages 0026R-0036L and 0070R-0079L were not blocked: read and counted above. Only the strokes under the long lines stay for a better image.
2. G1, G2, G4 and G5 are now read (section above).
3. 0085R run 3 group 1 is struck 241, *le Roy de Prusse* (the middle digit is a 4 like the 4 of 394 beside it; we knew the checker's call, so the look is not blind).
   L8 by the key alone 294 -> 295; all papers 1,486 -> 1,487; words of the decipherment 29 -> 28. `reading/NUMBERS_papers.tsv`, `READING_CHANGES_papers.tsv`.
4. and 7. N1_en.md: "than it showed three years ago"; "and in order to accustom people".
5. L8_L67_en.md: Manteuffel's speech is given whole, from "Unhappily" to "took them"; note 6 no longer calls part of it an aside. "Ille" on 0094L is the
   catchword at the foot (the script now prints it there).
6. "often two neighbours get on together like thieves at a fair" in README, profile, PR text and translation.
8. The PR text names its sources for the background and says plainly how the numbers work.
9. 0084L line 15 (40 or 46): left as filed; not looked at again.
10. profile.json: documents[].read and outcome.texts[].state now agree for every paper (read, or read in part).

## Escalation

- [x] siblings: the volume's other items in this key are listed under Remaining gaps; `flemming1716` holds the 1716
  letters in key v1; the 1717-18 items of Loc. 00695/05-07 are in the period table Loc. 00675/10 file 0080 (a third key).
- [x] clear-pages: the office's clear versions of G1-G5 found and used as ground truth.
- [x] known-keys: DECODE R5075 identified and applied; its images 29253-29254 are a second system of the same record (letter-pair syllabary and nomenclator), which no counted page uses; tested against 0104R on 20 Dec 2026 (night): not its key.
- [x] clear-pages and retry (21 Dec 2026): the chancery's decipherment of the letter of 8 Jan 1717 found in the same volume (0099R-0103L); the clear text of the eight papers read twice and settled; 0069L-R read anew.
- [x] retry (21 Dec 2026): every cipher number of the nine papers read a third time, blind; nine left-out numbers found; the key tested on 0040R-0042L, 0070R-0071R, 0073R and 0075R-0079L.
- [x] retry (22 Dec 2026): 0026R-0036L and 0070R-0079L transcribed twice (one reader blind), settled under a stamped rule, decoded and counted (M1-M4); 0085R run 3 group 1 corrected after the independent check.
- [x] print: no edition or modern reading found by the contributor, nor by web searches at the review and after it (22 Dec 2026: Kirchmann, Manteuffel, Flemming, Görtz, 1717, the shelfmark). One printed work was then searched, in the Internet Archive's machine-read text: J. G. Droysen, *Geschichte der preussischen Politik*, IV.2 (1869) and IV.4 (1870, documents). It uses Manteuffel's reports of these years, and IV.4 pp. 357-358 names Kirchmann in December 1715 (see What was happening), but we found none of these letters. The machine reading of its Gothic type is poor, so a quotation could have been missed. Not opened: D. Legutke, *Diplomatie als soziale Institution* (Saxon envoys at The Hague), and Seydewitz's life of Manteuffel (1926).
- [n/a] key-rebuild: not needed; the period key is applied unchanged.
- [x] retry (N1, 18 Dec 2026): 14 groups settled and 24 one-digit groups looked at on crops; the doubtful groups of G3-G5 not.
- [x] siblings (20 Dec 2026): files 0081 and 0083-0094 transcribed twice, settled, decoded and counted (section of that date).
- [x] retry (20-21 Dec 2026, final): population test of the x204/x264 forms (not separable: four places IMAGE-LIMITED); third blind call at 0061R run 16 (x219; no two blind calls agree: open); N1 clear text read twice and settled; every slip-rule and gloss word marked in the ledgers.
- [x] retry (20 Dec 2026, night): every settlement made by a party reverted and redone blind under the stamped rule c; 0068R read anew from two blind transcriptions; DECODE R5075 images 29253-29254 tested against 0104R (another key).
- [x] retry (20 Dec 2026, late): the 98 doubtful groups of the third batch and 62 of G3-G5 settled on the image by a blind reader under a stamped rule; 28 one-digit groups looked at blind; covering letter 0044R-0045L, 0107R and 0108L read.

## Image check at the write-up (22 Dec 2026)

The review of PR #3043 could open no image. Later on 22 Dec 2026 archiv.sachsen.de answered, and the write-up agent (AI; not a person) fetched frames 0046 and 0092 and
compared one page, 0092R, with `transcriptions/0092R_p.tsv`: all 185 numbers agree, strokes included; the blotted group `{x208|x218|~218}` of run 5 is
as undecided on the frame as in the file. The transcription was at hand, so this is not a blind reading. No other page was compared. No image is kept or
published: the archive reserves its rights in the scans (see `wackerbarth1717`). Write-up: https://cyphersolver.com/kirchmann1717.html.

## Remaining gaps

Counts of 22 Dec 2026. In the nine papers of 21 Dec 2026 every group below was looked at on the frames we hold; in M1-M4 and the G papers the
undecided places in runs with holes were looked at by two blind readers, and no place is settled by them (section "Check 7 and the fourth look"). The archive's site
(archiv.sachsen.de), unreachable from 12 Dec 2026, answered again on 22 Dec 2026 (next section); it serves the same black-and-white film, so no gap below moves. "Colour image" means a colour image of the original, or a look at it in Dresden.

Two places where our readers disagree, one word each; a better image or the original would settle them:

- **0087L run 4 group 56** (struck 204 or 404; one word, *de*) - blocker: illegible; four blind calls, four values, split on whether the first digit
  is 2 or 4; the key has no struck 404. Reader H (21 Dec 2026) read struck 204 and the lead agent's look agreed; one more call does not settle it. The decipherment of the time has *de* there. Frame 0087, about x 1425, y 2317.
- **0061R run 16 group 31** (struck 211, 214 or 219; one word, *sur* if 219) - blocker: illegible; three calls, no two agree; reader H and the
  lead agent's look then gave 219. Frame 0061, about x 3337, y 2927.

N1: 28 holes of 509 cipher words (0.945). It has no full decipherment of the time that we know of.

- Codes without a value: 139 (0059R run 14), 192 (0059R run 4), struck 11 (0061R run 13), 255 (0062R run 15) - blocker: no-key-material. The key sheet leaves 132-143 and 189-197 blank (DECODE image 29251): no key material.
- A sign wrong, too many or too few - blocker: needs-physical-access; places where reader H has the same numbers as we do, so that no better image can help: 0059R runs 16 and 18; 0060L run 7; 0060R runs 3, 21 and 22; 0061L runs 10, 13, 17
  and 19; 0061R runs 4 and 14; 0062L runs 3 and 13; 0062R runs 8 (two words) and 12. An original or a second copy could mend them; none is known to us. In 0061L run 13 struck
  218 (*t*) stands where the plain number, the Tsar, would make sense.
- One stroke in doubt: 200 in 0060L run 2 and in 0060R run 14 - blocker: illegible. H saw a line through it, we could not tell; if it is struck, *les alliez* and *la* are read: colour image.
- Signs lost on the film - blocker: illegible: 0060L runs 4 and 6 (gutter), 0061L run 9 (blot), 0062R run 9 (struck 200, 210 or 260): colour image.

The eight papers: 69 holes of 1,190 cipher words. For 54 of them (G2b 8, P41 12, L68 34; marked ᵐ in the letters) the office's freer clear text gives a word, which is not
counted. The other 15 are the clerk's faults, on which the readings agree, or signs the film does not decide, and the clear text of the time, where there is one, has no
word there or another wording:

- G2b, P41 and L68, the 54 words given only by the freer clear text - blocker: illegible; numbers without a visible stroke, or the clerk's faults
- L8 - blocker: illegible: 0087L run 4 *de* (above). L67: 0088R run 3 *certain* (a sign wrong); 0091R run 2 *en* (written *na*).
- G2b - blocker: illegible: 0053L run 6 *qu* (215 and struck 201 give no such letters).
- P41 - blocker: illegible: 0056R run 3 *qui* (extra groups), run 6 *a* (22, *e*).
- L68 - blocker: illegible: 0069L run 1 *retablir*, run 7 *a*, run 8 *me*, *uint*, *tout*; 0069R run 1 *deguise*, *et*: numbers from 200 to 225 without a stroke
  to any reader, or a sign too few.
- L110 - blocker: illegible: 0109R, one group struck out with "du Czar" above it; 0110R run 4 *elle* (a sign too few).

Other pages:

- **The four letters of 0026R-0036L and 0070R-0079L (M1-M4): 35 holes of 318 cipher words** - blocker: illegible (22 Dec 2026, after check 10). Most sit on a number whose stroke (struck or
  not: letter or name) or digit the two readers saw differently and the film does not decide, because the long lines ruled through every run hide the
  number's own stroke; on the bitonal film it cannot be read: a colour image, or the original in Dresden. The rest are the clerk's faults where the office
  wrote another word or none; M1 (Manteuffel, 2 Jan 1717) has no decipherment of the time, only some names glossed, so its 24 holes rest on the key alone.
- **G1, G2, G4 and G5: 74 holes of 512 cipher words** - blocker: illegible (22 Dec 2026). For 50 of them (G2 11, G4 39) the office's freer clear text gives a word, which is not counted. The other 24 are mostly numbers whose stroke or digit the readers saw differently under the long
  cancellation lines (kept as both options), and names in passages the plain texts of the time leave out (the items 3-10 of G1 are only summarised
  there); 0050R line 2 is either the words "l'Esp." or the code 252, Görtz: a colour image or the original.
- 0040R-0042L: Nostitz to Manteuffel, Hanover, 27 Nov 1716, a copy in another cipher (codes up to 918), with the office's decipherment between the lines - blocker: no-key-material. 0043R is in clear but for one number.
- 0104R-0106L - blocker: no-key-material: Görtz to Manteuffel, Hanover, 3 Jan 1717, a copy in Görtz's own cipher (codes to about 970), with glosses of the time that
  give its reading: tested on 20 Dec 2026 against both systems of DECODE R5075: not this key.
G3-G5: the 23 doubtful groups left open on 20 Dec 2026 are superseded by the settlement of 22 Dec 2026 (G papers above).

## Transcription doubts

The eight papers (21 Dec 2026): 67 groups corrected after blind looks, then 221 more after the third reading (`transcriptions/third/THIRD_CALLS.tsv`, which also lists the 111 differences where the value in use was kept), each with its rule and grade in `reading/NUMBERS_papers.tsv`; every
  slip in `reading/CHECKS_papers.tsv`; places and calls in `transcriptions/papers_clear/settle/`. Three places in the clear text stay open, below.

- 0081L, clear column, line 3 {juste|jusste} - read: juste; checked: image, transcription (clear words, so no decode bears on it); a third look saw a double s, *jusste*, likely (`settle/CALLS_B1.tsv`, P034); the sense is the same.
- 0108L, the initials that sign the letter {AM|ECM} - read: open; checked: image, transcription (clear, no decode); built like the initials on 0045L, with more strokes than A and M, but the letters before the M cannot be parted (P066).
- 0109R, heading, after "Copie d'une lettre", three words blotted out - read: open; checked: image, transcription (clear, no decode); illegible under the ink.

Every doubtful group is kept as `{a|b}` (both readings) in `transcriptions/*_settled.tsv` and decodes as `?` in
  `decode/`; 65 in N1 0060L-0062R and 57 in G3-G5 were merged by the frozen rule and not settled on crops; those of
  0046R-0059R were settled on enlarged crops. Struck numbers are the weakest call: both readers missed some, which
  gives false names in the decode ([la Reine] for struck 200 a); the readings mark these.
- 0046R run 6 - read: 67; checked: image, decode, transcription (both cold readers read 67, "je le vis hier" for "je le sis hier"; the file has 61, one reader). The frozen
  file is not changed.
- 0061R run 16 group 31 ({x211|x214|x219}) - read: open (a hole); checked: image, decode (*sur* if x219); on the image (S1 x211 or x214, cannot tell; second cold check x211, likely, not blind; third blind helper with an exemplar sheet x219, likely); no two blind calls agree: PERSON-WORTHY.
- 0061L run 8 {4|x11|x4} - read: struck 4; checked: image, decode; 4 and struck 4 both give the King of Poland ("[le Roy] est entré"); the reading is corrected.
- 0046R run 11 group 1 (24, under the ruled line) - read: 24, not decided; checked: image, decode.
- 0061R run 4 group 16 - read: 68 (likely); checked: image, decode, transcription (transcribed 68; both cold readers 66): written here on 9 Dec as not decided; the lead agent then set it to 66 on 18 Dec, which `transcriptions/0061R_final.tsv` carried; that call is reverted on 20 Dec 2026 (night) and the blind settler of rule c read 68 (likely): see the section of that date.
The fourteen groups of N1 called on 18 Dec 2026 (one reader, `transcriptions/SETTLE_N1_2026-12-18.tsv`) were reverted and called again by a blind settler on 20 Dec 2026
(`transcriptions/settle_2026-12-20c/APPLIED_c.tsv`); the values in use, in `transcriptions/*_c.tsv` (0061L run 8 and 0061R run 4 are above):

- 0059R run 3 {32|33} - read: 33; checked: image, decode, transcription; both give h.
- 0059R run 3 {46|48} - read: 46; checked: image, decode, transcription; both give n.
- 0059R run 4 {?} - read: 245, the stroke not decided (kept as `{?}`); checked: image, decode, transcription; the blind settler leans to struck 245, le Roy de Suede, which would cancel 192.
- 0059R run 5 {x211|x241} - read: struck 241; checked: image, decode, transcription; le Roy de Prusse, "en detachant [le Roy de Prusse] de la ligue".
- 0059R run 8 {60|69} - read: 69; checked: image, decode, transcription; sure.
- 0059R run 8 {23|73} - read: 23; checked: image, decode, transcription; conquerir; on 18 Dec read as 73, the clerk's slip for 23.
- 0060L run 22 {x211|x241} - read: struck 241; checked: image, decode, transcription; "jusqu'a ce que [le Roy de Prusse] ait quelque chose a craindre".
- 0060R run 14 {208|x208} - read: struck 208; checked: image, decode, transcription; the stroke, likely.
- 0061L run 17 {206|x206} - read: struck 206; checked: image, decode, transcription; g, longue.
- 0061R run 12 {204|x204} - read: struck 204; checked: image, decode, transcription; the stroke, likely.
- 0061R run 12 {61|67} - read: 67; checked: image, decode, transcription; lieu.
- 0062R run 8 {x311|x34} - read: struck 311; checked: image, decode, transcription; written 3H as struck 211 is written 2H: Congres.

The other doubtful groups of N1 stay as `{a|b}` unless the blind settler of rule c settled them (20 Dec 2026, night);
  under rule c no word that holds an unsettled one counts as read (`reading/COUNT_N1.txt`; the 18 Dec figure of 26 such
  words by the one-digit rule is superseded).

## Files

- `replay.py` (with `replay.json`, `replay.tsv`): the key applied by machine to every counted paper, for `docs/_replay.py kirchmann1717 --check`. It shows that every difference between the key and the filed readings is marked. Its "exact" (2,079 of 2,544 words) is not our count: 87 of those are words we mark as not the key's own. The count by the key alone stays 2,045 of 2,529, which `scripts/papers_count.py`, `new_count.py` and `g_count.py` make.
- `COPIES.tsv`: the 91 exact copies counted at the review, each with the file it equals, and one more pair found since (`decode/0062L_final.txt`, equal to an older file). 23 were removed on 22 Dec 2026, 69 stay because a count script opens them, a time-stamped manifest names them, or (two files) for the reason given there.
- `transcriptions/g_2026-12-22/` (G1, G2, G4, G5: H's numbers and clear words, K's clear words, settled files, stamps), `reading/g_readings.tsv`, `reading/CHECKS_g.tsv`, `reading/COUNT_g.txt`, `decode/g/`, `READING_g_words.md`, `scripts/g_count.py`; `letters/G1.md`, `G2.md`, `G4.md`, `G5.md`, `M1.md` to `M4.md` with `_en.md`.
- `transcriptions/new_2026-12-22/` (M1-M4: readers A and H, rules, looks, settled files, stamps), `reading/new_readings.tsv`, `reading/new_runs.tsv`, `reading/CHECKS_new.tsv`, `reading/COUNT_new.txt`, `decode/new/`, `READING_new_words.md`, `scripts/new_count.py`.
- `README.md` (the contributor's account); `letters/` (the nine papers whole, French and `_en.md` English);
  `READING_papers_words.md` (every cipher word with its class); `transcriptions/third/` (the third blind reading). `READING_0059R.md`, `READING_0059R-0062R.md` (N1, 9 Dec 2026, with elisions).
- Superseded on 21 Dec 2026 and kept as the record of the earlier counts: `N1_LETTER.md`, `N1_LETTER_en.md`,
  `READING_N1_words.md`, `reading/COUNT_N1.txt`, `reading/N1_runs.tsv`, `READING_jan1717.md`,
  `READING_jan1717_words.md`, `READING_k2_words.md`, `READING_cov_words.md`, `READING_0068R_words.md`, and
  `reading/COUNT_jan1717.txt`, `COUNT_k2.txt`, `COUNT_cov.txt`, `COUNT_0068R.txt`.
- `glosses/` (the N1 glosses, two readings and settled, with the test results), `reading/` (word ledgers, image checks,
  counts), `scripts/` (gloss test, counts, settlement).
- `transcriptions/` (A and B readings and the settled files), `decode/` (unedited decodes), `clear/` (the office's clear
  versions as read once), `freeze/` (protocol, manifests, RFC 3161 receipts), `verify.py`.

Text and tables CC BY 4.0, code MIT, as the repository. Andrew Beling (ajbeling), with AI agents; split into this
folder at review.
