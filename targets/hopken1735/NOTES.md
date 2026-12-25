# Höpken and Carlson (Constantinople) to the King, 1735-1737: a four-digit code with interlinear plaintext (Riksarkivet R0003581, volume I/9/20)

Status: in progress

Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/20 (Brev till Kungl. Maj:t, 1734-1738; image series
R0003581, 398 images; manifest `https://lbiiif.riksarkivet.se/arkis!R0003581/manifest`). Carl Fredrik von Höpken and Edvard
Carlson, chargés d'affaires of Sweden at the Porte. Same envoy pair and the same kind of four-digit code as
`hopken1739` (R0003582, volume 9/21, 1739-41) and `hopken1740`. Leads record: `research/leads.json` id 1770 (this volume).
No images are published here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1312, 5 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24869542, CC BY 4.0) holding his key, transcriptions, decode, pre-registered plan, figures and solver. Files
as downloaded on 5 Dec 2026 are in `contributor_kvant/` (SHA-256 list included); the solver script was not run.

## Corrections to the issue

- The issue calls this "catalogue 2245" and gives the shelfmark `I/8`. Catalogue 2245 is the neighbouring volume I/9/24
  (R0003590, 1735-39). The volume worked is **I/9/20 (R0003581), leads id 1770**; the Zenodo title and the manifest agree.
  The catalogue text is the owner's to change (not changed here).
  The contributor confirmed on 7 Dec 2026 (issue #1312) that the catalogue number was a slip and that his notes and
  deposit give I/9/20 (R0003581).
- "Bare unglossed pages 00110-00112L (665 tokens)": in his own transcription the three images carry 602 cipher tokens, of which
  **471 sit under the volume's own interlinear gloss (CT lines)** and **131 are bare** (C lines: 64 + 64 + 3). The gloss is
  contemporary plaintext of the same passage and part of what his key is trained on. What his key gives beyond the gloss is
  the reading of the 131 bare tokens (replay below), not of 665.

## What the contributor reports (his figures, not re-run)

A table of 234 codes (training key 191), four-digit groups 1000-2999 standing for a letter, a syllable or a word
(1111 och, 2739 för, 1721 till, 1831 porten, 2280 turkarne, 2819 ryssland, 1091 kejsaren), shuffled, not alphabetical.
Trained on 00028, 00029, 00046, 00047, 00060; held out 00073 (349 tokens): SM 0.7506 (nulls at most 0.214), sv17 3.92
bits per character, z +5.6; the 471 gloss-carrying tokens of 00110-00112L: SM 0.6846 (z +16.4), sv17 3.99 (z +5.7); a blind
run without glosses reaches only z +5.06 (weak). Two readers on 9 images, 2,193 tokens, 98.99% raw agreement.

## Checked here (own code, `replay/replay_bare.py`, output `replay_bare.out`)

- The bare C-line tokens of 00110-00112L: 131; the training key gives a value to 120 of them (91.6%), the full key to 130.
- His decode of the bare spans reads as Swedish where short (`hö[1021]` -> `honom`, `deklagogiömål` -> `de klagomål`,
  `hansimamkonuning` -> `hans konung`, `raporteroch`, `habilminister`, `honomharifrånswenhan`): sense from the gloss around it,
  so a reading of the passage as a whole, not a blind reading of the bare codes.
- Against `hopken1739/key.tsv` (R0003582, French-based, 184 values): 122 groups have a value in both, **58 the same**. The two
  tables are not the same key state; the code is the same family, the values are partly different (his 1000 = k, ours c; 1021 =
  f, ours fensive). Applying one key to the other volume is not attempted.
- Not checked: his transcription against the images (none opened here), his sv17 figures, his segmentation. No word has been
  counted as sure, probable or hole, so nothing is claimed as read.

## Round 28 (9 Dec 2026): his comments of 9 Dec on issue #1312 (Zenodo v2)

He sent a held-out test on a new bare passage, a word division of the 131 bare tokens of 00110-00112L, and an updated
deposit, **Zenodo v2, 10.5281/zenodo.25002877** (9 Dec 2026, concept record 24869541). The new files, checked against the
deposit's SHA-256 list, are in `contributor_kvant/v2_2026-12-09/` (the PDF report, the solver and the zip of transcriptions
not kept here).

- **Held-out test, image 00170 (Constantinople, 3 March 1736, duplicate dispatch opening on 00169R).** Both pages carry no
  interlinear gloss. Two blind readers (`A_00170.tsv`, `B_00170.tsv`), 258 groups each, 252 the same at the same position.
- **The key was fixed before the passage was chosen, and this is shown from outside his record:** `nyckel_full.tsv` in v2 is
  byte for byte the file filed here on 5 Dec 2026 (commit 3b364f57a5e, in main's history) and published in Zenodo v1 the same
  day. 00170 is not among the nine images of v1. The test was not run through `tools/holdout/` (no protocol or manifest was
  frozen for it, and the measurement is his), so `tools/holdout/check.py` has nothing to check; the order rests on the
  commit date of the key and the date of the passage's first appearance (his issue comment of 9 Dec 2026, 06:29 UTC).
- **Replayed here** (`replay/replay_00170.py`, output `replay/replay_00170.out`, own code): the 5 Dec key values 248 of 258
  groups (96.1%, his figure). Scored with the repository's `sv-modern` letters model, the real key beats all 1,000
  shuffles of its values (z = +4.75; his own 1600s model gives +10.75, not re-run). The decode reads as Swedish with no
  refitting: "han Bonneval för den wör[1001]d han [1708]ser för ... samt wänskap för oss sade sig ei", "Ryssland och det
  ottomanske riket ... perpetuelle [1684]n förnyad". This is the first held-out test of this key on a bare page.
- **His count of 00170:** 101 cipher words, 93 sure, 6 probable (each with one code not in the key: 1001, 1708, 1684, 1188,
  1014, 1099/1669), 2 holes. Under the read bar probables are holes: 93 of 101 = 92.1%. The values he now gives those codes
  (1001 na, 1708 hy, 1684 fred, 1188 hwar, 1014 tt) come from this passage and are not covered by the test.
- **The 131 bare tokens of 00110-00112L** (`hopken_1735_00110_00112L_bare131.tsv`): 48 words, 47 sure, 1 probable (1093).
  Not recounted here; the file gives each span with its groups.
- Not done: his transcription of 00170 against the image; the rest of the volume.

The target stays in progress: the key is partial (codes still met for the first time in each new passage), and the volume
has further cipher passages (images 43, 152, 165, 193, 234, 302 and others).

## Round 31 (9 Dec 2026): the 131 bare tokens recounted against the frozen key

His file `hopken_1735_00110_00112L_bare131.tsv` gives, for 22 spans, the groups, the output of the frozen 5 Dec key
(`frozen_raw_decode`) and his word division. Compared here span by span:

- 57 words by whitespace, 8 of them the ends of words begun in clear (`-llerad`, `-lige`, `-te`, `-nera`, `-ter`,
  `-körde` ...); his "48 words" is counted another way, not reproduced here.
- In 9 of the 22 spans the reading drops or changes letters that the frozen key gives, with no mark: *kiörde* left out
  three times where 1616 (*rtkiörde*) stands for *rt* (*stort*, *wårt* twice); 1249 *klago* and 1512 *giö* read as *kla* and
  *go* in *klagomål*; *swen* dropped in "honom härifrån. Han"; *sadeurs* dropped in "wid des hof så at"; *ändska* and
  *sadeuh* dropped in "engelske ambassadeur"; 1093 *nsimam* read as a probable word in "hans [?1093] konung"; 1732, which is
  not in the key, read *ry* in *ryske*.
- So the 5 Dec key's long values (1616 *rtkiörde*, 1249 *klago*, 1015 *ftor* and others) were fitted to the glossed lines of
  00110-00111 and need splitting before the bare spans can be counted as the key's output. His count of 47 of 48 sure is
  not adopted; under the read bar each of these words is a hole until the key is revised and replayed.
- Not done: a revised key file with the split values (his to send, or to be rebuilt here from the gloss), and the image
  comparison.

## Round 37 (10 Dec 2026): the volume paged, image 00171 decoded once

- Paged the 398 images of R0003581 at thumbnail size (Riksarkivet IIIF). Pages with cipher and an interlinear gloss: about
  53R, 61-64, 90-97, 108, 110-112, 118-119, 122-124, 128-129, 143-146, 164-166, 174-176, 180-189, 192-200, 221, 232-235,
  269-270, 277-284, 301-302, 314-321, 336-338, 347-355, 363, 383-391. Bare number pages (no gloss): 164-165 in part,
  170-172, 364-365, 370-373. Thumbnail judgement only, not checked
  page by page at full size.
- Image 00171 left page transcribed here before decoding (`r37_2026-12-10/transcription_00171.tsv`, lines L01-L15; the
  group read 1481 is doubtful), then decoded once with the 5 Dec key unchanged (`decode_00171.py`, output `decode_00171.txt`):
  160 groups, 157 with a value (98.1%; 1103, 1114, 1545 not in the key); Swedish model z = +4.08, beats 1,000 of 1,000
  shuffles. It reads as Swedish: "bad oss ... hålla det i största tysthet ... omkullkasta deras mesurer ... få at ingenting
  skall blifwa utaf".
- Strict count (`marked_00171L.txt`, `count_00171L.py`): **44 read of 61 total cipher words** (72.1%), 12 probable,
  5 unread. Most probable words need one of the long fitted values again: 1615 *ssadeurs* standing for *ssa* in *dessa* and
  *mesurer*, 1559 as a null inside *emellertid*, *ändskaam* in an unclear word twice. This confirms round 31: the long
  values must be split before bare passages can be counted.
- Not done in this round: the right page of 00171 and image 00172, the other bare pages (364-365, 370-373). Done on 24 Dec 2026 (last section).

## What stays open

See Remaining gaps. A fair test is the next bare passage of the volume (leads id 1770 lists cipher lines at about images 43,
152, 165, 193, 234, 302, 315, 370, 383), decoded once with the full key before it is read.


## Merge with hopken1739 considered (10 Dec 2026)

The maintainer asked whether `hopken1735` (R0003581) and `hopken1739` (R0003582) should be one target, on the rule
one key, one folder: merge only if they share a key. They do not, on present evidence: of the 122 groups valued in
both key tables, 58 agree (his 1000 = k, ours c; 1021 = f, ours fensive). Same code family, different key state, so the
two folders stay separate. Revisit if a revised key shows the disagreements are fitting errors.

**24 Dec 2026 (Brice Dudout, with Claude agents):** revisited with the values of PR #3553. A table made only from glosses of R0003582 reads
358 of 505 glossed words (70.9%) of the 1736 and 1738 letters of R0003581 exactly (best of 1,000 permutations: 16), and 178 of 218 common
codes agree. The evidence is now for one code; the folders are left as they are for the maintainer. See `one_code_test_dudout/`.

## Transcription doubts

- 00171L (round 37, own transcription): the group read 1481 is doubtful (the third digit is unclear on the scan).
- The contributor's nine images have not been compared with the scans group by group here.

## Remaining gaps

- The bare spans of the other six images: decoded, not cut into words (00110-00112L divided by the contributor; recounted round 31: in 9 of 22 spans the reading departs from the frozen key with no mark) - blocker: open-codes
- The 5 Dec key's long fitted values (1616 rtkiörde, 1249 klago, 1015 ftor ...) need splitting and the bare spans replaying - blocker: not-attempted
- Image 00170 (3 March 1736): 93 of 101 cipher words read with the frozen key, 6 words each with one code first met there, 2 holes - blocker: open-codes
- Code values he marks by context only (rare codes shown in brackets in `avkodning_1735_nov17.txt`) - blocker: open-codes
- Image 00171 left page (round 37): 44 read of 61 cipher words with the frozen key, 12 probable (long fitted values), 5 unread (3 codes not in the key) - blocker: open-codes
- The rest of volume I/9/20: paged in round 37 (glossed and bare pages listed there); 00171R, 00172, 00364-365 and 00370R-372L were transcribed and decoded on 24 Dec 2026 (last section); still not done: the clear pages of letter B, the other glossed pages, and a trial of the 100 added values on another page - blocker: not-attempted
- Whether the key of this volume continues into R0003582 (58 of 122 shared groups agree) - blocker: no-key-material
- Transcription not compared with the images by a person - blocker: needs-physical-access

## Escalation

- [x] siblings: `hopken1739` (R0003582) and `hopken1740` read here; key tables compared (58 of 122 shared groups the same).
- [x] clear pages: the interlinear gloss of 00110-00111 is already used by the contributor's key (471 tokens).
- [ ] known keys: none found beyond the sibling volumes; no Riksarkivet key volume checked.
- [x] retry (round 31): the 131 bare tokens of 00110-00112L recounted against the frozen key; departures listed, count not adopted.
- [x] retry (round 37): image 00171L transcribed and decoded once with the 5 Dec key unchanged, z +4.08, 44 of 61 words strict.
- [x] retry: fresh held-out decode of image 00170 (3 March 1736) with the 5 Dec key unchanged, 248 of 258 groups valued, beats 1,000 shuffles (round 28).

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of nine images, the key table, the held-out tests and the decode of
00110-00112L. The contemporary interlinear gloss in the volume is the plaintext used.

## Bare pages 171R-172R, 364-365 and 370R-372L (24 Dec 2026, KubaFracek)

Work by KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz. The key is Viktor Kvant's of
5 Dec 2026, unchanged; the volume was paged in round 37. Files in `verification_kubafracek/`. No person has compared the
transcription or the gloss reading with the scans.

**Main result: the key holds on these pages, and both letters exist twice in the volume, the second time with the chancery's
gloss.** The pages are therefore not unread in the archive. The gloss is used here as an answer key.

| letter | bare copy | glossed copy |
|---|---|---|
| A, Höpken and Carlson to the King, Pera, 3 March 1736 (the glossed copy is dated 4/15 March) | 169R-172R | 173R-177L |
| B, the same to the King, 12/23 February 1738 | 361-374 (cipher on 364-365, 370R-372L) | 334R-356 (cipher on 336R-338R, 353R-355R) |

Round 37 lists 373 among the bare number pages; from 372L line 16 on, 373 included, the text looked clear at overview size.

**Order of the work.** Transcription, decoding with the frozen key, a word reading, SHA-256 of these files, then the glossed copy.
This order rests on our own record. Seen before the reading: thumbnails of the volume (a few gloss words of letter B can be made
out), the glossed opening of letter A (173R: 1195 Said Effendi, 1523 bu), and the contributor's own notes, which suggested 1684 = fred.
SHA-256: `blind_transcription.txt` 1832654153fb331a37c4c7b8ab3997f6e67403f12b049b3914d511d87d4098be, `reading_blind.txt`
f89024174a2d1361c0a808f76e0d22f1b9a03a42b26e2aa51bfd1f0d39330c2a.

**Transcription.** 1,197 groups (A 384, B 813). A second pass by the same reader over 371L and 172L: 290 of 290 groups with the same
digits, 289 with the same mark (`compare_passes.py`). It is not an independent reader.

**Marks.** A ring over a group turns the a or o of its value into å, two dots turn it into ä or ö: 1327 ma, 1327 with ring må. Letters
written behind a group belong to the word (1407 + e = *eller*). `profile.json` had `diacritics.used: false`; corrected at the review of
PR #3553.

**Frozen key alone** (`decode.py`): 1,093 of 1,197 groups have a value (91.3%); it beats 1,000 of 1,000 shuffles, z = +5.80 (A +4.73,
B +5.60). The letters model is a small one built from the clear Swedish of these letters and the volume's glosses, because the corpus of
`sv-modern` could not be downloaded on this computer; the z values cannot be compared with those of rounds 28 and 37.

**Word reading before the gloss** (`score_blind.py`; sure = the frozen key gives the word, apart from marks and doubled letters):

| | words | sure | probable | unread |
|---|---|---|---|---|
| A | 166 | 119 (71.7%) | 43 | 4 |
| B | 343 | 218 (63.6%) | 102 | 23 |
| both | 509 | 337 (66.2%) | 145 | 27 |

**Against the gloss** (`compare_gloss.py`, `gloss_compare.tsv`; four words have no gloss):

| | glossed | same | another form | different |
|---|---|---|---|---|
| sure | 335 | 320 | 12 | 3 |
| probable | 143 | 119 | 13 | 11 |

- The three sure words that differ: *stor* (gloss *god*, 172L line 6, where the glossed copy seems to have another group), and two wrong
  word divisions (*froideur*, *courieren*).
- Most of the wrong probable words are one mistake with consequences for the sense: **1684 is *alliance*, not *fred***, and 1586 1584 is
  *commerce tractat*. Said Effendi and Bonneval speak of a commercial treaty and a defensive alliance, not of a peace. The contributor's
  later suggestion 1684 = fred (round 28) falls with it: on 170 the gloss has "perpetuelle alliancen".
- The same reader read the gloss, knowing the reading, so a doubtful gloss word may have been seen as agreeing.

**Additions** (`additions.py`, `key_additions.tsv`; the frozen key file is untouched): 100 values, 61 for codes not in the key, 39 changed or
shortened (1615 ss, 1616 rt, 1675 am ...). (The script
prints 101 and 62: it also counts 1014 = tt, which no word of the reading uses.) 42 are used in at least two different words under the gloss, 57 in one, and 1 (1361) has
no gloss. Of the 507 words of the corrected reading (`reading_v2.txt`):

| | words | frozen key | with additions | irregular |
|---|---|---|---|---|
| A | 167 | 120 (71.9%) | 158 | 9 |
| B | 340 | 215 (63.2%) | 317 | 23 |
| both | 507 | 335 (66.1%) | 475 (93.7%) | 32 |

The additions were made from these pages, so the last figures are no test. The same values shuffled among their codes give 1.1 further words
on average (at most 12 in 200 shuffles), against 140. The irregular words are abbreviations (*ambassadeur* as 1675 1457 1615), letters
behind a group, and slips that both copies share (*obligera* with 1118 *wi*, *till* with 1338 *ker*).

**Check against `hopken1739/key.tsv`** (maintainers, 24 Dec 2026, proposed by Brice Dudout in the review of PR #3553). That table comes from
the French gloss of another volume (R0003582). It has 47 of the 100 codes, and 27 of these have exactly the same value (1684 = *alliance*
among them); the same values shuffled among the 47 codes agree at most 5 times in 1,000 shuffles (mean 0.7). Of the 20 codes marked *confirmed*
there, 17 agree; 1656 (*fri*, there *le*), 1674 (*tret*, there *tre*) and 1695 (*sy*, there *fi*) do not. So the additions as a whole have
support from outside these pages; it does not prove each single value.

**Texts.** `letter_A_1736_sv.txt` and `_en.txt`: letter A whole; 170 and 171L there come from the gloss and clear text of the glossed copy, read
once. It fills the holes of rounds 28 and 37 (170: *wördnad*, *hyser*, *bedt*;
171L: *förtroende*, *amusera*, *desse ambassadeurer*, *credit*). `letter_B_1738_sv.txt` and `_en.txt`: only the
cipher passages of letter B with the clear text around them.

`python docs/_check_reading.py --file` gives clean shares of 0.107 (A) and 0.016 (B): its Swedish word list does not know much of the spelling
of 1736. `fraction_read` and the outcome are unchanged.

**Not done:** the clear pages of letter B (361-363, 366-370L, 372R-374); a group by group collation of the two copies; the additions tried on
another page of the volume; the other glossed pages; a second reader; `replay/replay_00170.py` could not be run here (same missing corpus).
