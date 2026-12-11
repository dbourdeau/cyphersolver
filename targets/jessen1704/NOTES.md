# Thomas Balthasar von Jessen (Cracow) to Frederick IV of Denmark, August 1704: the enciphered Latin "Project eines neuen Tractats zwischen Dania et Polonia" (catalogue 4936; key shared with 4236, 4237)

Status: in progress (read in part, 445 read of 482 cipher words of 4936, 92.3%; the unvalued codes may be valued from other
glossed Jessen despatches, not yet searched; 4236 and 4237: the two witnesses collated and the glossed passages marked
against the key in round 37, `collation_4236_4237/`, not yet checked on the images; see Remaining gaps)

Copenhagen, Rigsarkivet, Tyske Kancelli, Udenrigske Afdeling (TKUA), Polen B no. 27 (71-27), image set 262319:

| catalogue | what | images | cipher |
|---|---|---|---|
| 4936 | unsigned, undated Latin treaty draft in cipher, 3 pages | frame 290 right, 291 left and right (api.rigsarkivet.dk images 49100116, 49100117) | 1,239 groups and signs, 169 clear words (measured, `transcription_4936.txt`) |
| 4236 | Jessen to Frederick IV, Cracow, 13 Aug 1704 | frames 268-271 (49100094-49100097) | 769 agreed numeric groups (PR #1649, `contributor_dudout_4236_4237/`) |
| 4237 | Jessen to Frederick IV, Cracow, 16 Aug 1704 | frames 287-289 (49100113-49100115) | cipher on 49100113 right and 49100114, code 1302 twice on 49100115 (PR #1649) |

One nomenclator (codes 2 to about 1302, letters, syllables in alphabetical order, words and names) across the three, as
far as the glosses show: one key, one folder.

**From issue #1609 by Precatio (Viktor Kvant, with Google Gemini through Google Antigravity and Python scripts),
9 Dec 2026.** His issue text and his data comment are kept in `contributor/` unedited (`issue_1609_body.md`,
`issue_1609_comment.md`, and split out: `4936_D.txt` his transcription, `4936_mechanical_decode.txt`,
`nyckel_vittnad.tsv` the key from the glosses, `nyckel_tillagg_4936.tsv` his additions, his reading and translation).

## What he reports

- **The duplicates.** The separate duplicate volume of the same series, image set 261461, carries "Duplicata" copies of
  Jessen's despatches of 13 August (frames 48926766-48926770 left) and 16 August (48926770 right-48926772) with a
  complete decipherment of the time between the lines. So catalogue 4236 and 4237 are deciphered in their duplicates.
- **The identification.** In the 16 August despatch (duplicate 48926770 right) Jessen writes that the King will receive
  "hiebey das jenige Project ... wovon damahls Erwehnung geschehen. Ich habe solches selbst in Ziffern gesetzt und folgl:
  von Wort zu Wort in die Feder dictiret, damit niemand von meinen Domestiquen etwas erfahren könne". The first line of
  4936 decodes "Project eines neuen Tractats zwischen Dania et Polonia": 4936 is that enclosure, enciphered by Jessen.
- **The key** (301 values) from the German and French glosses in 261461, with no value from 4936; 56 more values added
  from 4936 (syllables of the alphabetical part, names in Latin).
- **His tests** (contributor's record, not frozen in the repository): a German held-out despatch (87.3% coverage, z +5.98
  against 1,000 permutations), and on 4936 the gloss-only key (78.0% coverage, la17 z +6.62), plus a five-vowel syllable
  table (86.7%, z +9.77), and the full key (98.7%, z +11.41).
- **The reading**: a draft offensive and defensive treaty between Frederick IV and Augustus II with the Republic of Poland,
  a three-month delay before Denmark declares war on Charles XII, no separate peace, Prussia to be drawn in, the Tsar's
  guarantee, and separate (by the gloss on 1036: secret) articles on the territories each side has lost to Sweden. His count: 378 sure, 4 probable,
  15 holes of 397 cipher words, 96.2% (95.2% with probables as holes).

## Checked here (round 30, 9 Dec 2026)

- **The pages are as he says.** Frames 49100116 (right page) and 49100117 seen: three pages of dot-separated groups with
  clear Latin phrases ("ullo unquam tempore", "sive conjunctim sive separatim", "per expressum"), no gloss. The duplicate
  48926770 seen: right page headed "Duplicata", "Zu folge meiner allerunterthänigsten relation vom 13 dieses", with
  929 glossed "Project", 683.2.455.529 "hiebey das jenige", and "solches selbst in Ziffern gesetzt ... von Wort zu Wort
  in die Feder dictiret ... damit niemand" between the lines, as quoted. The identification holds.
- **The key was not fitted to 4936.** 301 of the values come from the glosses of other despatches; the Latin of 4936
  comes out of German-gloss values (Project, Tractat, Dennemarck/Dania, König in Pohlen, Czaar, and the syllables).
  The 56 added values and the two widened here are from the text read, graded C/I. One of them, 1036 "separat", is contradicted by a gloss (1036 = secret, see Sibling search).
- **Transcription: seven groups corrected on the image** (Transcription doubts below). Two of them change readings:
  P1_32 912 (pa) gives *pacem*, P2_04 14[bar] and 944 give *descendet* and *quibuscunque*, P2_29 13 gives *certis*,
  P3_18 1051 gives *quantum*.
- **Two key values widened.** 325 glossed "com" stands for *commun-* in all five places in 4936 (communia, communem,
  communibus, communicabit, communis), and 919 glossed "par" for *part-* in all six (parte four times, altera parte,
  participes). Both written into `key_jessen1704.tsv`, so the decryption gives the words.
- **The count does not reach the read bar.** His 378 "sure" words include about twenty where his reading departs from
  what the key gives for the groups as written: *renovanda* (decode renovandd), *amicabiles* (amic + 18[bar]),
  *communem* (commun-et), *ab* (ac), *conditiones* (condition-et), *sibique* (s-bi-que), *expromissio* (expromitsio),
  *sancte* (sacte), *auxilio* twice (auxili-t), *scopum* (cosum), *ut* (ur), *suppetias* (sudpetias), *copiarum*
  (copiopum), *hos* (hoc), *quae* (qun), *reservatur* (reservaiur), *altera* (altira), and *necessarium* where the key
  gives *necessum*. Some may be slips of Jessen's pen, some misreadings of the image; until settled they are holes. The
  two dropped syllables around [30] (*sic s [30] d to huic*) were not marked in his reading.
- **Recount** (cipher words only, clear words marked ⟨⟩ in `reading_4936.txt`, holes by words): **445 read of 482
  cipher words, 92.3%** (`research/reading_audit/v10_relabel.py`); 37 holes = 16 unvalued codes, 4 probable words, 17 words with a letter the key does not give.
  Read in part.
- **His permutation tests** were run and measured by him; nothing was frozen in the repository before measuring, so they
  are the contributor's record (README Conventions, held-out tests, 27 Nov 2026). The reading itself is the stronger
  evidence: coherent treaty Latin, clause by clause, from gloss values.
- **Prior art.** The catalogue vetting of 4936 (8 Dec 2026) found no reading in DECODE, Cryptiana, Lasry's lists or
  the literature; nothing further found here. He states that he opened no file in `targets/`. No earlier decipherment
  of 4936 is known; the Danish chancery's own decipherment of it, if one was made, is not in 261461 by his search.

## Sibling search (round 30, second pass, 9 Dec 2026)

Searched for the 15 unvalued codes (538, 30, 934, 322, 781, 1032, 189, 195, 86, 567, 188, 198, 190, 738) and the
barred 18, 5, 28, taking a value only where a gloss of the time stands on the same code:

- **Unit 261461** (703 images; "1704, 1711-14, 1733, 1748 Duplicata ... Jessen, Schack, Thomas Wilhelm v. Jessen,
  Bernstorff, St. Saphorin"): contact sheets of every 12th image, and of every image 1-48; only images 1 to about 140
  are Jessen's 1704 duplicates (the rest are later envoys and other keys). Glossed cipher pages read group by group:
  images 9 (both pages), 10 (both), 21 (right), 23 (both), 24 (both), 30 (both), 38 (both), 13 half-pages, about 400
  glossed groups. None of the codes searched for occurs. Images 11-12, 15-17, 29, 32, 35-37, 39, 44-46 and 49-115,
  126-140 also carry glossed cipher and were not read.
- **Unit 261420** (TKUA Polen B Nr. 28, 1705, 459 images): contact sheet of every 20th image; image 21 (left) read in
  part. It also carries glosses of the time in the same key; not searched further.
- **Found:** image 24 left (frame 48926674) glosses 1036.2.804 "secrete correspondence", so **1036 = secret**, not the
  "separat" the contributor took from 4936. The separate articles are *articuli secreti* (P2_27), *articulos secretos*
  (P2_31), *secretis articulis* (P3_23). Key, decryption, reading and translation corrected; the count does not move.
- Also seen: 930 glossed "proposition" (image 38 right), so 934 (alphabetically next, between 931 propon- and 936
  Puissance) is in the propos- range; *propositionibus* stays a guess, not counted.

Result: no unvalued code found in the pages read. The read share stays 445 of 482 cipher words (92.3%).

## 4236 and 4237: transcription and decode (PR #1649, Brice Dudout, 9 Dec 2026)

Brice Dudout (with Claude agents) transcribed the cipher of both despatches twice, blind and without the key
(`contributor_dudout_4236_4237/transcription_pass_A.txt`, `_B.txt`), kept the 1,096 positions where the passes agree and
left the 72 where they differ as holes (`prereg/transcription_consensus.txt`, RFC 3161 stamp, DigiCert, 9 Dec 2026
20:30:47 GMT, before the key was applied), then applied `key_jessen1704.tsv` unedited (`decryption_4236_4237.txt`). His
measure (`measure_out.txt`, one run): 94.3% of the 1,031 agreed numeric groups carry a key value; a letter-bigram score
against the clear German of the same letters, -2.555 per character against -2.707 for the best of 200 key shuffles (z +4.9).
He states the caveat himself: the key comes from the deciphered duplicates of these very despatches in 261461, so this is
no independent test of the key. Glosses of the time stand on 49100095 only (partial); 49100113 left is a clear Latin page.

Checked in the round-32 review (9 Dec 2026):

- Counts recomputed from the consensus file and the key: 1,168 positions = 1,031 numeric groups + 72 disputed + 65 other
  signs (X, barred groups); 59 numeric groups (51 distinct codes) have no key value; 972 of 1,103 positions (88%) carry a
  value, as he says.
- **Not a reading yet.** The decryption is the key output group by group, in syllables, with `?` and `[code]` holes in
  almost every line ("König in Pohlen mit Patkul gantz über den [629] ge s pa [X] t diese r mit den Muscowitischen ?
  Trouppen ? den Czaar ? die von ihm ? be e ? ? it ? ? alle ? der [654] ..."). There is no count by words, no reading made
  into sentences and no English translation (README Conventions, "A reading must read"), so both despatches are filed as
  decoded, not read, and are outside the target's count; the contributor's "read in part" is not taken over.
- **The route to a reading is in 261461.** The duplicates of both despatches (frames 48926766-48926770 left for 13 August,
  48926770 right-48926772 for 16 August) carry the complete decipherment of the time between the lines (issue #1609; the
  round-30 review saw 48926770). Transcribing those glosses gives the text (read from existing decipherment), settles the
  72 disputed positions against the key, and may value some of the 51 open codes for 4936 as well. Not done here: the
  Rigsarkivet image API did not answer this session (connection reset), so neither the 72 disputes nor the duplicates were
  looked at.
- The 59 unvalued groups and the 72 disputes are open; the barred groups and X signs are as transcribed.

**Two contributors on 4236 and 4237.** Viktor Kvant transcribed the cipher and the gloss of the time of the two
*duplicates* (set 261461, passage by passage; issue #1609 follow-up, filed in the same round under
`contributor/r31_2026-12-09/`, maintainer branch review32-n), and Brice Dudout the cipher of the *originals* (set
262319, this section). They are different witnesses of the same despatches, so differences can be copying differences
as well as misreadings. Compared here by sequence alignment (difflib, both files as filed, 9 Dec 2026, not on the images):

- 4236: originals 876 positions, duplicate 868 groups; 791 positions identical in the alignment. 51 of Brice Dudout's 59
  disputed positions (`?`) in 4236 fall one-to-one on a group of the duplicate, so the duplicate and its gloss can settle
  them. 21 other one-to-one differences, mostly a 0/3/6/7 or 2/7 digit (1105/1165, both *zu*; 876/816; 523/573; 873/813;
  658/958; 527/522; 1117/1137); which witness or which reader is right needs the images.
- 4237: the originals file has 292 positions, the duplicate 560 number groups in 37 passages (608 tokens); 250 positions
  identical, 9 of the 13 disputes fall on a duplicate group, 21 other differences (again 1105/1165, 560/500, 564/504,
  1167/1107, 367/307 ...). The duplicate carries about twice as much cipher as the originals file: either part of the
  original's cipher (49100113 right, 49100114) was not transcribed, or the duplicate holds passages the original has in
  clear; to be checked on the images.
- Neither transcription was compared with the images here (Rigsarkivet API refused through this session's proxy). The
  reading of 4236 and 4237 is best built from the duplicates' glosses (Kvant's files) with Dudout's originals as the
  second witness for the cipher.

## Round 37 (10 Dec 2026): collation of the two witnesses of 4236 and 4237

Folder `collation_4236_4237/` (`collate.py`, output in `counts.txt`). Viktor Kvant's transcription of the duplicates
(261461, cipher and gloss of the time, `contributor/r31_2026-12-09/`) aligned group by group with Brice Dudout's two
blind passes of the originals (262319, PR #1649: passes A and B and their consensus), both decoded with
`key_jessen1704.tsv` unedited (all its entries, the signs x = n, alpha = s, + = n, t = r and the barred groups
included). Not compared with the images: api.rigsarkivet.dk does not answer through this session's proxy (a session
problem, not an outside blocker).

- `collation_4236.tsv`, `collation_4237.tsv`: one row per aligned position (duplicate image, passage, group and value;
  original frame, consensus, pass A, pass B and value; status; for a difference, whose value is found in the letters of
  the passage's gloss, as a hint for the image check).
- **4236** (original 876 positions, 59 disputed; duplicate 868 tokens, 800 number groups): 792 identical; of the 59
  disputes, 44 are settled by the duplicate (pass A 5, pass B 39), 7 have neither pass's group, 8 fall where the
  duplicate has nothing; 20 one-to-one differences (the gloss's letters fit the duplicate's value in 10, the
  original's in 5 (523 di in *beschuldigt*, 1117, 1013, 819, 10), both in 3, neither in 2); 5 groups only in the
  duplicate, 5 only in the original.
- **4237** (original 292 positions, 13 disputed; duplicate 608 tokens, 560 number groups): 250 identical; 6 disputes
  settled (A 2, B 4), 3 open, 4 where the duplicate has nothing; 21 differences, 10 of them 1105/1165 (both *zu*) and
  others where both values fit the gloss (12 both, 3 duplicate, 5 original, 1 neither); 328 duplicate groups have no
  counterpart: the originals file stops short of most of the duplicate's cipher (or the original has those passages
  in clear), as round 32 found.
- `reading_4236.txt`, `reading_4237.txt`: the gloss of the time passage by passage, every word the key does not give
  from the duplicate's groups marked [word], words of the gloss with nothing under them in the decode (articles the
  glossator supplied) marked <word> and not counted, the clear context of each passage in «» as the files give it.
  **4236: 393 of 517 gloss words given by the key (0.760), 398 (0.770) when the original's group is taken where the
  witnesses differ; 4237: 205 of 332 (0.617), 209 (0.630).** Most holes are words over an unvalued code (51 codes in
  4236's originals, 42 groups of the duplicate of 4237 without a value), inflections where the key gives another form
  (den for dem), and syllables the key spells differently.
- The gloss transcription itself has 2 unread marks in 4236 (532 words) and 4 unread or supplied marks in 4237 (348
  words): as a decipherment of the time the passages are almost complete, but the clear text between them is not
  transcribed in the files and neither witness is checked on the images, so both letters stay decoded, not read, and
  outside the count.

## Holes

Unvalued codes (16): 538 (P1_18, *est [538]turus*; between 534 defensiv and 541 die, so *denunciaturus* "will declare"
is possible), 30 (P1_02 in *[?foedera]*, P1_25), 934 (P2_04; between 931 propon- and 936 Puissance, so
*propositionibus* is possible), 322, 781, 1032 twice, 189, 195, 86, 567, 188, 198, 190, 738. Probable words (4):
*foedera*, *eorum*, *foederis*, *istarum*. Words with a letter or syllable the key does not give (17): listed above.

## Transcription doubts

- 538 (P1_18) - read: 538 (his 938); checked: image, decode; the first digit is a clear 5 on 49100116.
- 912 (P1_32, second one) - read: 912 (his 942); checked: image, decode; blotted, but the middle stroke is 1, and *pacem* follows.
- 367/368 (P1_33) - read: 368 as he has it; checked: image, decode; third digit blotted on 49100116, the sense wants 367 (*ab*); left as transcribed, *a[b]* is a hole.
- 14[bar] (P2_04) - read: 14[bar] (his 14); checked: image, decode; the stroke is visible on 49100117, *descendet*.
- 934 (P2_04) - read: 934 (his 938); checked: image; last digit a 4 like the 4s around it.
- 944 (P2_04) - read: 944 (his 942); checked: image, decode; *quibuscunque*.
- 13 (P2_29) - read: 13 (his 18); checked: image, decode; *certis*.
- 1049/1048 (P2_28, last group) - read: 1049 as he has it; checked: image; the group runs into the gutter of 49100117, last digit not legible; *alt[e]ra* is a hole.
- 1051 (P3_18) - read: 1051 (his 1057); checked: image, decode; *quantum*.
- 18[bar] (P1_07, P1_15), 5[bar] (P3_01, P3_10), 28[bar] (P3_02), 14 (P3_19), 20 (P3_16), 879 (P3_17), 6 (P3_24) - read: as he has them; checked: image; the image shows what he transcribed, so these are the encipherer's, and the words stay holes.
- The rest of the 1,239 groups were not compared one by one with the image here; his two-reader comparison (97.9% agreement, 25 differences adjudicated) is his record.

## Round 32 (9 Dec 2026): the duplicates of 4236 and 4237, and his sibling search (PR #1636)

Files: `contributor/r31_2026-12-09/` (`dup_4236_48926766_48926770L.tsv`, `dup_4237_48926770R_48926772.tsv`,
`jessen_1704_r31_sibling_search.md`, README, SHA256SUMS).

- **The duplicates.** Passage by passage, cipher and gloss of the time: 4236 (13 Aug 1704), 89 passages, 800 number
  groups; 4237 (16 Aug 1704), 37 passages, 560 number groups. `dup_check.py` (output `.out`) applies this folder's key to
  them: mean letter ratio to the gloss 0.88 and 0.83, five passages under 0.6. The key was rebuilt from these same
  glosses, so this shows his files are consistent, not that the key is right. Neither file was compared with the
  images here: api.rigsarkivet.dk failed through this session's proxy on 9 Dec 2026 (a session problem, not an outside
  blocker). Before 4236 and 4237 can leave the catalogue as read from their decipherments of the time, a sample of
  passages has to be compared with the duplicate images and with the cipher of the originals in 262319 (frames 268-271,
  287-289), and both letters written up in this folder (one key, one folder).
- **30 = ae/oe** (his find, 261461 image 44 right, frame 48926694, line 2: `918 30 473 914 1047 x 1048 13` under the gloss
  "praecipitanter"). If it holds, *foedera* (P1_02) and the word in P1_25 come out of the key, under the stated æ/œ
  convention. Not seen here (the image would not load); not counted yet.
- **Bracketing glosses** he reports from images 12-44: 191 Cosaquen, 197 Curland, 534 defensive, 731 jalousie (not 781),
  939 rechnung, 1031 subsidien, 1034 succes/succurs, 1035 summe(n). They narrow 188-198 and 1032 but give none of the
  unvalued codes. His negative log: none of 86, 188, 189, 190, 195, 198, 322, 538, 567, 738, 781, 934, 1032 or the barred
  5, 18, 28 is glossed on images 11, 12, 15-17, 29, 32, 35-37, 39, 44-46.
- Count unchanged: **445 read of 482 cipher words (92.3%)**.

## Remaining gaps

- unvalued codes 538, 30, 934, 322, 781, 1032, 189, 195, 86, 567, 188, 198, 190, 738 - blocker: open-codes; none
  occurs in the 261461 glosses the contributor used (images 116-125) nor in the 13 glossed half-pages of 261461 read
  here (images 9, 10, 21, 23, 24, 30, 38); the other glossed pages of 261461 (1704) and of 261420 (1705) not read
- four probable words (foedera, eorum, foederis, istarum) - blocker: open-codes; depend on 30 and on groups whose
  value does not fit
- seventeen words where a group's value does not fit - blocker: open-codes; renovanda, amicabiles, communem, ab,
  conditiones, sibique, expromissio, sancte, auxilio x2, scopum, ut, suppetias, copiarum, hos, quae, reservatur,
  altera; the image shows most groups as transcribed (encipherer's slips, or barred values 18[bar], 5[bar], 28[bar] not
  yet known); P1_33 and P2_28 are blotted or cut
- 4236 and 4237 - blocker: workable; duplicates transcribed by Viktor Kvant (round 32, `contributor/r31_2026-12-09/`),
  originals transcribed and decoded by Brice Dudout (PR #1649), collated and marked against the key in round 37
  (`collation_4236_4237/`: 4236 393/517 gloss words given by the key, 4237 205/332); neither compared with the images
  (api.rigsarkivet.dk refused through this session's proxy): rule the 22 disputes the duplicate does not settle and the 41 differences on the
  frames, transcribe the clear text between the passages, then read both letters from the glosses; their catalogue
  entries are not yet closed
- 30 = ae/oe (contributor, 261461 image 44 right) - blocker: workable; the image would not load through this
  session's proxy on 9 Dec 2026; check it, then *foedera* (P1_02) and P1_25 can be recounted

## Escalation

- [x] siblings: 261461 images 9, 10, 21, 23, 24, 30, 38 read (no unvalued code; 1036 = secret found); images 11, 12,
  15-17, 29, 32, 35-37, 39, 44-46 searched by the contributor (round 32: 30 = ae/oe reported, not yet seen here); 261420
  sampled; images 49-115 and 126-140 of 261461 not read.
- [n/a] clear-pages: 4936 has no clear copy in 261461 by his search; the clear Latin phrases are used.
- [x] known-keys: the key is the one of the glossed Jessen despatches; lead 3948 (Brice Dudout's table for units 262319
  and 261420) has the same values where they overlap (151, 175, 1052, 1302).
- [ ] print: no edition of a Danish-Polish treaty draft of August 1704 searched here.
- [x] key-rebuild: 325 and 919 widened; alphabetical bracketing suggests 538 denuncia-, 934 proposit- (not counted).
- [x] retry: reading, decryption and count rerun with 1036 = secret; no hole changes.
