# Göran Sperling (Malmö) to Charles XI, August 1677 - June 1678: a homophonic number table in three blocks (Riksarkivet R0003390; catalogue 5665, 5666, 5704)

Catalogue 5665, 5666, 5704.

Stockholm, Riksarkivet, *Kollegiers m.fl., landshövdingars, hovrätters och konsistoriers skrivelser till Kungl. Maj:t, Skåne,
Halland och Blekinge*, SE/RA/1134/12/1/8 (image series R0003390, public domain mark; manifest
`https://lbiiif.riksarkivet.se/arkis!R0003390/manifest`). Göran Sperling, vice-governor and commandant of Malmö during the
Scanian War, to Charles XI with the army. Three letters with numerical cipher passages, all bare (no decipherment on the leaves):

| catalogue | date | images | cipher tokens (counted here) |
|---|---|---|---|
| 5665 | Malmö, 15 Aug 1677 | 00007L (opening) - 00006R (continuation, signed close, margin postscript) | 1,030 |
| 5666 | Malmö, 8 June 1678 | 00349R and the doublet 00351R (the same short passage twice) | 79 (both copies) |
| 5704 | Malmö, 22 June 1678 | 00361R (doublet) and its second page 00362L | 209 (135 + 74) |

This is Sperling's **System 2A** in the contributor's numbering. His later keys have their own folders: **System 2B** of July
1678 (`targets/sperling1678`, a shifted copy of Carl Bonde's Paris table) and **System 3** of Nov 1678 - June 1679
(`targets/sperling1679`, an alphabetical syllabary). Fabian von Fersen's German dispatches of June 1677 from the same series
(catalogue 5786, 5787; issue #1566) are filed separately and are not touched here. No images are published here; link the
Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1567, 9 Dec 2026**, with the Zenodo deposit
**10.5281/zenodo.25002800** (9 Dec 2026, CC BY 4.0; "Four Swedish Chancery Cipher Systems from Besieged Malmö during the Scanian
War (1677-1679)"), which covers all four Malmö systems. Files as downloaded on 9 Dec 2026 and checked against the deposit's
SHA-256 list are in `contributor_kvant/`: his System 2A file (`sys2a_sperling_1677_78.md`: key, readings, translations, the
line-by-line transcription with his mechanical decode, transcription doubts), the four keys (`malmo_all4_keys.json`), the
locked plan (`plan_locked.md`, in Swedish) and his statistics (`malmo_all14_stats.json`). The PDF report and his scripts are
not kept; the scripts read transcription files (`sperling2_glossed_A.tsv`, `sperling2_bare_A/B/D.tsv`) that are not in the
deposit. His gist (`Precatio/55d9bc85a59c059c614ae2bed94a20da`) is not reachable from this review; the deposit's system file
carries the same texts.

## What the contributor reports (his figures, not re-run)

- Key: three blocks of a fixed stride over numbers 27-131: 27-60 `A D G K N Q T Y Ä` four times (step 9), 61-95 `B E H L O R U
  Z Ö` (step 9, 95 = y), 96-131 `C F I M P S X Å` (step 8, 130 ä, 131 ö); 1 or a written `I` = och; word codes 170 Eders Kongl.
  Maj:t, 178 Flottan, 179 Guarnizonen, 195 [?Landskrona], 198 [?Christianstad]; nulls 10-26, 133-169, 200-305 at the start
  of a passage. Built from two glossed dispatches of the volume, 00028R (21 Sept 1677) and 00354L (9 June 1678).
- Two blind AI readers on the bare letters, SM 0.98964 (5666 1.00000, 5665 0.99459), differences settled in a gold file.
- sv17 5-gram score of each decode against 1,000 shuffles (seed 20261209): 5665 z +35.82, 5666 z +10.71, 5704 z +16.66.
- His counts: 5665 212 sure + 4 probable of 216 words; 5666 8 of 8; 5704 34 of 34; all called read.
- Content: 5665 reports artillery, foot and horse ferried from [?Landskrona] to Copenhagen, the snapphanar stopping supplies
  and levying contributions, an undated letter from the Scanian nobles Krabbe, both Tottes, Bille and Swabe excusing their
  absence from the summons, and in the margin that more than half the garrison is sick and the duplicate goes by the clergy;
  5666 that a priest who brings intelligence has come in; 5704 that the King's army is said to have broken camp toward
  Malmö while enemy parties make the roads unsafe.

## Checked here (own code, `replay/replay_malmo.py`, output `replay/replay_malmo.out`)

- **Decode replayed.** Every cipher line of his transcription (1,244 tokens), decoded with his key, gives his decode line,
  with no exception. 25 tokens have no key value: the opening nulls, the stray letters `M`, `E`, `H` he marks, and the code 14
  he reads as "[?datum]".
- **The key is from adjacent plaintext.** Image 00028 opened at full size: a Sperling dispatch of 1677 ("Malmö 21 Sep. 1677")
  with the chancery's decipherment written over the numbers (`33.67.62.31.58.71` under "twenne"); with his key the numbers give
  that gloss.
- **Transcription against the image, #5704** (00361R, lines 1-9): agrees group for group. The `97` in line 1 that he reads as a
  slip for `37` (d, "{+d}es arme") is 97 on the image; the second `78` in line 8 is struck through by the writer.
- **Recount by the read bar.** Holes: the words he marks with a supplied letter for a writer's slip (`nåde{+l}igen`,
  `Ho{+l}sten`, `snapha{+n}arne`, `samman{+k}omsten`, `{+h}wilke`, `säkerhete{+n}`, `forderliga{+s}t`; `{+d}es`, `{+f}iendens`,
  `giö{+r}a`), his guesses ([?Landskrona] twice, [?Christianstad], [?datum] where the cipher has the null 14), and one
  unmarked departure from the decode (`yppas`, written `ypfas`). The key is rebuilt, so the one-digit rule for slips (README
  Conventions) does not apply: a word whose cipher spells something else is a hole however sure the sense. Words counted from
  his coherent reading, a nomenclator word as one:

| catalogue | cipher words | holes | read | his count |
|---|---|---|---|---|
| 5665 | 204 | 12 | 192 = 94.1% | 212 of 216 sure |
| 5666 | 8 | 0 | 8 = 100% | 8 of 8 |
| 5704 | 31 | 3 | 28 = 90.3% | 34 of 34 |
| all | 243 | 15 | 228 = 93.8% | |

  So two of the three letters are under the 95% bar, and the folder reads in part. Almost all holes are the writer's slips,
  which no key can repair; the letters build coherent Swedish sentences throughout.
- Not checked: his sv17 figures, the glossed leaves' transcriptions (not in the deposit), the transcription of 5665 and 5666
  against the images, the historical identifications (the nobles, the context of 1677).

## Prior art

The catalogue entries were vetted on 8 Dec 2026 (DECODE, Tomokiyo, Lasry, editions: no reading of these letters found). The
contributor reports the same check on 9 Dec. No edition of Sperling's Malmö letters was searched beyond that.

## What stays open

See Remaining gaps and the round 30 section below (9 Dec 2026), which supersedes the list that stood here.

## Round 30 (9 Dec 2026): his reading files and glossed-leaf transcriptions (PR #1610)

Files: `contributor_kvant/r29_2026-12-09/` (reading_5665.tsv, reading_5666.tsv, reading_5666_doublet_00351R.tsv,
reading_5704.tsv, sperling2_glossed_A/B.tsv for 00028R and 00354L, sperling2_bare_A/B/D.tsv, SHA256SUMS).

- **Replay.** The groups of reading_5665 (1,030) and reading_5704 (135) are, in order, the groups of his line
  transcription (`sys2a_sperling_1677_78.md`). reading_5666 has 40 groups and its doublet 39: the transcription's 79
  groups for 5666 include six nulls before the passage that the reading folds into its first word.
- **Every departure is now marked.** In the reading files no word marked sure differs from the key's output except by
  u/v/w spelling, the nomenclator codes (Eders Kongl. Maj:t) and the two departures already judged not holes in round 28.
  The doublet copy writes `br[i]nga` (a supplied letter); the passage is counted once, from 00349R.
- **Count, per letter (19 Nov rule; the bar applies to each document).** 5665: 204 words, 192 sure, 4 probable, 8 holes:
  **94.1%**, under the bar. 5666: 8 of 8. 5704: 31 words, 28 sure, 3 holes: under 40 words, so the short-text floor allows
  2 holes; with 3 it is read in part. All: 228 of 243 (93.8%), his figure and ours.
- The glossed-leaf transcriptions (00028R, 00354L) are now here; the key was not rebuilt from them in this round.

So 5665 and 5704 are read in part. Their holes are the writer's slips (the rebuilt key does not qualify for the one-digit
rule) and three context guesses; what keeps the target **in progress** is the image comparison and the other letters.


## Round 31 (9 Dec 2026): image comparison, glossed leaves, siblings (maintainer write-up sweep)

- **Transcription against the images, all three letters.** Full-size IIIF images 00006, 00007, 00349 and 00361 of
  R0003390 opened here. 5665: every cipher line of 00007L (13 lines) and of 00006R (23 lines and the two margin lines)
  agrees group for group with his transcription; in 00006R line 17 a blotted group between 120 and 110 is left out by
  him as cancelled. 5666 (00349R, two lines): agrees. 5704 was compared in round 28. The letter of 5666 is dated
  "Malmö 8 Junÿ 1678" on 00349R.
- **The holes on the image.** Each of the eight slip words of 5665 was enlarged: `nåde{+l}igen` (97, L05 of 00007L),
  `yp{+p}as` (105) and `säkerhete{+n}` (51) are written plainly as transcribed, so they are the writer's slips.
  Four sit on altered figures: in `Ho{+l}sten` the second digit of 97 is overwritten (91 would be l), in
  `snapha{+n}arne` the first digit of 88 is overwritten (58 would be n), in `{+h}wilke` the first digit of 92 is
  overwritten (72 would be h), and in `forde{+r}liga{+s}t` (written `forde[r]liga[s]t` in the reading) one r is simply missing and only the 100 written for s is blotted. In `samman{+k}omsten` the group read 38
  looks on the scan more like 30, which is k. Which figure lies under an alteration cannot be told on this scan, and
  the 30/38 call is ours, made knowing which figure the sense wants, so all eight stay holes. A reader with the original or a
  better image could settle the five altered or doubtful groups; they would put 5665 over the bar (two are enough).
- **The key against the glossed leaves.** His key applied to his transcriptions of the two glossed dispatches (00028R,
  21 Sept 1677, and 00354L, 9 June 1678) gives the chancery's gloss line by line (e.g. `tuennzsuenskebåtzmän` under
  "twenne Swenske båtzmän", `påmagahinet` under "på Magazinet"); the differences are single figures in his
  transcription of the glossed leaves. Neither leaf has 195, 198 or 14, so the two place codes find no gloss there.
- **Siblings.** The volume (384 images) was fetched as thumbnails; at that size the cipher pages cannot be told from the
  clear letters, and the 8 Dec 2026 sweep (`research/sweep_2026-12-08_scans1000_sperling02/03`) lists only these three
  letters. No second copy of 5665 or 5704 was found. Further System 2A dispatches in the volume, if any, are new leads,
  not gaps in these three letters.
- **The 14 in 5665.** On 00006R line 8 the 14 stands at the end of a cipher span, right before the clear "nogh för
  liten, i dagh", in "sammankomsten til den 14"; it may be a date written in clear figures rather than a cipher group.
  Left as his `[?datum]` hole; either way 5665 stays under the bar.

Count: the writer's repeated word in 5665 ("kunne winne winna", the 10-group row) is now kept as both words in the
reading, so the replay shows no silent difference: 5665 193 of 205 (94.1%), 5666 8 of 8, 5704 28 of 31 (three holes,
one more than the short-text floor of two allows): 229 of 244 (93.9%). Every remaining hole now has an outside blocker (a figure the writer wrote or altered, or a code no gloss
gives), so the target is **read in part** and written up.

## Round 37 (10 Dec 2026): the rest of R0003390 paged (issue #1567, item N11)

- **Paged.** All 384 images of R0003390 fetched at 700 px wide and viewed as contact sheets, nine to a sheet (round 31 had
  only thumbnails, used to look for a second copy of 5665 or 5704). The volume holds many more Sperling dispatches of
  Aug 1677 - June 1678 with number passages in the same three-block table (numbers 27-131 with word codes and nulls), some
  bare and some with the chancery's decipherment written over the numbers. Seen on the sheets, not counted or transcribed:
  00030R-00031L, 00035R (glossed), 00036, 00037, 00059R-00060L (glossed), 00061R, 00062, 00074R, 00075, 00115R-00116
  (Malmö 13 Dec 1677, glossed), 00145R (an undated sheet of numbers and words in the undated 1677 section, perhaps a
  decipherment worksheet), 00232R-00235L (March 1678), 00266R (12 Apr 1678), 00270L, 00290 (May 1678), 00316R (Malmö 14 May
  1678, glossed), 00318R, 00323R, 00329R, 00331R (glossed), 00335R, 00336L (glossed numbers), 00338R (lines at the foot),
  00339L, 00341R, 00351R (the 5666 doublet), 00354L (Kvant's second key leaf), 00356L, 00359R (19 June 1678, glossed), 00361R
  (5704), 00364L, 00368R and 00369R. At 700 px a passage of one or two lines can be missed, so the list is a floor. The last
  frames (00371 on) are a separate bundle of enclosures (*diverse bilagor*) with no cipher seen.
- **Code 195 glossed.** On 00316R (Malmö 14 May 1678), opened at 2,400 px, the chancery writes *Landskrona* over 195 twice:
  "från 195.18.25.360" (18 and 25 are nulls; 360 is a number the key does not list, read as a null) and
  "79.69.31.28.80.93.31.89.30.65.107.116.45.123.40.98.195" under the gloss "böndrena komma in i Landskrona"; the key gives
  `bönderne komma in i Landskrona`. So Kvant's context guess [?Landskrona] for the two 195s of 5665 is now a value from the
  chancery's own decipherment, and both words are read. `build_texts.py` now writes 195 as sure in key.tsv and Landskrona
  without the [?] mark in reading_5665.txt; the translation follows.
- **The key against two more glossed passages.** On 00316R the line "61.35.101.37.80.30.67.49.110.39.45.108.54.66.89" gives
  `bäsde kunskapare` under the gloss "bästa kundskapare"; on 00359R (19 June 1678) the 47 groups transcribed here give
  `förtiden är det omöielig[i]t at få Guarnizonen fr[å] Ferichsholm hitty`, under a gloss that reads "... Guarnisonen ...". The
  few figures that do not fit are in this session's quick transcription, not checked twice. These leaves were not used to
  build the key, so they are an unregistered out-of-sample check: it holds.
- **Not found.** Every glossed leaf seen on the sheets was then opened at 2,400 px: 00035R, 00059R (Malmö 22 Oct 1677),
  00115R, 00316R, 00331R (25 May 1678), 00336L and 00359R. None has 198 or a 14 under a gloss. 00059R glosses 195 a third
  time ("179.98.195" under "Guarnizonen i Landskrona"). On 00331R and 00336L (May 1678) Sperling writes *Christianstad* in
  clear, which is a reason for some doubt that 198 is that town. A bare passage of the volume may still hold 198, but
  only a gloss would give it a value.
- **Count.** 5665: 195 of 205 (95.1%), now over the bar; 5666 8 of 8; 5704 28 of 31 (three holes, one more than the
  short-text floor allows): 231 of 244 (94.7%). 5704 keeps the folder read in part.

## Issue #2518 (17 Dec 2026): the second page of the 22 June 1678 letter, 00362L

- **Find.** Brice Dudout (with AI agents) reported a five-line number passage on 00362L, the left page of the next
  image, signed "Göran Sperling" and dated "Malmö 22 Jun 1678" at the foot. It is folio 109 after 00361R's folio 108, in
  the same hand, so it is the second page of the letter of catalogue 5704, not a new lead (Kvant's locked plan already
  gives 5704 as 00361-00362; his transcription stops at 00361R, and the round 37 paging at 700 px missed it).
- **Checked here.** The passage re-read from the full-size image (5434 x 4246 px): 74 groups (5 + 19 + 19 + 17 + 14),
  the same count as his. Key.tsv applied unchanged gives his decode letter for letter: *de til äfventyrs hafwa fådt
  kunskap om Eders Kongl. Maj:t desein at giöra en cavalcade h·t* ⟨och hålla-⟩ *sökia at uppassa*, "that they may by
  chance have got knowledge of Your Majesty's design to make a cavalcade hither, and seek to lie in wait". The group
  after 63 on line 2 looks like 24 (a null) at first sight; *hafwa* needs 27, and 27 is how the same figure reads on line
  4, so 27 is kept. The key was built from 00028R and 00354L and never saw this page, so this is a second out-of-sample
  passage (after 00316R and 00359R, round 37); his 3-gram score against 200 permuted keys (-3.028 against best -3.422)
  is reported, not re-run. No gloss of this passage exists.
- **Count.** 17 cipher words, 16 sure; *h[i]t* is a hole (81 206 51: the key gives h, a null, t; the first figure of
  206 is a plain 2, so 106 = i is not written). *desein* (one s) and *cavalcade* are exact key letters. 5704 is now 44 of
  48 cipher words (0.917) and the folder 247 of 261 (0.946), read in part. Counted as one letter, 5704 is over 40 words,
  so the short-text floor his issue applies to the page alone does not apply.
- **Not done.** No second blind reading of his 17 doubtful signs (98, 125 or 128, 58, 37; none changes a word); the clear
  words at the line break (*och hålla-* / *db*) are not read; DECODE, Cryptiana and print not searched for this page.

## Code 198 = Konungen i Dannemark, and a clear copy of 5665 (22 Dec 2026)

Brice Dudout, with Claude agents; first reported on issue #1567 on 16 Dec 2026, after that issue was closed.

**198.** Two places in the volume give it, and neither says Christianstad:

- R0003390_00037 (Malmö, October 1677, a glossed leaf that round 37 listed among the passages without saying so): the
  chancery writes "Ko. i Dan." over 198, in "som han 198 till".
- R0003390_00010, right-hand leaf: a clear copy of 5665. Where the cipher has "för 198 (nulls) hwilke skall draga honom öfwer
  watnet", the copy has "yppas för Konungen / j Dannem[ark]. Hwilken skall draga honom öfwer watnet".

The rule was written and hashed before the reading (SHA-256 370d10e5...a96d13, local, not timestamped outside). Two fresh
Claude Sonnet readers, without key, text or question, read enlarged crops: one the numbers (198 on 00007L L12), one the
handwriting (the gloss, whose first word and ending it marks as uncertain, and the copy). On the five passages of 5665 the
number reader agrees with the transcription on 134 of 142 groups; three of the eight differences are the figures below.

**Count: 5665 195 -> 196 of 205 (95.6%); 5666 8 of 8; 5704 44 of 48 (91.7%); all 247 -> 248 of 261 = 95.02%.** 5704 is still
under the bar, so the folder stays read in part.

**Three altered figures, not counted.** The reader's best reading is each time the figure the sense wants, but each time it
names the figure of the transcription as possible, and by the rule that leaves a hole: 00006R L01 `58` (or 88, 38),
snapha[n]arne; L08 `30` (or 38), samman[k]omsten; L13 `72` (or 92), [h]wilke. `97` in Ho[l]sten and the blotted group of L22 stay
as they were.

**What the clear copy would change, for the maintainer to decide.** 00010 carries the whole letter, same date and same
postscript, with small differences of wording (it ends "med en Express" where the cipher has "genom prästerne"). The
handwriting reader, blind, reads in it nådeligen, Holsten, yppas, Snapphanerne, sammankomsten, "den 14.", hwilka,
säkerheten and forderligast: every word that is a hole in 5665. If the README's "or the plain text beside it does" covers a
clear copy filed a few images away, 5665 is 205 of 205 and the folder 257 of 261 (98.5%). It is not counted here. Whether
the copy was made from the cipher by the chancery or from Sperling's draft is not known. Either way 5665 has a clear text of the
time in the same volume, which the earlier rounds did not find.

`validation.tsv` is the record of 9 Dec 2026 and keeps the old value of 198.

## Remaining gaps

- Five words written with another figure, checked on the image (5665 `nåde{+l}igen` 97, `yp{+p}as` 105, `säkerhete{+n}` 51; 5704 `{+d}es` 97, `{+f}iendens` 94) and `giö{+r}a` (5704, the second 78 struck through, no r) - blocker: illegible; legible but written wrong; no second copy
- Five words on altered or doubtful figures in 5665 (`Ho{+l}sten` 97 overwritten, `snapha{+n}arne` 88 overwritten, `{+h}wilke` 92 overwritten, `forde{+r}liga{+s}t` 100 blotted, `samman{+k}omsten` 38 or 30) - blocker: illegible; the figure under the alteration cannot be told on the scan
- `h[i]t` (5704, 00362L L04, 81 206 51) - blocker: illegible; legible but written wrong: the writer put the null 206 where the i belongs, and there is no second copy of this page
- The 14 in 5665, read as [?datum] - blocker: open-codes; the key has no value for it. The clear copy 00010 has "till den 14.", so it is the date in figures (22 Dec 2026). 195 and 198 are closed (Landskrona, round 37; Konungen i Dannemark, 22 Dec 2026).

## Escalation

- [x] siblings: the glossed dispatches 00028R and 00354L of the same volume are the key source; volume thumbnails fetched (round 31), no second copy of 5665 or 5704 found; Sperling's later systems are in `sperling1678` and `sperling1679`. Round 37: the whole volume paged at 700 px; about thirty further System 2A dispatches with number passages listed, several glossed, all opened at full size; 00316R and 00059R gloss 195, none glosses 198.
- [x] clear-pages: the clear Swedish around each cipher passage is in his transcription; it gives context only.
- [x] known-keys: the contributor's System 2B (Bonde's table shifted) is a different key, used from July 1678.
- [x] print: catalogue vetting of 8 Dec 2026, nothing found.
- [x] key-rebuild: the key applied to the glossed leaves gives their gloss (round 31), and to passages of 00316R and 00359R, which were not used to build it (round 37); every letter number has a value; 195 is glossed on 00316R and 00059R; 198 occurs in no gloss of the volume found so far.
- [x] retry: every hole enlarged on the image (round 31); five sit on altered figures, the rest are written as transcribed.

## Transcription doubts

- `75` vs `45` (5665, 00007L L02) - read: 75 (r in "patrioter"); checked: image, decode, his two readers; 75 on the image
- `45` vs `40` (5665, 00006R L01) - read: 45 (a in "snaphanarne"); checked: image, decode, his two readers; 45 on the image
- `89` vs `84` (5665, 00006R margin L02) - read: 89 (e in "sendes"); checked: image, decode, his two readers; 89 on the image
- `97` (5665, 00007L L11, "Ho{+l}sten") - read: 97; checked: image, decode; second digit overwritten, 91 (l) possible; stays a hole
- `88` (5665, 00006R L01, "snapha{+n}arne") - read: 88; checked: image, decode; first digit overwritten, 58 (n) possible; stays a hole
- `92` (5665, 00006R L13, "{+h}wilke") - read: 92; checked: image, decode; first digit overwritten, 72 (h) possible; stays a hole
- `100` (5665, 00006R L22, "forde{+r}liga{+s}t") - read: 100; checked: image, decode; blotted; stays a hole
- `38` (5665, 00006R L08, "samman{+k}omsten") - read: 38; checked: image, decode; the second digit looks more like 0 (30 = k), not settled; stays a hole
- blotted group (5665, 00006R L17, between 120 and 110) - read: cancelled, left out; checked: image, decode; the word reads without it
- `97` (5704, 00361R L01) - read: 97 (f, a slip for d in "des"); checked: image, decode; 97 on the image, so the slip is the writer's and the word is a hole
- `78` (5704, 00361R L08, second of two) - read: struck through; checked: image, decode; the writer cancelled it, "giöra" lacks its r

## Credits

Viktor Kvant (Precatio), with AI agents (Google Gemini, his own Python scripts): transcription of the three letters, the key
from the volume's glossed dispatches, the decode, readings and translations. The Swedish chancery's interlinear decipherments
of other Sperling dispatches in the volume are the plaintext the key rests on.
Brice Dudout (with AI agents, issue #2518): found the second page of 5704 (00362L), transcribed it and decoded it with
Kvant's key unchanged.

## 25 Dec 2026: a fourth letter, 22 August 1677 (R0003390 00008R-00009R), key unchanged

Images saved by hand from the Riksarkivet site by Andrew Beling; none is filed here. Work by AI agents (Claude Opus) for Andrew
Beling (ajbeling). Two transcriptions were made without sight of each other or of any decode; differences were settled by the shape
of the figures, and the settled text and the key were hashed before the key was applied. Another agent then divided and counted the
words again from the numbers, the key and the images, without seeing our count; we took over its word division. No person has checked
the numbers.

| letter | leaves read | groups | cipher words | key alone | + chancery's words | other copy |
|---|---|---|---|---|---|---|
| 22 August 1677 | R0003390 00008R-00009R | 397 | 71 | 63 | 71 | none seen |

- The chancery wrote the words above the numbers on both pages, so this is not a first reading.
- **What it says:** Sperling sends a list of the artillery and of the horses needed to move it. The citizens can raise hardly six or
  eight pairs of horses; what came in from the country went to the dismounted troopers; next to nothing has reached the magazine.
- **Where the key fails:** underd (E); hästar (63 120 126 51 27 93); illa (106 73 97 54); är (83 93); åtta (103 73 51 27); deel (28 62 71 97); erkleckeligt (62 84 48 97 80 104 39 89 64 115 29 42); ännu (103 40 58 94). All are slips of the
  writer but the first, a sign like a capital E where the chancery has "underd:" (*underdånig*, most humble).

## Recount of 30 December 2026 (PR #4889 rule)

Under Daniel Bourdeau's decision in PR #4889, a cipher word spoilt by a writer's slip or altered figure counts as read when the chancery wrote the word above the cipher or when a contemporary clear copy of the same message supplies it. No new reading is claimed and no image was opened; the transcriptions, key, and readings are unchanged (`docs/_replay.py --check` reproduces unchanged). `clear_words_2026-12-30.tsv` and `recount.py --check` record the 17 words already documented above:

- **22 August 1677 (`malmo_16770822`, R0003390 00008R–00009R):** all 8 open words (*underd*, *hästar*, *illa*, *är*, *åtta*, *deel*, *erkleckeligt*, *ännu*) stand in the royal chancery's interlinear decipherment written directly above the numbers -> **71 of 71 (1.000)** (63 of 71, 0.887, by the key alone).
- **Catalogue 5665 (15 August 1677, R0003390 00007L–00006R):** all 9 open words (*nådeligen*, *Holsten*, *yppas*, *Snapphanerne*, *sammankomsten*, *14*, *hwilka*, *säkerheten*, *forderligast*) stand in the contemporary clear copy of the same letter filed three leaves away (`R0003390_00010R`, blind-read on 22 December 2026 above) -> **205 of 205 (1.000)** (196 of 205, 0.956, by the key alone).
- **Catalogue 5666 (8 June 1678):** 8 of 8 (1.000) by the key alone.
- **Catalogue 5704 (22 June 1678):** no gloss or clear copy is known; stays **44 of 48 (0.917)** (4 holes).

| Letter | Cipher words | By key alone | + chancery glosses (16770822) | + clear copy 00010 (5665) |
|---|---:|---:|---:|---:|
| 5665 (15 Aug 1677) | 205 | 196 (0.956) | 196 (0.956) | **205 (1.000)** |
| 5666 (8 Jun 1678) | 8 | 8 (1.000) | 8 (1.000) | **8 (1.000)** |
| 5704 (22 Jun 1678) | 48 | 44 (0.917) | 44 (0.917) | 44 (0.917) |
| 22 Aug 1677 (`malmo_16770822`) | 71 | 63 (0.887) | **71 (1.000)** | **71 (1.000)** |
| **All four letters** | **332** | **311 (0.937)** | **319 (0.961)** | **328 (0.988)** |

Both `319 of 332 (0.961)` (interlinear glosses only) and `328 of 332 (0.988)` (interlinear glosses plus clear copy `00010` of 5665) cross the 95% bar beside the strict key-alone count `311 of 332 (0.937)`. `state`, `outcome.class`, and `reading_review` are left untouched for the maintainers. No person has checked this recount.
