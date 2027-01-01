# Göran Sperling (Malmö) to Charles XI, July 1678: Carl Bonde's 1676 number table shifted (Riksarkivet R0003391; catalogue 5517, 5518, 5519)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 5517, 5518, 5519.

Stockholm, Riksarkivet, *Kollegiers m.fl., landshövdingars, hovrätters och konsistoriers skrivelser till Kungl. Maj:t, Skåne,
Halland och Blekinge*, SE/RA/1134/12/1/9 (image series R0003391, public domain mark; manifest
`https://lbiiif.riksarkivet.se/arkis!R0003391/manifest`). Göran Sperling, commandant of Malmö, to Charles XI with the army.
Three letters with short numerical cipher passages, all bare (six more were added on 25 Dec 2026; see the last section):

30 December 2026: the letters of 8 and 10 July 1678 set to read by the rule of issue #4889 (words written over the cipher at the time count). 40 of 40 and 39 of 41. All nine letters: 203 of 208 (97.6%), 196 by the key alone. Catalogue 5518 (41 of 44) stays read in part.

| catalogue | date | images | cipher tokens (counted here) |
|---|---|---|---|
| 5519 | Malmö, 4 July 1678 | 00007R-00008L (copy headed "Copia Malmö 4 Julÿ 1678"; cipher on 8L) | 61 |
| 5517 | Malmö, 11 July 1678 | 00013R-00014L (cipher on 13R) | 93 |
| 5518 | Malmö, 13 July 1678 | 00015R-00016L (doublet; cipher on 16L) | 212 |

This is Sperling's **System 2B** in the contributor's numbering, between his three-block table of 1677-June 1678
(`targets/sperling1677`) and his alphabetical syllabary of Nov 1678-June 1679 (`targets/sperling1679`); each has its own
folder. Fabian von Fersen's 1677 dispatches (issue #1566) are filed separately. No images are published here.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1568, 9 Dec 2026**, with the Zenodo deposit
**10.5281/zenodo.25002800** (9 Dec 2026, CC BY 4.0), which covers all four Malmö systems. Files as downloaded on 9 Dec 2026
and checked against the deposit's SHA-256 list are in `contributor_kvant/` (his System 2B file `sys2b_sperling_jul1678.md`,
the four keys, the locked plan, his statistics). PDF and scripts not kept; his gist
(`Precatio/5a3e3352f1f1feaefb5dc04631b29544`) is not reachable from this review.

## What the contributor reports (his figures, not re-run)

- Key: numbers 6-179, one number a letter, in rows that run through the alphabet forwards and backwards; 58, 86, 113 st,
  157-165 å ä ö (three each), 170 ll, 171 mm, 172 nn, 174 rr, 175 and 179 ch. It is Carl Bonde's Paris table of 1674-1676 (his
  own reconstruction, Zenodo 10.5281/zenodo.24869545) with the numbers lowered by 13 (rows 1-3 and the first half of row 4), 12
  (the rest of row 4) and 11 (rows 5-6). The raw shifted Bonde table, with nothing taken from Malmö, beats 1,000 shuffles on
  all three letters (z +9.60, +12.43, +13.42); the glossed dispatches 00019L (17 July 1678) and 00020R (24 July 1678) of the
  same volume confirm the shifts.
- Final sv17 scores against 1,000 shuffles: 5519 z +14.72, 5517 z +18.95, 5518 z +23.45.
- His counts: 5519 10 of 10 words; 5517 15 of 15; 5518 43 of 45 (codes 189 and 207 before "2000 tunnor miöl" unread).
- Content: 5519, that the enemy say Bohus has surrendered from hunger, "contrarium hoppas och önskas"; 5517, that the enemy's
  parties watch the roads so that letters get through only with difficulty; 5518, why the 2,000 barrels of flour could not be
  milled (no wind, the King's letter not received), the harvest beginning in fourteen days, and the priests not to be trusted.

## Checked here (own code, `replay/replay_malmo.py`, output `replay/replay_malmo.out`)

- **Decode replayed.** Every cipher line of his transcription (366 tokens), decoded with his key, gives his decode line. Three
  tokens have no value: the codes 189 and 207 and the figure 2000.
- **The Bonde shift holds against an independent key.** Malcolm McBratney's Bonde key v3 in `targets/bonde1676/key.tsv` (built
  from the chancery's 1675 gloss in Bonde's own volume, R0003797, with no knowledge of Malmö) gives, under the contributor's
  shift, the same value as his Malmö table for **101 of 116** numbers both have. Of the 15 others, three are s / ss or t / st
  variants; the rest are places where one of the two keys is uncertain. So the July 1678 Malmö table is Bonde's table moved
  down by 11-13: a finding that does not rest on the Malmö letters themselves.
- **Recount by the read bar** (words of his coherent reading that stand for cipher; holes = his marks and unmarked departures
  from the decode):

| catalogue | cipher words | holes | read | his count |
|---|---|---|---|---|
| 5519 | 10 | 0 | 10 = 100% | 10 of 10 |
| 5517 | 15 | 1 (`upå`, the cipher has `t` for the u) | 14 = 93.3% | 15 of 15 |
| 5518 | 45 | 3 (`conser{+v}era`, codes 189, 207) | 42 = 93.3% | 43 of 45 |
| all | 70 | 4 | 66 = 94.3% | |

  Under the 95% bar by four words in a short corpus; the letters build coherent Swedish sentences.
- Not checked: his sv17 figures, his transcription against the images, the glossed leaves 00019L and 00020R (their
  transcriptions are not in the deposit), his Bonde reconstruction on Zenodo (only McBratney's key in this repository was used).

## Prior art

Catalogue vetting of 8 Dec 2026 (DECODE, Tomokiyo, Lasry, editions): no reading of these letters found; the contributor
reports the same. Bonde's key itself is in `targets/bonde1676` (read in part, contributed by Malcolm McBratney).

## What stays open

See Remaining gaps and the round 30 section below (9 Dec 2026), which supersedes the list that stood here.

## Round 30 (9 Dec 2026): his reading files and glossed-leaf transcriptions (PR #1610)

Files: `contributor_kvant/r29_2026-12-09/` (reading_5517.tsv, reading_5518.tsv, reading_5519.tsv, sperling2_glossed_A/B.tsv
for 00019L and 00020R, README_r29.md, SHA256SUMS).

- **Replay.** The groups of the three reading files are, in order, the groups of his transcription (61, 93 and 212). No
  word marked sure differs from the key's output.
- **5517, `upå`.** His new division reads 00013R line 3 as "aletädes flitigt på vägarne": 114 *t* closes *flitigt* and 72
  160 is *på*, as the key gives them. The departure counted in round 28 disappears; 5517 is 15 of 15.
- **Count, per letter.** 5519: 10 of 10. 5517: 15 of 15. 5518: 45 words, 42 sure, 3 holes ([189], [207],
  `conser{+v}era`): **93.3%**, under the bar, and 45 words is too long for the short-text floor. All: 67 of 70 (95.7%), but
  the bar applies to each letter, so 5518 is read in part and the target with it.
- The glossed-leaf transcriptions (00019L, 00020R) are now here; not used for a new check in this round.

The target stays **in progress**: 5518 is under the bar, and the image comparison and the other letters are not done.


## Round 31 (9 Dec 2026): images, siblings, texts

- **Images.** Every cipher line was compared with the full-size Riksarkivet images: 00008L (5519, five lines), 00013R
  (5517, five lines), 00016L (5518, nineteen lines). All 366 groups agree with his transcription group for group; the
  seven doubts of his two readers (below) read as he has them. The 130 of 5517 L02 is written over another figure, and
  the 13 at the end of 5518 L11 is retouched; both read as transcribed.
- **conser{+v}era.** On 00016L line 13 the seven groups 36 151 20 110 66 89 148 (c o n s e r a) are written plainly in one
  run, with no gap or blot: the writer left out three letters (v, e, r). The reading writes it `cons[erv]era`, where the
  replay aligns the wanting letters. It stays a hole.
- **Codes 189 and 207.** Neither is in Bonde's key (no codes 180-240 in `bonde1676/key.tsv`) nor on the glossed leaves
  00019L and 00020R (whose code values his file gives); neither occurs again in the three letters. Images 00014 and 00015
  carry clear postscripts, not cipher, and the volume thumbnails show no second copy of 5518 (marked doublet). They stay
  open: no gloss gives them.
- **The glossed leaves.** The key applied to his transcriptions of 00019L and 00020R (`replay/glossed_check.py`, output
  `replay/glossed_check.out`) follows the chancery's gloss line by line (*försöriaosmedal* under "försöria oss medh all",
  *landskronåochhel* / *singiorg* under "Landscrona och Helsingborg", *incommod* / *eraelerhlndra* under "incommodera eller
  hindra"), apart from scattered slips in his transcription of those leaves.
- **Texts.** `build_texts.py` writes key.tsv, transcription, decryption and reading files from his files; the replay
  (`docs/_replay.py sperling1678`) reproduces the readings with every difference marked (66 of 67 words exact, the
  other `cons[erv]era`). Statistical test (`docs/_validate.py`, sv-modern): -2.350 against -5.949 for random keys and
  -2.850 for keys refitted to shuffled cipher (best -2.807): pass.
- **Other letters.** Further Sperling dispatches of July-October 1678 in R0003391 in the same table, if any, are new
  leads, not gaps in these three letters.

Count (claims review, 9 Dec 2026): 2000 is written as a plain number among the cipher groups, with no key value, and is
not counted as a cipher word. 5519 10 of 10, 5517 15 of 15, 5518 41 of 44 (93.2%): 66 of 69 (95.7%). 5518 is
under the bar and too long for the short-text floor. Every remaining hole now has an outside blocker (two codes no gloss
gives, three letters the writer left out), so the target is **read in part** and written up.

## Round 32 (9 Dec 2026): his comment on codes 189 and 207 (issue #1568)

No new files. He re-examined 00016L lines 1-2 (189 and 207 written plainly before the figure 2000) and reports that neither
code occurs on the other Sperling leaves of July-August 1678 in R0003391 (00018L of 16 July, 00019L, 00020R, 00021L of
24 July) or in Bonde's table (R0003797). His suggestion that 189 and 207 are nulls rests on the sense ("mala i förråd
2000 tunnor miöl" is complete without them) and on Bonde's table having no codes in that band; an absent code is not a
null, so they stay unread, as he also concludes. The leaves 00018L and 00021L are his check, not repeated here.
Count and class unchanged: 5518 41 of 44, the target read in part.

## Image check (issue 2349, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) checked the five cipher lines of `00008L` (61 numbers, catalogue 5519) against Viktor Kvant's `key.tsv`. Reproduced here: the numbers of `transcription_5519.txt` equal his table on every line (61 numbers, including `147` at the seventh number of L5 and `159` at the sixth of L2), and `key.tsv` gives his key output, equal to `decryption_5519.txt`. The alternatives he mentions (`144` for `147`, `157` for `159`, `10` for `16`, `132` for `137`) are his shape readings of the scan; the transcription already carries his preferred values and the scan was not opened here. The other two letters (5517, 5518) were outside his check. No key or reading change.

His "human review" is his own check with AI tools, not a second independent reader.

## Remaining gaps

- Codes 189 and 207 before "2000 tunnor miöl" (5518) - blocker: open-codes; not in Bonde's key or on the glossed leaves 00019L and 00020R, and used nowhere else (also not on 00018L and 00021L, by the contributor's check of 9 Dec 2026)
- `cons[erv]era` (his `conser{+v}era`) in 5518 - blocker: illegible; legible but written wrong (00016L line 13: the seven groups give consera with no gap, three letters left out); no second copy

## Escalation

- [x] siblings: glossed dispatches 00019L and 00020R in the same volume (key applied here, round 31: gives the gloss); images 00014 and 00015 (clear postscripts); the volume thumbnails (no second copy of 5518); Sperling's other systems in `sperling1677` and `sperling1679`.
- [x] clear-pages: the clear Swedish around each passage is in his transcription; context only, it does not give codes 189 and 207.
- [x] known-keys: Bonde's table (`targets/bonde1676/key.tsv`) compared under the shift: 101 of 116 values agree; it has no codes 180-240.
- [x] print: catalogue vetting of 8 Dec 2026, nothing found.
- [x] key-rebuild: codes 189 and 207 sought in Bonde's key and the glossed leaves (round 31); no value found. Sense alone would be a guess (a quantity or a place before "2000 tunnor miöl").
- [x] retry: recounted on his marked reading files (round 30) and after the image comparison (round 31): 66 of 69, with 2000 not counted.

## Transcription doubts

From his file, settled between his two readers; all seven checked on the image here (round 31), each as he reads it:

- `147` vs `144` (5519, 00008L L05) - read: 147 (s in "önskas"); checked: image, decode, his two readers
- `130` vs `180` (5517, 00013R L02) - read: 130 (e in "fienden"); checked: image, decode, his two readers
- `10, 17` vs `60, 47` (5517, 00013R L03) - read: 10, 17 (e, l); checked: image, decode, his two readers
- `110` vs `120` (5517, 00013R L05) - read: 110 (s in "skilige"); checked: image, decode, his two readers
- `47` vs `44` (5518, 00016L L02) - read: 47 (m in "miöl"); checked: image, decode, his two readers
- `37` vs `97` (5518, 00016L L13) - read: 37 (d in "kunde"); checked: image, decode, his two readers
- `137` vs `134` (5518, 00016L L17) - read: 137 (a in "ostadige"); checked: image, decode, his two readers

## Credits

Viktor Kvant (Precatio), with AI agents (Google Gemini, his own Python scripts): transcription, the key and its match with
Bonde's table, the decode, readings and translations. Malcolm McBratney's Bonde key (`bonde1676`) is the independent check of
the shift.

## 25 Dec 2026: six more letters, 8 July to 21 August 1678 (R0003391)

Images saved by hand from the Riksarkivet site by Andrew Beling; none is filed here. Work by AI agents (Claude Opus) for Andrew
Beling (ajbeling). Two transcriptions were made without sight of each other or of any decode; differences were settled by the shape
of the figures, and the settled text and the key were hashed before the key was applied. Another agent then divided and counted the
words again from the numbers, the key and the images, without seeing our count; we took over its word division. No person has checked
the numbers.

| letter | leaves read | groups | cipher words | key alone | + chancery's words | other copy |
|---|---|---|---|---|---|---|
| 8 July 1678 | R0003391 00009R-00010L, "Doublet" | 174 | 40 | 37 | 40 | 00011R-00012L, no words above; the same numbers, with the same two slips |
| 10 July 1678 | R0003391 00010R-00011L | 217 | 41 | 35 | 40 | 00012R-00013L (doublet), no words above; same numbers but one, 85 for 86 in the word att |
| 17 July 1678 | R0003391 00019L | 72 | 16 | 16 | 16 | 00019R-00020L (doublet), no words above; same numbers |
| 12 August 1678 | R0003391 00031R-00032L, no words above | 118 | 23 | 23 | 23 | 00030R-00031L, with the chancery's words above; five slips there are right here |
| 14 August 1678 | R0003391 00032R-00033L, cipher on 00032R | 54 | 10 | 10 | 10 | none seen; the chancery's words above |
| 21 August 1678 | R0003391 00042R-00043L, cipher on 00043L | 58 | 9 | 9 | 9 | none seen; the chancery's words above |

- **Who read them before:** the chancery, in 1678. Viktor Kvant's agents transcribed the glossed 00019L of 17 July
  (`contributor_kvant/r29_2026-12-09/`), used here to check the key but not filed as a letter. For the others we know of no
  transcription.
- **8 July:** both copies have the same two slips, 8 (*f*) for 6 (*h*) in *hindra* and 44 (*p*) for an *o* in *boskap*. On 00009R the
  chancery wrote the passage out in the left margin: "at hindra oss i wårt höslagh och lura på wår boskap". So both words are read.
- **10 July and its correction:** the chancery could not read 156 130 122 107 71 164 146 189 177 and noted "NB är orätt satt i Chiffror".
  On 17 July Sperling answers in clear (00019R): "i stellet för 122 skulle wara 126 och för 71. 61", and in one place 6 is not
  the letter but the number six. With that the key gives *een präs*, then 189 and 177, which it does not have: *een präst*, "a
  priest", by the sense only, and counted as open. The figures 6 and 3 ("6 månader", "3 månader") are followed by a colon.
- **189** stands here after *präs* and before 177. In catalogue 5518 it stands before 207 and "2000 tunnor miöl". Not settled.
- **12 August:** the copy 00030R has 18 for 28, 57 for 51 and 157 for 151; 00031L leaves out an 85 and has 155 for the last 105. The
  bare copy is right in each place. The chancery's words confirm *Sven Erlandsson*.
- **14 August:** the cipher is on the first page only, and is read in full. The end (00033L) is in clear and is not copied here.
- **The doublet of 10 July** (00012R-00013L) has the slips of *utgå* and *och* too, so they were in Sperling's draft. In *att* it has the
  right 85 where 00011L has 86.
- **An address leaf** (00042L) shows under the paper edge a scrap of another cipher letter in this key: 21 61 11(7?) / 116 136 131, with
  "ingen" written between the lines. Not enough to place it.

## 26 Dec 2026: two key values corrected (issue #4268)

JeetuSK0808 (Team CIARA, with AI agents) typed the 302 numbers of 17 July and 12, 14 and 21 August blind and confirmed all our numbers there. Comparing the key
with the chancery's words and with Bonde's table, they found two wrong values. We looked at each place on the images and agree:

| code | was | now | places | why |
|---|---|---|---|---|
| 27 | t | **st** | 8 July, 00010L L08 (175 139 150 **27** 15 14 154 58 34 37); 5517, 00013R L03 (90 18 156 **27** 158 67 10 87) | the chancery wrote *Christianstadh*; Bonde's 40 is st; 5517 now gives *alestädes*, "everywhere", for *aletädes* |
| 121 | c | **p** | 10 July, 00011L L08 (135 46 34 **121** 140) | the chancery wrote *knapt*; Bonde's 132 is p |

- The figures are plain at all three places. Neither number stands anywhere else in the nine texts.
- By the key alone 8 July is now 37 of 40 words and 10 July 35 of 41; the six letters 130 of 139; all nine texts 196 of 208 (0.942). No state changes.
- Both values rest on words that the chancery wrote over these letters, so they are glossed values, not a test of the key.
- In `contributor_kvant/` and `replay/` Viktor Kvant's own files keep his values.
- Also corrected after the issue: the slip in *boskap* is the number 44, not 13, and the chancery's words stand over the letters of 14 and 21 August too.

## 30 Dec 2026: 8 and 10 July 1678 counted with the chancery's words

The rule given in PR #4889 (29 Dec 2026): a cipher word counts as read when it is written over the cipher or stands in a clear copy of the same
message. The chancery wrote its decipherment on both letters (section of 25 Dec 2026). The count by the key alone stays beside the new one.

| letter | key alone | + chancery's words on this letter | read now | open |
|---|---|---|---|---|
| 8 July 1678 | 37 of 40 (0.925) | 3: *hindra, boskap, fotfolcket* | **40 of 40** | none |
| 10 July 1678 | 35 of 41 (0.854) | 4: *utgå, sådane, och, att* | **39 of 41** (0.951) | *een*, *präst* |

- *een* (10 July) is not counted. The chancery could not read the passage, and the word rests on the writer's correction in his letter of 17 July, which is
  another message. *präst* rests on the sense only.
- `clear_words_2026-12-30.tsv` lists the nine words with their leaf, line and numbers and with what the key gives there; `recount_2026-12-30.py` checks the list
  against the transcriptions and the readings and prints the counts.
- The key, the transcriptions and the readings are unchanged. The words are those that Andrew Beling's agents reported from the leaves (PR #3984). We opened no
  image for this recount, and no person has checked the glosses.
- Catalogue 5518 stays at 41 of 44: it has no words above and no second copy.
- By the key alone the folder is 196 of 208 (0.942). With the seven words it is 203 of 208 (0.976), which is now its `fraction_read`.
