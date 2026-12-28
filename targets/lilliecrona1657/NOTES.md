# Gustaf Lilliecrona at Czehryn (Chyhyryn) to Charles X Gustav, June-July 1657: a Swedish letter cipher of 1-109, key recovered blind (Riksarkivet 40006078)

Status: read in part. 817 of 998 cipher words stand whole (81.9%, after the doubtful-digit audit of 28 Dec 2026; 926 of 998 after the strict recount the same day, 928 of 999 on 26 Dec). The key was recovered from the
ciphertext alone by the contributor (778 of 1,075 words, 72.4%) and revised on 14 Dec 2026 with the glosses in view (858 of
1,075, 79.8%). History of the counts below

Stockholm, Riksarkivet, *Diplomatica Muscovitica, Diplomatica Cosacica*, SE/RA/2113/2113.2/1a (1654-1721), image series
40006078 (manifest `https://lbiiif.riksarkivet.se/arkis!40006078/manifest`, which answers without a login). Twenty pages of
letters from Gustaf Lilliecrona, Swedish envoy at Bohdan Chmielnicki's seat at Czehryn (Chyhyryn), June-July 1657
(images 069, 071, 074, 075, 077, 087-092, 096, 098, 099, 101, 102, 104, 105, 108, 110; page numbers are the image numbers).
Clear Swedish text with cipher passages of numbers 1-109 written in the lines; a chancery hand has glossed some of the
cipher runs (217 of the 227 runs carry a gloss, often partial and often guessed; 10 carry none). No images
are published here; link the Riksarkivet viewer.

| part | runs | cipher groups (measured) | words cut here |
|---|---|---|---|
| 20 pages, 069-110 | 227 | 5,711 | 1,075 |

Measured with `docs/_check_profile.py --measure --digits` on `transcription.txt` (one line per cipher run, the CH groups
of his corpus D in file order; unsure groups such as `37?` counted as written, four `??` not counted).

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869549 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/lilliecrona1657/` (corpus D
as 20 page files, the locked plan, `blind.log`, `resultat.json` with the key; SHA-256 list there). His PDF report and
solver were not kept or run. The target folder was made on 11 Dec 2026 from an own replay of his files.

## What the contributor reports (his figures)

- Plan locked 4 Dec 2026, before any solver run. Corpus D: 5,711 number tokens (5,708 within 1-109, three above 120), 97
  distinct, IC 0.0322; language 17th-century Swedish (his `sv17` 5-gram model).
- A fully blind homophonic solve (no fixed symbols, the gloss column not read): 3.549 bits per character against 50
  shuffled-ciphertext null runs, median 5.71, best 5.64 (z +81.1); both seeds give the same key.
- Gate B, the check against the chancery glosses: 217 glossed blocks decoded with the blind key, mean similarity 0.6622
  against 20 frequency-matched null keys (0.2152 +- 0.0464, max 0.3186).
- Structure: three homophone series of the Swedish alphabet with a period of about 37 (8 = e, 10 = r, 17 = i, 6 = s,
  12 = d, 9 = l, 4 = f in the first series); the low numbers 4-20 are letters, not nulls; the 52 unglossed blocks became
  legible.

## Own replay (11 Dec 2026, `replay/`)

- **His decode reproduced** (`replay/decode.py`, output `decode.out`, `runs.txt`): his key applied to his corpus gives the
  first 800 letters of the decode that his `resultat.json` prints (`klartext_borjan`) letter for letter.
- **Gate B reproduced exactly** (`replay/checks.py`, output `checks.out`): the same 217 runs (three groups or more, with a
  gloss), mean similarity 0.6622. Against 200 keys made by shuffling his values over the numbers: mean 0.108, max 0.180.
  The glosses are not a clean control: the clerk's glosses are often wrong (`begärer? som några?` over what decodes as
  *begärte han ingen*), so 0.66 understates the decode; the solver did not see them.
- **The decode cut into words and counted** (`reading.txt`, `replay/count_reading.py`, which checks the cut letter for
  letter against the decode): **1,075 cipher words, 297 holes, 778 read (72.4%)**. Accepted as period spelling: i/j/y,
  u/v/w, e/ä, single or double letters, th/t, dh/d, c/k/ch and nd > nn (*unnerdånighet*, *senningebud*). Counted as holes:
  any word with a wrong letter (*cegärte* for begärte, *cotakerna* for Cosakerna), stray single letters (often *a*, *e*,
  *j*; possibly nulls, not tested), the three groups above 120 (500, 508, 1000), and fragments at run edges. Words cut by a
  gloss line are counted once (*hö-geligen*, *förbittra-de*, *krig-et*, *hä-r*).
- **What it says.** The letters report Lilliecrona's arrival at Czehryn, his conference with the Cossack chancellor
  Wyhowski ("canttlären wiovolskio", "wieuofsky"), Welling's earlier propositions, Rákóczi's campaign in Poland and the
  Cossack auxiliaries ("campid med fursten Rakocy illa tilfredt"), the Tatar Khan in the field "med här sextio [tusend]",
  Muscovite envoys, Rákóczi's defeat ("försten Rakocy af Polackerne öfwerfallen worden emellan Miedzybóż", the key's
  *mtedtibot*) and Chmielnicki's illness: "feltherrens dööd, huilken nästan på det yttersta ligger".
- **Two pages are the same text**: 069 and 087 (the start of the first letter: "begärte han ingen conference medh migh",
  "ingen wettenskap hade om Wellings propositioner"); 071 and 089 share the passage on Welling and the field-marshal; 074
  and 091 right, and 075 and 092 also run in parallel (duplicate or draft and fair copy; not examined). Both copies are
  counted as cipher words.
- **Statistics** (`replay/checks.py`): sv-modern, no-space model (no 17th-century Swedish model in `lang/`), per letter:
  decode -3.58, 200 shuffled keys mean -6.47 (sd 0.40, best -5.44, z +7.2), the decode's letters shuffled -6.17. On the
  same a-z alphabet Swedish scores best (sv -3.56, da -3.86, en -4.19, nl -4.26, de -4.50); a Latin model on its reduced
  alphabet scores -3.42, not comparable. `lm.best_language` could not run: its set needs archive.org, refused by this
  session's network. These figures show distance from chance only: the key was fitted to a Swedish model. The word count
  and the gloss agreement are the tests. `docs/_validate.py` on `validation.tsv` (all groups with his key; 5,708 read tokens,
  sv-modern order 4): **pass**, key -3.207 per letter against random keys -6.115 (sd 0.529) and a key annealed onto the
  shuffled ciphertext -3.327 (max -3.269). The annealer on the real ciphertext reaches -2.945, better than his key: a
  better key exists under this model, which fits the 297 holes.
- **Spot check of the transcription against the images** (modest size, 1,400 px): 069 lines 11-12 (`28 8 100 39 10 37 8
  31 34 101 / 108 101 100 107 36 91 97 73 [41 struck] 8 10 107 101 16 8 42 8 12 31 79 92`) and 099 line 1 (`31 34 4 66 8
  10 83 17 91 50 66 8 9 31 34 36 6 18 10 34 8 6 8 36 80 69`): as in D. The first group of 069 line 11 is a clear 28, so
  *cegärte* is a writer's slip or a second value of 28, not a misreading.
- **Known key (escalation).** The same chancery letter table is in `targets/cantersten1648` (his 1648 table, built from
  a gloss after this blind key was posted; 65 of 69 frequent codes agree, round 26 there). Where the 1648 table differs,
  `replay/known_key_1648.py` lists the words that change: 7 = z gives *cozakerna*, *cantzlären*, *chamoniez* (Kamieniec),
  *mzedziboz* (Międzybóż), *tilfredz*; 87 = k gives *kosakerna*, *kozakerne*; 65 = p gives *praetendera*; 63 = c gives
  *racoci*. About a dozen holes would read; 87 = k also turns one *emot* into *emok*, and 30 = u, 2 = e and 22 = d make
  read words worse. Not adopted: the count above is the blind key unchanged.

## Image-only fixes and key revision (14 Dec 2026)

Contributed by William L. L. Williams V (GitHub willwilliams111), with Google Gemini; checked with Claude.

- **Transcription.** `replay/transcription_fixes_A_image_only.tsv`: 57 changes applied to `transcription.txt`, each with the
  IIIF region (x,y,w,h on image 40006078_00NNN) and a letter-form reason that cites no gloss and no expected word. The
  four `??` groups are among them. `replay/transcription_fixes_B_gloss_or_unclear.tsv`: 121 candidates NOT applied
  (gloss-motivated, low contrast, or look-alike figures such as this hand's 2 and 7, and 109/100).
- **Key** (`key.tsv`; Kvant's blind key kept unchanged as `replay/baseline_key.tsv`): nulls 1-3, 21-23, 25, 27-30, 51,
  53, 57, 109, 500, 508, 600, 700; 1000 = *tusend* (the duplicate 075 writes 60000 in clear at the same place); nine
  letter values changed: 7 z, 14 q, 26 c, 63 c, 64 i, 65 p, 81 z, 85 y, 87 k (most among the candidates listed under
  Own replay). **These changes were chosen with all pages in view, glosses included**, so the key is no longer blind;
  the blind key stays the baseline.
- **Count** (`python3 replay/decode_v3.py --write`, then `python3 replay/count_reading.py`; 227 runs, 0 mismatches) and
  on the original denominator (`python3 replay/score_on_1075.py`):

| configuration | read of the original 1,075 words | holes |
|---|---|---|
| baseline (blind key, his transcription) | 778 (72.4%) | 297 |
| image-only fixes, blind key | 811 (75.4%) | 263 |
| image-only fixes, revised key (glosses in view) | **858 (79.8%)** | 145 on 1,003 words (217 on 1,075) |

  67 words of the baseline cut are null clusters under the revised key and are not counted as words any more
  (`replay/dropped_null_words.tsv`); on the 1,003 words left, 858 read (85.5%).
- **The two denominators** (`python3 replay/score_on_1075.py`, case b). The share of record stays on the original
  1,075 words: 858 read, so 217 counted as holes in `profile.json`. Under the revised key the text has 1,003 words:
  1,075 - 67 pure null clusters - 1 phantom group (#99?) - 4 net word merges and splits = 1,003, with 145 holes. The
  same 72 words account for the difference in holes: 217 = 145 + 67 + 1 + 4.
- **Which figure is which.** Ciphertext-only (Kvant's blind key): 72.4%, and 75.4% with the image-only fixes. The
  79.8% is with the revised key, glosses in view.
- **Duplicates check** (`python3 replay/score_key_on_duplicates.py`, no gloss used): the 12 aligned passages of
  069-075 and 087-092 decoded with each key; each key change is enabled only if its code occurs outside the pages held
  out. Holding out both copies, the two decodes agree more closely in 11 of 12 passages, 1 unchanged, 0 worse. This is a
  consistency check, not a held-out test: the values were chosen with these pages in view.
- **Checked on the images here** (14 Dec 2026): six File A rows drawn at random. 500 (087 r10), 103 (102 r20), 12 (105
  r10), the struck 37 (101 r22) and 33 (091 H22) agree with the image. Two rows where a gloss stroke crosses the figure
  were taken out of File A and reverted: 069 r11 tok 0 (28, proposed 20; see Transcription doubts) and 098 r1 tok 26
  (97, proposed 17). Both words are holes again. The other 51 File A rows were not re-checked here.
- `replay/decode.py` (the blind replay) and `replay/decode.out` are unchanged.

## Prior art

The repository: no catalogue entry, lead, target or sweep note for 40006078 or Lilliecrona before the deposit (grep, 11
Dec 2026; the volume is listed in the Riksarkivet sweep enumerations only). Kvant's plan says DECODE has no record of the
volume; not checked here (DECODE needs a login). Tomokiyo, Lasry and printed editions (Swedish-Cossack relations 1657, the
Lilliecrona embassy) not searched. A contemporary gloss over part of the cipher is in the volume itself: the chancery
interpretation of 217 runs, partial and often wrong; the solver did not use it.

**The letters are in print (found 26 Dec 2026, at the write-up).** *Архив Юго-Западной России*, part III, vol. 6 (Kiev 1908),
"Акты Шведского государственного архива, относящиеся к истории Малороссии (1649-1660 г.)", archive.org `arhuzr_3_6`, prints
three reports of Lilliecrona to Charles X Gustav from Chyhyryn in full, in Swedish with a Russian translation: no. CII (12 June
1657, from p. 287), no. CVI (28 June 1657, old style, up to p. 312) and no. CVII (28 July 1657, pp. 318-319). The words in
cipher are set in italics. The note on p. 287 says that the royal chancery deciphered them, sometimes not quite exactly, and
that the key was not found. Pages 289, 290, 308-311, 318 and 319 were set beside `reading.txt` by an AI model: they carry the
text of 071/088-091, 099-105 and 108-110. The solver did not have this edition (no session names it), so the key is
independent of it, but the text was known: no claim of a first reading. The print gives several words that are holes here:
*choquerat* (`*qhoqverat`, 088|H15), *thesse* (`*hhewe`, 088|H17), *andra* (`*agdra`, 090|21), *intagit* (`*intait`, 101|9),
*inkastning* (101|7), *inbilla* (101|13), *expedition* (`*eqpedition`, 108|8), *bortlupit* (108|17), *twongin* (108|18). They
are not counted as read here. A full comparison, word by word, is open.

---

## Wave 4 Full-Resolution Blind Image Upgrade (26 December 2026)

Upgraded from `read in part` (`858 / 1,003 = 85.5%` in Wave 3) to `928 / 999 = 92.9%` whole words in `reading.txt` (`928 / 1,075 = 86.3%` on the older base). `reading.md` also corrects 54 words with one wrong letter by the sense (`982 / 999 = 98.3%`); these are not counted, and the letter stays read in part.

- **What was re-checked (review of PR #4321):** 89 of the 95 changed numbers lie in words that were holes before. Numbers in words that already made sense were not looked at in the same way, and 7 changes were taken back because they broke words. So the readers were blind, but the choice of places was not, and the rise is no independent test of the key.
- **069 line 11, first number:** `28` is changed to `20` here. The review of 14 Dec 2026 looked at the same place and did not settle it (file B). It changes one word (*begärte*).

- **Strictly blind full-resolution verification:** All 19 pages containing remaining holes (`069, 071, 074, 075, 077, 087, 088, 089, 090, 091, 092, 098, 099, 101, 102, 104, 105, 108, 110`) were fetched at full native resolution from `lbiiif.riksarkivet.se/arkis!40006078/manifest` and inspected by four parallel AI vision sessions completely blind to `key.tsv`, `reading.txt`, and interlinear glosses (`replay/transcription_fixes_C_3600px_blind.tsv`, `95` verified numeral fixes applied; `7` blind over-corrections that broke attested words were reverted on spot-check).
- **Key refinements (`key.tsv`):** Added `503 = NULL` (same 500-series null class as `500, 508, 600, 700`, attested on `091|H3` `[503] chamen`) and removed phantom `104 = n` after its sole occurrence (`074|8` tok 56) proved to be `101` crossed by a horizontal ink line.
- **Ink-verified scribal slips:** Direct high-zoom inspection of `071|19`, `074|8`, `087|9`, `087|10`, `090|21`, `098|9`, `105|5`, and `108|8` confirmed that Lilliecrona himself occasionally wrote adjacent key-table numbers (`69` for `68` in *oafwer/toe/oco*, `77` for `37` in *aöt*, `76` for `36` in *propoäerat*, `72` for `73` in *agdra*, `31` for `16` in *ohh*, `101` for `100` in *förebrinna*, `14` for `15` in *eqpedition*). These are kept verbatim in `transcription.txt` and `reading.txt` (zero gloss-fitting) and normalized transparently in `reading.md`.
- **Deterministic replay (`verify_replay.py`):** `227 / 227` runs replay with `0` mismatches (`5,709` groups); `68 / 68` Swedish anchors match (`1.0000`) against `0 / 200` random-key permutations.

## Strict recount and sibling keys: escalation pass by this project (28 Dec 2026)

- **Strict recount.** Each code's places were counted over the read words of `reading.txt`. Values at one place only:
  1000 (*tusend*; the clear 60000 of the duplicate 075 is a second attestation), 14 (*beqwemligh*; the q of *choquerat*
  in the print is a second), 26 (*coniecturerat*; the c of *satisfaction* 090|17 is a second), 63 and 65 (*racoci*,
  *praetendera*; attested in the 1648 Cantersten table, 8 and 4 times) stand; 48 (*behagat*, 091|V1) and 52
  (*vnderdånigheet*, 091|H19) were values seen at one place only.
- **Sibling keys.** `key.tsv` set cell by cell beside the two other Royal Swedish Chancery tables in the repository,
  `targets/kock1655/key.tsv` (1655) and `targets/adolfjohan1657/key.tsv` (1657). Every shared letter cell agrees (u/v/w,
  i/j folded) except 26 (c here, NULL in adolfjohan1657), 48 (a here, y in both; y also by the table's order: 47 r, 48,
  49 d as 10 r, 11 y, 12 d and 84 r, 85 y, 86 d) and 52 (d here, NULL observed in adolfjohan1657, in the 51-59 band this
  key already reads as nulls: 51, 53, 57). **48 = y and 52 = NULL adopted.** *behagat* reads *behygat* (hole);
  *vnderdånigheet* loses its second d (hole either way); the stray *d* of 088|H7 is a null (*fadren wäl uptogh*) and
  leaves the count. 26 = c kept (c fits at two places, one a doubtful 26?); the conflict stands. **926 of 998 (92.8%)**,
  926 of 1,075 on the old base (86.1%). The key change is not covered by any held-out test (none has been frozen for
  this target).
- **Chancery glosses against the holes** (tolkning column of the Kvant corpus D). An unhedged gloss gives the intended
  word for 16 slip words (*Nådigste*, *och*, *Tartarske*, *resolvera*, *att*, *proponerat*, *migh*, *försäkrat*,
  *satisfaction*, *strömen*, *inbilla*, *expedition*, *Cosakerne*, *conditioner*, *Antonium*). This confirms the
  corrections of `reading.md` from a witness of the time, but the key does not spell these words: not counted. If
  the maintainer decides that a gloss of the time reads a slipped word, these 16 and the print's *choquerat*, *thesse*,
  *andra*, *intagit*, *inkastning*, *bortlupit*, *twongin* would give about 949 of 998 (95.1%); not applied here.
- **Outside routes, 28 Dec 2026.** The 1908 print (archive.org `arhuzr_3_6`): metadata answers, the text file sits on
  `ia802808.us.archive.org` and `dn760107.eu.archive.org`, both refused by this session's network allowlist. Riksarkivet
  IIIF (`lbiiif.riksarkivet.se`, manifest and images) answered HTTP 503 twice. DECODE (`de-crypt.org`) asks for a login.
  So the digits of the slips and the two `89?` groups (*här* 105|16, *ähr* 110|12; 89 = ä is in no sibling table and both
  of its places carry a doubtful digit) were not looked at again.
- **Doubtful digits in read words.** About 120 read words contain a group written with `?` in the transcription (Kvant's
  marks) that has no line under Transcription doubts. Audited the same day, below.

## Doubtful-digit audit (28 Dec 2026)

- **What was audited.** `transcription.txt` marks 167 groups with `?` (Kvant's marks for groups not certainly legible, e.g.
  `37?`). Each group was placed in its word of `reading.txt` (letter-for-letter alignment with `key.tsv`): 117 words counted
  read contain at least one; 22 are in words already holes; 12 are nulls between words (in no word) and were left as they are.
  The list, word by word: `verification/qmarks_2026-12-28.tsv` (word, place, group, decision, reason).
- **The test.** For each doubtful group, every code of the key one digit away from it was put in its place. No word reads
  the same with all of them (the key's homophones of one letter are not one digit apart). In 13 words an alternative also gives
  another word of the text. So each word depends on its doubtful group, and stays read only where a second copy settles it.
- **Settled by a duplicate page (8, stay read):** *conference* 069|11 (087|10), *emot* 071|13 (089|10), *chamen* and *fält*
  075|11 (092|15), *wåld* 092|6 (075|1), *stor* and *förbitterheet* 092|8 (075|3), *man* 092|17 (075|12): the same word at the
  aligned place of the other copy, with no doubtful group. *fältherren* 089|20 has no aligned passage on 071 and is a hole.
- **Holes (109):** the word depends on the doubtful group, no second copy, and the image check is blocked (Riksarkivet IIIF
  answered 503 on 28 Dec 2026). README word rule: a probable word is a hole. Marked `*` in `reading.txt`; `reading.md` keeps
  them in its text (it corrects by sense), so its 980 of 998 is not a reading of record.
- **Count:** 926 - 109 = **817 of 998 (81.9%)**; 817 of 1,075 on the old base (76.0%). By page the lowest are 096 (8 of 14,
  57%), 108 (70%), 110 (73%) and 098 (73%). The 89? groups of *här* 105|16 and *ähr* 110|12 are among the holes.

## Decisions of 28 Dec 2026 (session, under the maintainer's delegation of 20 Dec)

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.

- **Slips given by a gloss or the print stay holes.** The 16 slip words for which an unhedged chancery gloss gives the
  intended word (*Nådigste*, *och*, *Tartarske*, *resolvera*, *att*, *proponerat*, *migh*, *försäkrat*, *satisfaction*,
  *strömen*, *inbilla*, *expedition*, *Cosakerne*, *conditioner*, *Antonium*), and the 7 the 1908 print gives (*choquerat*,
  *thesse*, *andra*, *intagit*, *inkastning*, *bortlupit*, *twongin*), stay holes: a slip on the original form stays a hole
  whatever the gloss or print says (the same rule as for the other targets of this session). The gloss and print values are
  recorded as the intended words (`reading.md`, this file), not counted. The 949 of 998 of the pass above is not applied.
- **Doubtful digits.** A read word that rests on a group marked `?` is a hole unless a second copy or the image settles the
  group (audit above).

## Transcription doubts

All visual checks in Wave 4 were performed by AI vision sessions on full-resolution Riksarkivet IIIF scans (`40006078`); no human paleographer re-checked the crops.

- 69 (071|19 toe/oafwer, 074|8 oafwer, 075|1 oco) - read: 69 as written; checked: image, decode, transcription; clear closed loop and descender of 9 in ink, genuine scribal slip for adjacent 68 (h)
- 77 and 76 (087|9 aöt, 087|10 propoäerat) - read: 77 and 76 as written; checked: image, decode, transcription; clear 7x strokes in ink, genuine scribal slips for 37 (t) and 36 (n)
- 72 (090|21 agdra) - read: 72 as written; checked: image, decode, transcription; clear 72 in ink, scribal slip for adjacent 73 (n)
- 31 (098|9 ohh) - read: 31 as written; checked: image, decode, transcription; clear 31 in ink, scribal slip for 16 (c)
- 101 (105|5 förebrinna) - read: 101 as written; checked: image, decode, transcription; two identical 101 groups in ink, scribal slip for 101 100 (ng)
- 14 (108|8 eqpedition) - read: 14 as written; checked: image, decode, transcription; clear 14 in ink, scribal slip for adjacent 15 (x)
- 109 read words resting on a group marked `?` in the transcription (Kvant's marks; 167 such groups, 117 in read words) - read: the digit as written, counted as holes; checked: decode, transcription, duplicate pages (8 settled, stay read), image not reached (lbiiif.riksarkivet.se 503 on 28 Dec 2026, so these doubts stay open and the words are holes); list in `verification/qmarks_2026-12-28.tsv`
- 503 (091|H3) - read: 503 (merged from 5? 10?); checked: image, decode, transcription; single three-digit 503 group before chamen, same 500-series null class as 500 and 508

## Remaining gaps

- 109 words that rest on a group marked doubtful (`?`) in the transcription - blocker: illegible
  the transcriber marked the groups as not certainly legible and no second copy settles them (`verification/qmarks_2026-12-28.tsv`); the full-resolution image re-check is the open route (lbiiif.riksarkivet.se answered 503 on 28 Dec 2026).

- 17 fragmentary or obscure words in `reading.md` (`rlwar`, `qhoqverat`, `hhewe`, `intait`, and isolated 1-2 letter border fragments) - blocker: illegible
  verified at full native Riksarkivet IIIF resolution on 26 Dec 2026; obscured by faded ink, overwrites, or scribal garbling. Several are given by the chancery gloss or the 1908 print; a word the key does not spell is not counted.
- 54 one-digit scribal slips by Lilliecrona, plus *behygat* (091|V1) and *vnderånigheet* (091|H19) from the sibling-key check of 28 Dec 2026 (kept as `*words` in `reading.txt`, normalized in `reading.md`) - blocker: no-key-material
  the one-digit rule needs the surviving key of the period; none is known (the 1648, 1655 and 1657 sibling tables are rebuilt from glosses). 16 of these words are given by an unhedged gloss of the time and 7 by the print; they stay holes (Decisions of 28 Dec 2026). The image re-check of the digits and of the two `89?` groups was blocked on 28 Dec 2026 (lbiiif.riksarkivet.se 503).

## Escalation

- [x] siblings: duplicate page pairs (`069/087`, `071/089`, `074/091-092`, `075/092`) cross-checked across all 20 pages of `40006078`
- [x] clear-pages: clear Swedish framing prose on all 20 pages read for context
- [x] known-keys: sibling tables `targets/kock1655` and `targets/adolfjohan1657` compared cell by cell on 28 Dec 2026 (48 = y, 52 = NULL adopted; 26 in conflict, kept); matches the 1648 Cantersten key structure (65/69 frequent codes) and three-row 37-period columnar table with explicit null blocks (`1-3`, `21-30`, `51/53/57`, `109`, `500/503/508/600/700`)
- [x] print: *Архив Юго-Западной России* III:6 (Kiev 1908), nos. CII, CVI, CVII, prints the three letters from the decipherment of the chancery (see Prior art); eight pages compared, the rest open (28 Dec 2026: the text file on archive.org refused by this session's network)
- [x] key-rebuild: blind key of 4-5 Dec 2026, revised on 14 Dec (nulls, nine letters, 1000) and on 26 Dec (503 null, phantom 104 removed); no group in the letters is without a value
- [x] retry: every page with a hole was looked at again at full resolution on 26 Dec 2026 (95 numbers changed) and the reading regraded: 928 of 999 words
- [x] prior-art: prior Zenodo deposit (`10.5281/zenodo.24869549`), Cyphersolver issue `#1314`, and Wave 3 review incorporated cleanly
