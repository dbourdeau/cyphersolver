# Johan Kock (Danzig) to Karl X Gustav, May-September 1655: number-cipher passages in three Swedish letters (catalogue 6181, 6182, 6183)

Status: in progress (finished as read in part, 53 of 59 cipher words; the write-up is owed: page, ledgers and claims
review were not done in round 29)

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
- **Same letter table as cantersten1648.** Compared here with his Cantersten 1648 table
  (`targets/cantersten1648/contributor_kvant/nyckel_1648.tsv`): 71 of 79 shared groups agree; the others are w/v (19, 33,
  66, 94), i/j (27) and 48 (y here, s there). Cantersten's groups above 115 are words; here the large groups are nulls. A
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
  [?kruth]); 6181 45 of 50 (defen[s]ion, *härmstet*, *mie(b)* and the unread group after it in 297R L09, *hee* in 298L
  L14); together 53 of 59, 0.898. His count was 56 of 60 with the probable words and the supplied s counted as read and
  the numeral 10 as a word.
- **Statistical test** (`docs/_validate.py`, sv-modern, nulls fixed): reading -3.374 per letter, random keys -6.425
  (z 9.0), a key fitted to shuffled text -3.324: underdetermined. With 124 types (most of them nulls) a letter model cannot
  separate the table from a fitted one. The evidence is the gloss-built table and the cipher words: names that fit their
  clear sentences (*Gyldenstiernii* after *ex dictamine*, *Pillau och Memel*, *rådhman ifrån Elbingen*, *Thorns
  parlamenterande*).

Outcome: **key recovered based on adjacent plaintext** (glosses on other letters of the same volume), class read in part
(0.898); 6182 read in full.

## Prior art

None known for these letters; the catalogue entries were vetted as open. The letter table is the one he rebuilt for
Cantersten 1648 (issue #1375, Zenodo 10.5281/zenodo.24899808); his claim that it also matches a Gustaf Lilliecrona key of
1657 is his and is not checked here (no such target in the repository).

## Remaining gaps

- 6181: *härmstet* (297R L06), *mie(b)* and the unread group 1?5 (297R L09), *hee* (298L L14) - blocker: illegible;
  bleed-through from the facing page, figures uncertain on the scan
- 6181 defen[s]ion (297R L04-05) and 6183 *kruta* for kruth (289L L05) - blocker: illegible; a missing s at the page edge
  and a writer's slip, read as written and counted as holes

## Escalation

- [x] siblings: the six glossed leaves of the volume are the key source; cantersten1648 compared (same letter table).
- [n/a] clear-pages: the letters are clear apart from the runs; no decipherment of these three found.
- [x] known-keys: Cantersten 1648 table applied by him zero-shot (z +9.63, +6.62, +19.74, his figures) and compared here.
- [x] print: one web search (9 Dec 2026: Johan Kock, Danzig, 1655, cipher, edition): no edition or decipherment found; printed Swedish and Polish series not searched by hand.
- [x] key-rebuild: every non-null group has a value.
- [x] retry: the bleed-through groups re-read by his readers at 2.5x; open.

## Transcription doubts

- 297R L06 107 in *härmstet* - read: 107 (e); checked: his crops, decode; bleed-through from 298L; his record, not re-checked here.
- 297R L09 last groups 20? 398 1?5 - read: as given; checked: his crops; bleed-through; the 1?5 group unread, counted as a hole.
- 298L L14 31 82 8 (*hee*) - read: as given; checked: his crops, decode; bleed-through; counted as a hole.
- 297R L03 101 in *sin* - read: 101 (n); checked: image 297 (round 29, overview), his crops; under a blot from 298L.
- 297R L04-05 *defen|ion* - read: no s; checked: his crops; the s may be lost at the right edge of 297R; counted as a hole.
- 289L L05 71 in *kruta* - read: 71 (a); checked: his crops, decode; his reading kruth; a writer's slip or a misread 31, counted as a hole.
