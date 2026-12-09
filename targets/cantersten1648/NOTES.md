# Lars Cantersten (Warsaw) to Queen Christina, 1648: a periodic-row number cipher with interlinear plaintext (Riksarkivet R0003211, I/5/17)

Status: in progress

Stockholm, Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/5/17 (Sekreteraren L. Cantersten, Brev till Kungl. Maj:t, 1648;
image series R0003211, 72 images; manifest `https://lbiiif.riksarkivet.se/arkis!R0003211/manifest`, which answers without a
login). Lars Cantersten, Swedish secretary in Poland. Leads record: `research/leads.json` id 2259 (vetting of 5 Nov 2026: "partly
read", the only cipher of the volume is one letter of about three pages, images 9-11, nearly every row carrying its Swedish
decipherment; a few rows without could be filled from a key rebuilt from the glossed rows). No images are published here; link
the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1375, 6 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24899808, CC BY 4.0) holding his letter table, adjudicated transcription, decode of the bare lines, locked plan,
figures and solver. Files as downloaded on 7 Dec 2026 are in `contributor_kvant/` (SHA-256 list as it came with the deposit,
which also lists the PDF report and the solver script; neither is kept here and the solver was not run).

## What the contributor reports (his figures, not re-run)

Seven images, two readers (A-B ratio 0.9623), 2,188 tokens: the letter of 13 Oct 1648 (images 9L, 9R, 10L, 10R, 11L, 12L) and
a second letter of 4 Nov 1648 (image 32R, held out). A table of 90 small groups (1-115) read as letters, built into three
periodic rows over one 25-letter order, plus about 62 groups above 115 for words (1298 Swerige, 1732 pretension, 1718 Prinz
Casimir, 1791 Polen, 3840 Cosacken, 1006 tractat). Held-out letter: ratio 0.7040 against a null maximum of 0.1883; blind run with
no gloss on all 2,126 small groups: 3.75 bits per character against 6.50 for nulls, 65 of 70 frequent symbols agreeing with his
alignment table. Decode of the 88 bare lines (787 small groups) in `contributor_kvant/avkodning_otolkade.txt`.

## Checked here (own code, `replay/replay_key.py`, output `replay/replay_key.out`)

- Counts from his files agree with the issue: 2,188 tokens, 2,126 below 116 and 62 above, 90 distinct small groups.
- Line types: 1,377 tokens lie under the volume's own gloss (CT) and 811 are bare (C); of the bare ones 787 are small groups and
  all 787 have a letter in his table, 24 are nomenclator groups. The gloss is contemporary plaintext of the same passages and
  the plaintext his table is built on; what his table adds beyond it is the reading of the bare lines.
- Row strides: +37 holds for 8 of 9 (4-13), 9 of 10 (31-40) and 8 of 9 (41-50) groups, +28 for 15 of 15 (63-77 to 91-105), so
  the periodic structure is in his table as described.
- One line compared with the image (a fresh download of image 10, `lbiiif.riksarkivet.se`): line L01b of 010_R, groups
  `66 17 12 86 45 80 6 107 67 107 80 94 104` with the gloss "med desse beswärlige tijder, ey", agrees with the page. Nothing
  else was compared with the images.
- His table against the gloss on the CT lines gives letter ratios of 0.48 to 0.60 per page with the nomenclator groups left out
  of both sides in our crude comparison; that is lower than his 0.70-0.74 because ours does not align by block. Not a refutation,
  and not a confirmation of his figures.
- Not checked: his sv17 figures and null runs, his page-level alignment, his transcription beyond the one line, his claims that
  the decode fills worn passages of the gloss (010_R, 012_L). (His Lilliecrona comparison was checked in round 26, below.)
- Not searched here: DECODE, Tomokiyo, Lasry and the Swedish editions. The leads record suggests DECODE R4160 / R4172 (Chifferklaver,
  1648) as a possible key source, untested.

## Round 26 (8 Dec 2026): his comment of 7 Dec on issue #1375

**Same table in 1648 and 1657 (checked, `replay/compare_lilliecrona.py`, output `.out`).** His 1648 table (built from the 1648
gloss) against his blind 1657 Lilliecrona key (`research/kvant_zenodo_2026-12-05/lilliecrona1657/resultat.json`, posted 5 Dec,
before the 1648 work), letters folded w=v=u, i=j: 67 of 80 shared codes 4-108 agree, 65 of 69 with frequency 5 or more (his
figures exactly; 64 of 69 for his blind 1648 run). 1,000 random relabellings of the 1657 values over the same codes give at most
11. The four frequent differences are 63, 64, 87 and 104 (1648 c, i, k, ä; 1657 s, k, t, n). The 1657 key applied unchanged to
the glossed lines of 1648 gives letter ratios of 0.46-0.60 per page against 0.48-0.60 for the 1648 table (our crude measure, no
block alignment; his aligned figures are 0.73 and 0.71). So the chancery used one letter table in 1648 and 1657; we state it
that way, not as the 1648 stride "explaining" the 1657 one. Both keys are his; neither 1657 transcription nor key has been
compared with the images here.

**Readings and counts (his, not adopted).** He sends a word-divided reading and translation of the whole letter of 4 Nov 1648
(00032R: 64 words, 46 sure, 16 probable, 2 holes by his count) and of four passages of the letter of 13 Oct (about 340 words,
about 255 sure). Two problems before a count can stand:
- Most words of 00032R are in the volume's own gloss (`D/032_R.tsv`, CT lines: "der Jagh hadhe den ringeste ordre", "Polniske
  Ständerne önskes och åstundes", "Twänkar dem på alla sijdor j Tysklandh" ...). By the 19 Nov rule those words are read from
  the plain text beside them, whatever the table gives; some of his holes and probables ([4093], "?twänkar", the nomenclator
  words) are written in the gloss.
- The bare segments, which only the table reads, partly decode to Swedish that continues the glossed words (parter-/terne,
  Mediat-/orerne, öfverdragit) and partly to none (`ilkan`, `amuan`, `asatt`, `stt`, `bågestä`; his `avkodning_otolkade.txt`).
  His running Swedish text smooths these over.
What is needed is a reading file per letter in which each word is tied to its groups and to its source (gloss or table), so
the count can be made by the rule.

## Round 28 (9 Dec 2026): his comment of 9 Dec on issue #1375

He explains the bare segments of 00032R that decode to no Swedish: his `C` lines are the numbers with no gloss ink directly
above them, but the clerk's gloss runs one or two lines ahead of the numbers, so each such segment is the tail of the glossed
word before it (`bågestä` the end of "ringeste", `ilkan` of "tidspillan" glossed `tijdsspilningh`, `amuan` of "sammans",
`asatt` "hopp-as att", `stt` "me-ste"; also `enkannerlimen` = "enkannerligen", `grnntsar` = "gräntsar"). This fits our copy of
his transcription: on `D/032_R.tsv` line L01a the gloss "der Jagh hadhe den ringeste ordre" (28 letters) stands over 17
groups, and the 7 bare groups of L01b follow it. By his new count 00032R has 64 words, 63 sure, 1 probable, 0 holes, and the
letter of 13 Oct 433 words, 405 sure, 9 probable, 19 holes (93.5%). Each word is tied to its lines, groups, table decode,
gloss and source in two TSV files, but they are on a GitHub gist (`Precatio/938f1f40c331f66ca3dca08454a73ffa`), which our
review environment cannot reach, and not in his Zenodo deposit (10.5281/zenodo.24899808, still version 1 on 9 Dec). Not
filed, not counted here; asked for them in the deposit or a pull request.

## What stays open

See Remaining gaps and the round 30 section below (10 Dec 2026), which supersedes the list that stood here.

## Round 30 (10 Dec 2026): his reading files (PR #1610)

Files: `contributor_kvant/r29_2026-12-09/` (reading_009L_012L_13oct1648.tsv, reading_032R_04nov1648.tsv,
README_cantersten_1648.md, SHA256SUMS). These are the two files of his gist, now in the repository.

- **Replay.** The groups of each reading file, in order, are the groups of his transcription (`D/*.tsv`): letter 1, 1,858
  groups (the two clear phrases he bracketed in `D/`, "[kan wara att facilitera]" and "[H. K. Maij:t]", are not groups);
  letter 2 (032_R), 330 of 330.
- **Count (19 Nov rule, probables and guesses are holes).** Letter 1 (009_L-012_L): 433 cipher words, 405 sure, 9 probable,
  19 holes: **405 of 433 = 93.5%**, under the bar, so letter 1 is read in part. The holes are mostly single nomenclator
  codes with no gloss and no second occurrence ([148] [116] [129] [121] [297] [128] [266] [143] [294] [140] [622] [153]
  [280]) and three short bare spans ([?e], [?sttdef], [?cei]). His running text in the README also supplies words
  where the cipher has none ([om], [att hon], [möjlighet], [att], [sätta]); those would be further holes.
  Letter 2 (032_R): 64 words, 63 sure, 1 probable ([?haft]): 63 of 64 = 98.4% by his file; his running text supplies
  [utan], which makes 63 of 65 (96.9%). Letter 2 is read; 54 of its words are given by gloss and table together, 9 by the
  gloss alone.
- His sources column (`both`, `table`, `gloss`) was not compared with the images here beyond what round 28 checked.

So the target stays **in progress**: letter 1 is under the bar with open codes, and the rest of the volume, the sibling
volume I/5/18 and an image comparison are not done.


## Round 31 (9 Dec 2026): Cantersten's clear draft in I/5/18

- **The draft.** Volume I/5/18 (R0003212, "Koncept", 27 images) holds Cantersten's own drafts. Image 9 right is headed
  "13 Octob. 1648", and the passage that letter 1 enciphers runs over 10 right to 11 left, in clear Swedish in his hand.
- **The names stay numbers in the draft too.** The draft writes 121.86.107.95.10.45.35.64 (letter 1's [121] De Bregi),
  128.111.49... ([128] d'Arpajon) and 266.143 as numbers, with no clear word for them: the codes were in the key before the
  draft was written, and the draft does not give their values.
- **Groups with no word in the draft.** Where letter 1 has 148 116 129 (after "prætension på Swerige"), the draft has only
  ";" ("Swerige; så är migh af"); where it has 297 148 2, the draft reads "Och detta lära de[m] hålla lönt" against the
  letter's clear "Och detta lära de fullow(?)"; where it has 294, the draft has ";" ("inthet hade att wänta; och där han").
  The contemporary gloss gives no word for these seven groups either, so they are probably nulls or punctuation. The
  clerk's gloss on 010_L line 8 shows ":" between Swerige and Sigismundi, where the draft has "; Kong Sigismundi".
- **A missed clear phrase.** The draft shows that the letter's own clear "så är migh af", between 129 and 121, is missing
  from the transcription.
- **[140][622].** The draft reads "prætension. [Jag] sade migh om sådana desiderier" here; 622 may be punctuation (unclear).
- **Provisional recount.** If the seven groups are nulls, letter 1 is 405 of 426 words read (95.07%) by the reading file;
  if the six words he supplies in his README running text count as holes, 405 of 432 (93.75%). Neither is adopted: the
  draft hand is too hard to read reliably here, and a reading of the draft by a paleographer is the next step.
- Images used: R0003211_00009; R0003212_00009 to 00013 (full size, IIIF).

The target stays **in progress**: letter 1 is under the bar until the draft is read and the seven groups are settled.

## Round 32 (9 Dec 2026): his reading of letter 1 with the draft, checked on the images (PR #1636)

Files: `contributor_kvant/r31_2026-12-09/` (`koncept_R0003212_verification.md`, `reading_009L_012L_13oct1648_v2.tsv`,
README, SHA256SUMS).

- **The groups with no word are nulls.** The letter table reads the names letter by letter: 86 107 95 10 45 35 64 is
  *debregi* (De Bregi), 49 77 10 18 99 36 72 17 32 70 is *dörpangiou* (d'Arpajon). The codes around them (121 before De
  Bregi, 128 111 before and 266 143 after d'Arpajon) and the codes 148 116 129, 297 148 2, 294 111 3 1, 140 622, 113 622
  3 2, 153 280, 111 249 3 stand where neither the draft nor the clerk's gloss has a word. Round 31 here took 121, 128 and
  266 for name codes; that was wrong, the names are spelled out beside them. Image R0003212_00010 (right) opened again:
  the draft writes "Så är migh af 12[1 or 6]. 86. 107. 95. 10. 45. 35. 64." and "128. 111. 49. 77. 10. 18. 99. 36. 72. 17.
  32. 70. 266. 143. sade när jagh 4. mijl härifrån staden ..." in Cantersten's hand, so these numbers were written as
  numbers in the draft too, with no word for them. They are counted as nulls (no cipher word), as he proposes.
- **The bare phrase on 009R lines 11-12.** Image R0003211_00009 (right) opened at full size: the clerk's gloss over
  76? 48 10 34 42 17 64 83 reads "fijra mijle ifrån staden", not "sijst skijle från handhon" as in his transcription D,
  and the line below has 43.37.34.12.45.7[3] (*staden*), not 43 37 37 12 45 78. So *fyra miil*, *härifrån*, *staden* and
  *på vägen* are given by the gloss itself (misread in D) and by the draft. Letter 2's gloss is misread in D in the same
  way (image R0003211_00032 right: "enkannerligen" not "nehmmerligen", "Gräntsar" not "Twänkar"; "att uthan" before
  74 17 12 80 16 is clear text, so the [utan] of his running text is not supplied).
- **Count of letter 1** (his file; replay exact against D, 1,858 groups, apart from the two clear phrases bracketed in D).
  413 cipher words (the nulls are no longer words), 408 sure and 5 probable by his marking. Checked here word by word
  against the key's output and the gloss column: seven words he marks sure are given neither by the key nor by the
  gloss as transcribed (*inthet* from unthet, *på* from ph, *och* from roch, *är* from ur, *vänskap* from vänrkap,
  *huaruthinan* from huaruåhinan, *upskiuta* from upsk[1720]t); they are counted as holes until the gloss over them is
  read on the image. **401 read of 413 cipher words (97.1%)**: letter 1 is read.
- **Letter 2** stays as counted in round 30: 63 read of 64 cipher words (98.4%), read.
- **Volume I/5/17.** He reports images 00036 and 00039 to be clear German pages of the Warsaw election diary (fol. 601,
  604), with no cipher. With the leads vetting (the only cipher of the volume is images 9-12 and 32), nothing else in the
  volume is in this cipher.

Both letters are now over the bar by the count. The target is still **in progress**, for one reason: the repository
holds only the cipher groups and the clerk's gloss (`D/*.tsv`), not the clear Swedish that runs between the cipher
passages. The reading files list the cipher words alone ("att Ständerna inthet skola fördiupa sigh ... De Bregi inthet
låtha honom blifua kong ..."), which do not make sentences without the clear words around them, so no reading text or
English translation can be built yet (README, "A reading must read"). The next step is a transcription of the clear text
of 009L-012L and 032R (online, IIIF), then the reading files as running text with the clear words marked, the
translation and the write-up. While doing so, the seven words counted as holes above should be checked against the
gloss on the image (his D misreads the gloss in several places).

## Remaining gaps

- Letter 1 (009_L-012_L): 12 holes of 413 words (round 32): 5 probable, and 7 words the key and the gloss as transcribed do not give (inthet, på, och, är, vänskap, huaruthinan, upskiuta); the gloss over them to be read on the image - blocker: open-codes
- The clear Swedish between the cipher passages of both letters is not transcribed, so the readings cannot yet be built into sentences and translated - blocker: not-attempted; online (IIIF), the next step before a write-up
- Transcription not compared with the images by a person beyond one line - blocker: needs-physical-access

## Escalation

- [x] siblings: no other Cantersten cipher in the repository; the row structure is tested on his own table (strides above).
- [x] clear pages: the interlinear gloss is the plaintext used (1,377 of 2,188 tokens).
- [ ] known keys: DECODE R4160 / R4172 (Chifferklaver, 1648) from the leads record, not opened; no Riksarkivet key volume checked.
- [ ] print: no edition of these letters searched beyond the repository.
- [x] sibling key: his blind 1657 Lilliecrona key agrees with the 1648 table on 65 of 69 frequent codes (round 26).
- [x] drafts: Cantersten's clear draft of 13 Oct 1648 found in I/5/18 (round 31); round 32: the codes around the spelled names and the groups with no word are nulls (draft and gloss), and the draft gives the bare phrase of 009R lines 11-12.
- [x] retry: word division and count of both letters by the contributor (PR #1610), counted here: letter 1 405 of 433, letter 2 63 of 64 (round 30).

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of seven images, the letter table, the held-out test and the decode of the
bare lines. The contemporary interlinear gloss in the volume is the plaintext used.
