# jefferson1787 — Jefferson's Code No. 11 (the Barclay–Lamb code), 1786-1791

Status: read in part (16 Nov 2026, recounted over cipher words: about 0.96 of the words of the readings; 8 of 17 documents with words at or above 95%; 5 moved from read to read in part; 3 Dec 2026: the 28 Sep 1787 postscript added from print, about 0.95, 8 of 18)

Catalogue no. 483 (Founders Online sweep, `research/founders_emlo/`). Worked 26 Oct 2026 from the solve-page brief.

## What it is

Code No. 11 in the numbering of *The Papers of Thomas Jefferson* (Boyd et al., Princeton 1950–) is the code Jefferson
and John Adams gave Thomas Barclay and John Lamb for the Barbary missions of 1785. Barclay used it from Madrid (1786)
and from France (1787); William Carmichael at Madrid had a faulty copy (left by Barclay via David Franks), then a
checked copy from Jefferson (1 Feb 1788), and used it to 1789; Jefferson used it with Carmichael to 1791 and once, by
mistake, with Adams (28 Sep 1787); William Short used it in despatches to Jay (Oct 1789). No key sheet survives. The
Jefferson Papers editors decoded every passage from a partial reconstruction and printed their guesses in brackets.

The system: a two-part numerical code of about 1,750 groups (numbers 1-1750 not in alphabetical order), each a word,
syllable, single letter or punctuation mark, groups separated by dots. Homophones exist: full stop 1013 and 1235,
"is" 1363 and 1306, "the" 1196 and 1190, "their" 1365 and 1565, "minister" 396 and 896.

## Sources and files

- `founders_passages.md`: the printed text of every coded passage (Founders Online), with the editors' notes on numbers.
- `images_manifest.tsv`: Library of Congress, Thomas Jefferson Papers series 1, master images on tile.loc.gov (images
  are not committed). LoC item pages sit behind a bot check; frames were found by item JSON (early in the session) or
  by probing tile.loc.gov thumbnails.
- `transcription/*.tsv`: every code group, letter by letter, with TJ's interlinear decoding (RCs), the clear-text
  sheet (TJ's letters) or the decoding in the State Department copy (Short), and notes on doubtful digits. 18 letters.
- `attested_key.py` → `key.tsv`: 348 values attested outside the editors' reconstruction (T = TJ's interlinear over
  that group, S = a clear-text sheet where the word sits on one group, P = a pair printed in the notes).
- `make_reading.py` → `reading.tsv` (each group's reading and grade) and `validation.tsv`.
- `make_passages.py`, `segment.py`: a segmentation solver tried and not trusted (see WORKLOG).

| Letter | LoC frames | Groups | Plaintext from |
|---|---|---|---|
| Barclay → Commissioners, Madrid 10 Apr 1786 | 005_0494-0497 | 153 | TJ interlinear |
| Barclay → TJ, undated [ca. 3 Jul 1787], two coded footnotes | 007_0476-0481 (filed under 12 Jun 1787) | 7 | — |
| TJ → Barclay, 4 Jul 1787 (PrC) | 007_0605-0606 | 17 | editors only |
| TJ → Carmichael, 25 Sep 1787 (PrC + clear sheet) | 008_0145-0149 | 219 | TJ clear sheet |
| TJ → Adams, 28 Sep 1787 (PrC) | 008_0161-0163 | 33 (from print) | illegible in PrC; groups from Ford 1904 (3 Dec 2026) |
| TJ → Carmichael, 15 Dec 1787 (test line) | 008_0689; plaintext 007_0489 | 40 | 14 Jun 1787 PrC |
| Carmichael → TJ, 8 May, 29 May, 5 Jun, 24 Jul 1788 | 009_0339-0342, 0469-0472, 0516-0517, 0892-0895 | 509 | TJ interlinear |
| TJ → Carmichael, 3 Jun 1788 (PrC + list) | 009_0503-0511 | 74 | TJ list |
| TJ → Carmichael, 25 Dec 1788 (PrC) | 010_0626-0630 | 32 | editors only |
| Carmichael → TJ, 26 Jan 1789 | 010_0877-0885 | 182 | TJ interlinear |
| TJ → Carmichael, 9 Aug 1789 (PrC) | 011_0780-0783 | 27 | editors only |
| Short → Jay, Paris, 9 Oct, 25 Oct, 28 Oct 1789 (Nos. 2, 5, 6) | NARA M34 roll 2, frames 0010-0012, 0017, 0020 | 120 | decoding in the copy (Nos. 2, 6); editors (No. 5) |
| TJ → Carmichael, 11 Apr 1791 (PrC + "decyphered" sheet) | 014_0279-0285 | 544 | clear sheet |

## Key

Rebuilt from the plaintext next to the ciphertext: Jefferson's interlinear decodings of Barclay's and Carmichael's
letters, the clear-text sheets that go with his own (25 Sep 1787, 3 Jun 1788, 11 Apr 1791) and the decoding written
in the State Department copies of Short's despatches. 348 values attested
(`key.tsv`). The editors' reconstruction was built the same way ("made up from various passages in the
correspondence"), but they printed no table; `key.tsv` is the first published table of Code No. 11 values. It is
partial: a code of ~1,750 groups, of which the 18 letters use about 800 distinct numbers.

## Reading

All coded passages already carry a reading in *The Papers of Thomas Jefferson* (prior solution, used here for
alignment). Measured over the transcribed groups (`make_reading.py`): **1,868 of 1,917 counted groups carry a
reading (97.4%)**; grades H 1,519 (a contemporary decoding or clear sheet), C 153 (value attested in another letter),
M 216 (editors' reading not checked by another occurrence), I 16 (conjecture). 37 groups excluded: TJ quoting Carmichael's
numbers back to him (3 Jun 1788) and groups struck out by the writers.

### The conjectured passages, checked against the key

1. **TJ → Barclay, 4 Jul 1787** (the target of the brief). Groups: `M. 1420. 1336. 459. 1089.` (de Rayneval),
   `M. 1420. 374. 1139. 1128.` (de Montmorin, twice), `of the 495.` (editors: [sea]), `223. him.` ([trouble]),
   `1336. 459. 1089.` ([Rayneval]).
   - 1420 = de: confirmed independently: the 15 Dec 1787 test line opens 1420.1250.1194.1307 = De-ar Si-r.
   - [Rayneval] 1336.459.1089: 1336 and 459 occur nowhere else. 1089 ends Carmichael's "imperi-al" (TJ's decoding,
     29 May 1788) but stands for "la" in "la-t-ter" twice in 1791. A name in three groups ending -al/-la after "M. de",
     in the conference on Barclay's case, fits Rayneval (Montmorin's premier commis); grade I, not verified.
   - [sea] 495: **not supported.** 495 is "larg-" in Barclay's 10 Apr 1786 letter ("a 495.1243 sum", TJ wrote
     "larger" over it; 1243 = -er; digits checked at 4x). "Sea" is 1164 in TJ's decoding of L'Oiseau (Carmichael
     29 May 1788). "Opposition from another quarter of the larg[e]" does not read; the word is open (an encoding slip by
     TJ, or a value the 1786 decoding hides). The opposition, from TJ's letter to Jay of 21 Jun 1787, came from the
     ministry of justice side (Lamoignon, garde des sceaux), not from England.
   - [trouble] 223: occurs nowhere else; grade I.
2. **Barclay's footnotes, ca. 3 Jul 1787** (007_0478 and 0479, at the foot of the pages): `* 1196. 1084?. 758. 861.
   1307. 626` and `† 265`. † 265 = Congress, confirmed (TJ wrote "Congress" over 265 in Carmichael 26 Jan 1789; the
   "?65 = Congress" of Barclay 1786). * has six groups, not the five the editors' "The Pro[cu]re[ur]" implies: 1196 = the,
   861 = e, 1307 = r (TJ's decodings), so "The [1084][758] e r [626]", most likely "The Pro-cur-e-r [General]", the
   Procureur général Dudon. 1084, 758, 626 occur nowhere else.
3. **TJ → Adams, 28 Sep 1787**: the LoC press copy is blotted past reading (about 30 groups). The editors decoded the
   RC at MHi (Adams Papers), not seen here. Since 3 Dec 2026 the 33 groups are transcribed from print (Ford 1904; section
   "Outside check of the printed postscript", below).
4. **TJ → Carmichael, 25 Dec 1788**: "our Kentuck[ians]" = 457.980.913.537.814; 537 = u (TJ's decoding, "U-lloa"),
   so the editors' [ians] on 537.814 is a wrong split: Ke-nt-u-[814], with 814 unattested (ck, cky or ckians).
   "It mer[its] your in[vestig]ation": 904, 1581, 1438 unattested; 254 = -ation/-ed (1791 "demand-ed").
   10 Dec 2026 (#1760): Ke[nt]u[ck]ey across 814.478 (478 = ey from Hum-ph-r-ey-s), re-cal-[led], it-[mer]-it-s; see
   the section of that date below.
5. **TJ → Carmichael, 9 Aug 1789**: line 2 re-read: `1579. 1017. 1363. 1111. 1497. 1271. 402. 1169. 1107. 1363.
   1128. 1088. 31.` 1107 = t fits both "t-alk" and "Braban-t", so [tal]k is t + alk (9?? hidden by a paper flaw). 1111 =
   this (the first transcription had 1001). "their" is written 1569, which is "you" in Carmichael 8 May 1788 (TJ);
   1565 = their elsewhere: a slip of one digit by TJ or the copy.
6. **TJ → Carmichael, 15 Dec 1787**: the printed 40-group line has two misprints (group 12 is 519, not 515; group 15
   is 1097, not 1057). Its plaintext is the opening of TJ's 14 Jun 1787 letter (PrC 007_0489): groups 14-40 align as
   got back to Paris three days ago, I resume immediately the correspondence with which you have been pleased to;
   groups 1-4 are De-ar Si-r; groups 5-13 stand for the heading and "Having" and are not resolved one by one.

### Other findings

- 1360/1363: TJ told Carmichael that his copy wrote 1360 for 1363 (= is); the interlinears confirm 1363 = is.
- Carmichael's TJ-corrected numbers (1567→1527 sa, 1106→1006 fel, 806→600 sto, 1538→1338 on, 59→89 contrary,
  1552→1052 cap, 1396→1390 ne, 146→140 Sweden) are in the transcription notes.
- Short's copies: the State Department clerk wrote the decoding over the groups in Nos. 2 and 6 (9 and 28 Oct 1789);
  No. 5 (25 Oct) has none, and its reading is the editors'. No. 6 ("for the ransom of our prisoners", 581.623 /
  468.623.1043) is not among the Founders "Code No. 11" hits.
- TJ → Short, 6 Apr 1790, which the "Code No. 11" search also returns, is in Code No. 10 (editors' note), not 11.

## Read share over cipher words only (16 Nov 2026)

README Conventions count the read share over the words written in cipher, holes by words, sure words only. The
`texts/*_reading.txt` files hold the coded words alone (the clear text of each letter is not in them, except in
`tj_17870704`, where the clear sentences sit between the coded words and the coded words are listed in
`tj_17870704_decryption.txt`), so only that letter had to be separated. The old figures were counts of code groups
(`make_texts.py`: groups with a reading over groups counted); the new ones are counts of words, with `?` after a word or
alone (a doubtful or unread group), bracketed conjectural syllables (`[Bru]tes`), `[x?]` and the unread `[1531]`
groups as holes. Counted by hand, word fragments joined; `make_texts.py` was not rerun (it would rewrite the files).

| document | was | now | class |
|---|---|---|---|
| Barclay 10 Apr 1786 | 1.0 | 0.991 | read |
| Barclay's footnotes, ca. 3 Jul 1787 | 0.857 | 0.500 (2 of 4 words) | read in part |
| Jefferson to Barclay 4 Jul 1787 | 0.941 | 0.556 (5 of 9 cipher words: de x3, Montmorin x2 read; Rayneval x2, 495, trouble open) | read in part |
| Jefferson to Carmichael 25 Sep 1787 | 1.0 | 0.993 | read |
| Jefferson to Carmichael 15 Dec 1787, test line | 0.775 | 0.913 (21 of 23; the nine unread groups 5-13 are 2 words, an estimate) | read in part |
| Carmichael 8 May 1788 | 1.0 | 0.971 | read |
| Carmichael 29 May 1788 | 1.0 | 0.957 | read |
| Jefferson 3 Jun 1788 | 1.0 | 1.0 | read |
| Carmichael 5 Jun 1788 | 1.0 | **0.941** (16 of 17) | **read -> read in part** |
| Carmichael 24 Jul 1788 | 1.0 | **0.920** (23 of 25; the doubtful full stop, group 1609, is punctuation, not a word, and is not counted) | **read -> read in part** |
| Jefferson 25 Dec 1788 | 0.875 | 0.706 (12 of 17) | read in part |
| Carmichael 26 Jan 1789 | 1.0 | **0.926** (about 112 of 121) | **read -> read in part** |
| Jefferson 9 Aug 1789 | 1.0 | **0.765** (13 of 17; [beg]in, [Bru]tes, [Braban]t, com[motion] open) | **read -> read in part** |
| Short 9 Oct 1789 | 1.0 | 1.0 | read |
| Short 25 Oct 1789 | 1.0 | **0.943** (33 of 35; group 1612, Marquis twice, has no key value) | **read -> read in part** |
| Short 28 Oct 1789 | 1.0 | 1.0 | read |
| Jefferson 11 Apr 1791 | 1.0 | 1.0 | read |

The 28 Sep 1787 postscript to Adams stays decoded, not read (no transcription). Class of the target unchanged (read in
part). fraction_read 0.974 (groups) -> about 0.96 (words, estimated, the word count being approximate where the files
split words into syllables). Grade M groups (216, the editors' reading with no second occurrence) are not marked in the
files and are counted as read because they rest on the editors' printed decipherment (an external plaintext); the
shares would be lower if that reading were not accepted: a stricter reading of "sure words only" would lower the figures further and is for
the coordinator to decide. No measure declaration can be added: the files have no clear/cipher marks to declare (and
`v10_relabel.py` does not read a bare `?` as a hole), so the hand count above is the figure of record.

## Decrypt audit, 16 Nov 2026

`research/decrypt_audit` applied `key.tsv` to `ct/*.txt` and compared the letters with `texts/*_reading.txt`. Five
letters could be compared (Barclay 10 Apr 1786, Carmichael 8 May and 29 May 1788 and 26 Jan 1789, Short 9 Oct 1789):
124 of 508 words depart (24%).

**Cause: the readings were never produced by `key.tsv`.** Each group's reading is the `plain` column of
`transcription/*.tsv`, one row per occurrence: Jefferson's interlinear decoding or clear-text sheet, the clerk's
decoding in Short's copies, or the editors' printed text, laid along the groups. `make_reading.py` copies that column
to `reading.tsv` and grades it; `make_texts.py` joins it into `texts/*_reading.txt`. `key.tsv` is a by-product: the
348 numbers whose value stands on one group in a contemporary decoding. Checked here: `reading.tsv` regenerates exactly
from `transcription/*.tsv` and `key.tsv` (1,954 rows), and 16 of the 18 `texts/*_reading.txt` regenerate exactly from
`reading.tsv` (the other two, 4 Jul 1787 and Barclay's footnotes, are hand-written, as `make_texts.py` says). So the
records are in step; they do not pass through the key.

Of the 1,904 groups that carry a reading (group by group, all 18 letters):

| relation to `key.tsv` | groups |
|---|---|
| number in `key.tsv`, same value | 807 |
| number not in `key.tsv` (273 of them with a doubtful digit) | 727 |
| number in `key.tsv` with another value: the group is part of a longer word laid over several groups, a homophone, a sender's slip or an editors' correction | 301 |
| number in `key.tsv`, but the value there is a transcriber's note or a mark, not a value | 44 |
| punctuation or a mark on both sides | 25 |

Example (the audit's "an" against "politicians"): in Carmichael 29 May 1788 Jefferson wrote "politicians" over 548,
and the word runs over 548.882.1008, none of them in `key.tsv`; the next group 1237 is "an" in `key.tsv` (8 May) and
has Jefferson's error mark here, so the reading prints "?".

What is a defect:

1. **`key.tsv` holds raw interlinear strings, some of which are not values.** Notes and marks stand as values for
   1252 ("[struck-through word]"), 1399 ("[above: 1349 ks]"), 371 ("[below: c]"), 905 ("[below: k]"), 6, 1279, 1280
   ("—"), and with a value beside them for 249, 508, 1362, 1538 and 186 ("816 con-"). Phrases stand for 1420 ("because
   his de-"; = de, section 1 above), 270, 740. 1166 and 1390 both have "indispensibly" from one unsplit row of the 1791
   sheet, while 1166 ends treat-y, superiorit-y, neutralit-y and ver-y in three other letters and 1390 is "ne" in
   Jefferson's correction of 29 May 1788; 1190 has "ain" (= the, homophone list above); 1307 has "mr" (also r).
   `key.tsv` was not edited: it is written by `attested_key.py`, and for several of these numbers the value is a
   matter of judgement on the images.
2. **Nineteen groups graded H print the editors' word where Jefferson's decoding over the group gives another, with
   no bracket in the reading file** (16 words). Jefferson's decoding to the editors' word: 751 fused to refused,
   1285 do to does, 887 that to what (Barclay 1786); 456 my to mine (the editors' bracket dropped), 1509.950.1509.694
   ral fical ral owl to "official? nature?", 708 that? to their, 684 constitu to draw (8 May 1788); 1209 cor- to
   at(tention), 1164.587 sea w to (L'Oiseau), 1206 des to (ad)ds, 146 President to Sweden, 329 now to how?
   (29 May 1788); 1314 the to tho (5 Jun 1788); 1252 dis to (Ca)di(z) (24 Jul 1788); 1017 s to (Natche)z
   (26 Jan 1789). Each is recorded in the note column of the transcription; the reading files print the word bare
   ("official?", "nature?" and "how?" carry a query). The grade H ("a contemporary decoding") is wrong for these 19.
3. A further 13 groups print Jefferson's own correction, written under the group with the right number, instead of
   what the number as sent gives: 1360 blo to is (four times), 1190, 1538, 806, 378 (8 May 1788), 59, 1552, 1396
   (29 May), 1098, 772 (24 Jul). These follow the manuscript; the reading files do not mark them.
4. `make_texts.py` writes a word once when consecutive groups carry it, but not when the forms differ, so the reading
   files repeat fragments: "information formation", "months s", "promoting promot promoting", "superiority superi
   superiority", "discourse course", "assured assur assured".

Changed: nothing in the key, the transcriptions or the readings. A second key file made from the `plain` column was
considered and not written: it would be the reading in key form, and for the press copies with clear sheets it would
give whole phrases to single groups. Figures after: the same, 124 of 508. Not checked: no image was re-read, and the
124 words were not attributed one by one; the group counts above stand for them. For decision elsewhere: bracketing
the words of point 2, regrading them, and whether `key.tsv` should carry cleaned values.

Marked on 16 Nov 2026. The reading files are Jefferson's decodings and sheets and the editors' text, not the output
of the key, so nothing was marked inside them: each of the 18 `texts/*_reading.txt` now opens with one `#` line saying
so and naming its `_decryption.txt`. The 19 groups of point 2 were marked in the grading of the decryption files:
grade H changed to M ("editors' reading only") in `texts/barclay_17860410_decryption.txt` (3 groups),
`carmichael_17880508` (7), `carmichael_17880529` (6), `carmichael_17880605` (1), `carmichael_17880724` (1) and
`carmichael_17890126` (1), with a `#` line in each saying so. No word was changed. Left unmarked: the 13 groups of
point 3 (Jefferson's own corrections; they are a contemporary reading and stay H) and the repeated fragments of point 4.
Out of step until decided: `reading.tsv`, `make_reading.py`, the profile and the page still count those 19 as H
(H 1,519, M 216; with the regrade H 1,500, M 235), and `make_texts.py` would write the files again without the new
header lines and with H. `key.tsv` was not touched. Page (`docs/jefferson1787.html`): "its value taken only from those
decodings" now says the key was built only from the decodings and the readings also use the editors' text; "every
value in key.tsv is a contemporary decoding" now says the key is built only from contemporary decodings and that about
20 entries are notes, marks or phrases. Hole rate (`v2_score.py`, en) unchanged by the header line: 0.013 for
8 May 1788 and 0.0 for Barclay 1786, before and after. Audit figures unchanged, 124 of 508.

## 10 Dec 2026: Kentuckey across 814.478, recalled, merits, the Adams record and 495 (issue #1760, Youngwoo Yoon)

Youngwoo Yoon (GitHub yyw0220-rgb), with OpenAI ChatGPT (GPT-6), in https://github.com/dbourdeau/cyphersolver/issues/1760,
proposed local changes to three readings; no new key. Checked here against `key.tsv`, the transcriptions and two LoC
images (014_0281 and 010_0630, master JPEGs from tile.loc.gov, opened 10 Dec 2026, not committed).

**25 Dec 1788, line 9: Ke-nt-u-[ck]-ey.** The proposal moves the end of the place name one group to the right:
980.913.537.814.478 = Ke-nt-u-ck-ey, and 887.1363 = "what is" (887 = what on the 1791 clear sheet, seq. 187).
- 478 = ey comes from the first Humphreys of 11 Apr 1791 (seq. 83-87, 163.1482.1307.478.1017), with 1482 = ph
  (geographical, seq. 356), 1307 = r (Error, Mr.) and 1017 = s, which leaves Hum-ph-r-ey-s. The second Humphreys (seq.
  209-213) spells it with 846 re and a blotted 1066 and cannot test 478.
- The contributor's prediction, that the faint first digit of 478 on 014_0281 line 11 is a 4: checked here on the image
  at 4x. The digit has the clerk's 4 shape (as in 494 at the start of the same line and in 1482), not his 9, whose tail
  runs below the line (1299 in the same line). So 478 stands as transcribed.
- On 010_0630 line 9 the groups read 537. 814. 478. and then 887.1363., with a wider space after 478 than between the
  groups around it: weak support for a word break after 478, nothing more.
- 980 = ke rests on Short's Duke (9 Oct 1789, the State Department copy's decoding "ke"); key.tsv has 980 = -ked from
  Carmichael 26 Jan 1789 (embar-ked), which fits ke + a following d. 913 = nt rests only on Carmichael's
  "intellige-nt" split (seq. 113, no interlinear); 537 = u (Ulloa, TJ); 814 = ck is inferred here only.
- The spelling Kentuckey: the contributor counts Kentuckey five times and Kentucky twice in Jefferson's other 1788
  letters in a corpus snapshot, and Carmichael writes Kentuckey on 26 Jan 1789. Not checked here; it shows the spelling
  was in use, not the code split.
Taken into the reading as Ke[nt]u[ck]ey, with [nt] and [ck] as holes, and "What is it?" becomes what (887) is (1363)
[?it] (the edge mark i? and 1271, which Washington prints as 12; not split here).

**25 Dec 1788, line 5: re-cal-[led].** 846 = re (TJ interlinear, three letters; 1791 Recovery, removed), 1453 = cal
(1791 geographical and call, 1453.924). The printed text has "recalled", so 915 = led follows only from the editors'
word: a hole. Taken in as re cal [led].

**25 Dec 1788, line 10: it-[mer]-it-s.** 1271.1266.904.1266.1017: with 1266 = it twice (key.tsv, 13 occurrences) and
1017 = s, "It merits" is 1266 It, 904 mer, 1266 it, 1017 s, and 1271 belongs with i? to the question before it. 904 =
mer rests on the editors' word only: a hole.

**Recount of the 25 Dec 1788 reading** (cipher words only, sure words only, by hand): Eden, re-cal[led], concerting,
between, your, court, and, our, Ke[nt]u[ck]ey, what, is, [?it], It, [mer]its, your, in[vestig]ation: 16 words, 5 holes
(recalled, Kentuckey, it, merits, investigation), 11 read, 0.688. Before: 12 of 17, 0.706, where Eden's three unread
groups counted as one word and 1271 as part of "It mer". The target-wide figure (about 1,220 words, about 56 holes,
0.95) is unchanged at that precision.

**The Adams Early Access record (28 Sep 1787 P.S.).** The contributor read record 3752 of the Confederation-period CSV in
a public GitHub snapshot of Founders Online text (AdamWhiteHat/founding-fathers-corpus-dataset at 96eb697, ZIP SHA-256
36e042a7...2d4b, as he gives it): all 33 numbers from 1547 to 1401 match the `adams_ea` column of
`transcription/tj_17870928_print.tsv`, with 13 = 581, 16 = 590 and 24 = 1565 where Ford has 501, 390 and 1363. Not
checked here (the repository is not attached to this session, and Founders Online answered with a bot check on 3 Dec).
If it holds, it confirms Willy Nilsson's Adams column (#1144) at the transcription level; it is an archived editorial
transcription, not a second manuscript witness, and does not settle 1339 or what Jefferson wrote. The P.S. reading is
unchanged (1565 = their stays a hole until the record or the RC is seen here).

**4 Jul 1787, standalone 495.** In Short to Jay, 25 Oct 1789 (NARA M34 roll 2 frame 0017), `short_17891025.tsv` gives
495 = ministry three times (seq. 14, 32, 39), from the editorial column: the copy carries no decoding. "Opposition from
another quarter of the [?ministry]" makes sense, against Barclay's 495.1243 = larger (TJ's interlinear over both
groups). A candidate only: the reading keeps 495 open.

## Remaining gaps

- single unread or doubtful groups marked ? in Carmichael 5 Jun 1788, 24 Jul 1788, 26 Jan 1789 and Jefferson 25 Sep 1787, and the conjectural syllables of Jefferson 9 Aug 1789 ([beg], [Bru], [Braban], [motion]) - blocker: no-key-material; Jefferson's interlinear carries a ? for the group, or the group occurs once, and no other letter in this code fixes the value

- TJ to Adams, 28 Sep 1787, coded P.S. (33 groups, from print): 11 of 20 cipher words not given by key.tsv (channel, decided, arranging, two empires, see, recall, their, officers, Dutch service) - blocker: no-key-material; groups 610, 943, 1411, 1246, 1250, 501/581, 390/590, 758, 808, 1064, 1506, 773, 1268, 70, 519, 1401 have no key.tsv value and most occur nowhere else in the transcribed letters. The variants at 13, 16 and 24 need the Adams Papers Early Access record (Founders Online answered with a bot check on 3 Dec 2026) and, to settle 590/390 and 1339/1399, the RC at the Massachusetts Historical Society (not online; needs the archive or its film)
- Short to Jay, 25 Oct 1789 (No. 5), group 1612 for the Marquis (Lafayette), used twice - blocker: no-key-material; the State Department copy carries no decoding and no other letter has 1612
- TJ to Barclay 4 Jul 1787, groups 495 ([sea]), 223 ([trouble]), 1336 and 459 ([Rayneval]) - blocker: too-short; each occurs only here, and 495 contradicts the editors' word
- Barclay ca. 3 Jul 1787, groups 1084, 758, 626 (Pro-, -cur-, General?) - blocker: too-short; single occurrences
- TJ to Carmichael 25 Dec 1788, groups 913 (nt?), 814 (ck), 915 (led), 904 (mer), 1271 and the edge mark i?, 1581, 1438; 9 Aug 1789 group 9?? - blocker: too-short; single occurrences (913 also in one unglossed Carmichael split; the values in brackets are inferred from the editors' words and the 10 Dec 2026 split, #1760), and 9?? is under a paper flaw (illegible)
- 15 Dec 1787 test line, groups 5-13 (heading and "Having") - blocker: too-short; the plaintext is known, the split among nine groups is not
- 47 groups of the 11 Apr 1791 PrC with blotted digits - blocker: illegible; the plaintext is fixed by the "decyphered" sheet

## Escalation

- [x] siblings: all 18 Founders "Code No. 11" documents and the 14 Jun 1787 letter collected; 15 transcribed from LoC images, Short's despatches from NARA M34 roll 2 (No. 6 of 28 Oct 1789, 'ransom ... prisoners', is a further coded passage the search had not listed); Barclay's undated letter found misfiled under 12 Jun 1787
- [x] clear-pages: TJ's clear-text sheets for 25 Sep 1787, 3 Jun 1788 and 11 Apr 1791 used; the 1791 "decyphered" sheet supplied 544 aligned groups
- [x] known-keys: Code No. 8 (Adams) and Code No. 10 (foreign affairs) are different codes (editors); Carmichael's Franks copy is Code No. 13; none applies
- [x] print: Founders Online (PTJ, Adams Papers), cryptiana and a general web search; no key table published
- [x] key-rebuild: key.tsv rebuilt from interlinears and clear sheets (348 values); segmentation solver tried and set aside (wrong seeds propagate); every conjectured group checked against all occurrences
- [x] retry: every bracketed group re-read on the images at 2x-4x (495, 1084/758/626, 1111, 1107, 537) and regraded
- [x] print (3 Dec 2026, 28 Sep 1787 P.S.): Ford 1904 vol. V p. 352 read on the page image, 33 groups, used as the transcription from print (issue #1144)
- [ ] print: the Adams Papers Early Access record (Founders Online, Adams 99-02-02-0221) for the forms 581, 590, 1565 at 13, 16, 24, and Ford 1894 vol. IV p. 457 - not reached on 3 Dec 2026 (Founders Online bot check; archive.org file hosts refused by the network); needs a browser session; 10 Dec 2026 (#1760): Youngwoo Yoon read the record in a GitHub snapshot of Founders text (record 3752; 33 numbers match the adams_ea column), not checked here
- [ ] archive: the RC at MHi (Adams Family Papers reel 370, slip 053038; film also at the APS) for 590/390 and Dudout's 1339/1399 conjecture

## Outcome

Method: key recovered based on adjacent plaintext (Jefferson's interlinear decodings and clear-text sheets in the same
files). Extent: partial (read in part): 97.4% of groups carry a reading, but the Adams P.S. is known only from print (Ford 1904; 9 of 20
cipher words given by the key) and single-occurrence groups stay open. Prior solution: the Jefferson Papers editors' printed decodings (vols. 9-20,
1954-1982), found before the work and used for alignment. What this adds: the first value table of Code No. 11; the
transcription of 18 letters; corrections to four editorial readings (Barclay's footnote split; Kentuck[ians]; [tal]k;
the 15 Dec 1787 misprints) and the finding that [sea] (495) is contradicted by the code.

## The 33 printed groups of the 28 Sep 1787 postscript (issue #1144, 1 Dec 2026) [contributor's report, not checked here]

Willy Nilsson (GitHub WillyNilsson), with OpenAI Codex (gpt-6.2-astra), in https://github.com/dbourdeau/cyphersolver/issues/1144
(1 Dec 2026), gives the numbers of the coded postscript of TJ to Adams, 28 Sep 1787, from print: the Adams Papers Early Access
record (Founders Online, Adams 99-02-02-0221) has 33 groups, and Ford printed 33 in 1894 (vol. IV p. 457) and again in 1904
(Federal Edition vol. V p. 352), agreeing with the Adams record at 30 positions. Adams numbers: 1547 1406 610 943 708 1111 173
1363 1411 1001 1246 | 1250 581 1418 1339 | 590 758 808 830 | 1064 520 1506 773 1565 1508 1268 1209 1017 1128 1196 70 519 1401.
The variants: position 13 Adams 581 / Ford 501 (581 supported by 581 623 "ransom" in Short to Jay, 28 Oct 1789, and 1240 581
1422 1265 "Arrangement" in 1791); position 16 590 / 390, unresolved; position 24 1565 / 1363 (1565 = their in Carmichael 29 May
1788). He did not see the recipient's copy (MHi, Adams Family Papers reel 370, slip 053038); the 1829 and 1853 editions omit
the postscript. Credit as asked: "OpenAI Codex (gpt-6.2-astra, Ultra) located and compared the two published numerical texts
and checked the cross-letter evidence. Willy Nilsson (@WillyNilsson) initiated and coordinated the work."

Checked against the repository only (2 Dec 2026, review of the issue): read with `key.tsv`, the Adams numbers give 1547 very,
1406 good, 708 that, 1111 this, 173 court, 1363 is, 1001 i, 581 ran(som), 1418 gi, 1339 on, 830 es, 520 them, 1565 their, 1508
of, 1209 cor-, 1017 s, 1128 in, 1196 the, in step with the Jefferson Papers' English ("very good channel that this court is
decided ... see them recall their officers in the Dutch service"); 18 of the 33 are keys in the 348-row table, as he says; the
first digits the press-copy reading could make out in run 1 (`transcription/tj_17870928.tsv`) agree with the first digits of the
Adams numbers, and run 4's "77?" falls on 773, which is *al* in the 1791 sheet ("alluded"), fitting re-c-al(l) at 22-23 (a point
the issue does not make). His cross-references (581, 1565, 1246 = ded, 758 in Barclay's footnote, 1339 = on) stand where he
says. Not checked: the printed numbers themselves in the Adams Papers record and in Ford (Founders Online, archive.org and the
OLL PDF were not reached from the session). **Decision by Daniel Bourdeau, 2 Dec 2026:** recorded as a contributor's report;
the numbers are not added as a transcription and no count, gap blocker or class changes until that outside check is made.
When it is, they go in as a print-sourced transcription (`transcription/tj_17870928_print.tsv`) beside the press-copy reading,
with the three variants named. (Done for Ford 1904 on 3 Dec 2026, next section.)

Correction, 3 Dec 2026 (second reader): the first count in the next section gave 21 words and 12 holes; the reading file has
20 words and 11 holes (`wc -w`, 11 `[?` marks), so 9 of 20, 0.45 (0.50 with the Adams 1565). Figures below corrected.

## Outside check of the printed postscript, 3 Dec 2026 (issue #1144)

One AI reader (Claude), 3 Dec 2026. What was reached and seen:

- **Ford 1904** (*The Writings of Thomas Jefferson*, Federal Edition, vol. V, p. 352; Online Library of Liberty PDF
  `0054-05_Bk.pdf`, PDF page 372, no text layer, read on the page image rendered at 300 dpi; image kept in the scratchpad,
  not committed). The postscript reads: "P. S. Since writing the above, I learn thro a 1547. 1406. 610. 943. 708. 1111. 173.
  1363. 1411. 1001. 1246. & is 1250. 501. 1418. 1339. with the 390. 758. 808. 830. Perhaps as a proof of this we may soon
  1064. 520. 1506. 773. 1363, 1508. 1268. 1209. 1017. 1128. 1196. 70. 519. 1401." That is 33 groups in four runs (11, 4, 4,
  14), the same as Willy Nilsson's Ford column at every position, including Ford's 501, 390 and 1363 at 13, 16 and 24.
- **Not reached:** the Adams Papers Early Access record (Founders Online, Adams 99-02-02-0221) answered with an AWS WAF
  bot check (HTTP 202, `x-amzn-waf-action: challenge`), and no browser session was available to this agent; Ford 1894
  (archive.org, cu31924027055650): the item's metadata answered but its file hosts were refused by the session's network;
  HathiTrust answered with a Cloudflare check. So the Adams forms 581, 590 and 1565 at 13, 16 and 24 are still the
  contributor's report, not seen here, and Ford 1894 is not seen.

**Applied (decision by Daniel Bourdeau, 2-3 Dec 2026: a printed numerical text counts in the strict count, marked as from
print).** The 33 Ford 1904 groups are the transcription of the postscript, from print, in
`transcription/tj_17870928_print.tsv` (with the Adams forms and notes per position) and `ct/tj_17870928_print.txt`. The
press-copy reading (`transcription/tj_17870928.tsv`, `ct/tj_17870928.txt`) is kept beside it. `key.tsv` applied unedited:
`texts/tj_17870928_print_decryption.txt` (1547 very, 1406 good, 708 that, 1111 this, 173 court, 1363 is, 1001 i, 1418 gi,
1339 on, 830 es, 520 them, 1363 is, 1508 of, 1209 cor-, 1017 s, 1128 in, 1196 the; 16 groups with no value). Reading,
cipher words only: `texts/tj_17870928_print_reading.txt`, the Jefferson Papers' English with every word the key does not give
for the printed groups marked `[?word]`.

**Count (sure words only).** 20 cipher words; the key gives 9 (very, good, that, this, court, is, them, in, the); 11 holes
(channel, decided, arranging, two, empires, see, recall, their, officers, Dutch, service, counted one each). read_share
**0.45**; state read in part (before: 0.0, decoded, not read, no transcription). With the Adams form 1565 = their at 24,
once it is seen, 10 of 20 (0.50). Counted the way this target's other readings are (the editors' words counted as read
unless bracketed in PTJ), the postscript would be 13 of 20; that figure is given for comparison only. Target, cipher words:
about 1,200 words and 45 holes before, about 1,220 and 56 now, **about 0.95** (estimate, was about 0.96); 8 of the 18
documents with words reach 95%. Class unchanged: read in part.

**Checked against the ledger:** 18 of the 33 printed groups are rows of `key.tsv` (Ford's 1363 at 24 is one of them, as
"is", against the sense; the Adams 581 and 1565 would also be rows). The first digits of run 1 agree with the first digits
seen on the blotted press copy (1, 1, 6, 9, 7 ...), but the press copy was counted as 10 groups where print has 11; the
press copy was not re-read for this check. Credit: Willy Nilsson, with OpenAI Codex (transcription, from print), in his own
words as in the section above; Brice Dudout's comment on the issue (his independent partial key: 1418 gi, 1001 i, 1565
their; 1339/1399 a conjecture; a conflict for 1209) is recorded in the doubts below, and he claims nothing on the postscript.

## Transcription doubts

- 501 / 581 (P.S. group 13) - read: 501 (Ford 1904); checked: image (Ford 1904 page), decode, transcription (Adams EA as reported only); 581 = ransom in Short to Jay 28 Oct 1789 and ran- in the 1791 "Arrangement" favour 581; the Adams record not seen, so the printed 501 stands with 581 as the variant
- 390 / 590 (P.S. group 16) - read: 390 (Ford 1904); checked: image (Ford 1904), decode; neither has a key value; unresolved
- 1363 / 1565 (P.S. group 24) - read: 1363 (Ford 1904); checked: image (Ford 1904), decode, transcription (Adams EA as reported only); 1363 = is gives no sense before "officers", 1565 = their (Carmichael 29 May 1788) does; the Adams record not seen, so "their" is a hole
- 1339 (P.S. group 15) - read: 1339 (Ford 1904; Adams as reported); checked: image (Ford 1904), decode; Brice Dudout's conjecture (#1144 comment) that it is 1399 (= ng in Carmichael) misread from a press copy is not settled; only the RC can
- 1209 (P.S. group 27) - read: 1209 (Ford 1904); checked: image (Ford 1904), decode; key.tsv cor- (cer once) against "of-fi-cer-s"; Dudout's Carmichael transcription puts it under at(tention); open
- the 30 press-copy positions (`tj_17870928.tsv`) - read: digits with ?; checked: image (LoC PrC, earlier), transcription (Ford 1904); not re-read on 3 Dec 2026
- 478 (11 Apr 1791, 014_0281 l. 11, first Humphreys) - read: 478; checked: image (LoC master at 4x, 10 Dec 2026), decode; the faint first digit has the clerk's 4 shape (494, 1482 in the same line), not his 9 (1299, tail below the line); #1760 predicted a 4, and 478 = ey follows from Hum-ph-r-ey-s
