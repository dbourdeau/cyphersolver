# Göran Sperling (Malmö) to Charles XI, August 1677 - June 1678: a homophonic number table in three blocks (Riksarkivet R0003390; catalogue 5665, 5666, 5704)

Status: in progress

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

See Remaining gaps and the round 30 section below (10 Dec 2026), which supersedes the list that stood here.

## Round 30 (10 Dec 2026): his reading files and glossed-leaf transcriptions (PR #1610)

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


## Remaining gaps

- Ten words with the writer's slips (seven in 5665, three in 5704) and `yp{+p}as` (5665, written `ypfas`) - blocker: illegible
- Codes 195 and 198 (5665, read [?Landskrona], [?Christianstad] from context) and the null 14 read as [?datum] - blocker: open-codes
- Transcription of 5665 and 5666 not compared with the images here - blocker: not-attempted
- Other Sperling letters of 1677-1678 in R0003390 in the same table - blocker: not-attempted
- The key not rebuilt here from the glossed leaves 00028R and 00354L (his transcriptions now filed) - blocker: not-attempted

## Escalation

- [x] siblings: the glossed dispatches 00028R and 00354L of the same volume are the key source; Sperling's later systems are in `sperling1678` and `sperling1679`.
- [x] clear-pages: the clear Swedish around each cipher passage is in his transcription; it gives context only.
- [x] known-keys: the contributor's System 2B (Bonde's table shifted) is a different key, used from July 1678.
- [x] print: catalogue vetting of 8 Dec 2026, nothing found.
- [n/a] key-rebuild: the table is complete for the letters here (every letter number has a value); what stays open are slips and two codes.
- [ ] retry: once marked reading files arrive, recount; look at 5665 on the image.

## Transcription doubts

- `75` vs `45` (5665, 00007L L02) - read: 75 (r in "patrioter"); checked: decode, his two readers (B confirmed); not checked on the image here
- `45` vs `40` (5665, 00006R L01) - read: 45 (a in "snaphanarne"); checked: decode, his two readers; not checked on the image here
- `89` vs `84` (5665, 00006R margin L02) - read: 89 (e in "sendes"); checked: decode, his two readers; not checked on the image here
- `97` (5704, 00361R L01) - read: 97 (f, a slip for d in "des"); checked: image, decode; 97 on the image, so the slip is the writer's and the word is a hole
- `78` (5704, 00361R L08, second of two) - read: struck through; checked: image, decode; the writer cancelled it, "giöra" lacks its r

## Credits

Viktor Kvant (Precatio), with AI agents (Google Gemini, his own Python scripts): transcription of the three letters, the key
from the volume's glossed dispatches, the decode, readings and translations. The Swedish chancery's interlinear decipherments
of other Sperling dispatches in the volume are the plaintext the key rests on.
