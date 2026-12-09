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
| 5704 | Malmö, 22 June 1678 | 00361R (doublet) | 135 |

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

## Remaining gaps

- Five words written with another figure, checked on the image (5665 `nåde{+l}igen` 97, `yp{+p}as` 105, `säkerhete{+n}` 51; 5704 `{+d}es` 97, `{+f}iendens` 94) and `giö{+r}a` (5704, the second 78 struck through, no r) - blocker: illegible; legible but written wrong; no second copy
- Five words on altered or doubtful figures in 5665 (`Ho{+l}sten` 97 overwritten, `snapha{+n}arne` 88 overwritten, `{+h}wilke` 92 overwritten, `forde{+r}liga{+s}t` 100 blotted, `samman{+k}omsten` 38 or 30) - blocker: illegible; the figure under the alteration cannot be told on the scan
- Codes 195 and 198 (5665, read [?Landskrona], [?Christianstad] from context) and the 14 read as [?datum] - blocker: open-codes; not in the glossed leaves 00028R and 00354L

## Escalation

- [x] siblings: the glossed dispatches 00028R and 00354L of the same volume are the key source; volume thumbnails fetched (round 31), no second copy of 5665 or 5704 found; Sperling's later systems are in `sperling1678` and `sperling1679`.
- [x] clear-pages: the clear Swedish around each cipher passage is in his transcription; it gives context only.
- [x] known-keys: the contributor's System 2B (Bonde's table shifted) is a different key, used from July 1678.
- [x] print: catalogue vetting of 8 Dec 2026, nothing found.
- [x] key-rebuild: the key applied to the glossed leaves gives their gloss (round 31); every letter number has a value; 195 and 198 occur in no gloss.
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
