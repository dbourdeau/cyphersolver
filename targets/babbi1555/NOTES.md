# babbi1555: Francesco Babbi's figure cipher, Ferrara to Cosimo I, 1551-55 (lead 2347)

Status: read in part, open avenues. Since 1 Jan 2027 the two bare pages read as sentences: 445 c. 386, 106 of 116 words (91.4%), and
402 A c. 675, 167 of 175 (95.4%), with the round-4 key in `round4/`. **Most of the key values that made this possible were first published by Jason Alan Merchant** (issue #1650, 10 Dec 2026,
`lead2330/`): with the round-2 table and those values alone, on the corrected copies, 266 of the 291 words read; the values added here bring it to 273. Merchant published no reading of these two pages. Gabbrielli's table of 1865 (DECODE R6095), seen only afterwards, agrees with 43 of the 48 values and fills nine open signs: with it 284 of the 291 words read (97.6%). The two counts are kept apart. Of the two leaves of lead 2330 (Jason Alan Merchant), 427 c. 48r is read and
c. 237r is decoded, not read. The three counted texts together: 364 of 392 words (92.9%). Page: https://cyphersolver.com/babbi1555.html. Start with `round4/NOTES_round4.md`; the sections below, written on 28 Nov and 10 Dec 2026, describe rounds 1 and 2
and keep their own counts (75 of 120 and 109 of 175 words). Independent AI check; no person has compared the readings with the scans.

Rounds 1 and 2: key partly recovered from the decipherments of the time (445 cc. 367/368, 444 cc. 126/127) and
tested twice under plans frozen and stamped by FreeTSA before each run. The first test passed its rule only thinly.
The second test's rule was chosen after round 1's result had been seen, and it uses a different measure (slip
similarity); under it the second test passed clearly. With those tables the bare pages gave phrases with holes in most lines.

AI agents (Claude Opus 5.5) did all of this work on 28 Nov 2026. One lead agent, three helper agents and one
independent AI reviewer of ours (below) worked between about 17:00 and 20:10 UTC; the packaging agent's marking pass
of the readings and its recount ran until about 23:10 UTC; a second AI agent applied the fixes of a cold check
(another AI agent of ours) from about 23:30 UTC. **No person has checked any of it**: not the
transcriptions, the slip readings, the alignments, the tables, the decodes, the readings or the dating argument.
Nothing here was published before this folder. Times are UTC; the lead agent's notes were kept in Eastern time
(UTC-5).

## Results, in the order they were registered

1. **Round 1, plan frozen and stamped by FreeTSA at 18:25:47 UTC** (`freeze/babbi/PROTOCOL_babbi.md`, manifest
   `freeze/babbi/MANIFEST_babbi_freeze.txt`, 26 files, SHA-256
   `9dd9456ef887ffed6502a135d592814f3d6c5a198bf5dc2c53df90a13ac62e29`). Table built from 445 c. 368 against its
   decipherment slip c. 367; held-out page 444 c. 127.
   - The pass rule was a word measure: W, the share of decoded letters that fall in Italian words of the upstream
     list `lang/lexicons/it.json.gz`, at least 0.70 and above the best of 1,000 shuffled tables.
   - **It passed only thinly: W = 0.938 against a control best of 0.923** (mean 0.695). The measure barely separates
     the real table from shuffled ones: with this large word list, short words are easy to find in any string.
   - Reported, but not part of the rule: the similarity of the decode to the reading of the slip 444 c. 126r (a
     difflib character ratio) was **0.707 against a control best of 0.282** (mean 0.158)
     (`freeze/babbi/step_test_444_127.txt`).
2. **Round 2, plan frozen and stamped by FreeTSA at 19:36:28 UTC** (`freeze/babbi/round2/PROTOCOL_babbi_round2.md`,
   manifest `freeze/babbi/round2/MANIFEST_babbi_round2.txt`, 20 files, SHA-256
   `74c78ada53c78c35762dc614402133fa2ebb77e19f2af4606d3be2c30109ce32`; the round-2 token stamps the manifest's
   SHA-512, `3fb3b3992e44a80c...`, not this SHA-256; the round-1 token stamps the SHA-256 above). Table extended with
   the 444 cc. 127/126 pair; held-out page 444 c. 113, whose figures had never been decoded, against the interlinear
   words written over them. The 113 gloss shares a few phrases with the 126 slip used in the build ("buona soma di
   danari", "questo Duca", "a quello che habbino a servire"); the two are separate documents, so this is not a leak,
   but such shared phrases help the score.
   - The pass rule was the slip similarity S (matched letters over decoded letters, edit-distance alignment), at least
     0.50 and above the best of 1,000 shuffled tables. This rule was chosen after round 1's thin result had been
     seen. S is a different measure from round 1's reported 0.707, which is a difflib ratio, so the two figures are
     not comparable.
   - **It passed: S = 0.648 against a control best of 0.364** (mean 0.267) (`freeze/babbi/round2/step_test_444_113.txt`).
3. **Also reported in round 2, not in its rule:** a stricter word measure (letters inside words of four or more
   letters) **does not separate the real table at all on this page: 0.533 against a control best of 0.680**. Slip
   similarity is the only usable score for this cipher.
4. **The round-2 extension added only one symbol, 67 = u**, and its votes are tied (o 2, u 2; the value was taken by
   vote order). The round-2 decode equals the round-1 decode on 402 A c. 675 and differs in one place on 445 c. 386.
5. **Two symbols of the round-2 table are tied 2 to 2** and were kept by vote order: 67 = u (o 2, u 2) and y. = b
   (b 2, r 2; in the round-1 table y. had b 2 and no rival, and the 127/126 votes added r 2). Every word they decide on the bare pages is counted as a hole:
   67's one place, 445 c. 386 L01, is `[?u]`; y. decides "obstante" (386 L01) and "bene" (675 L09), now `[?obstante]`
   and `[?bene]`, and the cut word `[?be-]` at the end of 386 L01, already a hole.

The order of plan and run rests on the two FreeTSA tokens: the manifests, which hash the protocols, tables, scripts,
transcriptions and the slip readings used as references, were stamped before each test. The decode scripts
(`freeze/scripts/babbi_decode_bare.py`, `freeze/babbi/round2/b2_decode.py`) are not in the manifests; `rerun.py`
reruns them and their outputs come out byte-identical. Everything else about timing
rests on local file times and the lead agent's notes only:
- the held-out pages were opened before the stamps, but only as figures: 444 c. 127 and 444 c. 113 were transcribed
  blind by the helpers from about 17:12 UTC; the lead agent first read the slip 444 c. 126r at about 18:20 UTC and the
  113 gloss shortly before 19:36 UTC (the gloss file says "about 14:38 EST", but it is in the manifest stamped at
  19:36:28 UTC, so it was written before that); the lead's vetting text, read during the claim check, quotes phrases
  of the 126 slip;
- each test was run once, at about 18:26 and 19:36 UTC;
- the round-2 protocol's header says "about 14:45 EST"; it was written before the stamp, 14:36:28 EST (19:36:28 UTC).
  The file is hashed and was not edited.

## The documents

Archivio di Stato di Firenze (ASF), Mediceo del Principato, Carteggio universale di Cosimo I. The images are public on
the archive's PAD viewer (no login); links are by carta. Images were fetched by curl on 28 Nov 2026 at 2000 px and kept
locally with SHA-256 sums; none is in this folder.

| Page | What it is | Used for | PAD image |
|---|---|---|---|
| 445 c. 368r | Babbi avviso in figures, 9 lines (inventory note 52) | round-1 build | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=604332&ua=445 |
| 445 c. 367r | its clear decipherment slip, 6 lines | round-1 build | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=604330&ua=445 |
| 444 c. 127r | avviso in figures, 17 lines, filed with Babbi's letters of 18-19 Mar 1555 | round-1 test, round-2 build | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=603167&ua=444 |
| 444 c. 126r | its clear decipherment slip, 14 lines (identified in the vetting of lead 2347) | round-1 reference, round-2 build | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=603165&ua=444 |
| 444 c. 113r | Babbi, Ferrara, 28 Mar 1555, 4 lines of figures with small interlinear words of the time | round-2 test | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=603139&ua=444 (lead 2347 gives 18 Mar 1555; 28 Mar is as read on the page by the lead agent, not checked by a person) |
| 445 c. 386r | "Avviso in cifra di [Francesco Babbi]", 14 lines, filed inside his letter of 14 Apr 1555 (cc. 385, 387) | bare page, decoded | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=604368&ua=445 |
| 402 A c. 675r | undated page of figures, 18 lines, filed with letters of 9 May 1551; dark | bare page, decoded | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=540096&ua=991 |

Versos: 386v blank (https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=604369&ua=445); 675v show-through only, no endorsement or date (https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=540097&ua=991).

Figure counts of the settled transcriptions (`python3 targets/babbi1555/count_words.py`): 386r 626 figures in 14
lines, 675r 822 in 18, 368r 369 in 9, 127r 731 in 17, 113r 145 in 4.

## The system (as far as the two pairs show it)

- A figure with a dot below is a one-figure symbol: 0. a, 1. e, 2. i, 3. o, 4. s, 5. t, 6. u/v, 8. d, 9. s, y. b.
- Undotted figures pair into two-figure symbols, in alphabetical order: 10 c, 12 g, 13 h, 14 l, 15 m, 16 n, 17 p,
  19 r (and 1y r). 18 is not in the tables; "cinquanta" on 675 needs 18 = q, which fits the series.
- Homophones: 20 e, 21 a, 24 l, u m, y r.
- Word signs: 92 che, 5y di, 66 questo.
- The writer does not always dot correctly, so the decoder (`freeze/scripts/babbi_lib.py`, a deterministic dynamic
  programme with no language model) lets an undotted figure stand alone at a cost.
- `y` and `u` are the settler's labels for two written shapes not settled as digits (`freeze/transcripts/S_GLYPHS.md`).
- Seen in the 127 alignment but not in either table, because the decoder gives each symbol one value: the dotted
  figures 3. 8. (with 4) for "non" (5 places), a dotted 2 sometimes for "per". The readings mark "non" as a departure.

Tables: `freeze/babbi/table_frozen.json` (round 1, 27 symbols: 24 letter symbols for 17 letters, and 3 word signs;
the frozen protocol, written before the build, says "21 letter values, 3 word values", which matches neither count;
the hashed protocol was not edited) and `freeze/babbi/round2/table_round2.json` (round 2,
28 symbols), both with their votes. `key.tsv` lists the round-2 table with its votes.

## Who did what

- **Transcription.** Helpers A and B (Claude Opus helper agents, about 17:12-17:50 UTC) transcribed the five cipher
  pages blind and independently, figure by figure with dots, under `freeze/helper_brief/TRANSCRIBE_BRIEF.md`. Neither
  saw a slip. By helper C's own counts (the `COUNT:` line of each `S_*.txt`) they disagreed in 49, 108, 28, 69 and 97
  places (368, 127, 113, 386, 675): 351 in all, many of them one shape given different digit names. The machine
  difference files `freeze/transcripts/DIFF_*.txt` have 104, 180, 56, 158 and 208 lines (706); a line there is a
  character difference, not a disagreement, and one disagreement often spans several lines. The interlinear words on 444 c. 113 were visible on that
  image; all three helpers say they did not use them.
- **Settling.** Helper C (Claude Opus, about 17:55-18:22 UTC) ruled on the disagreements on the images and fixed one
  label per shape (`freeze/transcripts/S_*.txt`, `S_GLYPHS.md`): 317 of the 351 disagreements settled, 34 still open
  (3, 6, 5, 6 and 14).
- **Everything else** was done by the lead agent (Claude Opus 5.5): reading the slips and the 113 gloss, working out
  the system, the hand alignment of the 445 pair, both protocols, the builds, the tests and the readings.
- **Independent AI check.** An AI agent of ours, Claude Opus 5.5, which did none of the work above, checked it on
  28 Nov 2026, 19:42-20:07 UTC (14:42-15:07 EST). It read the slips from the images before opening the agent's
  readings, spot-checked 20 figures on each bare page against the images (seeds 1555 and 1551: 20 of 20 agree on each)
  and decoded the Corsica passage by hand. Its draw was 4 lines per page, then 5 figures in each: 445 c. 386 lines 1, 6,
  11 and 12; 402 A c. 675 lines 2, 5, 13 and 18. Its report gives the token positions only for the places it was less
  sure of (386 L11 token 1; 675 L05 token 35, L18 tokens 3 and 27); the other positions were not recorded. Its findings are applied below, in new files only. It is not a person.

## Readings of the bare pages

`reading/reading_445_386.md` and `reading/reading_402A_675.md`: the round-2 readings of the lead agent (one model
reader), written again in this repository's marks by the packaging agent after checking each word against the round-2
decode. Every departure from the key is marked; nothing was re-read from the image.

- **Measured count of the rewritten files** (`python3 targets/babbi1555/count_words.py`; all words, a word cut at the
  line end counted once, an undivided stretch counted as one hole of unknown extent; a word with a supplied or changed
  letter, or one decided by a tied symbol, is a hole):
  - 445 c. 386: 120 words, 75 straight from the key (49 of three or more letters), 45 holes (12 of them stretches);
    share from the key 0.625;
  - 402 A c. 675: 175 words, 109 straight from the key (52 of three or more letters), 66 holes (29 of them
    stretches); share from the key 0.623.
  These replace the packaging agent's first recount (123/78/45 and 177/112/65), which had two faults found by the cold
  check: `count_words.py` did not join a bracketed cut word such as `[?be-]` to the start of the next line, so some
  continuations counted as words straight from the key (fixed in the script; corrected to 120/76/44 and 175/110/65),
  and "obstante" and "bene", decided by the tied y., were counted as clean (now holes).
- Aside, superseded: the registered round-2 hand count (by hand, words of three or more letters, including some
  fragments split at line ends) was about 60 words straight from the key and 20 holes on 386, about 60 and 24 on 675.
  It is higher than the measured count because the marking pass found departures the round-2 files did not
  mark: on 386 ha{+bb}i twice, ma{+g}gior, de{+l} mondo, stat{+o}, racc{+a}pitusato, r{+a}ro; on 675 {+q}ueste (found by
  the independent check), cin{+q}uanta in L06, ac{+c}orsi, te{+m}-.
- Holes stand in almost every line, so both pages are **decoded, not read**.
- **445 c. 386, sense with all doubts:** its phrases suggest that, notwithstanding what the writer wrote yesterday,
  the news of "la creatione de{+l} nuouo" was received with great displeasure ("ma{+g}gior dispiacere", itself a
  hole); "molta participatione"; "doppo la creatione"; "cose
  di[s]perate"; "gli premeno"; "l'anima". This fits the covering letter of 14 Apr 1555 and the election of Marcellus II
  on 9 Apr 1555, but the word "papa" is not in the decode.
- **402 A c. 675, sense with all doubts:** "impresa di Cor-sica" straight from the frozen key, with no departure
  (confirmed by the independent check, which decoded the figures by hand and checked them on the image);
  "cin{+q}uanta mi{+l}ia scudi" twice; "io mi ac{+c}orsi che costui se lui ua"; "tanto caute che un pas-"; "se puo cosi
  [?bene] a posta se ne indiuinare"; "alla notitia di questo"; "pensassi po-o{+t}er se nuocere".

**"cinquanta milia scudi".** The 14-figure string `1 0 2. 1 6 1 8 6. 0. 1 6 5. 0. u 2. 4 2. 0.` stands twice,
identically (L03 and the end of L06), and L07 opens with `9. 1 0 6. 8 2.` = s c u d i. With the frozen key it gives "ci
n [1 8] u a n t a m i [4] i a". It needs two values the table lacks: 18 = q (fits the series) and an l from the lone
undotted 4. The exact repeat is strong support that it is one real phrase; the two values are still supplied.

**Dating of 402 A c. 675: 1553-55 most likely, medium confidence.** It rests on these points only:
- the decoded "impresa di Corsica", which comes straight from the key, and "cinquanta milia scudi", which needs the
  two supplied values above;
- the French and Ottoman attack on Corsica began in August 1553 (general history, not from the sources here);
- Babbi's letters run only to 1555 (as the independent check notes);
- the ASF unit gives no item description (filza 402 A is "Lettere dal 4 maggio 1551 al 31 maggio 1551"), and the
  verso has no endorsement or date.
Talk of a Corsica plan a little before August 1553 cannot be ruled out, so no fixed year is claimed. If the decode is
right, the page is misfiled under May 1551. No outside source confirms it.

## Slip readings, with the independent check's fixes

The frozen slip readings stay as they were hashed. New, unfrozen files in `slips/` carry the fixes:
- `slips/gloss_444_113r.txt`: "a q[ue]llo habbino a seruire", not "a questo" (the round-2 test used the frozen
  reading and was not rerun);
- `slips/slip_445_367r.txt`: "di quello Cesare", not "di questo"; "presi" came from the cipher, not the slip. So the one
  round-1 vote for 66 = questo was wrong; round 2 keeps 66 = questo on three votes from the 127/126 pair;
- `slips/slip_444_126r.txt`: "mercè" possible for "mentre" (low to medium confidence), with small spelling points.
None of them changes how the tables were built beyond the 66 vote above.

## Which readings rest on one model reader

- The readings of the three slips and of the 113 gloss: the lead agent, then checked once by the independent AI
  reviewer (same model family).
- The readings of 445 c. 386 and 402 A c. 675: the lead agent only. The packaging agent checked them against the
  decode, not against the image, and added no word.
- Ambiguous: every `[?...]` word; "non" for 3. 8.; the words decided by the two tied symbols ("u" in 386 L01 by 67;
  "obstante" in 386 L01 and "bene" in 675 L09 by y.); the sense "pope" on 386; the date of 675.

## Prior work

- Lead 2347 (Daniel Bourdeau, ASF Florence sweep, 6 Nov 2026) found the pages, the key material at 445 cc. 367/368 and
  444 c. 113, and, in its vetting the same day, that 444 c. 126 is the decipherment of c. 127.
- `targets/pagni444` (`timestamps/stamped/KEY_COMPARATOR.md`) compared Babbi's 444 cc. 113, 126, 127 with the Pagni
  key and found a different system; it noted the interlinear "questa notte" over the figures "1 8 6 1 9 5 0 1 6 3".
  That fits 18 = q, but it was not used here.
- Catalogue entry 2564's `key_check` mentions a "Babbi KEY_v2" held by the maintainers' project (trackB b150,
  12 Nov 2026). It is not in this repository; we have not seen it and did not compare it. We learned of it only in
  the upstream recheck of about 22:45 UTC on 28 Nov 2026, after both tests (18:26 and 19:36 UTC), so the tables here
  were built without it. `key.tsv` can be set beside it by whoever holds it.
- No edition of Babbi's letters or study of his cipher was found in the lead's prior-art search.

## Issue #1650, round 35 (10 Dec 2026): lead 2330, 67 = quel and the 456 c. 281r addendum, from Jason Alan Merchant

From issue #1650 by jasonm-ai (Jason Alan Merchant), comment of 10 Dec 2026, 20:36 UTC, and his gist
jasonm-ai/1ff9ed3facec7ba3335d3ec07d5081d6 (revision c3f8c59, 10 Dec 2026, 20:33 UTC). The gist's files are in
`lead2330/` unchanged, except that his `NOTES.md` is renamed `CONTRIBUTOR_NOTES.md`. He worked with Google Gemini
(transcriptions, the 281r alignment) and Anthropic Claude (decode, controls, grading). No person has checked it.

**One key, one folder.** Lead 2330's 427 cc. 48r and 237r decode in this folder's round-2 table, so they are filed
here as `lead2330/`, not as a target of their own. The third piece of lead 2330, 426 c. 160 (with its decipherment of
the time at c. 159), was not touched.

**67 = quel(lo), not u: checked, he is right.** In `freeze/babbi/align_445_368.txt` L01 the slip words "che con quel
cap.no" stand over the five tokens 20 92 93 67 52, so 67 sits under "quel". All four places of 67 in
`freeze/babbi/round2/align_444_127.txt` fall inside a "quel"/"quello" of the 126 slip (the EM aligner split the word
and gave 67 a letter). The one bare-page place, 445 c. 386 L01, decodes "...obstante [67] che scrissi hiero...", where
"quel che scrissi hieri" fits. 67 thus pairs with 66 = questo as a word sign. The frozen tables and the counts above are
not changed (the 386 word stays a hole, now `[?quel]` in sense); the value is a lead for a third frozen round.

**456 c. 281r addendum** (`lead2330/babbi1555_addendum_456_281r.md`, `lead2330/babbi1555_456_281r_alignment.txt`): a
Gemini transcription and alignment of the Pero Gelido avviso of Nov 1556 against its interlinear decipherment. It
reports 21 table symbols with the same values and no conflict, and new values: 18 = q (4 places, independent of
"cinquanta" on 675), 30 = i, 40 = o, 11 = f, 22 = z, 50 = u, and word signs 23 et, 43/93 con, 42/92 che, 53 come,
38 non, 52 per, 68 quale, 51 corte, 44 cardinale, 75 Re, 76 regina, y3 il. Not checked here: neither the image nor the
alignment was seen by a person, and he asks for an image check of 18, 42/92, 43/93 and 38. Recorded as a lead.

**Lead 2330, 427 cc. 48r and 237r (June 1554).** What was checked here:
- `lead2330/p2dec.py` run on his `transcription_427_237r.txt` gives `decryption_427_237r_pass2.txt` byte for byte
  (lines L01-L19). The 48r decryption was re-derived from his Pass-2 cut with the round-2 table plus his added values and
  word signs: it equals `decryption_427_48r.txt` word for word.
- The 48r decode is plain Italian for most of its length straight from the figures ("ho riceuta la lettera del [3^6]
  per quel [52] gabriello il quale habita a modena et non [72] ... con sr achille del lodrone ... ma non sa niente
  essendo più presto a sospetto che altrimenti"). That a table rebuilt on 1555 pages gives this on a bare 1554 leaf is
  good evidence that the leaf is in the same system.
- The extended table is not tested: the letter values 18, 30, 40, 11, 22, 50, the 9u = o rule and the word signs 38,
  52, 53, 55, 65, 67, 68, 72, 84, 93, y3, 23 are outside the frozen round-2 table. His control (character-trigram score
  above 300 shuffled tables on each leaf) shows Italian-like output, not the values.
- **Counts, made here.** c. 48r: 101 words on the Pass-2 cut (cut words joined, overdotted null pairs left out),
  10 holes by his own marks ([3^6], [52], [72] twice, [7^3], [69], an{+da}ndo, <b>ocha, metter[mi], mancere<bb>e):
  91 read of 101 total cipher words, 90.1%, read in part. Counting as holes also the words that need a sign outside the
  frozen round-2 table (this folder's rule for the bare pages), 46 more words are holes: about 50%. c. 237r: 163 words
  in his line-by-line reading, 37 holes by his marks (8 unread stretches, the open signs 7^8 and 7^3, the doubtful
  [?Re...], [?qua], [?casa], and 24 words with a letter he restores against the decode or marks as doubtful): 126 read of 163 total cipher
  words, 77.3%, not the "about 90%" he gives. With the strict rule it is lower still. So 48r is read in part and 237r is
  decoded, not read.
- The transcriptions are Gemini's. Pass 1 of 48r was blind; Pass 2 was made after decoding and is not blind. Only 48r
  L04 and seven lines of 237r were checked on the image, by him. The ASF PAD images could not be opened from this
  session (connection refused by the archive host through this session's network), so no figure was checked here.
- Writer: Francesco Babbi at Ferrara, probable, on his evidence (hand compared with 444 c. 113r, "questo Duca",
  Achille de Lodron at Ferrara on 3 Jun 1554, the bishop of Lodève). Not checked here.
- Prior art: no catalogue entry, issue, edition or study found by him; the lead's vetting of 6 Nov 2026 found none.

**Footnote of the second ASF sweep.** He reports that the note "Testo in cifra probabilmente si riferisce alla carta
precedente" is note 8 of filza 426, c. 122 (inventory vol. VI p. 123), and that in filza 427 note 8 belongs to c. 47
and reads only "Con annotazione sull'indirizzo" (p. 134), c. 48 having no note. The lead's own vetting (6 Nov 2026)
already says "427 c. 48 and c. 237 have no note". The inventory PDF could not be opened from here; the sweep README now
carries his correction as his report.

Remaining gaps and next steps for these files are listed under Remaining gaps and Untried below.

## Remaining gaps

- 445 c. 386: 4 words of 116 (10 with our key alone) - blocker: illegible; two first figures of lines are hidden in the binding (L10, L11) and two words are written with a letter missing or wrong (L11, L13).
- 402 A c. 675: 3 words of 175 (8 with our key alone) - blocker: illegible; two blots (end of L14, L15), and 17 with one dot at the very end, which is in no table.
- The nine signs that only Gabbrielli's table of 1865 fills (DECODE R6095) - blocker: no-key-material; the table may be rebuilt from these letters. A period key is not known to us.
- 402 A c. 675: the date - blocker: no-key-material; rests on two decoded phrases, no outside source found.
- lead 2330, 427 c. 48r: 4 words of 101 (Gabbrielli's table fills 36^, 72^ twice, 73^ and 69, our key 52) - blocker: workable; four words with a letter wrong in the transcription, to be looked at on the image.
- lead 2330, 427 c. 237r: 37 holes of 163 words on the count of 10 Dec; 62 of 157 when every restored letter is a hole, 57 with Gabbrielli's table (`round4/recount_427_237r.py`, `with_gabbrielli.py`) - blocker: workable;
  the transcription is checked on the image for seven lines only, by the contributor. The figures need copying again with the dots and with 4, 9 and 15 kept apart
  (`round4/NOTES_round4.md`); only the image is missing (PAD id 579478); the archive's image server did not answer on 1 Jan 2027.

426 c. 160, also named in lead 2330, is not in Babbi's key: the Pavia table reads it (note of 12 Dec 2026 on the lead, PR #2087, targets/pavia1548).

## Escalation

- [x] siblings: the three cipher pages with decipherments in filze 444-445 used (368/367, 127/126, 113); 402 A cc.
  674 and 676 are by other writers (lead 2347 vetting).
- [x] clear-pages: 444 c. 126 is the slip of c. 127 (lead vetting, confirmed by the test); 445 cc. 385 and 387 are
  Babbi's covering letter, clear.
- [x] known-keys: Gabbrielli's table of 1865 for Babbi (DECODE R6095, twin R6062) compared on 1 Jan 2027, after the readings: 43 of 48 values agree (`round4/NOTES_round4.md`). No period key is known to us. The "Babbi KEY_v2" named in catalogue
  2564 is not in the repository. The Pagni, Nucci, Serristori and Pavia keys of the same filze were compared: none shares this table.
- [x] print: no edition of Babbi's letters found in the lead's search, nor in two web searches of 2 Jan 2027. The printed correspondence of Dominique du Gabre, the King's treasurer at Ferrara from 1552 (A. Vitalis, *Correspondance politique*), may name the same money; it was not opened.
- [x] key-rebuild: round 4 (1 Jan 2027) reads the three glossed pages again with the dots and the true figures; checked against the published
  alignment of 456 c. 281r, which did not build it (241 of 249 signs agree, none disagree).
- [x] retry: both bare pages copied again blind and decoded with the round-4 key.

## Untried

- An image check of the 456 c. 281r alignment (18, 42/92, 43/93, 38 = non) and of the Pass-2 changes on 427 c. 48r
  (lead 2330, issue #1650).
- The small brown-ink notes in the right margin of the 402 A c. 675 image ("Ca", "80", "850", "2272" and others). They
  may be on another sheet showing past the edge. Nobody has looked at them.
- 402 A c. 845, the Babbi insert sent "via il Sarto" named in the lead's `verify` field (not on the PAD carte 845-846).
- The ASF register Cifrari, F. III (not online, not seen; we do not know whether it holds period keys or later tables).
- The "Babbi KEY_v2" named in catalogue 2564 (not in the repository).
- 444 c. 113v and the rest of filze 444-445 beyond the carte listed above.

## Transcription doubts

- 445 c. 386 and 402 A c. 675, round 4: every figure marked `?` in `round4/transcription_*.txt` - read: the option given; checked: image (enlarged, by two agents), decode, blind copy; `round4/blind/` lists the other shapes the ink allows. Words that depend on one are marked `context` in `round4/words_*.tsv`.
- 675 L11, the figure after 3 (8 or 0) - read: 8, "non"; checked: image, decode, blind copy (0); 8 is likelier on the image, not certain.
- 675 L14 end and L15, blots - read: open; checked: image, decode, blind copy; "tempo" by the sense, the next figure not readable.
- 675 L18 end, 17^ - read: open; checked: image, decode; one dot only, so not written as the other nulls are.

The entries below are those of rounds 1 and 2.

- 402 A c. 675, 14 places (`[a/b]` and `[?]` in `freeze/transcripts/S_402A_675.txt`) - read: open; checked: image (helper C), decode; dark page with spread ink. The independent check drew 20 figures (seed 1551) and agreed on 20, three of
  them only medium sure (L05 token 35, L18 tokens 3 and 27).
- 445 c. 386, 6 places - read: open; checked: image (helper C), decode; the independent check drew 20 figures (seed
  1555), 20 agree.
- 445 c. 368, 3 places; 444 c. 127, 6; 444 c. 113, 5 - read: open; checked: image (helper C), decode, transcription (A and B).
- The shapes `y` and `u` - read: kept as labels, not digits; checked: image (helper C), decode, both transcriptions; see `S_GLYPHS.md`. Round 4 takes them as figures.
- Dots: several attachments on 675 (L02, L04, L08, L17) - read: as in the settled copy; checked: image (blurred crops), decode; a dot above the 1 before the dotted 7 on L02 is taken as the 1's own i-dot.
- lead 2330, 427 c. 48r and c. 237r - read: the contributor's settled transcriptions (48r Pass 1 blind, Pass 2 after decoding); checked: image (48r L04 and 237r L01, L06, L08, L10, L11, L18, L19, by the contributor only), decode; not checked here (the archive's server did not answer). Open on 237r: one extra sign in "Se?bastiano", the "-nare" vowel, the blotted 24
  of "fore?sterie" and "Lodeua", the opening of L19.

## Checks

- `python3 targets/babbi1555/rerun.py` copies `freeze/` to a temporary folder, checks both manifests (26 of 26 and 20
  of 20 files match; the lexicon is the repository's `lang/lexicons/it.json.gz`, byte-identical to the scratch copy
  that was hashed), and reruns the round-1 build, test and decodes and the round-2 build, test and decodes. All eight
  outputs are byte-identical to the stored ones. With `--tsa-certs <folder>` (FreeTSA's `cacert.pem` and `tsa.crt`,
  from https://freetsa.org) it also checks both tokens: "Verification: OK" four times, stamp times 18:25:47 and
  19:36:28 UTC.
- `replay.py` (`python docs/_replay.py babbi1555`) applies `round4/key.tsv` to the two pages of round 4, without Gabbrielli's table; 427 c. 48r is not replayed.
- `docs/_validate.py babbi1555` (2 Jan 2027, `validation.tsv`: the two pages of round 4 with our key alone): pass. The reading scores -1.916 per letter; 200 random keys reach at most -3.180, keys refitted to shuffled text at most -2.817.
- `docs/_validate.py` was not run in rounds 1 and 2: the readings are decoded, not read, and the held-out tests above are the checks.
- `docs/_check_reading.py babbi1555` (28 Nov 2026, after the cold-check fixes): `reading/reading_445_386.md`
  "marginal", score 0.585 (31 of 53 sentences), holes 0.172; `reading/reading_402A_675.md` "not a reading", score 0.321 (17 of 53 sentences), holes 0.281; both decodes "not a reading"; every text is
  "decoded, not read".

## Files

- `round4/gabbrielli_r6095.tsv`, `round4/with_gabbrielli.py`: our transcription of Gabbrielli's table, and the comparison and second count.
- `round4/`: key, settled and blind copies, unedited decryptions, word tables, readings, `round4.py` (rebuilds and compares them, counts, tests), notes.
- `freeze/`: the work folder's frozen files at the paths their manifests name (paths relative to `freeze/`), plus the
  outputs of each run: `babbi/` (round 1: protocol, manifest, FreeTSA query and reply, hand alignment, table, slip
  126 reading, test output, decodes, first readings), `babbi/round2/` (round 2: protocol, manifest, FreeTSA query and
  reply, scripts `b2_*.py`, 127 alignment, table, 113 gloss reading, test output, decodes, readings), `scripts/`
  (round-1 scripts), `nucci/scripts/` (the alignment and scoring code that round 2 imports, from the sister work on
  Medoro Nucci), `transcripts/` (A, B and settled transcriptions, differences, glyph table), `helper_brief/`.
  `scratch_upstream/lang/lexicons/it.json.gz` in the manifests is the repository's `lang/lexicons/it.json.gz`.
  `.gitattributes` (`* -text`) keeps the hashes on a Windows checkout.
- The manifest headers give paths relative to the original work folder (`output/florence_ciphers_2026-11-28/...`,
  on Andrew Beling's machine); the entries themselves are relative and check from the folder here. The briefs in
  `freeze/helper_brief/` quote local folder and image paths on that machine (four lines). Neither was edited, because the manifests hash them.
- `reading/`: the two readings in the repository's marks (not frozen).
- `slips/`: the slip readings with the independent check's fixes (not frozen).
- `key.tsv`: the round-2 table with votes.
- `lead2330/`: Jason Alan Merchant's files for lead 2330 (427 cc. 48r, 237r) and the 456 c. 281r addendum, as in his gist
  (issue #1650, round 35); his notes are `CONTRIBUTOR_NOTES.md`.
- `count_words.py` (not frozen; its cut-word join was fixed after the cold check of 28 Nov 2026), `rerun.py`.
