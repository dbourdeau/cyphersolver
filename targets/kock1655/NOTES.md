# Johan Kock (Danzig) to Karl X Gustav, May-September 1655: number-cipher passages in three Swedish letters (catalogue 6181, 6182, 6183)

Status: read in part (51 of 59 cipher words, 0.864; key recovered based on adjacent plaintext); written up 9 Dec 2026
(docs/kock1655.html; claims review owed)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Stockholm, Riksarkivet, *Diplomatica Polonica, Kommissarien Johan Kock, Brev till Kungl. Maj:t*, SE/RA/2115/II/3/249
(image series R0003208, Public Domain Mark). Viewer https://sok.riksarkivet.se/bildvisning/R0003208_00297. Clear Swedish
letters of the Swedish commissioner in Danzig with short runs of dot-separated numbers; no gloss on these three:

| catalogue | date | images | groups (measured) | cipher words | read |
|---|---|---|---|---|---|
| 6182 | Danzig, 19 May 1655 | 200R-201L | 38 | 3 | 3 |
| 6183 | Danzig, 8 Sep 1655 | 289L | 47 | 6 | 5 |
| 6181 | Danzig, 22 Sep 1655 | 297L-298R | 424 | 50 | 45 |

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1588, 9 Dec 2026**, with a Zenodo deposit
10.5281/zenodo.25007606 (CC BY 4.0; downloaded 9 Dec 2026, SHA256SUMS checked for the files copied; PDF report not
copied). His gist could not be reached from here. Files in `contributor_kvant/`.

## The system (his table, `key.tsv`)

- Letters 4-109 in three rows of one alphabet order, the second row 37 above the first and the third 28 above the second
  (f 4/41/78, m 5/42/79, s 6/43/80, e 8/45/82 ...), with extra homophones 106 a, 107 e, 108 i, 109 ö, 27 i; å ä ö have
  their own groups.
- **Nulls**: 1, 2, 3 and every group of 110 and above (110-690, 1096, 1299, 2092). His evidence: none of them carries a gloss
  on the six glossed leaves. They stand in pairs and threes round the cipher words (2 190 *poloni* 2092).
- Rebuilt by him from the glosses on 292L, 299R, 300L, 300R and tested frozen on 301L+301R (his figures: coverage 93.5%,
  SM 0.913).
- **A closely matching letter table to cantersten1648.** Compared here with the Cantersten 1648 table
  (`targets/cantersten1648/contributor_kvant/nyckel_1648.tsv`): the two files share 77 letter groups and 71 agree; the 6 that differ are 19, 66 and 94 (w/v), 33 (u/v), 27 (i/j) and 48 (y here, s there); 14 (q) and 109 (ö) are not in nyckel_1648.tsv. Cantersten's groups above 115 are words; here the large groups are nulls. A
  sibling target, not the same key: the two pages should link each other.

## Checked here (round 29, 9 Dec 2026)

- **Replay on the glosses.** `key.tsv` on his 30 glossed spans gives 26 glosses exactly and the other 4 up to ö/ü
  (*churförsten* for *churfürsten*). The glossed spans are where the table comes from, so this checks consistency, not
  independence; the held-out leaf figure is his.
- **Replay on the letters.** `decryption_*.txt` are the table on his transcription, unedited; they give his readings.
- **Image check**: image 297 (IIIF, overview size): the runs on 297L (173.410.16.31.70.10 / 4.40.47.80.102.8.73.130.116.271
  ...) and the top of 297R (10.102.70.6.8.73.86 ...) agree with the transcription. The 10 before *tusend man* is written
  as a numeral, as he says. 200R-201L, 289L and 298 were not compared.
- **Recount** by the read bar (probable, corrected and unread are holes): 6182 3 of 3; 6183 5 of 6 (*kruta*, read
  [?kruth]); 6181 43 of 50 (defen[s]ion, *härmstet*, *mie(b)* and the unread group after it in 297R L09, *hee* in 298L
  L14, *Churfürste[?n]* 297L L02, *[?t]ill* 297L L05); together 51 of 59, 0.864. His count was 56 of 60 with the probable words and the supplied s counted as read and
  the numeral 10 as a word.
- **Statistical test** (`docs/_validate.py`, sv-modern, nulls fixed): reading -3.374 per letter, random keys -6.425
  (z 9.0), a key fitted to shuffled text -3.324: underdetermined. With 124 types (most of them nulls) a letter model cannot
  separate the table from a fitted one. The evidence is the gloss-built table and the cipher words: names that fit their
  clear sentences (*Gyldenstiernii* after *ex dictamine*, *Pillau och Memel*, *rådhman ifrån Elbingen*, *Thorns
  parlamenterande*).

## Write-up check (9 Dec 2026)

- The doubtful groups were looked at on the full-size Riksarkivet images (R0003208_00297, 00298, 00289; about 5400 px).
  The blots and bleed-through over 297R L03, L06 and L09 and 298L L14 are as recorded; 297R L04 ends with 73 (n) at the
  edge, with no group for the s of *defen[s]ion*.
- 289L L05, the last group of *kruta*: the first figure has a hooked top and a straight descender with no lower bowl, the
  writer's 7 as in 73 on 297L, so 71 (a) as transcribed; the slip stands. Nothing changes in the reading or the count.

Outcome: **key recovered based on adjacent plaintext** (glosses on other letters of the same volume), class read in part
(0.864); 6182 read in full.

## Prior art

None known for these letters; the catalogue entries were vetted as open. The letter table is the one he rebuilt for
Cantersten 1648 (issue #1375, Zenodo 10.5281/zenodo.24899808); his claim that it also matches a Gustaf Lilliecrona key of
1657 is his and is not checked here (no such target in the repository).

## Remaining gaps

- 6181: *härmstet* (297R L06), *mie(b)* and the unread group 1?5 (297R L09), *hee* (298L L14) - blocker: illegible;
  bleed-through from the facing page, figures uncertain on the scan
- 6181 defen[s]ion (297R L04-05) and 6183 *kruta* for kruth (289L L05) - blocker: illegible; a missing s at the page edge
  and a writer's slip, read as written and counted as holes

- 6181 *Churfürste[?n]* (297L L02) and *[?t]ill* (297L L05) - blocker: illegible; the figures read 23 and 162 on the image where the transcription has 73 and 102; a person should look at both

## Escalation

- [x] siblings: the six glossed leaves of the volume are the key source; cantersten1648 compared (same letter table).
- [n/a] clear-pages: the letters are clear apart from the runs; no decipherment of these three found.
- [x] known-keys: Cantersten 1648 table applied by him zero-shot (z +9.63, +6.62, +19.74, his figures) and compared here.
- [x] print: one web search (9 Dec 2026: Johan Kock, Danzig, 1655, cipher, edition): no edition or decipherment found; printed Swedish and Polish series not searched by hand.
- [x] key-rebuild: every non-null group has a value.
- [x] retry: the bleed-through groups re-read by his readers at 2.5x; open.

## Transcription doubts

- 297R L06 107 in *härmstet* - read: 107 (e); checked: image, decode, his crops; at full size the group after 6 is smeared by bleed-through from 298L and cannot be confirmed; counted as a hole.
- 297R L09 last groups 20? 398 1?5 - read: as given; checked: image, decode, his crops; at full size the group after 107 is blotted and the one after 398 smudged; the 1?5 group unread, counted as a hole.
- 298L L14 31 82 8 (*hee*) - read: as given; checked: image, decode, his crops; at full size the second group is under a blot of bleed-through; counted as a hole.
- 297R L03 101 in *sin* - read: 101 (n); checked: image, decode, his crops; at full size the group after 17 is largely covered by a blot from 298L and was not confirmed here; his two readers read 101 on enlarged crops; kept as read on their record.
- 297R L04-05 *defen|ion* - read: no s; checked: image, decode, his crops; at full size L04 ends with 73 (n) at the edge and L05 begins 64 (i), no group between; counted as a hole.
- 289L L05 71 in *kruta* - read: 71 (a); checked: image, decode, his crops; at full size the first figure is the writer's hooked 7 (as in 73 on 297L), not a 3; his reading kruth; a writer's slip, counted as a hole.
- 297L L02 group 7 (73 in *Churfürsten*) - read: 73 (n) as transcribed; checked: image, decode (full-size image, three AI readers, 12 Dec 2026, issue #1948): looks like 23 (flat top, diagonal, foot, as the 2 of 271), which has no value; the n is then supplied by the sense; counted as a hole
- 297L L05 group 1 (102 in *till sigh*) - read: 102 (t) as transcribed; checked: image, decode (full-size image, same readers): looks like 162 (closed bowl with a rising stem; this hand's 0 is small and round), a null by the rule, which leaves *ill sigh*; counted as a hole
- 297L L04 sign after 179 - read: 611 (null) as transcribed; checked: image, decode (full-size image, AI readers, issue #1948): they take it for letters ("bu."); null either way, no change to the decryption
