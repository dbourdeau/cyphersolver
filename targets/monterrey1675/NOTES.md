# monterrey1675: the Count of Monterrey to the Duke of Villahermosa, Spain 1675-1676 (BNE Mss/2408, Mss/2410, Mss/2413 and Mss/2414, lead 3982)

Status (1 Jan 2027): **read in part.** By the bar of 1 January 2027 (75% of the words) every letter that is counted is read:
- the three letters of 1675 with no translation, **767 of 831 words (0.923)**: 14 Aug 290/317, 3 Jul 246/261, 17 Jul 231/253. Key v6 alone gives 766; the new word is "noticias" (14 Aug), from 150 = noticia;
- two letters of 1676 that have a translation of the time and were not used to build the key, **369 of 444 words (0.831)**: 18 Nov 137/153, 6 Apr 232/291. Key v6 alone gives 131 and 225. See `## Two letters of 1676`.

Together 1,136 of 1,275 words (0.891).

The class stays "read in part" because the letters of 10 Apr and 23 Oct 1675 are kept here only as mechanical decodes. They have a translation of the time and are not counted.

Status of 26 Dec 2026, as written then: **read in part; 766 of 831 cipher words (0.922), not at the 95% bar.** The three letters with no translation were
transcribed again and judged word by word against key v6, from the image alone: 14 Aug 289/317, 3 Jul 246/261 (0.943), 17 Jul 231/253
(`python3 -I scripts/count_keyv6.py`). It was 629 of 809. One of the 766 words, "bien" (17 Jul), uses a value known only from the sense of these letters.
At the binding ten more words have one figure of a cut group left, and only one value fits; five more words have a sign on
which both readers wavered between two shapes, and only one makes sense in the sentence. With these fifteen it is 781 of 831 (0.940), a second figure that is not the headline. AI agents did the readings and no person has checked them. See `## Follow-up of 26 Dec 2026`. The step
that was still open, the start of the letter of 8 May 1675 (Mss/2408 f. 139r), is closed: that page has no cipher on it.

Count of 22 Dec 2026: read in part; not at the 95% bar. Letters read by the key alone (one definition for the three Villahermosa targets, 22 Dec 2026): the three bare letters judged word by word against key v5 (passed M10) by scripts/judge.py, whichever way the count moved: 629 strict words of 809 (0.778): 14 Aug 232/308, 3 Jul 210/255, 17 Jul 187/246 (scripts/count_keyv5.py). The count was made stricter on 22 Dec 2026: every group of a judged line now belongs to a word, so a word whose group was dropped at a line edge is a hole (636 of 810 before; see `## Checks`). Shown separately and not in the share: 11 Sep and 9 Oct 1675 read from the copies of the time, 474 of 479 words resting on those copies. Earlier figures: 639/810 by hand (21 Dec; 14 Aug kept on key v4 under a one-sided rule) and 1,113/1,289 mixing the copies in. The status paragraphs below are as written at the time.

Status of 3 Dec 2026. Read in part: the key was recovered from the translations of the time in the same volumes ("key recovered based on adjacent plaintext") and passed two frozen held-out tests on letters it was not built from. One letter with no translation, 14 Aug 1675, was read with it in draft: 214 of 340 words read strictly (0.629), counting every emended, supplied or disputed word and every unread stretch as a hole.

**Follow-up of 6 Dec 2026.** The bare letters of 11 Sep and 9 Oct 1675 (Mss/2410 ff. 127r-128r, 233r-234r) were transcribed by two blind readers, settled on the image, frozen, and decoded with key v2 unchanged (601 of 652 and 443 of 494 groups in the key; a decode share, not a held-out test). Read with every departure marked: **177 of 246 words strictly (0.720) and 179 of 237 (0.755)**, with English translations. Together with 14 Aug, the three bare letters read 570 of 823 words strictly (0.693). Key v3 (key v2's alignment plus the 20 Nov letter) was built and frozen with the protocol of two tests on lead 3982's marginal clear of 8 May 1675 (Mss/2408 f. 139v), before the page was fetched: **key v2 passed (M3, char 0.7990 against a best control of 0.2990) and key v3 passed (M4, 0.8445 against 0.2984)**.

AI agents did all of this work on 3 Dec 2026, from about 00:45 to about 03:00 Eastern time (05:45-08:00 UTC). Stamp and test times are given in UTC. No person has checked any of it: not the transcriptions, the key, the tests or the reading.
- A lead agent (Claude Opus 5.5) settled the training letter, built the keys, wrote the protocols, ran the tests, read the bare letter and wrote this folder.
- Two helper agents (Claude Opus 5.5), RA and RB, transcribed every cipher text and every translation, each blind to the key and to the other's files.
- A third helper agent (Claude Opus 5.5) settled the disputes of the second held-out letter on the images, blind to every key, decode and reading.
- A cold check by a further agent of ours is recorded under `## Checks`.
- **6 Dec 2026, about 02:00-03:00 UTC:** a lead agent (Claude Opus 5.5) settled the bare letters and f. 139v, built key v3, wrote protocol M3/M4, ran the tests, decoded and read the letters of 11 Sep and 9 Oct 1675, wrote their English translations and the additions here; two blind helper agents (Claude Opus 5.5), readers C and D, transcribed the 11 Sep, 9 Oct and 8 May texts. The readings of 11 Sep and 9 Oct and their translations rest on the lead agent alone. A further agent of ours cold-checked the additions (`## Checks`).

## The letters

- **Holder and shelfmarks.** Biblioteca Nacional de España (BNE), Madrid, Mss/2408 (volume 1), Mss/2410 (volume 3) and Mss/2414 (volume 7, the 10 Apr 1675 letter) of the letters to the Duke of Villahermosa. The table below lists the letters of the first round (3 Dec 2026); later letters are in the follow-ups. Catalogue: Inventario general de manuscritos de la Biblioteca Nacional, vol. VII (Mss/2408-2415).
- **Images.** BNE Digital record https://bnedigital.bne.es/bd/card?oid=0000010219, licence given there as CC BY 4.0. Viewer: `https://bnedigital.bne.es/bd/es/viewer?id=<volume>&page=N`, volume 1 = `c8c4fef0-4231-43f0-9270-c8a6f84a4215`, volume 3 = `bfbd5a5a-eabd-48d4-8a19-702b9371b46c`. Image numbers below are the viewer's page numbers; each is a double page. In volume 1 image N shows f. (N-5)v left and f. (N-4)r right; in volume 3 image N right is f. N recto. No image is in this folder.
- **The system.** Monterrey's letters from Madrid in 1675, signed "El Conde de Monterrey". A different cipher from his Brussels letters of 1674 (`targets/monterrey1674`): decoded with that key, 40-47% of these groups are not in it and the rest is nonsense.

| Letter | Folios (images) | Translation of the time | Used for |
|---|---|---|---|
| 24 Apr 1675 | Mss/2408 f. 149r-v (vol. 1 images 153 R, 154 L) | f. 150r-v (images 154 R, 155 L), the whole letter | training key v1 and v2 |
| 25 Sep 1675 | Mss/2410 ff. 163r-v and 166r (vol. 3 images 163 R, 164 L, 166 R) | f. 164r-v (images 164 R, 165 L), bound between the letter's leaves | held-out M1; then training key v2 |
| 20 Nov 1675 | Mss/2410 ff. 239r-240v (images 239 R to 241 L) | ff. 241r-242v (images 241 R to 243 L), dated 20 Nov 1675 | held-out M2 |
| 14 Aug 1675 (date from the Inventario; the month on f. 147r is under the library stamp, its visible start, A with a superscript, fits "Ag.to") | Mss/2408 ff. 147r-148r (vol. 1 images 151 R, 152) | none seen | read with key v2 |

## The cipher

- A syllabic nomenclator: 165 codes in key v2 (262 in key v5; 288 entries in key v6, the counted key), a few of them nulls. Numbers of one to three digits stand for syllables or letters (3 n, 17 r, 18 s, 46 de, 51 re, 60 la, 63 lo, 68 no, 76 es, 88 yo, 194 V.E.).
- Syllables written out in clear letters stand for OTHER syllables: `sa` ma, `te` en, `em` se, `on` co, `in` ci. A barred z is que; a cross, capitals M and N and an opening compound sign also occur.
- Several codes give the same syllable (30, 18 and 13 for s). Everything here is inferred from the alignments; no key sheet of the time was found.

## How the cipher works

A syllabary nomenclator, different from Monterrey's 1674 cipher, decoded with key v6 (`verification/key_v6.tsv`). The groups run on
without word breaks. As now understood it has five parts.

- **Numbers** of one to three figures stand for letters or syllables (17 r, 46 de, 55 ta, 76 es) or for whole words (132 medio,
  208 aunque, 194 V.E.).
- **Syllables written in clear letters** stand for other syllables (`te` en, `on` co, `sa` ma).
- **Letter codes for words**: `bex` considera, `cir` hacer, `gur` principe, `bur` bien, `cor` hauer. Some are written with x or with r at
  the end (cix/cir, cox/cor). Both spellings are on the pages.
- **A vowel sign after a code word** changes its ending. The code is then only a stem: `bex` + T = consider-e, `bex` + a cross with two
  bars = consider-o. The signs are: wave = a, T = e, cross with one bar (+) = i, cross with two bars (`#dcross`) = o.
- **Capital N repeats the group before it.** `M` is para.

A worked line, 3 Jul 1675, Mss/2410 f. 235r, image 235 R line 21 (`transcription/reread_2026-12-26/0703_prepared.tsv`):

| groups | re | 17 | um | a | 47 | 17 | 25 | 33 | bex | T | 3 | on | so | 71 | 63 | 30 | om |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| key v6 | pe | r | su | a | di | r | a | que | consider- | e | n | co | mo | el | lo | s | so |

*persuadir a que consideren como ellos so-*, "persuaded to consider what they a(re)". In key v5 `bex` had the value "nsi" and T "raze", so
the word was a hole.

## What was happening

Monterrey had been recalled from the governorship of the Spanish Netherlands on 8 February 1675 and succeeded by Villahermosa
(Wikipedia, "Juan Domingo de Zuñiga y Fonseca", read 22 Dec 2026, https://en.wikipedia.org/wiki/Juan_Domingo_de_Zu%C3%B1iga_y_Fonseca); in 1675 he wrote to him from Madrid. Messina had revolted against Spain on 7 July 1674 (Wikipedia, "Messina revolt", read 22 Dec 2026, https://en.wikipedia.org/wiki/Messina_revolt), and Spain
paid for Ruyter's Dutch squadron to fight the French there (the Constable's letters of 1675-1676, `targets/condestable1675`); Ruyter was mortally wounded off Augusta on 22 April 1676 and died a week later
at Syracuse (Wikipedia, "Battle of Augusta", read 22 Dec 2026, https://en.wikipedia.org/wiki/Battle_of_Augusta). The letters themselves (folios in `## The letters`) speak of the war in Flanders, the means sent from
Madrid and their poor quality, and Brittany (14 Aug 1675).

## Method

1. **Upstream check** (3 Dec, before any work): no target, claim or pull request on Monterrey's 1675 letters; lead 2253 (Brice Dudout, 4 Nov 2026, issue #254) covered them, and the maintainers re-issued this system as lead 3982 the same day.
2. **Transcription.** Two blind AI readers per text under one set of conventions (shapes only). The training letter was settled with reader A as pivot; the lead agent decided one dispute on the image (`transcription/0424_settle_decisions.tsv`).
3. **Key v1** (131 codes, `verification/key_v1.tsv`): monotone EM alignment (`scripts/em_align2.py`, the monterrey1674 `em_align.py` with an adjustable null prior) of the two cipher stretches of 24 Apr to the translation, seeded with 20 values taken from an unseeded run (`key_build/seed.json`); each code's value is its majority Viterbi segment.
4. **Held-out test M1.** Protocol (choosing the 25 Sep letter) stamped by FreeTSA at 06:18:01 UTC, before key v1 was frozen (it was written before the key was built; the stamps show only that it preceded the freeze); key v1 stamped 06:25:33 UTC; manifest of the held-out stamped 06:35:58 UTC; scored once.
5. **Key v2** (165 codes; `key.tsv` = `verification/key_v2.tsv`): the same alignment on 24 Apr plus 25 Sep. Protocol v2 (choosing the 20 Nov letter) stamped together with key v2, 06:45:08 UTC.
6. **Held-out test M2.** Two blind readers, given the folio extent so that they cropped only the cipher pages before locking their files; 164 disputes settled on the image by a third agent blind to the key (`verification/heldout_decisions_v2.tsv`, `verification/settler_notes.md`); manifest stamped 07:17:54 UTC; scored once.
7. **Bare letter** (14 Aug): key v2 applied unchanged to reader A's transcription (`decryption/0814.txt`) and to both readings group by group (`reading/0814_aligned_keyv2.tsv`), then read as sentences with every departure marked (`reading/0814_reading.md`).
8. **Bare letters of 11 Sep and 9 Oct 1675** (6 Dec): two blind AI readers, C and D (Claude Opus 5.5), transcribed both letters (`transcription/raw/0911_cipher_RC.tsv`, `_RD.tsv`, `1009_...`; agreement 0.90 and 0.91); their files were frozen and stamped (FreeTSA 2026-12-06 02:12:14 UTC, `verification/bare_freeze/`). The lead agent (who later built key v3; no blind settler) decided 9 disputes on image crops (`transcription/0911_settle_decisions.tsv`, `1009_settle_decisions.tsv`); elsewhere the pivot (C) stands, which also fixes the naming (`~z` for the barred z that reader D wrote `Z`; a partly lost group at the gutter as the visible group followed by `[lost]`). The settled texts, decisions and dispute lists and key v2 were frozen and stamped (02:15:09 UTC) before the first decode. Key v2 applied unchanged (`decryption/0911.txt`, `1009.txt`; `reading/*_aligned_keyv2.tsv`), read as sentences with every departure marked (`reading/0911_reading.md`, `1009_reading.md`) and translated (`translation/0911.md`, `1009.md`).
9. **Key v3** (219 codes, `verification/key_v3.tsv`, `scripts/build_key_v3.sh`): the key v2 alignment run on 24 Apr, 25 Sep and 20 Nov 1675; 12 values changed from v2 and 54 codes added. Three of the changes (80 on, 67 ni, 23 u) fit emendations the 11 Sep reading had already marked by sense before key v3 was built; for 80 = on the likelier cause is the writer's t and 8, which look alike, so that `to` (= on) was read as `80` in the training transcription, rather than a separate code. Frozen and stamped with protocol M3/M4 (2026-12-06 02:28:10 UTC). `key.tsv` stays key v2, and the readings use key v2.
10. **Held-out tests M3 and M4** (6 Dec): image 144 of volume 1 fetched after the freeze; its left page, f. 139v, ends Monterrey's letter of 8 May 1675 with two cipher stretches (main column lines 1-8 and 18-24, 234 groups), each with its clear written in the margin. Two blind readers (C, D) transcribed the main column, saved it, and only then the margin; one place settled (a stray token in reader C's file, by C's own note); reader C's margin text is the reference (D's differences not settled). Manifest stamped 02:49:35 UTC; each test measured once. Decodes `decryption/0508.txt` (key v2), `0508_keyv3.txt`; English translation of the marginal clear `translation/0508.md`. f. 139r, the start of the letter, was not fetched.
12. **Contemporary clear copies of the 11 Sep and 9 Oct letters** (reported 6 Dec 2026 by the contributor in a comment on PR #1331, after the readings above were frozen; the contributor transcribed both copies in PR #1380, `witnesses/`, with the group alignments in `witnesses/README.md`; the copy pages were not opened here, only the cipher side was checked against our settled transcriptions). 11 Sep: Mss/2408 ff. 115r-116r gives the letter in clear, with the docket 'Lo decifrado' on f. 116v; the signed original is Mss/2410 ff. 127r-128r. 9 Oct: Mss/2410 ff. 221r-222r, docket naming Monterrey. The copies supply words in the cipher stretches (the contributor quotes three stretches of the September letter and two of the October letter, with spelling normalised). Consequences recorded here: the decodes with key v2 and key v3 were made without them and stay what they are (a decode share, with the contributor's counts of 177/246 and 179/237 strict words); these two letters are not 'bare', and the strict shares record what the frozen key recovered before the copies were known. Two corrections originally recorded here have since been applied in `reading/` and `translation/`: September 'en que Dios nos castiga por nuestras propias manos' (the key reading has 'castigan nuestras propias manos'), and October 'en cualquier empeno en que V.E. y el Principe de Orange se pongan los ha de ir a buscar' (our draft translation reversed who seeks whom). Farah Laporte discussed the Prince's character in the September letter and cited Mss/2408 (2006-07, printed p. 101, n. 103; the printed page was not opened here). Round 18 (7 Dec 2026): the 'Reading from the contemporary copy' sections of `reading/0911_reading.md` and `reading/1009_reading.md` and the revised translation sections are read from the existing decipherment (not from the key); the key-based tables and counts are kept as scored. The contributor asks that the September decipherer, the unnamed October copyist and Laporte be credited; they are in `outcome.credits`.
11. **Statistical validation** (`docs/_validate.py`, `validation.tsv`): key v2 on the M2 held-out (1,265 read tokens, 131 types): -2.086 per letter on es-golden-age-nospace, against -3.553 for random keys (z 11.6) and -2.491 at best for keys annealed onto shuffled ciphertext (z 58.6): pass.

## Follow-up of 20 Dec 2026: key v4 from the contemporary copies, held-out tests M5 and M6, readings, recount

Done 20 Dec 2026 (about 19:30-21:00 UTC) by a lead AI agent (Claude Opus 5.5) and one blind helper AI agent, reader X (Claude Opus 5.5). No person has checked it, and no agent that did not build it has checked it yet.

- **Key v4** (249 codes; 15 values changed from key v3, 30 codes added; `verification/key_v4.tsv`, `key_build/v4/`): the key v3 procedure (`em_align2.py`, the 20 seeds, LMAX 4, null prior 0.2, 40 iterations) on the key v3 pairs + the 8 May marginal clear (f. 139v) + the five cipher stretches of 11 Sep and 9 Oct 1675 against their contemporary copies (`key_build/v4/copy_stretches.txt`, from `witnesses/`). Groups lost at the gutter become unique tokens that never enter the key. Protocol `verification/PROTOCOL_v5.md` stamped 19:45:17 UTC; key v4 frozen and stamped 19:48:15 UTC (`MANIFEST_key_v4.sha256`), before the held-out pages were fetched.
- **Held-out tests M5 and M6.** Inventario VII, Mss/2410 no. 21: Monterrey, Madrid 31 July 1675, "con fragmentos en cifra precedidos de su traducción". The cipher is on ff. 69r-70r (volume 3 images 70 R, 71 L-R) and the translation of the time on f. 67r-v (images 68 R, 69 L). Reader X (pivot, blind) and the lead agent (who built key v4; shapes only) transcribed the cipher; 44 places differ and none was settled on the image (pivot throughout, which can only lower the score; a departure from the protocol, which planned settling). The translation has one reader (X). Left out: the cipher after "a mi Hermano" on f. 70r, struck through by the writer, and the gutter note that renders it; the translation of the letter's own clear passage. 469 tokens, 456 groups. Manifest `MANIFEST_v5.sha256` stamped 20:35:11 UTC; each measured once. **M5, key v3: char 0.7901** against a best control of 0.2413 (pass). **M6, key v4: 0.7879** against 0.2391 (pass). Key v4 is not better than key v3 on this letter. The protocol's second letter (no. 83, 23 Oct 1675, f. 271) was not fetched: BNE Digital answered "503 Service Unavailable" for much of the session and returned some pages one request late (`NOTES_access.md` in the work folder).
- **11 Sep and 9 Oct read from the contemporary copies** (`reading/0911_copy_reading.md`, `1009_copy_reading.md`; `scripts/copy_lines.py`, `make_copy_readings.py`): the copies' words placed on the cipher lines by the key v4 alignment. Letters lost in a copy's binding count only where key v3 (never trained on the copies) gives them; three words of 11 Sep and the disputed alboroto/alboroço of 9 Oct are holes; 11 Sep adds "en obseruar", which the cipher has and the copy omits. **257 of 261 and 217 of 218 words.** These are readings from decipherments of the time (the September decipherer and the October copyist), not independent solutions.
- **14 Aug 1675 re-read with key v4** (`reading/0814_keyv4_reading.md`; 645 of 671 groups in the key): **225 strict words of 309 (0.728)**; key v2 gave 214 of 340 (0.629). The word totals differ because unread stretches are cut differently; each unread stretch is one hole.
- **Recount** (`scripts/count_reading.py` over the three letters counted since 3 Dec): **699 of 788 words (0.887)**; key v2 figure 570 of 823 (0.693).
### Two shares kept apart, why the denominator changed, and the settling of M5/M6 (20 Dec 2026)

- **Read from the contemporary copies (a collation; credit to the September decipherer and the October copyist):** 472 of 477 words (0.990): 11 Sep 255 of 259, 9 Oct 217 of 218. Fifteen of these words lost letters in a copy's binding; key v3 gives the missing letters (listed at the head of each reading).
- **Read by our key on cipher with no clear:** 227 of 311 words (0.730): 14 Aug with key v4, 225 of 309, plus "en obseruar" (11 Sep 128L6), which the cipher has and the copy leaves out, read with key v3.
- **Denominator 823 → 788 (-35).** 11 Sep 246 → 261 (+15) and 9 Oct 237 → 218 (-19): the copies give the real words; the key readings had counted unread stretches as one word each (11 Sep: 43 stretches) and nonsense runs as words, and counted each line-broken word twice. 14 Aug 340 → 309 (-31): the 3 Dec reading counted decoded syllable runs as strict words where they made no sense (e.g. 152L9 "han te lo do", four strict words) and split unread runs at each line; the 20 Dec reading makes such a run one unread stretch. The 20 Dec total is checked against an outside rule: where the copies give the real word count, the cipher has 2.50 groups per word (11 Sep, 652 groups, 261 words) and 2.27 (9 Oct, 494 groups, 218 words), so 14 Aug's 671 groups (645 in key) stand for about 268-296 words; 309 is above that range, not below it. Counted against the old 340 instead, 14 Aug would be 225/340 = 0.662 and the three letters 699/819 = 0.853.
- **M5/M6 settled (M7/M8).** The 44 differences between reader X and the lead reader on the 31 Jul 1675 cipher were settled on the image under a rule stamped before any place was looked at (`verification/SETTLE_RULE_v7.md`, FreeTSA 20:39:26 UTC; `decisions_v7.tsv`): only one place changed (70R24, 25 → 75); the image at this resolution does not decide the others, so the pivot stands; partly visible gutter groups are illegible. Re-measured (`PROTOCOL_v7.json`, `v8`, manifest stamped 20:40:12 UTC; a re-measurement of a burnt passage, not a new test): key v3 0.7901 (was 0.7901), key v4 0.7879 (was 0.7879); best controls 0.2469 and 0.2416. The translation still has one reader.
- **Search for a clear of 14 Aug.** The Inventario (VII, Mss/2408-2415) was split into its 1,384 items and searched by date (July-September 1675), writer and subject (Ronquillo, Mancera, Cristyn, plenipotentiaries, Bellegarde): no clear or copy of the 14 Aug letter is listed.

### Second follow-up of 20 Dec 2026: the bare letters of 3 and 17 July 1675 transcribed and read

Done 20 Dec 2026 (about 20:55-21:55 UTC) by a lead AI agent (Claude Opus 5.5) that had not worked on this target before, and one blind helper AI agent, reader Y (Claude Opus 5.5). No person has checked it, and no agent that did not make it has checked it yet.

- **Images.** 3 Jul (Inventario VII, Mss/2410 no. 70): f. 235r-v, volume 3 images 235 R and 236 L, held since 3 Dec. 17 Jul (no. 79): f. 259r-v, images 259 R and 260 L, fetched from BNE Digital on 20 Dec (`sources/raw/villahermosa_finish_2026-12-20/mss2410_v3_p259.pdf`, `p260.pdf`).
- **Transcription.** Two readers per letter: Y (blind to every key, decode and reading; pivot) and the lead agent L (shapes only, saved before Y's file was opened; L had read these NOTES, where some values are quoted, and before settling 17 Jul had read key v4 values while reading 3 Jul). Raw files `transcription/raw/0703_cipher_RY.tsv`, `_RL.tsv`, `0717_cipher_RY.tsv`, `_RL.tsv`. Agreement 541 of 585 and 468 of 511 positions (`scripts/compare_0703.py`, `compare_0717.py`). Settling rules written and stamped by FreeTSA before the comparison (`transcription/SETTLE_RULE_0703.md`, 21:17:34 UTC; `SETTLE_RULE_0717.md`, 21:42:43 UTC): pivot Y; a place changed only where an enlarged crop clearly shows the other reading; partly visible gutter groups read differently become `[lost]`. 3 Jul: 40 places, 6 changed; 17 Jul: 38 places, 9 changed (`transcription/0703_decisions.tsv`, `0717_decisions.tsv`). Settled files stamped before the first decode (`MANIFEST_0703_settled.sha256`, 21:19:17 UTC; `MANIFEST_0717_settled.sha256`, 21:47:47 UTC).
- **Decode and reading.** Key v4 unchanged (`decryption/0703_keyv4.txt`, `0717_keyv4.txt`; 560 of 575 and 494 of 509 groups in the key), read as sentences with every departure marked (`reading/0703_keyv4_reading.md`, `0717_keyv4_reading.md`; English summaries at their foot). Where the reading took reader L's group against the settled pivot (because only L's group makes the word), the word is a hole (`disp`). **3 Jul: 206 strict words of 255 (0.808). 17 Jul: 186 of 246 (0.756).** Word totals checked against the outside rule of the copies (2.27-2.50 groups per word): 575 and 509 groups stand for about 230-253 and 204-224 words; both totals are at or above that range.
- **What the letters say.** 3 Jul: the want of means as the cause of every ill in Flanders; Madrid consoles itself with hopes of the allies, who will look to their own houses when the subsidies are not paid; Messina; in clear, the Moorish siege of Oran. 17 Jul: after the loss of Limburg, no human help can be expected; Villahermosa's resolve not to refuse battle approved; Monterrey expects to be kept away from Madrid.
- **Code 80** (key v4 "on"; in training on 6, ia 5, xa 4) reads "xa" five times in the new letters (dexan, dexarse, dexar twice): each is an emendation and counted as a hole. Plain z (unbarred), not in key v4, stands for "que" six times.
- **Recount** (`scripts/count_all.py`, five documents): **1,091 of 1,289 words (0.846)**; it was 699 of 788 (0.887) over three documents. **Read from the contemporary copies** (credit to the September decipherer and the October copyist): 472 of 477 (0.990) as split on 20 Dec (the script, which splits by document, gives 474 of 479 by putting "en obseruar" with the copy). **Read by our key on bare cipher:** 619 of 812 (0.762): 14 Aug 225/309, 3 Jul 206/255, 17 Jul 186/246, "en obseruar" 2/2. The total falls because two bare letters that were not counted are now covered, as the read bar requires; no denominator was shrunk.
- **Not counted yet:** Mahudes, 4 Dec 1675 (Inventario VII, Mss/2410 no. 12, fol. 43, "con fragmentos en cifra"), Monterrey's, not transcribed (workable; the system is not checked).

### Third follow-up of 20 Dec 2026: the letter of 10 Apr 1675, key v5, the Mahudes fragments

Done 20 Dec 2026 (about 22:20-23:30 UTC) by a lead AI agent (Claude Opus 5.5) and one blind helper AI agent, reader Z (Claude Opus 5.5). No person and no agent that did not make it has checked it. Counts changed on 21 Dec after M10 (below).

- **10 Apr 1675** (Inventario VII, Mss/2414 no. 57, "en cifra, con su traducción", fol. 168). Cipher Mss/2414 f. 171r l.12-25 and f. 171v l.1-20 (volume 7 images 174 R, 175 L; fetched as JPEG 20 Dec, `sources/raw/villahermosa_finish_2026-12-20/mss2414_v7_p174.jpg`, `p175.jpg`); the translation of the time f. 168r l.12-21 and f. 168v l.3-17 (images 171 R, 172 L). f. 172r is the copy of Pedro Coloma's paper of 5 Apr 1675; f. 172v-173r blank with a docket. Two readers: Z (blind; pivot) and the lead agent L (shapes only, saved before Z's file was opened); 496 of 567 positions agree (`scripts/compare_0410.py`). Rule stamped before comparing (`transcription/SETTLE_RULE_0410.md`, FreeTSA 22:58:18 UTC): 64 places, 4 changed on the image (an `a` written past the margin, 63→69, 66→68, 36→35), 9 gutter groups normalised, the rest pivot (`transcription/0410_decisions.tsv`). Reader Z writes plain `z` where the earlier readers of this series mostly wrote `~z`; the crops show no bar, so the pivot's `z` stands (both stand for que). Translation one reader (Z), compared line by line with the lead agent's own reading of the image crops of the two cipher passages: no substantive difference. Settled files stamped 23:02:08 UTC (`transcription/MANIFEST_0410_settled.sha256`).
- **Key v5** (`verification/key_v5.tsv`, 262 codes; `key_build/pairs_v5.json`, `scripts/build_pairs_v5.py`): the key v4 procedure on the key v4 pairs plus the two 10 Apr stretches (242 and 318 groups against 439 and 631 letters). Reader Z's p-shaped letter (pem, por, po, pim) is named g as in the series. 9 values differ from key v4 (208 que→nque, 133 ment→ente, 155 den→orde, 132 medi→dio, 204 assi→ass, co homb→fo, bix espo→corr, x n→null, ni quel→uelo); 13 codes added, among them plain z = que and the lambda sign = a. Protocol M9/M10 (`verification/PROTOCOL_v9.md`, stamped 23:02:02 UTC, before key v5 was built) and key v5 (`MANIFEST_key_v5.sha256`, 23:05:33 UTC) frozen before any held-out page was fetched. The protocol text says "about 23:15 UTC"; it was written about 23:00 (the stamp gives the time).
- **M9/M10 (21 Dec 2026, after BNE Digital answered again).** Held-out Mss/2410 no. 83: Monterrey, Madrid 23 Oct 1675; cipher f. 272r l.10-24 and f. 272v l.2-16 (volume 3 images 272 R, 273 L), translation of the time f. 271r-v (images 271 R, 272 L), all fetched after the freeze. Readers Z (pivot, blind) and L (lead, who built key v5; shapes only, saved before Z's file was opened): 427 of 451 positions agree; settled under `verification/SETTLE_RULE_1023.md` (stamped 00:20:34 UTC before the comparison): 21 places, 1 changed on the image (46 -> 96), gutter groups normalised, the rest pivot (`verification/decisions_v9.tsv`). Translation one reader (Z); the clear passages Z mapped are left out of the reference. 448 groups (9 lost) against 876 letters (`scripts/build_holdout_v9.py`). Manifest `MANIFEST_v9.sha256` stamped 00:22:12 UTC and committed before measuring. **M9, key v4: char 0.8242** (best control 0.2531); **M10, key v5: char 0.8505** (best control 0.2497): both pass.
- **Re-judgement with key v5** (as PROTOCOL_v9.md fixed: only where key v5 differs from key v4; a letter takes it only if it does not lose words): 3 Jul 1675 **210/255** (was 206; plain z = que now in the key, four «que»[supplied] become strict; `reading/0703_keyv5_reading.md`); 17 Jul 1675 **187/246** (was 186; two «que» strict, one "que" lost to 208 = nque; `reading/0717_keyv5_reading.md`); 14 Aug 1675 would fall to 223 and stays with key v4 at 225/309 (`reading/0814_keyv5_judgement.md`). **Recount (`scripts/count_all.py`): 1,096 of 1,289 (0.850)**; copies 474/479 by the script; our key on bare cipher 622/810 (0.768). The denominator is unchanged.
- **Mahudes, 4 Dec 1675** (Mss/2410 no. 12, f. 43r-v; volume 3 images 43 R, 44 L, fetched 20 Dec): the cipher passages (f. 43r l.13-25, f. 43v lower third) are written over at the time with dense loops and heavy figures ("48 48 48", "88"), a deliberate cancellation; reader Z could read 34 of 133 positions cleanly and the readable figures (88, 98, 484, 882, 490) do not look like Monterrey's 1675 nomenclator. Not transcribed further, not counted. Class: illegible (cancelled at the time); only a multispectral image could show what lies under the over-writing. It is not a place for a person to look at.

## Held-out tests

Upstream `tools/holdout/` (identical to origin/main at e2e561057c and ea8775f5dc), metric `char`, 200 shuffled-key controls, bar 0.70 with a margin of 0.30 over the best control, as in monterrey1674; the reason (a new letter brings unseen codes) is in the protocols. The manifests were first committed in a local repository; those commits are not in this history, so the order rests on the RFC 3161 stamps (`.tsr`).

| Test | Key | Held-out | Groups | Char score | Best of 200 controls | Result |
|---|---|---|---|---|---|---|
| M1 | v1 (24 Apr) | 25 Sep 1675 | 505 legible (515 in RESULT_v1, 10 illegible; 461 in key) | 0.7405 | 0.2321 (mean 0.1317, z 16.42) | pass |
| M2 | v2 (24 Apr + 25 Sep) | 20 Nov 1675 | 1,353 legible (1,361 in RESULT_v2, 8 illegible; 1,265 in key) | 0.7438 | 0.1794 (mean 0.1086, z 21.64) | pass |
| M3 | v2 (24 Apr + 25 Sep) | marginal clear of 8 May 1675, f. 139v | 234 (212 in key) | 0.7990 | 0.2990 (mean 0.1715, z 13.29) | pass |
| M4 | v3 (24 Apr + 25 Sep + 20 Nov) | the same | 234 (218 in key) | 0.8445 | 0.2984 (mean 0.1821, z 14.05) | pass |
| M5, M6 | v3, v4 | 31 Jul 1675 (Mss/2410 no. 21) | see the follow-up of 20 Dec | 0.7901, 0.7879 | | pass |
| M7, M8 | v3, v4 | the same after settling | | 0.7901, 0.7879 | | pass (unchanged) |
| M9, M10 | v4, v5 | 23 Oct 1675 (Mss/2410 no. 83) | 448 (9 lost) | 0.8242, 0.8505 | 0.2531, 0.2497 | pass |
| M11 | v5 | 31 Jul 1675 again (seen; informative, gates nothing) | | 0.8047 | | - |

M1-M4 are below the README example's 0.85; M10 is above it.
- The freezes were not posted to the freeze registry (#1023), so under CONTRIBUTING they count as notices; the FreeTSA stamps give the times. A pass shows the code-to-value assignment is far from random on a letter the key never saw; it does not show that every value is right.

## Departures from the protocols

- **M3/M4 (6 Dec).** The protocol says "written about 02:30 UTC"; it was written about 02:27 UTC (stamp 02:28:10). The protocol named image "about 144"; the clear and both cipher stretches are on image 144 left, and nothing else was substituted. The held-out keeps the two struck groups at the start of line 1 (`~St ~ga`) and reader C's `e` and `à` at line ends (not seen by D) as the pivot has them. The lead agent who built key v3 settled the one dispute (a stray token). The freezes are FreeTSA notices, not posted to #1023.

1. **M1 blindness.** To find where the 25 Sep cipher runs, both readers opened low-resolution views of image 164, whose right page is the translation. Both say they read nothing of it before locking their cipher files. For M2 the extents were given and only cipher pages were cropped.
2. **M1 settling.** The lead agent, who built the key, looked at two strips; the image did not decide them and the pivot stands everywhere. For M2 the settling was done by an agent blind to the key.
3. **Translation settling.** The two readers' translations were not settled on the image in either test. They differ mostly in spelling; three M2 words where reader A marked doubt or loss were taken from reader B (`verification/reference_source_v2.txt`).
4. **M2 extent.** Two cancelled blocks (f. 240r lines 24-28, struck with wavy lines inside the stretch; f. 240v lines 24-29, scribbled out after it) were left out of the held-out before measuring.
5. **Times.** The M1 addendum says "about 07:05 UTC"; it was written about 06:35 UTC (stamp 06:35:58). Protocol v2 says "about 07:00 UTC"; it was written about 06:44 UTC (corrected in the v2 addendum). The protocol stamps cover a `.sha256` file holding the protocol's hash.

- **Frozen files and working paths.** The frozen protocols name the working folders (`reader_A`, `reader_B`, `output/monterrey1674_2026-12-02/scripts/em_align.py`). The alignment actually run is `scripts/em_align2.py` with its default null prior 0.2, which computes exactly what `em_align.py` does (the only change is that the prior can be set). The raw readings are in `transcription/raw/` and `verification/heldout*_readings/` here.

- **Names unified by the key's builder.** Before measuring, the lead agent (who built the key) unified sign names that the two readers wrote differently for the same shape: M1 `z` = `~z`, `#neq` = `+` (v1 addendum item 3); M2 the same, applied by `apply_settler.py` after the blind settler's decisions.
- **Extent cuts by hand.** `verification/heldout_settled_raw_v1.txt` and `_v2.txt` were cut from the settled files by hand: v2 keeps image 239 R lines 5-27, 240 L, 240 R (lines 24-28 replaced by a break), 241 L lines 1-9.

## Who read what

- **Follow-up of 26 Dec 2026:** Andrew Beling, with AI agents: three blind readers, one lead who made key v6 and the readings, one checker of the reading, and one agent that checked the finished folder. The key still rests on the translations made at the time and bound in the same volumes.
- **The two letters of 1676.** Carlos Ortega (coforfe), with an AI model: copies of the cipher and of the translations, the held-out test, the new values, the reading (issue #5971, 1 Jan 2027). The translators of the time made the clear texts. The count, the line by line check and the English here are ours.
- **Lead.** Brice Dudout found lead 2253 (4 Nov 2026, issue #254); this system is lead 3982.
- **Translators of the time.** The translations made for the Duke of Villahermosa of 24 Apr, 25 Sep and 20 Nov 1675. Every word of those three letters rests on them, not on our key.
- **The three counted bare letters (14 Aug, 3 Jul, 17 Jul 1675).** No translation seen; every counted word rests on key v5, judged word by word (`scripts/count_keyv5.py`). 14 Aug: blind readers A and B (3 Dec); 3 and 17 Jul: blind reader Y and the lead (20 Dec); reader disputes given a fresh third call by blind reader T (21 Dec). Read and translated by AI lead agents (3-22 Dec); the counts rerun by an AI agent that did not build them (22 Dec, `## Checks`).
- **Translators of the time, later letters.** 31 Jul 1675 (f. 67r-v, M5/M6), 10 Apr 1675 (Mss/2414 f. 168r-v, key v5) and 23 Oct 1675 (f. 271r-v, M9/M10); one reader each (X, Z, Z).
- **The 8 May 1675 letter (f. 139v).** Deciphered at the time in the margin (presumably by the Duke of Villahermosa's secretariat); lead 3982 (the maintainers' re-issue of Brice Dudout's lead 2253) pointed to it. Our readers transcribed cipher and clear on 6 Dec 2026 for M3/M4.
- **The 11 Sep and 9 Oct 1675 letters.** Transcribed by readers C and D and read with key v2 by the lead agent (6 Dec 2026); since then read from the contemporary copies that the contributor of PR #1380 reported (Mss/2408 ff. 115r-116r; Mss/2410 ff. 221r-222r), so their words rest on those copies and are not in the counted share.

## Follow-up of 26 Dec 2026

**What was wrong.** Many holes came from the transcription and from code words cut short, not from missing codes. On translated pages the text wanted "on" (written `to`) where the old
transcription had 80, and "mo" (written `so`) where it had 50. The old readers had not been warned that some signs look alike. Key v5 also cut the
values of long codes, because its alignment let one group stand for four letters at most.

**New transcription.** Two AI agents (N1, N2) read the seven counted pages again from the images. They had neither the key nor the text and were not told which
reading was wanted. Their readings were joined with the old one by a rule written and hashed first (`verification/RULE_reread.md`). They
gave the same group in 1,731 of the places compared; in 95 of these the old transcription had another sign. The look-alikes:

| signs | values | what tells them apart |
|---|---|---|
| `to` / `80` | on / xa | `to` is t and o |
| `so` / `50` | mo / ra | first sign s or 5 |
| 21 / 24 | y / t | the last figure |
| b / 6 | e | one sign under two names |
| 20 / 90 | por / por | same value |
| 13 / 18 / 19 | e / s / z | the last figure |

**Key v6.** The translated letters were aligned again with their translations, letting one group stand for up to ten letters
(`key_build/v6/`). Seventy values changed and 26 entries are new, 189 among them. `verification/key_v6_evidence.tsv` lists every change with the places in the translated
letters for and against it. The starting values for the long words were taken by hand from the translations. So the sentences are the
evidence, not the alignment.

Where the two blind readers wavered between the same two signs, the script that joined the readings had first settled four words (151R l15, 152L l13, 235R l15,
260L l6) against the hashed rule; this was found before posting, and all four are now holes, like "desnudo" (152L l11, see "The second check").

**Tests.**
- Vowel signs: the values were predicted for twelve translated places and hashed before the pages were looked at. The old transcription wrote both
  crosses as "+". A third blind reader (V1) counted the bars: 12 of 12 as predicted (`scripts/test_vowel_signs.py`).
- The same hashed file also predicted that `gur` at 233R l18 and l23 would prove to be written `gux`. That failed: V1 read `gur` at both.
- The repeat sign N: 6 of the 7 translated places inside a passage want the same value twice.
- Key v6, before 189 was added from that letter, on the letter of 23 Oct 1675, which had not been used to make it: 0.905 of the letters of the translation of the time, against 0.851 for
  key v5 (`scripts/score_1023.py`; shuffled keys reach 0.25 at most). With 189 in the key the script prints 0.914, but 189 was taken from this letter, so that figure tests nothing. The letter had been used before to test key v5, so this is not a held-out test.
- These hashes were made on our own computer and have no outside time stamp. The original hash files named a working path; only the file
  name in them was changed.

**The check, and what it corrected.** An AI agent that had not made the reading counted it again with a counter of its own and
looked at six lines and the doubtful codes of this set on the images.
- The first count put the letter of 3 July over 95%. The check took out words that are only the first figure of a cut number, and the letter came under the bar (0.946 then, 0.943 now).
- The reading had assumed that r looks like x in this hand. That is wrong: `cix`, `cox` and `cux` are written with a real x, beside
  `cir`, `cor`. `cix` and `cux` each have one translated place, where the old transcription had read `cua`.
- "no man" (151R l19) is "no fortune", and "munition" (236L l6) is "ambition".

**The second check.** After the folder was finished, another AI agent that had built none of it went through it and listed 36 points for this folder and
monterrey1674. It reran the scripts, read the Spanish against the English, and looked at some pages. What changed here:
- 152L l11, "desnudo", had been counted in the image-alone figure in the first version. Both readers had left the sign open between 63 and 69, and 69 was chosen because of the sentence. It
  is now a hole. It is kept in the second figure.
- `gux` = principe is in a letter with a clear of the time after all: 11 Sept 1675, Mss/2410 f. 127r, l.17, where the clear copy has "el Principe de Orange"
  (`witnesses/0911.txt`). So one counted word rests on the sense alone, not four.
- 14 Aug, 151R l13-15, was misread as a sentence: "the nearest [...]" are the people or things that want to persuade, not the beginning.
- Words supplied by us were marked as supplied, above all the "not" at 3 July, 236L l4. It did not check the blind readers' files line by line.

**What failed or stays open.**
- `mu` is su in the key and hu in the series ma ha, me he, mi hi, mo ho. The translated letters have one place for each. It stays su, and
  "rehusar" (17 Jul, 260L l12) stays a hole.
- 183 todo rests on one clean place (174R l25) and gives four counted words.
- `bux` bien (1 word) is in no translated letter. It rests on `bur`, on the pairs gux/gur, cix/cir and cox/cor, and on the sense. `gux` principe
  (3 words) has one place in a letter with a clear of the time.
- 189 is uoluntad. It was added after the check. The translated letter of 23 Oct 1675 has 189 + es in "las uoluntades de todos" (272R l23), the only
  place in a translated letter, and "las leyes de uoluntad agena" (the laws of another's will) fits 17 July, 259R l23. It adds one word.
- Five words have a sign on which both readers wavered: "podiamos" (151R l15, 25 or 26), "desnudo" (152L l11, 63 or 69), "u-" of "una" (152L l13, 23 or 25), "vencido"
  (235R l15, `in` or `on`) and "lo" (260L l6, 63 or 65). They are holes. The other sign makes no word in any of the five.

**The count, and the second figure.** Image alone: **766 of 831 (0.922)**. A word broken at a line end counts as two words, as before; with the
halves joined the share is a little lower (the checking agent worked it out). Many lines on the left pages end in a number of which the binding hides the
second figure. The key has nine to nineteen codes that begin with such a figure. At ten places only one of them makes a word that fits the
sentence. `scripts/cut_groups.py` lists all the codes for each place, and the places that were turned down. With these ten and the five words with a doubtful sign: 781 of 831
(0.940); 3 Jul 250 of 261 (0.958), 17 Jul 238 of 253, 14 Aug 293 of 317. This rests on the sentence as well as the image, so it is kept apart.

**What the letters now say.** Full English and lists of the changes are in `translation/0703.md`, `0717.md` and `0814.md`.
- 3 July: Monterrey doubts that Villahermosa can bring "«any» German" to the Netherlands (the start of "ningun" is cut). What they have enjoyed there (the noun is
  unread) has reduced those countries to «not» having any substance left to satisfy "the least part of their ambition"; the "not" is cut and supplied. People in Madrid rely on the forces of the allies and do not consider how they keep them
  when the subsidies are not paid.
- 17 July: Villahermosa cannot do other than he does. Monterrey approves of his resolve not to «refuse» battle ("rehusar" is a hole, see `mu`), since little is sacrificed
  and much is at stake.
- 14 August: the unrest in Brittany as a beginning to build on, if it is as great as people in Madrid are told; Manuel de Lira left out of the peace commission with almost no votes, only the
  Admiral placing him well; the siege of a town, probably Ath; the advice to persist in forming two bodies [of troops]; the Prince of Orange as master
  of the operations.

**The letter of 8 May 1675.** Its first page (Mss/2408 f. 139r) was looked at again. It is all in clear Spanish: Aranjuez, 8 May 1675; an appointment
as captain general of the artillery of Spain; the French in the citadel of Liège. There is nothing to decipher on it. The cipher of that
letter is on f. 139v (held-out tests M3 and M4).

## Two letters of 1676

Added 1 January 2027 from issue #5971 (Carlos Ortega, coforfe, with an AI model; repository https://github.com/coforfe/cartas-monterrey-1676, text and data CC BY 4.0).

| letter | cipher | translation of the time | Inventario VII, Mss/2413 |
|---|---|---|---|
| Salamanca, 6 April 1676 (`0406-1676`) | f. 147r-v (volume 6 images 153 R, 154 L) | f. 143r-v (images 149 R, 150 L) | no. 40 |
| Loeches, 18 November 1676 (`1118-1676`) | f. 252r-v (images 257 R, 258 L) | f. 248r (image 253 R) | no. 70, translation no. 68 |

Both are in the cipher of this folder, and neither was used to build a key. So they are the held-out test that key v6 lacked.

**His test.** The rule was written first (`verification/PROTOCOL_mss2413_coforfe.md`): at least 0.80 of the letters of the translation in order, and more than any of 200
shuffled keys. 18 Nov: 0.826 on the copy made before he read the translation, 0.835 after four corrections; best shuffled key 0.335. 6 Apr: 0.864 against 0.344. Both
passed. One caveat, which he states: about ten lines of the translation of 6 April were seen by chance before the cipher was copied. We did not run his program or repeat the shuffled keys.

**Our count** (`python replay.py`, own code): a word counts only when its groups spell it exactly. A group marked ? in the copy (doubtful, or cut by the binding) gives nothing.

| letter | words | key v6 unchanged | with the new values | with the ? groups taken as copied |
|---|---|---|---|---|
| 18 Nov 1676 | 153 | 131 (85.6%) | 137 (89.5%) | 138 |
| 6 Apr 1676 | 291 | 225 (77.3%) | 232 (79.7%) | 243 |

The second figure of 18 Nov also uses four signs that he looked at again (le, del, and como twice: `transcription/mss2413_1676/corrections.tsv`). The last column is not the headline.
The pull request review had counted 138 and 236 with another word division.

**New values** (`verification/key_v7_additions.tsv`): bez continua (two places, in both letters); 150 noticia, 111 Francia, 113 frances, 214 despues, 207 auiso, dum imperio, gi chi (one
place each). 150 = noticia also fits the letter of 14 August 1675, "las noticias mas uecinas", where this folder had guessed it. Key v6 stays the tested key and is not changed.
Two values are not used: **ga = cha** is doubtful, because in the letter of 3 July 1675 (235R l13) ga stands in "cierra una [...] que", where cha does not fit; and the
joined sign 3+ as a null.

**What they say.** In April, from Salamanca, Monterrey regrets that nobody in Madrid listens to Villahermosa while France prepares for the next campaign. He mistrusts the haste of the French to send
plenipotentiaries to the congress, and says that Madrid walks "with feet of lead". In November, from Loeches, he writes of the "lethargy" of the court and stops his ears in his retreat.

**Not checked.** The scans were not opened in the review. Each letter has one reader, an AI model. No person has checked them.

## Escalation

- [x] siblings: lead 3982's marginal clear of 8 May 1675 (Mss/2408 f. 139v) used as held-out M3/M4 (6 Dec). The volumes hold more translated Monterrey letters (Mss/2410 no. 73 was used as M2; Mss/2411-2414 hold others, by the Inventario). Later done: 31 Jul 1675 (M5/M6), 10 Apr 1675 (key v5) and 23 Oct 1675 (M9/M10) aligned or tested (20-21 Dec); the 1676 Monterrey letters seen in Mss/2411 and Mss/2412 use an all-number cipher, a different system, but two of 1676 in Mss/2413 are in this cipher (1 Jan 2027, `## Two letters of 1676`). The start of the 8 May letter, f. 139r, is all in clear (26 Dec).
- [x] clear-pages: the 14 Aug letter has none on the pages held.
- [x] known-keys: none found; the 1674 Monterrey key does not fit (40-47% of groups outside it).
- [x] print: no edition of this correspondence found (lead 2253 prior-art search, 6 Nov 2026; not repeated).
- [x] key-rebuild: key v2 from two letters, then keys v3-v5 (6-20 Dec), each tested on a further translated letter (M3-M10). Key v6 (26 Dec) is key v5 with longer code words, the vowel signs and the repeat sign, from a new alignment of the same letters; it is counted. On the 23 Oct letter, seen before, it scores 0.905 against 0.851 for key v5. Corrected 1 Jan 2027: this list said that no unused letter with a translation was left. Two were, in Mss/2413, and Carlos Ortega tested key v6 on them (0.835 and 0.864).
- [x] retry: the bare letters of 11 Sep and 9 Oct 1675 read with key v2 (6 Dec). Key v3 now exists (frozen 6 Dec); with it 640 of the 14 Aug letter's 671 groups have a value (key v2: 621), 614 of 652 for 11 Sep (601) and 458 of 494 for 9 Oct (443). Later: 11 Sep and 9 Oct read from the copies of the time; 14 Aug, 3 Jul and 17 Jul judged against key v5 (22 Dec), then transcribed again and read with key v6 (26 Dec).

## Follow-up of 21 Dec 2026: fresh third calls on reader disputes

The fifth Villahermosa round's blind reader T made a fresh third call at the older reader disputes of 14 Aug, 3 Jul and 17
Jul 1675 (34 places; rule stamped 21 Dec 2026 21:01:12 UTC: a call settles a place when it equals one of the two readings).
The sixth round (lead Claude Opus 5.5) applied them: where the dispute was a word's only departure and the call settled it to
the reading the word was built from, the word is now plain (`reading/third_calls_2026-12-21.tsv`: 14 Aug 13 words, 3 Jul 1,
17 Jul 3). Recount (`scripts/count_all.py`): **1,113 strict words of 1,289 (0.863)**, key share 639/810 (0.789); was 1,096
(0.850). Eleven of the 14 Aug places got a call that matched neither reading and stay open. No agent other than the one that
applied them has checked these changes. No new held-out pair of this system was found: the Monterrey letters of 1676 seen in
Mss/2411 (images 170-171, 473-474) and Mss/2412 (images 346-350) are in an all-number cipher, not the 1675 system. (1 Jan 2027: this is true only of those letters. Two letters of 1676 in Mss/2413 are in the 1675 system and have translations; see `## Two letters of 1676`.)

## Remaining gaps

64 of the 831 words of the three letters of 1675 are holes (14 Aug 27, 3 Jul 15, 17 Jul 22), and 75 of the 444 words of the two letters of 1676 (18 Nov 16, 6 Apr 59).

- the two letters of 1676: most holes are line ends in the binding of f. 147v and f. 252v, and words under the library's watermark in the image that was seen (f. 252r, last line) - blocker: needs-physical-access; the volume, or images taken with the binding opened. `reading/words_1676.tsv` lists every hole.
- ga = cha (6 Apr 1676, "desdichas"), the joined sign 3+ and code 304 - blocker: no-key-material; one or two places each. A further letter with a translation would settle them.

- 36 words cut by the binding at the line ends (14 Aug 17, 3 Jul 6, 17 Jul 13) - blocker: needs-physical-access; the volumes, or images taken with the binding opened, would settle them. For ten of them one figure is left and only one value fits (`scripts/cut_groups.py`).
- four codes with no value: 144, 121 (3 Jul), 115, 392 (17 Jul) - blocker: no-key-material; they stand in no translated letter, the two of 1676 included. A key sheet or another letter in this cipher with its translation would settle them. The fifth of this list, 150 (14 Aug), is noticia since 1 Jan 2027.
- five words with one sign on which both readers wavered between two shapes: "podiamos", "desnudo" and "u-" (14 Aug), "vencido" (3 Jul), "lo" (17 Jul) - blocker: needs-physical-access; a sharper image or the volumes would settle them. All five are in the second figure.
- `mu` in "rehusar" (17 Jul, 260L l12) - blocker: no-key-material; one translated place each for su and hu. A third place would settle it.
- 18 words whose groups are legible or nearly so but do not spell the word the sentence wants, such as "medios" with 132 medio and no s, or 48 where 46 is wanted (3 Jul 6, 17 Jul 5, 14 Aug 7) - blocker: no-key-material; slips of the clerk or doubtful signs that only the sender's draft or a decipherment of the time would settle. None is known.
- Mahudes, 4 Dec 1675 (Mss/2410 no. 12): cipher cancelled by over-writing at the time - blocker: illegible; a multispectral image might show it.
- three words of the 11 Sep copy and the disputed word of the 9 Oct copy - blocker: needs-physical-access; lost in the binding where the cipher's own groups are lost in the gutter of f. 127v.
- the cancelled cipher blocks of 20 Nov 1675 and 31 Jul 1675 - blocker: illegible.

## Maintainer review, round 5 (3 Dec 2026, PR #1217)
Integrated from PR #1217 (Andrew Beling) by Claude (AI agent) for Daniel Bourdeau, maintainer review (round 5):

- **Checked.** `sh scripts/check_all.sh` reproduces every derived file; `tools/holdout/check.py`: valid (two results,
  manifests match, stamps before the results); the 14 Aug count (214 strict words of 340, 0.629) recomputed with
  `scripts/count_reading.py`; `_check_profile.py`: valid.
- **English translations** written in review (`translation/0424.md`, `0925.md`, `1120.md` from the translations of the
  time; `translation/0814.md` from the draft reading).
- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau: **A** for 24 Apr, 25 Sep and 20 Nov (texts of the
  time); **B** for the 14 Aug draft reading, which builds sentences in places (Don Manuel de Lira and the consultation,
  "no tengo consuelo", "la experiencia del año passado") but not throughout (152L l6-9 and l17-24 do not build). Each
  unread stretch counts as one hole word, so the strict share is if anything high.
- **Credit.** Brice Dudout keeps the `new cipher` credit as finder of lead 2253 (issue #254), re-issued as lead 3982.
- **Write-up held** (Status: in progress): the marginal clear of 8 May 1675, the translated letters of Mss/2411-2414 and
  the bare letters of 11 Sep and 9 Oct 1675 are untried and have no outside blocker.

## Transcription doubts

The letters of 1676 (one reader, 1 Jan 2027):

- + / 1 (18 Nov, r01 and r10) - read: 1, the barred 1 of this hand; checked: image (by the contributor only), decode, transcription; "le", "del".
- 50 / so (18 Nov, r09 and v07) - read: so; checked: image (by the contributor only), decode, transcription; "como" twice; the flag on the 5 tells them apart.
- ga (6 Apr, v23) - read: ga, a hole; checked: image (by the contributor only), decode, transcription; "desdichas" wants cha, 3 July 1675 does not.
- groups with ? in `transcription/mss2413_1676/` - read: as copied, holes; checked: image (by the contributor only), decode, transcription; most are line ends in the binding.

The letters of 1675:

Three places of 3 July that Brice Dudout asks about (issue #5313, 30 December 2026). He looked at each once, without the expected word; only one of his three control signs came out right, so his choices do not count, and nothing is changed. In this round we asked BNE Digital for the pages by script and it refused, so we did not look.

- in / on (3 Jul, 235R l15, sign 10) - read: left open, a hole; checked: image, decode, transcription; `in` gives "vencido"; see the entry below
- so (3 Jul, 235R l23, sign 8) - read: so (mo), a hole; checked: image, decode, transcription; 10 would give "subsidios"
- 18 (3 Jul, 236L l24, sign 17) - read: 18 (s), a hole; checked: image, decode, transcription; 13 would give "tiene"; the doubt is the second figure

- 80 / `to`, 50 / `so`, 21 / 24, 13 / 18 / 19, b / 6 (all three letters, 26 Dec) - read: as both new blind readers wrote them; checked: image, decode, transcription; the readers were warned of the pairs and the places where they disagreed are in `transcription/reread_2026-12-26/disputes.tsv`.
- 63 / 69 (14 Aug, 152L l11) - read: left open, a hole; checked: image, decode; both readers wrote both signs, the sentence wants 69, "tan desnudo".
- 25 / 26 (14 Aug, 151R l15) and 23 / 25 (14 Aug, 152L l13) - read: 26 by the rule, and left open; both words are holes; checked: image, decode; both readers wrote both signs and the image does not settle them; the sentence wants 25 ("podiamos") and 23 ("una").
- `in` / `on` (3 Jul, 235R l15) and 63 / 65 (17 Jul, 260L l6) - read: left open, holes; checked: image, decode; both readers wrote both signs; the image favours `in` and 63, and the sentence wants them ("vencido", "lo").
- struck group (3 Jul, 236L l4) - read: one blotted group, then 48; checked: image, decode; "gozado".
- 45 / 85 (17 Jul, 259R l24) - read: 85, a hole; checked: image, decode; the first figure is written over, and 45 would give "cada".
- tall sign after 76 (17 Jul, 259R l26) - read: 4, a hole; checked: image, decode; not the usual 4; the word wanted is "exteriores".

- f. 139v (M3/M4), seven places - read: as reader C, the pivot; checked: image, decode, transcription; key v5 gives different values for the two forms of l23 (mo, b) and l24 (r, f) and does not settle them by itself; the struck `St ga` opening line 1 (reader D: a barred S or z); line-end `e` (l1) and `à` (l7, reader D `#caret 1`) seen by reader C only; l23 `so` / `10`, l24 `17` / `12`, `19 #endsign` / `12? #pflourish` (checked: image, undecided; pivot C).

- 11 Sep and 9 Oct 1675, t and 8 - read: by shape, two by sense and marked; checked: image, decode, transcription; key v5 gives `to` and 80 the same value (on), so that pair changes nothing; the writer's t and 8 look alike (`to` / `80`, `te` / `8e`); readers C and D differ at 233R l15 and 234L l21 and in the reading two groups settled as 80 read as `to` (= on) by sense (128L l17, l22), marked as emendations; key v3 gives 80 the value on (checked: image, decode). 50 / so and 20 / 90 as in the earlier letters. 127R l25 `ro` / `70` and 233R l21 `90` / `go` are undecided on the image; the reading follows reader D (`70` al, `go` cho) by sense, marked.

- 5 and s before o (50 / so) - read: by shape; checked: image, decode, transcription; key v5 gives ra for 50 and mo for `so`; the two look alike; the image settler told them apart by shape in M2 (12 to reader A, 9 to reader B); in the training letter they stand as reader A read them.
- 12 / 13 and 2 / 3 - read: as transcribed; checked: image, decode; key v5 gives f and e, m and n, so a wrong choice shows as a departure and counts as a hole; in this hand they are often not decided at this image resolution.
- groups lost in the gutter of f. 149v and f. 239v-240v - read: none, lost; checked: image, decode; no group, so no value; they are marked `??`.

## Checks

- **26 Dec 2026.** `sh scripts/check_reread.sh`: rebuilds the merge, the group files, the key, the decryptions, the tests and both counts from the blind readings, and checks the hashes of the rule and the prediction. An AI agent that had not made the reading reproduced the count with its own counter, and its corrections are in the figures above. It looked on the images at 152L l11, 259R l17 and l26, 260L l9, l13 and l23 and at the codes in x and r. It did not check the blind readers' files line by line, nor the test of the repeat sign. A second AI agent that had built none of it checked the finished folder; see "The second check" above. The older keys, frozen files and `key.tsv` (key v2) are unchanged.
- Follow-up of 6 Dec 2026: `sh scripts/check_all.sh` step 8 rebuilds key v3 (identical), the settled bare letters, decodes, aligned tables, the M3/M4 held-out and reference files and decodes, verifies the v3 manifests and recounts the readings; `tools/holdout/check.py`: M3 and M4 ok (order shown by the local commits and the FreeTSA stamps); `_check_profile.py`: valid; `_check_writeup.py --gate`: 0 new violations. **Cold check of the 6 Dec additions:** an AI agent of ours (Claude Opus 5.5) that built none of it, on 6 Dec 2026 about 02:58-03:15 UTC, reran every script twice on copies (check_all.sh, build_key_v3.sh, measure.py as a dry run on M3 and M4; all identical to what is shipped), verified every FreeTSA stamp against its manifest with the CA chain, recounted every figure, and checked about 300 groups on the images (no settled group found wrong; the differences are the shape ambiguities listed under `## Transcription doubts`). Verdict: ready with fixes; the fixes (settler disclosure, wording) are applied in this version. No page exists yet, so `_check_terms.py` has nothing to check.

- **Independent check of 22 Dec 2026 (after the profiles and translations were brought up to date).** An AI agent of ours that built none of it reran the count scripts and reproduced every count; compared the profile with these NOTES field by field and the new English with the counted Spanish word by word. Its corrections to the profile, the English and these NOTES are applied. It also found that the word judge counted three words as given by the key where it does not spell them (3 Jul 236L l24 "ti-", the line-end group l dropped; 17 Jul 259R l20 "pero", the pivot's leading e dropped; 14 Aug 151R l13 "cue-r po", one broken word counted as three) and two doubtful ones (17 Jul 260L l8-9 "e-/-s", 3 Jul 235R l22 "-n"), and estimated about 633 of 809, or about 630. **Corrected the same day, all five.** The word judge was made stricter for all three targets: `scripts/judge.py` now aligns each letter as one stream: every group of a judged line belongs to a word, so a word whose group was dropped at a line edge is a hole; the last word of a line and the first of the next may share the groups around the line end (only where the two lines follow each other in the transcription with no clear text between them), so a word broken across a line end, whether the reading writes it in halves or whole on one line, is judged with the groups on both sides; a final m is read as n only before the next half of a broken word; a reader dispute between punctuation and nothing gives no letters; where two alignments give the same count, the one whose strict words spell more groups is listed. So "so-/-n" from the key's "som" is a hole, and at "ti-/-ne" the gutter group l now goes with "-ne", which becomes the hole. Two reading items were re-written: 14 Aug "r po" is «-rpo», one word (the count has 308 words, not 309), and 17 Jul «e-»/«-s» are unread stretches, because the key gives e + s where the sense wants esos or estos. Count: 629 of 809 (0.778); eight words or half-words lost their credit and one ("grande", 3 Jul 236L l22, against the supplied «de» beside it) gained it (`reading/strict_count_changes_2026-12-22.tsv`). The English of 3 Jul, 17 Jul and 14 Aug follows the new holes.
- **Independent rerun of the strict count (22 Dec 2026).** An AI agent of ours (Claude Opus 5.5) that built none of it reran the count scripts and the 1674 merge and checked every letter with a verifier of its own (its own token preparation, key lookup and alignment): no strict word is left unspelled by its groups, every group of a judged line is taken exactly once, only the last word of a line and the first of the next share groups across a line end, and its own optimum equals the judge's count in every letter. It checked every 1674 and 1675 change and 27 of the Constable's against the reading, the transcription and the key and found them right under the rule; several are same-count swaps chosen by the tie-break, none a net gain. It reproduced 629 of 809. It also noted two runs that cross a line end where clear text lies between the two lines but the transcription leaves the clear rows out (20 Nov 1675 80L l11 to 80R l10; in 1674 the merged files drop clear rows, so the rule cannot see them); only null groups cross there and no count changes. The Spanish tables of the three English translations match the judge word for word, and the English marks exactly the holes.
- `sh scripts/check_all.sh`: every derived file reproduces from the raw readings (settled texts, disputes, decode, aligned table, held-out and reference files, pairs, manifests, key.tsv = key v2, reading counts).
- `sh scripts/build_key.sh`: rebuilds key v1 and key v2; every code and value is the same (131 and 165 codes, 0 differences).
- **Cold check.** An AI agent of ours (Claude Opus 5.5) that did none of the work checked both folders from the commits alone on 3 Dec 2026, about 07:20-07:50 UTC: it reran `check_all.sh` and `build_key.sh` twice, the four checkers and `_validate.py`; recomputed the four held-out scores with measure.py's own functions (all agree to 4 decimals), the stamp order and imprints, and the counts; and checked five places on the images (four agree; one bare-letter line favours reader B at two groups already marked as disputed or unread). Verdict: ready after fixes. Its 20 points (times, stamp wording, missing Escalation and registry lines, the miss not first in the Constable folder, counts, an over-sure "Oran") are fixed in this version.
- Checkers on main at ea8775f5dc plus this commit: `tools/holdout/check.py`: valid; `_check_profile.py`: valid (5 unknown fields); `_check_terms.py`: 0 hits; `_check_writeup.py --gate`: 0 new violations.

## Files

- Letters of 1676 (1 Jan 2027): `transcription/mss2413_1676/` (copies as sent, the earlier copy of 18 Nov, `corrections.tsv`), `witnesses/0406-1676.txt`, `1118-1676.txt`, `verification/key_v7_additions.tsv`, `PROTOCOL_mss2413_coforfe.md`, `decryption/*-1676_keyv6.txt`, `reading/*-1676_reading.md`, `reading/words_1676.tsv`, `translation/*-1676.md`, `replay.py`, `replay.tsv`, `replay.json`.
- Follow-up of 26 Dec 2026: `transcription/reread_2026-12-26/` (blind readings, merge, corrections, prepared groups; its README explains each); `verification/key_v6.tsv`, `key_v6_evidence.tsv`, `RULE_reread.md`, `PREDICTION_1675_vowels.md` and their hashes; `key_build/v6/`; `reading/*_keyv6_reading.md`; `decryption/*_keyv6.txt`; `translation/0703.md`, `0717.md`, `0814.md`; `scripts/check_reread.sh`, `merge_reread.py`, `prepare_keyv6.py`, `build_key_v6.py`, `decode_keyv6.py`, `test_vowel_signs.py`, `count_keyv6.py`, `cut_groups.py`, `score_1023.py`.
- Follow-up of 6 Dec 2026, M3/M4: `verification/heldout3_readings/` (the two readings of f. 139v, cipher and margin), `heldout_disputes_v3.tsv`, `heldout_decisions_v3.tsv`, `heldout_settled_v3.tsv`, `holdout_v3.txt`, `reference_source_v3.txt`, `reference_v3.txt`, `MANIFEST_v3.sha256` and stamp, `RESULT_v3.json`, `RESULT_v4.json`; `decryption/0508.txt`, `0508_keyv3.txt`; `translation/0508.md`.
- Follow-up of 6 Dec 2026: `transcription/raw/0911_cipher_RC.tsv`, `_RD.tsv`, `1009_cipher_RC.tsv`, `_RD.tsv`; `transcription/0911_*`, `1009_*` (disputes, image decisions, settled texts); `verification/bare_freeze/` (the two freezes and stamps); `decryption/0911.txt`, `1009.txt`; `reading/0911_reading.md`, `1009_reading.md`, `*_aligned_keyv2.tsv`; `translation/0911.md`, `1009.md`; key v3 (`verification/key_v3.tsv`, `key_v3_table.tsv`, `key_build/pairs_v3.json`, `scripts/build_key_v3.sh`, `scripts/build_pairs_v3.py`, `verification/MANIFEST_key_v3.sha256` and stamp); protocol M3/M4 (`verification/PROTOCOL_v3.md`, `PROTOCOL_v3.json`, `PROTOCOL_v4.json`).

- `transcription/raw/`: the two blind readings of the training letter (cipher and translation) and of the 14 Aug letter. The held-out readings are in `verification/heldout_readings/` (M1) and `verification/heldout2_readings/` (M2).
- `transcription/`: settled training cipher, disputes and image decisions, translation of the cipher parts; settled 14 Aug cipher and disputes.
- `key.tsv`, `key_build/` (pairs and seeds), `verification/` (protocols, keys, manifests, stamps, results, settling files).
- `decryption/0814.txt`, `reading/0814_reading.md`, `reading/0814_aligned_keyv2.tsv`, `validation.tsv`.
- Rounds of 20-22 Dec 2026: keys v4 and v5 (`verification/key_v4.tsv`, `key_v5.tsv`; key v5 counted, `key.tsv` stays key v2), held-out tests M5-M11 in `verification/`; the 14 Aug reading with the marks of key v5 (`reading/0814_keyv5_reading.md`, set by `scripts/judge.py --rewrite`; same words and count as the key v4 reading, 232 of 308); the 3 and 17 Jul letters in `transcription/0703_*`, `0717_*`, `decryption/*_keyv5.txt`, `reading/*_keyv5_reading.md`; the 10 Apr 1675 letter in `transcription/0410_*`; English `translation/0703.md`, `0717.md` and `0814.md` (22 Dec, from the counted readings, holes as counted); the count `scripts/judge.py`, `scripts/count_keyv5.py`; the words whose judgement the strict count of 22 Dec 2026 changed, in `reading/strict_count_changes_2026-12-22.tsv`.
- `scripts/`: `check_all.sh`, `build_key.sh`, `build_pairs.py`, `em_align2.py`, `key_from_viterbi.py`, `settle.py`, `apply_settler.py`, `compare.py`, `decode.py`, `aligned.py`, `count_reading.py`, and the settling scripts of the held-out tests.
