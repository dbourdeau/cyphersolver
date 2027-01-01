# Report of L. Spengler on closing the rivers Suriname and Commewijne (c. 1781)

Status: in progress; read in part. Read with the period key sheet of 1739, already in this repository (`targets/suriname1743`); this is not an independent
solution. 811 of the 919 cipher words that carry no gloss are sure (0.882), under the 95% bar. The open words are listed below.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Result.** Eight pages in cipher, bound among the papers of the Sociëteit van Suriname. The heading names "de heer L. Spengler, voerende het
lands fregat de Theetis". He sets out how to bar the two rivers to an enemy with floating cables:

- the two rivers measure 993 rods together, 200 of them too shallow for ships, so 793 rods have to be barred: 11 1/2 heavy cables of 70 rods,
  buoyed with spars and driftwood and lashed with hawsers, so that they float and the enemy cannot cut them;
- 24 heavy anchors, one for every half cable, for the flood, and 12 lighter ones for the ebb; flat hoop iron and chains between the lashings;
- a second barrier in the Suriname, over 410 rods, to break the way of the ships before they reach the main one, where the fortress, the redoubt and
  the line of ships can fire on them; none in the Commewijne, which heavy ships cannot enter because of its shallows;
- a list of anchors, cables, hawsers, lines and blocks for the barrier, for three brigantines, floating batteries, gunboats, pontoons and boats;
- beside the list, a note that some of the line should be white, not tarred, because it is stifled in the tar, and that it is tarred in the colony;
- last, what the second barrier would need if it is approved in Holland: 12 more heavy cables, as many anchors, and cables for the ebb anchors.

| part | cipher words | read | share |
|---|---|---|---|
| **without a gloss** (391R line 8 to 395L) | 919 | 811 | **0.882** |
| under the clerk's gloss (391R lines 1-7) | 37 | 34 | 0.919 |

Of the 108 open words, 59 are words where a sign with two values gives two Dutch words, and 49 are words the key gives misspelt, unfinished or not at all.
If a shape test settled all 59, the share would be 0.947, still just under the bar.

## Sources

Nationaal Archief, The Hague, archive 1.05.03 (Sociëteit van Suriname), inv. 375, scans 391 right to 395 left (item No. 549). The scans are open on the
archive's site and marked public domain; none are included here. We could read no date in the report; a clear petition that follows it (scan 395 right)
is of 9 November 1781. The clerk's gloss stands over lines 1-7 of 391R only.

## The key in this hand

`key_1739.tsv` is an unchanged copy of `targets/suriname1743/key_1739.tsv` (sha256 9490752ba5bea7a98263f3a9b5b6f195e1a41921b837c57d0d8cf2e2262a74fb), the key sheet
of 2 December 1739 (inv. 86, scan 3). This writer draws some of its signs alike:

- g and 9 (l, g), e and E (v, e), d and D (b, e), 6 and & (s, b): typed with one code, which carries both values;
- y and Y (m, n): typed as drawn, without or with dots, but both serve for both letters;
- a large round O is taken as o (r), as in `targets/suriname1743/key_1739_notes.md` 3;
- T (o) often lacks its bar; ^ (a) and a 4 (w) with a closed foot look alike, as do t (y) without its bar and l (n).

None of the nine signs for whole words (guns, powder, the forts) was met.

## Method and the count

1. `PREREG.md` was written and hashed before any sign was copied (sha256 aa0443e6...a18c).
2. The eight pages were copied from the scans line by line. **The copy was not blind.** The copyist, an AI agent, knew the key, had read the gloss, and followed the
   words while copying. `AMENDMENT.md` (sha256 ae11ab4f...882a), written before any script applied the key, says so. One agent did all the work; there was no second reader.
3. The writer runs his words together. The word division is ours, so the number of cipher words is ours too.
4. `key_test.py`: with the key of 1739, Dutch words of four letters or more cover 0.726 of the 4,504 unglossed signs; with 200 shuffled keys the best is 0.186 and the mean
   0.080. Rank 1 of 201: pass (the mark fixed beforehand was rank 1 and twice the best control). It shows that this is the key. It says nothing on the accuracy of
   the copy, since the copyist knew the key.
5. A word is counted only if the key gives it sign by sign and no other value of a two-valued sign gives another Dutch word. Frequency and sense do not decide.
   The rule was fixed beforehand; the list of word pairs it catches was drawn up by hand after the reading, so a pair may have been missed.
   Period spellings are kept as the key gives them (*iedem*, *leyne*, *tuigasie*).

The copy was frozen four times. The first freeze (sha256 9cc4843b...0931) had lost the sign `$` on 11 lines through a shell error; the second (714ed691...759c)
restored it. The third (e3e23788...1887) moved one word division (395L line 14). The fourth, published here (dedab530...bf83), writes the o-sign
always as the letter o and drops two stray dots. The key loader first skipped the sign `#`; that was corrected and the test run again. The test passed on
each version on which it was run (0.676 against 0.145 on the first).

## Who read it before

Andrew Beling (with AI agents) listed these scans in `targets/suriname1743/NOTES.md` (PR #4069) as cipher in the same archive, not tested. That is where we found
them, and the key file is his. K. de Leeuw printed the key in 1997 (Tijdschrift voor Zeegeschiedenis 16) and read with it the legends of maps of the colony's defences of
1781-82; we have not seen the article. J. Dinnissen and N. Kopal used the key at HistoCrypt 2024, and it is DECODE record 8049; we did not search DECODE for
this report. We found no reading of it beyond the clerk's seven lines, which does not show that there is none.

## Remaining gaps

- 1: 59 words where two Dutch words are possible - blocker: workable; a blind shape test by two sorters
- 2: 4 words that fit no word - blocker: workable; a second, blind copy of the lines
- 3: 45 words the key gives misspelt, unfinished or doubtful - blocker: workable; a second, blind copy of the lines

(1) **Two words possible: 59 words.** *duim/duin* 14, *maakt/naakt* 4, *met/net* 4, *duym/duyn* 4, *staagen/staalen* 4, *nog/mol* 3, *geen/leen* 3, *dog/dol* 2, *dus/des* 2, *maaken/naaken* 2, *lang/gang* 2, *ses/bes* 2, *by/sy* 2, *meer/neer*, *maar/naar*, *kunnende/kennende*, *dan/dam*, *kun/ken*, *een/ben*, *by/ey*, *het/hut*, *saamen/baanen*, *seeven/beeven*, *gevoegt/gevoelt*. The signs g/9, 6/&, y/Y, d/D and e/E are drawn alike here. A blind
shape test like the one in `targets/suriname1743/shape_test.md` (y/Y, passed there on another hand) might separate some of them; it needs two sorters who have
not read the text, and none was run. That is the most useful next step.

(2) **4 words that fit no word**: 391R line 19 *tbrse* or *terse*, 393R line 13 *deie*, 394L line 12 *tiersies*, 395L line 5 *styw*. Marked [...].

(3) **45 words the key gives misspelt, unfinished or doubtful.** The probable word is shown as [?word] and not counted. 4 of the 49 words in 2 and 3 have a sign
that could not be read. The others are the writer's slips or errors of the copy; a second reader would tell which.

| line | signs | key gives | reading |
|---|---|---|---|
| 391R L08 | `ZCHq3l` | `schpen` | [?schepen] |
| 391R L09 | `vfel6'3o` | `di{v/e}n{s/b}?er` | [?dienen] |
| 391R L11 | `O3veh` | `red{v/e}n` | [?roeden] |
| 391R L13 | `gadH37g` | `{l/g}e{b/e}hee{l/g}` | [?geheel] |
| 391R L15 | `$Tv` | `hod` | [?hout] |
| 391R L16 | `wfabre` | `diekt{v/e}` | [?dikte] |
| 391R L18 | `ZLebb^qq3` | `st{v/e}kkappe` | [?stukkappen] |
| 391R L19 | `Ldo63` | `t{b/e}r{s/b}e` | [...] |
| 392L L01 | `g6` | `{l/g}{s/b}` | [?96] |
| 392L L01 | `5tf` | `vyi` | [?vyf] |
| 392L L02 | `v?` | `d?` | [?de] |
| 392L L06 | `ym?r` | `{m/n}i?t` | [?niet] |
| 392L L07 | `C^db3c` | `ca{b/e}kel` | [?cabbel] |
| 392L L10 | `5{T/^}T?` | `v{o/a}o?` | [?voor] |
| 392L L16 | `7db` | `e{b/e}k` | [?ebb] |
| 392L L17 | `bT3YY7l` | `koe{n/m}{n/m}en` | [?kunnen] |
| 392R L06 | `vm3b48g6` | `diekwi{l/g}{s/b}` | [?dikwils] |
| 392R L08 | `bk3yy7h` | `koe{m/n}{m/n}en` | [?kunnen] |
| 392R L09 | `^*6` | `aa{s/b}` | [?als] |
| 392R L09 | `r3Z` | `tes` | [?des] |
| 392R L09 | `d37veo` | `{b/e}eed{v/e}r` | [?beeter] |
| 392R L15 | `^pZ` | `aas` | [?als] |
| 392R L16 | `TTydY` | `oo{m/n}{b/e}{n/m}` | [?koomen] |
| 392R L17 | `TSrkol3` | `optorne` | [?optornen] |
| 392R L18 | `5^^gc3` | `vaa{l/g}le` | [?vallen] |
| 393L L02 | `bT3lle` | `koenn{v/e}` | [?kunnen] |
| 393L L08 | `C*gC5cv3ox` | `ca{l/g}cvlderq` | [?calculder] |
| 393L L09 | `LfL` | `tit` | [?dit] |
| 393L L20 | `C*yYTlf33o7` | `ca{m/n}{n/m}onieere` | [?cannoniere] |
| 393L L20 | `Skll63Y` | `ponn{s/b}e{n/m}` | [?ponsen] |
| 393R L08 | `C^db3c` | `ca{b/e}kel` | [?cabbel] |
| 393R L09 | `S#l6` | `pon{s/b}` | [?ponds] |
| 393R L13 | `v3f3` | `deie` | [...] |
| 393R L15 | `vf6r7` | `di{s/b}te` | [?dikte] |
| 394L L05 | `5*^v6` | `vaad{s/b}` | [?vaadems] |
| 394L L08 | `vm6L#` | `di{s/b}to` | [?ditto] |
| 394L L08 | `8wvy` | `idd{m/n}` | [?idem] |
| 394L L11 | `5tWLfh` | `vyftin` | [?vyftien] |
| 394L L12 | `rf3oZm76` | `tiersie{s/b}` | [...] |
| 394R L08 | `wopw` | `drad` | [?draad] |
| 394R L11 | `5fo` | `vir` | [?vier] |
| 394R L13 | `rk5343` | `tovewe` | [?touwe] |
| 394R L13 | `5tQrmY` | `vyfti{n/m}` | [?vyftien] |
| 394R L17 | `vfrr^` | `ditta` | [?ditto] |
| 394R L18 | `f3wd8` | `ied{b/e}i` | [?idem] |
| 395L L05 | `6rt4` | `{s/b}tyw` | [...] |
| 395L L08 | `bg553` | `k{l/g}vve` | [?kluwe] |
| 395L B4 | `l*l` | `nan` | [?na] |
| 395L L11 | `5*po` | `vaar` | [?vaart] |

## Escalation

- [x] siblings: the five texts of `targets/suriname1743` in the same key used for the word list and for the rules on merged signs
- [ ] clear-pages: only this volume's scans around the report were looked at (the gloss on 391R, the petition on 395R); the archive was not searched for a clear copy
- [x] known-keys: the period key sheet of 1739 itself; it has a value for every sign copied
- [ ] print: De Leeuw 1997 and 2000 were not seen, and DECODE was not searched for this report
- [x] key-rebuild: n/a, the key is the period sheet; only the merged signs of this hand were added
- [ ] retry: a second, blind copy of the eight pages, then the shape test above

## Transcription doubts

No sign has been checked by a second reader. The checks below are the copyist's own, on enlarged strips of the scans, and he knew the key.

- every word of the table above and the 59 words of gap 1 - read: as typed in `spengler_transcription.txt`, all holes; checked: image, decode (no independent transcription)
- 392L line 1, *g6* - read: two cipher signs, a hole; it may be the figure 96 in clear, which fits (five lashings of about 20 fathoms); checked: image, decode (no independent transcription)
- 392L line 10, end - read: no number between *voor* and *ankers*, though the sense asks for one; checked: image, decode (no independent transcription)
- 391R line 19 - read: a word struck out by the writer, not copied; checked: image, decode (no independent transcription)

Signs lost in the gutter or unclear are written ?, and a sign between two shapes {x/y}. The merged signs are typed with one code, so the copy does not record which of
the two shapes a sign is closer to.

## Another text on the same list

`targets/suriname1743/NOTES.md` also lists inv. 337 scans 356-358 as not identified. It is a letter of Governor Jan Nepveu, 28 March 1769, in cipher, and the clerk's clear Dutch
stands above every cipher line on all four pages. It has a decipherment of its time, so we did not work on it. It deals with the defence of the fortress, the
magazines, the Marrons (*Wegloopers*) and the need for ships and officers.

## Files

- `spengler_transcription.txt` the cipher as copied; `spengler_decryption.txt` the unedited key output; `spengler_reading.md` the reading with its holes;
  `spengler_translation.md` the English translation; `spengler_words.tsv` every word with its signs, key output and status
- `key_1739.tsv` the key; `decode.py`, `count.py --check`, `key_test.py`; `replay.py`, `replay.tsv`, `replay.json` for `docs/_replay.py`
- `PREREG.md`, `AMENDMENT.md` the criteria and what changed

Work by Claude agents for Brice Dudout, 27 December 2026. No person has checked the transcription, the reading or the translation.
