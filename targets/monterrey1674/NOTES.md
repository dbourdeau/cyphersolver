# monterrey1674: the Count of Monterrey to the Duke of Villahermosa, Brussels 1674 (BNE Mss/2408, lead 2253)

Status (26 Dec 2026): **read in part; 751 of 822 cipher words (0.914), not at the 95% bar.** The six letters with no clear of the time were
transcribed again and judged word by word against key v6, from the image alone: 9 May 237/252, 29 Jun 43/46, April f. 337 125/146,
September f. 247 277/304, 29 Apr (image 343 R) 37/42, May f. 332r 32/32 (`python3 -I scripts/count_keyv6.py`). It was 607 of 784. Five of
the 751 words use a value known only from the sense: four plain numbers marked with a caret, and "dias" (April, 341L l6), where the barred x = as. At the binding four more words have one figure of a cut
group left, and only one value fits, and one more word has a sign on which the readers differed and only one shape makes sense; with these five it is 756 of 822 (0.920), a second figure that is not the headline. AI agents did the
readings and no person has checked them. See `## Follow-up of 26 Dec 2026`.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

30 December 2026: the letter of 29 June 1674 set to read: with ~17 = *je*, from a letter of 2 April with a clear copy, it has 44 of 46 cipher words (95.7%), with no word to spare. The six letters are then at 752 of 822. The value rests on one place, and the target stays read in part.

Status (22 Dec 2026): read in part; not at the 95% bar. Letters read by the key alone (one definition for the three Villahermosa targets, 22 Dec 2026): the six bare letters judged word by word against key v5 (passed H6) by scripts/judge.py: 607 strict words of 784 (0.774; run with KEEP_TILDE=1, because in this cipher a tilde marks a barred code, not a cancelled group): 9 May 178/239, 29 Jun 40/45, April f. 337 103/132, September f. 247 227/299, 29 Apr (image 343 R) 31/39, May f. 332r 28/30 (KEEP_TILDE=1 python3 -I scripts/count_judge.py). Transcriptions for the judge are the two blind readers' files with their disputes kept as a|b and 76 of the fifth round's 88 third calls applied where they match (scripts/build_m1674.py); a word with an unsettled dispute counts only if both readings give the same value. Shown separately and not in the share: 1,015 of 1,045 words read from clears of the time (16 Sep, 23 Sep copy 2, 1 Sep memorandum). The count was made stricter on 22 Dec 2026: every group of a judged line now belongs to a word, so a word whose group was dropped at a line edge is a hole; with it, nine more third calls applied and two older faults corrected that the independent rerun found, the count is 607 of 784, was 598 of 797 (see `## Checks`). Earlier key-alone figure by hand: 607/779 (0.779). The status paragraphs below are as written at the time.

Earlier status, before the write-up of 22 Dec 2026 (write-up held by Daniel Bourdeau at the integration of PR #1199 until the translated letters were aligned and the bare letters re-decoded; both are done in the follow-up of 3 Dec 2026, see "Follow-up of 3 Dec 2026"; the 1 Sep cipher was read and the volume paged in the follow-up of 6 Dec 2026, see "Follow-up of 6 Dec 2026"). Read in part: the key was recovered from the decipherments and translations of the time in the same volume ("key recovered based on adjacent plaintext") and passed three frozen held-out tests on letters it was not built from (H1 key v1, H2 key v2, H3 key v3: 0.9041 against a best control of 0.3342). Ten readings made with key v3 give 1,243 strict words out of 1,779 (0.699). This includes the 23 September letter, for which a contemporary clear was found after the reading. Among the other nine, 994 of 1,462 words (0.680) are strict. The May passage on f. 332r contributes 28 of 30 words, and the French memorandum associated with 1 September contributes 309 of 463.

AI agents did the first round of this work on 2 Dec 2026, from about 17:54 to about 22:10 Eastern time (about 03:10 UTC on 3 Dec). Times of the stamps and tests are given in UTC, so some fall on 3 Dec. No person has checked any of it: not the transcriptions, the key, the tests, the readings or the translations.
- A lead agent (Claude Opus 5.5) built the keys, wrote the protocols, settled the reader differences on the images, ran the tests, and wrote this folder.
- Helper agents (Claude Opus 5.5), each blind to the key and to the other readers' files when transcribing:
  - 30 Mar cipher: T1, T2 (both cipher copies each). 30 Mar decipherment: C1, C2.
  - 8 Apr cipher: H1, H2. 8 Apr clear copy: H3, and R_B later the same evening.
  - Bare letters: R1 to R5 (two readers per letter, except as stated in the table below), and R_A later the same evening for 23 Sep copy 2.
  - 27 Sep cipher and clear: R_A and R_B later the same evening.
  - Readings of the bare letters: W1 and W2. English translations: R_A, after the second test was measured.
- A cold check by a further agent of ours (Claude Opus 5.5) that did no other part of the work is recorded under `## Checks`.
- **Follow-up, 3 Dec 2026, about 07:50-09:30 UTC** (Claude Opus 5.5 throughout): a lead agent (who built key v3, wrote protocol v3, ran H3 and wrote the changes); blind readers RA, RB (with three helper agents of its own, RB1-RB3), RC and RD for the new cipher letters and translations; a settler (blind to every key, decode and reading) who decided the reader disputes of the new letters and of H3 on the images; readers W3a and W3b for the re-reading of the eight bare letters with key v3 and the revised translations; and a separate cold checker.

## The volume

- **Holder and shelfmark.** Biblioteca Nacional de España (BNE), Madrid, Mss/2408, volume 1 of letters to the Duke of Villahermosa. Catalogue: Inventario general de manuscritos de la Biblioteca Nacional, vol. VII (Mss/2408-2415, pp. 259 ff.).
- **Images.** BNE Digital record https://bnedigital.bne.es/bd/card?oid=0000010219, licence given there as CC BY 4.0 (no image is in this folder); viewer of volume 1: `https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=N` (each page is also served as a one-page PDF, `.../bd/es/pdf?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=N`). BNE Digital gives the licence as CC BY 4.0. Image numbers below are the viewer's page numbers; no image is in this folder.
- **Image and folio.** Each image is a double page: the left page is a verso, the right page a recto. Up to about image 270, image N shows f. (N-5)v on the left and f. (N-4)r on the right; by image 275 the stamped folio numbers run one higher (image 275 right is stamped 272, image 277 right "27?", most likely 274, image 279 right 276, image 340 right 337, image 343 right 340). Folios below follow the stamps where they were read.
- **The letters in this key.** Letters of the Count of Monterrey from Brussels in 1674, signed "El Conde de Monterrey" (that he was then governor of the Spanish Netherlands is background not from the sources and not checked here). They are in one cipher system: numbers of one to three digits standing for letters, syllables and some words, plus letter-like signs, many with a bar. Other ciphers in the volume (Monterrey's own letters from Madrid, 1675; the Constable of Castile) are different systems: decoded with this key, 40-63% of their groups are not in it and the rest gives nonsense. They are not part of this folder.

| Letter | Folios (images) | Clear of the time | Used for |
|---|---|---|---|
| 30 Mar 1674, to the Maestre de Campo General | cipher copies ff. 190r-191r and 194r-195r (images 194-195, 198-199); decipherment ff. 192r-193v (images 196 R-198 L) | the Duke of Villahermosa's decipherment, "Copia de carta ... [descifra]da por el Duque", Bruges 1 Apr 1674 | training key v1 and v2 |
| 8 Apr 1674 | cipher f. 253r-v (images 257 R, 258 L); clear copy ff. 249r-250r (images 253 R, 254) | clear copy | held-out H1; then training key v2 |
| 27 Sep 1674 | cipher f. 274r-v by stamp (images 277 R, 278 L); clear ff. 272r-v (images 275 R, 276 L) | clear text headed "Bruselas 27 de Sept.e 1674", no signature | held-out H2; then training key v3 |
| 7 Sep 1674 | two cipher copies, ff. 285r-286r and 287r-288r by stamp (images 288 R-289 R, 290 R-291 R) | translation ff. 283r-284r (images 286 R-287 R) | training key v3 |
| 6 Sep 1674 | cipher ff. 299r-300r (images 302 R, 303 L) | translation ff. 297r-298r (images 300 R, 301 L), dated 6 Sep 1674 | training key v3 |
| 2 Apr 1674, first letter ("He visto lo que V.E. me dice en su carta de 31") | cipher ff. 304r-305r (images 307 R, 308 L) | "Copia de carta de Su Ex.a de 2 de Abril 1674", f. 303r-v (images 306 R, 307 L) | training key v3 |
| 2 Apr 1674, second letter ("Poco se me ofrece que decir ...") | cipher f. 335r (image 338 R) | "Descifrado de la carta de su Ex.a de 2 de Abril 1674", f. 333r (image 336 R) | held-out H3 |
| 1 Sep 1674: memorandum in French for the Prince of Orange | cipher f. 291r-v (images 294 R, 295 L; f. 292 is a blank leaf, image 295 R shows f. 293r through it), no clear words, no date | none: it is French, so the Spanish clear letter of 1 Sep on f. 289r (image 292 R) is not its translation; that letter asks Villahermosa to have the Prince told the same points in the same order (see `reading/0901_reading.md`) | read with key v3 unchanged (6 Dec 2026) |
| May 1674 (5 May in the inventory) | ff. 331r–332v, cipher on f. 332r (335 R) | none located | read with unchanged key v3 |
| 9 May 1674 | ff. 156-157 (images 160 R, 161) | none seen | read with key v2, re-read with key v3 |
| 29 Jun 1674 | f. 188 (image 192 R) | none seen | read with key v2, re-read with key v3 |
| about 16 Sep 1674 | f. 174r-v (images 178 R, 179 L) | the Inventario mentions a translation; not found on the images paged by 6 Dec 2026 (see Remaining gaps) | read with key v2, re-read with key v3 |
| 16 Sep 1674 | f. 176r (faded) and f. 177r (fresh-ink copy) (images 180 R, 181 R) | none seen | read with key v2, re-read with key v3 |
| April 1674, probably 27th | f. 337r-v by stamp (images 340 R, 341 L) | a faint second copy on images 341 R / 343 L may be clear; not read | read with key v2, re-read with key v3 |
| September 1674, day lost in the gutter | f. 247r-v (images 251 R, 252 L) | none seen | read with key v2, re-read with key v3 |
| 23 Sep 1674 | copy 1 ff. 260r-v (images 264 R, 265 L); copy 2, marked "Dupp.do", ff. 262r-v (images 266 R, 267 L) | a note on f. 261v says it was deciphered on the 25th ("Descifrado en el campo a 25 del d[ic]ho", two readers; the third reads "mal amigo?" for "en el campo"); the clear text of the letter is f. 281r-v (images 284 R, 285 L), found 6 Dec 2026 | read with key v2, re-read with key v3; key v3 checked against the f. 281 clear (6 Dec 2026) |
| 29 Apr 1674 (the "undated fragment") | f. 340r-v by stamp (images 343 R, 344 L; date on 344 L) | none | read with key v2, re-read with key v3 |

The images relied on are pages 194-199, 253-254, 257-258, 275-278, 286-291, 300-303, 306-308, 336, 338 (training and tests) and 160-161, 178-181, 192, 251-252, 264-267, 340-341, 343-344 (bare letters) of the viewer above; pages 176-177, 182, 268-274, 292-297 and 304 were looked at to identify letters and translations. In the stretch of images 285-344 image N right is f. N-3 recto by the stamps.

## The cipher

- A syllabic nomenclator with homophones: 184 codes in key v2, 16 of them nulls (key v5, 282 codes; key v6, the counted key, 298 entries). Numbers stand for letters or syllables (58 n, 67 r, 87 de, 47 que), some for words or names (172 regimiento, 152 Ypre, 120 Bruxas, 159 para). Letter-like signs are codes too (x s, g a, t to, t^ mo).
- A bar through a number usually marks another code (~36 la, ~39 lo, ~87 Neoporte, ~90 holand-, ~53 Dixmuda); a few barred groups are nulls. 8 is a null. Several letters open with nulls (7 . 9 . 8).
- The two copies of 23 Sep were enciphered separately: only 81% of their groups are the same, yet their decodes agree on 91.8% of letters. The differing groups are homophones that decode to the same text.
- All these statements are inferred from the alignment, not from a key sheet of the time; none was found.

## How the cipher works

A syllabary nomenclator with homophones, decoded with key v6 (`verification/key_v6.tsv`). The groups run on without word breaks. As now
understood it has five parts.

- **Numbers** stand for letters or syllables (58 n, 67 r, 87 de) or whole words (142 cuydado, 163 plaza). A bar over the number makes
  another code: 36 ya, ~36 la; 42 ce, ~42 el. In this cipher a tilde in the transcription marks that bar, not a struck group.
- **Letter-like signs** are codes too (x s, r y, u t). Three of them have several forms with different values:

| sign | form | value |
|---|---|---|
| g | loop, no bar (`gP`) | a |
| g | loop and bar (`gT`) | me |
| g | straight tail and bar (`gB`) | ta |
| f | small, one bar (`fS1`) | ti |
| f | long, two bars (`fL2`) | ma |
| t | two bars (`t2`) | to |
| t | one bar and a dot (`t1.`) | mo |
| t | tall and thin (`t1H`, also `#tl`) | pa |

- **4 and 9 look alike in this hand**, and they make different codes: 94 co / 99 fo, 47 que / 97 fe, 54 d / 59 o, 14 ro / 19 so,
  46 qua / 96 fa, 48 qui / 98 fi.
- **A vowel digit after a code word** changes its ending: 2 a, 3 e, 4 i, 5 o. The code is then only a stem: 153 principe, but
  153 2 l = princip-a-l; ~94 otro, but ~94 2 = otr-a.
- **~8 repeats the group before it.** A figure with a caret is a plain number (5 with a caret = five).

A worked line, September 1674, Mss/2408 f. 247r, image 251 R line 11 (`transcription/reread_2026-12-26/09xx_f247_prepared.tsv`):

| groups | ~34 | ~a | 36 | 87 | 68 | gB | 91 | 89 | ~39 | x | 5^ | ~h | 56 | 146 | 68 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| key v6 | no | ha | ya | de | s | ta | ca | do | lo | s | cinco | mi | l | hombre | s |

*no haya destacado los cinco mil hombres*, "has not detached the five thousand men". With key v5 the third group read "la" and the caret
number had no value.

## What was happening

The Count of Monterrey governed the Spanish Netherlands from June 1670 until he was recalled to Spain on 8 February 1675; his successor
was the Duke of Villahermosa, to whom these letters are addressed (Wikipedia, "Juan Domingo de Zuñiga y Fonseca", read 22 Dec 2026, https://en.wikipedia.org/wiki/Juan_Domingo_de_Zu%C3%B1iga_y_Fonseca). On 11 August 1674 a Dutch-Spanish army "led by William of Orange and Count Monterrey" fought Condé's French army at Seneffe
(Wikipedia, "Battle of Seneffe", read 22 Dec 2026, https://en.wikipedia.org/wiki/Battle_of_Seneffe). The letters themselves (folios in `## The volume`) show the spring and summer of 1674 from Brussels: troop moves
between Ypres, Nieuwpoort, Dixmude, Bruges, Ghent and Dendermonde as Dutch regiments arrive; Condé at Tournai; the imperial army under
Souches and the Marquis of Grana; in September the quarrel with the Prince of Orange.

## Method

1. **Upstream check.** Lead 2253 was found by Brice Dudout (4 Nov 2026; issue #254) and vetted upstream on 6 Nov (`research/vetting_2026-11/leads_2253_2254.md`, verdict open). [Corrected at the integration, 3 Dec 2026: "open" was the provisional verdict of that file. On main the lead's vetting verdict is `partly_read`, closed with the note that by the one-key rule the rest should go back as four leads, one per system; the three systems other than this one are re-issued as leads 3981-3983.] On 2 Dec (17:54 EST) and again before packaging (about 21:40 EST): no target folder, claim or pull request on lead 2253, Mss/2408, Monterrey 1674 or Villahermosa; nothing on it in issue #542.
2. **Transcription.** Cipher groups transcribed by blind AI readers under one set of conventions and a sign chart of shapes only (`verification/SIGN_CHART.md`). 30 Mar: two readers on each of the two cipher copies, settled position by position (`verification/consensus2.py` -> `transcription/0330_cipher_settled.tsv`). The Duke's decipherment: two readers, settled by the lead agent; letters hidden in the gutter are supplied in braces (`transcription/0330_decipherment_cipherparts.txt`).
3. **Key v1** (153 codes, 13 nulls; `verification/key_v1.tsv`): monotone EM alignment of the settled 30 Mar cipher to the decipherment (`scripts/em_align.py`, about 15 hand anchors); each code's value is its majority segment.
4. **Held-out test H1** (2 Dec): key v1 frozen and stamped by FreeTSA (RFC 3161) at 23:47:30 UTC before any held-out text was read; scored once with upstream `tools/holdout/measure.py` on the 8 Apr letter.
5. **Key v2** (184 codes, 16 nulls; `key.tsv`, frozen as `verification/key_v2.tsv`): the same alignment on 30 Mar plus 8 Apr (`scripts/build_pairs.py`, `key_build/`, `scripts/build_key.sh`).
6. **Bare letters** (2 Dec): key v2 applied unchanged to the two blind readings (`scripts/decode.py`, `scripts/decode_all.sh` -> `decryption/`), then read as sentences by W1 and W2 (`reading/`), every departure marked.
7. **Held-out test H2** (3 Dec UTC): protocol written and key v2 frozen and stamped (02:19:13 UTC) before any page of the 27 Sep letter was opened; two blind readers on the cipher and on the clear; disputes settled on the image by the lead agent, without opening the key file, though it had built key v2 and seen it earlier, so the settling was not blind to the key; manifest stamped 02:38:57 UTC; measured once.
8. **Statistical validation** (`docs/_validate.py`, `validation.tsv`): key v2 applied to the 27 Sep held-out (723 read tokens, 111 types) scores -2.111 per letter on the es-golden-age-nospace model, against -3.55 for random keys (z 10.0) and -2.326 at best for keys annealed onto shuffled ciphertext (z 8.7): pass.
9. **Translations** of the period clears and of the readings into English (`translation/`).
10. **Follow-up of 3 Dec 2026: new letters.** The translated letters of 7 Sep (two cipher copies), 6 Sep and 2 Apr (first letter) and the 1 Sep (?) cipher were transcribed blind (raw readings in `transcription/raw/`, named `<date>_<part>_<reader>.tsv`); the disputes of 6 Sep, 2 Apr and 1 Sep were settled on the images by an agent blind to every key (`transcription/settling/`; applied by `scripts/apply_settler_1674.py`; the pivot is the reader with fewer doubt marks). Each 7 Sep copy had one reader (the two copies were enciphered separately: 77% of groups identical). Translations: one or two readers, not settled on the image. Pairing of each cipher with its translation was checked with key v2 before training (`scripts/pairing_check.py`: char 0.52-0.69 against shuffled keys at most 0.21); the 1 Sep (?) cipher scored only 0.206 against the 1 Sep clear on f. 289 and 0.144 against the 8 Oct clear, above the shuffled keys (at most 0.14) but far below the true pairs, so it was left out of training: f. 289 may be a partial or summary clear of it.
11. **Protocol v3** (choosing the second letter of 2 Apr as held-out) written and stamped by FreeTSA at 07:51:24 UTC, before key v3 was built.
12. **Key v3** (270 codes, 28 nulls; `key.tsv`, frozen as `verification/key_v3.tsv` at 08:35:35 UTC): the same EM alignment (`scripts/em_align.py`, LMAX 10, `key_build/seed_v2.json`, 30 iterations) on 30 Mar, 8 Apr, 27 Sep, 7 Sep (both copies), 6 Sep and 2 Apr (first letter): `scripts/build_pairs_v4.py` -> `key_build/pairs_v4.json`, one pair per new letter (`scripts/letter_pair.py`: clear passages dropped from the cipher, the original's clear words removed from the translation). Of the 184 codes of key v2, 167 keep their value; 86 codes are new.
13. **Held-out test H3**: manifest stamped 08:36:00 UTC; measured once (below).
14. **Re-decode and re-reading**: `scripts/decode_all.sh` with key v3 (`decryption/`), then the eight bare letters re-read by W3a and W3b from their v2 readings, with the same conventions and every change of status listed at the head of each reading (`reading/`, aligned v2/v3 codes in `reading/W3/`); translations revised where the reading changed (`translation/`). The fragment's continuation (image 344 left, one reader) dates it 29 Apr 1674.

## Held-out tests

All three use upstream `tools/holdout/` (copied at origin/main 01bfbaf22b; unchanged at ea8775f5dc), metric `char`, 200 shuffled-key controls (seed 1674 for H1 and H2, 16740402 for H3), bar 0.70 with a margin of 0.30 over the best control. The bar of 0.70 rather than the README example's 0.85 was set in the protocol before H1, with the reason written down (on the training letter alone a key from one half scored 0.837 on the other half; a new letter brings unseen codes and new transcription noise). Order of events: RFC 3161 stamps from FreeTSA (`.tsr` files) on every manifest. The manifests were first committed in a local repository; those commits are not in this history, so `check.py` shows the order by the stamps.

| Test | Key | Held-out | Groups | Score | Best control (mean, z) | Verdict |
|---|---|---|---|---|---|---|
| H1 (2 Dec) | v1 (30 Mar only) | 8 Apr, f. 253r-v against ff. 249r-250r (1,151 letters) | 578 | 0.7750 | 0.2496 (0.1588, 17.97) | passed |
| H2 (3 Dec UTC) | v2 (30 Mar + 8 Apr) | 27 Sep, f. 274r-v against ff. 272r-v (1,376 letters) | 764 | 0.7907 | 0.2267 (0.1447, 20.53) | passed |
| H3 (3 Dec UTC) | v3 (30 Mar, 8 Apr, 27 Sep, 7 Sep x2, 6 Sep, 2 Apr first letter) | 2 Apr, second letter, f. 335r against the decipherment f. 333r (365 letters) | 189 | 0.9041 | 0.3342 (0.2166, 12.97) | passed |

- H1 and H2 are under the README example's 0.85; H3 is above it. No control reached any of the three scores (0 of 200). H3 is short (189 groups) and its controls run higher (best 0.334), as expected on a short passage.
- **H3 departures** (`verification/PROTOCOL_v3_ADDENDUM.md`, before the run): the held-out cipher was transcribed and locked by two readers (cropping only image 338 right) before key v3 existed, rather than after its freeze; the lead agent saw the settled held-out cipher and its decipherment after the training pairs were fixed and the EM run had started, before the freeze (key v3 is a deterministic function of the pairs and the seed: `scripts/build_key_v3.sh`). Disputes (16) settled on the image by the key-blind settler; the decipherment was not settled on the image (the two readers differ only in spelling). The protocol says it was written "about 08:20 UTC"; it was stamped at 07:51:24 UTC. The addendum gives the reference as 366 letters; it is 365 (the file count included the line end). Freezes v1-v3 were not posted to the freeze registry (issue #1023), so they count as notices; the stamps give the times.
- `docs/_validate.py` on H3 with key v3 (`validation_h3_keyv3.tsv`): underdetermined (186 read tokens, 76 types, 2.45 tokens per type: too few for the letter model to tell the reading from a key fitted to shuffled text). `validation.tsv` stays the H2 test of key v2 (pass).
- Strict counts: H1: 578 groups, 4 illegible, 534 with a code in key v1 (17 of them nulls), 40 groups (31 codes) not in key v1. H2: 764 groups, 3 illegible, 723 with a code in key v2 (38 nulls), 38 groups (31 codes) not in key v2. H3: 189 groups, 0 illegible, 186 with a code in key v3 (6 nulls), 3 groups (3 codes) not in key v3. (`scripts/count.py`.)
- **H1 departures** (`verification/PROTOCOL_v1_ADDENDUM.md`, written before the run): only one cipher copy of 8 Apr exists, so the held-out was settled from two readers of one copy (pivot H1, H2 fills only H1's lost groups); the clear copy had one reader (H3). The addendum's header gives its time as about 00:20 UTC on 3 Dec; it was written about 23:55 UTC on 2 Dec, before the stamp of 23:59:18 UTC. Later a second blind reader (R_B) transcribed the clear copy: 1,149 of the 1,151 reference letters match.
- **H2 departures** (`verification/PROTOCOL_v2_ADDENDUM.md`, before the run): the protocol named f. 275r (image 279 right) as the clear; both readers found it is another letter (7 Jan 1673), and under the protocol's fallback found the clear on images 275 R-276 L (f. 272r-v). The readers' cipher files were copied and hashed at 02:29 UTC before either opened a clear page (hashes in the addendum's folder, `verification/h2_readings/`). Cipher: 728 of 764 positions identical; 35 places differ: 21 settled on the image (8 for the non-pivot reader R_A, 13 for the pivot R_B), 1 partly (place 2), 13 left to the pivot (`verification/h2_settle_decisions_v2.tsv`). The frozen addendum says 19, 8 and 16: a miscount in the frozen file, left there; the decisions file is right. Clear: 16 word differences, 11 settled on the image (`verification/h2_settle_clear_v2.tsv`). `PROTOCOL_v2.md` says key v2 has 185 codes; it has 184 (the slip is in the frozen file and is left there).
- **What the tests show.** The code-to-value assignment of each key is far from random on letters it never saw. They do not show that every value is right, and they do not test the emended or supplied words of the readings. Values proposed in the readings (`reading/proposed_values_W1.tsv`, `reading/proposed_values_W2.tsv`) are not in key v2 and are untested.

## The bare letters, re-read with key v3

| Letter | Groups | Strict decode | Strict words | Words with a departure | Unread stretches | Read share (key v2) |
|---|---|---|---|---|---|---|
| 9 May (ff. 156-157) | 573 | 495 | 156 | 76 | 8 | 0.650 (0.635) |
| 29 Jun (f. 188) | 93 | 79 | 34 | 10 | 1 | 0.756 (0.667) |
| about 16 Sep (f. 174) | 403 | 326 | 100 | 54 | 17 | 0.585 (0.550) |
| 16 Sep (ff. 176-177) | 116 | 85 | 26 | 23 | 0 | 0.531 (0.510) |
| April, probably 27th (f. 337r-v) | 319 | 270 | 99 | 24 | 9 | 0.750 (0.677) |
| September, day lost (f. 247) | 636 | 568 | 211 | 62 | 20 | 0.720 (0.672) |
| 23 Sep, copy 2 (f. 262) | 735 | 680 | 249 | 50 | 18 | 0.785 (0.732) |
| 29 Apr, end of the letter (f. 340r, image 343 R) | 87 | 78 | 31 | 7 | 1 | 0.795 (0.692) |
| **Total of the eight letters (3 Dec)** | **2,962** | **2,581 (0.871)** | **906** | **306** | **74** | **0.705 (0.658)** |
| 1 Sep, memorandum in French (f. 291r-v; read 6 Dec, one settled transcription, three readers) | 1,214 | 1,155 | 309 | 125 | 29 | 0.667 (not read with key v2) |
| May, f. 332r (5 May in the inventory) | 69 | 66 | 28 | 2 | 0 | 0.933 |
| **Total of ten readings** | **4,245** | **3,802 (0.896)** | **1,243** | **433** | **103** | **0.699** |

- "Strict decode": both readers agree on the group, it is in key v3, and it is not a null. "Departure": a reader dispute settled by sense, an emended key value or a supplied value, each marked in the reading. Read share = strict words / (strict + departures + unread stretches), each unread stretch counted as one word. A stretch containing several words would make the reported share too high. Counts: `scripts/count.py`.
- Key v3 gives values that do not fit at some places (97 que, ~47 que, 2 a, 41 za, 21 ua, 163 aplaza, 64 ai, sign d = e; some of them fit elsewhere); the readers emended them back where they did not fit and marked each as a departure. The cold check found three plain words the decode did not give ("correspondencia", "expresadas", the "y" after "Tournay"); they are now marked as departures, and the 9 May count no longer counts the clear salutation (3 words). Each reading lists the words whose status changed from the key v2 reading.
- The two continuation lines on image 344 left (29 Apr, one reader) are read in `reading/undated_343R_reading.md` but not counted here. 23 Sep copy 1 was not re-read (copy 2 carries the text).
- Readers of the transcriptions as before (R1-R5, R_A). The words of these letters rest on key v3 alone. The readers completed those readings before the 23 September contemporary clear was identified.

## Follow-up of 6 Dec 2026 (answering #1219)

Done by AI agents on 6 Dec 2026 (UTC; 5-6 Dec Eastern time): a lead agent (Claude Opus 5.5), a blind transcriber (H) and an agent that paged the volume, all Claude Opus 5.5. No person has checked any of it.

- **The 1 Sep cipher is a memorandum in French.** The cipher on f. 291r-v (images 294 R, 295 L; not ff. 291r-292r: f. 292 is a blank leaf, and the text seen on image 295 R is f. 293r showing through it) was decoded with key v3 exactly as committed (`key.tsv`, unchanged) by `scripts/decode.py`: 1,155 of its 1,214 groups decode (0.951), 12 are nulls, 43 have codes not in key v3 and 4 are illegible. The edited reading opens “Memoire de ce que monsieur le […] informera monsieur le principe dorange de la part de […]”. The literal decode preserves Spanish values including principe, senor, regimiento, tercio and conde. That is why it did not pair with the Spanish clear on f. 289 (3 Dec, key v2: 0.206): it is not a translation of that letter. The clear letter of 1 Sep on f. 289r asks Villahermosa to have the Prince of Orange told the same points in the same order (flour at Ghent, Dendermonde and Brussels; carts and pioneers arriving; the man in charge of the Prince's hospital to confer with the King's; Don Francisco's memorandum on the Dendre; the march of the convoys "al avenante"), so the cipher is most likely the memorandum for the Prince that goes with it. That is our inference from the content; nothing on the page says so. Applying a known key unchanged is not a held-out test, and none is claimed.
- **Reading.** `reading/0901_reading.md`, with every departure marked: 309 strict words, 125 words with a departure, 29 unread stretches (0.667 read). Departures are many because the key's Spanish values do not always fit French (code 76 "tr" read "et" 16 times; g read "me" or "i"; 99 read "fo"); every such word counts as a hole. Codes not in key v3 that the French supplies are listed at the head of the reading (~43 "il" six times, 40 "lu", ~f "ma", 38 "li", 109 "artillerie"); they are departures, not key values. English: `translation/0901.md`.
- **Transcription.** Readers RB2 and RC (3 Dec) were settled on the image then (`transcription/settling/0901_decisions.tsv`, pivot RC, the reader with fewer doubt marks; `transcription/settling/0901_settled_3dec.tsv`). On 6 Dec a third blind reader, H (`transcription/raw/0901_cipher_H.tsv`), read the letter without seeing either reading, the key or a decode; 1,155 of 1,214 groups agree with the 3 Dec text. The 55 differing places (`transcription/settling/0901_disputes_H.tsv`) were looked at on the image by the lead agent, who had not seen the decode then but had seen key v3: 11 went to H, 44 stayed (`0901_decisions_H.tsv`, with a reason for each). Where 4 against 9, a strike under the stamp or a sign at the gutter could not be decided on the image, the majority of the three readers was taken. Result: `transcription/0901_cipher_settled.tsv` (SHA-256 8c5946715106f9c28d938decac2de5c3d0e14c4261470e5496f6e00694eff621, frozen before decoding).
- **The 23 Sep clear text found.** Paging the volume, the clear text of the 23 Sep letter was found on f. 281r-v (images 284 R, 285 L; the Inventario's item 117, "Bruselas, 23 septiembre 1674"): "Respondo a V.E. con el silencio delos extraordinarios accidentes ...", in a clean hand, with the postscript the cipher has. One blind reader, H, transcribed it (`transcription/raw/0923_clear_f281_H.tsv`; not settled on the image). Key v3 applied unchanged to the three cipher readings scores 0.788 (copy 2, R3), 0.774 (copy 2, R_A) and 0.794 (copy 1, R3) against it, against at most 0.197 for 200 shuffled keys; the 1 Sep cipher as a control scores 0.138 (`scripts/check_0923_clear.py`, tools/holdout's char metric). Key v3 was frozen on 3 Dec before this page was seen, but no protocol was written before the run, so this is a check, not a registered test. The clear confirms the reading's «silencio», «practicables», "Belueder" and "Bruselas" (267L3), and supports copy 1's "el no hauer de quedar" at 266R22-23 against copy 2. The reading of 23 Sep is left as it was; its read share is still that of our reading.
- **The f. 174 translation was not found.** Between 2 and 6 Dec every one of the volume's 588 viewer images has been looked at, one view at a time (images 1-53, 56-120, 124-150, 163-175, 183-191, 202-250, 261-263, 281-285, 311-336 and 345-588 on 6 Dec; the rest on 2-3 Dec). The readers did not identify the expected sequence about Desmotes, Don Francisco Pardo, Villeneuve, Artois and Condé. The pages were judged at viewing size, not read line by line. Closer inspection identifies f. 332r as the May item discussed below. Images 375R–377L belong to the reply following the Constable's letter signed on 374R. Borja's separate cipher begins at image 377R (f. 374r) and continues through 380L. The contemporary clear starts on 381R (f. 378r) and matches the notice about Bayonne. The inventory dates that letter to 14 December 1678 (VII, p. 272, item 157).

### May 1674, folio 332r

The BNE inventory, VII, p. 270, item 138, dates the letter beginning at f. 331r to 5 May. The month, year, signature and address appear on f. 332v. A fold hides the day. Monterrey's postscript says he deferred dispatch and then received a letter dated the 5th. The inventory gives no text of the cipher. Brice Dudout identified the collection as lead 2253. Its contemporary decipherments supplied the earlier project's key v3. No clear of these particular five lines was found on the four sides of the letter.

Two AI readers transcribed the five lines independently. Their preferred sign identities agree in 67 of 69 positions. With two nulls and one unresolved sign, 66 groups have non-null values. The unchanged key gives 28 of 30 words. The two restorations, *arrime* and *parte*, affect the description of the imperial army moving toward Trier. The surrounding clear names the Prince of Orange and Waldeck. [Spanish reading](reading/0505_reading.md), [English translation](translation/0505.md), [image decisions](transcription/settling/0505_decisions.md).

An AI reviewer who did not build the September work reran the target scripts on two copies, including the v2 and v3 key builds and the 23 September clear comparison. Both key builds matched at all 184 and 270 values respectively. The reviewer blind-copied two short passages of the French memorandum. Before enlargement 15/18 and 8/11 sign identities agreed. The original follow-up author settled the third reader's disputes. The automated French reading check returned marginal (clean share 0.555). The terminology checker found no page for this target. A further independent reader checked all 17 groups of the second May line and agreed on 16 preferred identities, including the crossed g. The disagreement affects the already bracketed word *parte*. The automatic language check on the mixed Spanish and English May reading file was marginal (0.560); the word-span check counts cipher words alone.

## Follow-up of 20 Dec 2026: two clears of the time found, held-out tests H4 and H5, recount

Done 20 Dec 2026 (about 19:30-21:00 UTC) by a lead AI agent (Claude Opus 5.5) and one blind helper AI agent, reader X (Claude Opus 5.5). No person has checked it, and no agent that did not build it has checked it yet.

- **The f. 174 translation is f. 175r.** The Inventario's "en cifra en parte, con su traducción" (VII, no. 77) is the clear page f. 175r (viewer image 179 right), held since 2 Dec in `sources/raw/monterrey1674_2026-12-02/`. It begins "Tambien a passado a Gante el thesorero General Desmottes ..." and runs to "... el daño que causarian en tierras Alem[ane]s y Holandeses". It renders the cipher of f. 174r lines 19-21 and f. 174v **and** the cipher end on ff. 176r/177r, so readings `0916_f174` and `0916_f176` of 3 Dec are one letter (`0916`). The 6 Dec paging judged the pages at viewing size and missed it.
- **The 1 Sep memorandum has its clear.** The Inventario's no. 72 (Mss/2408 fol. 166, "Mémoire de ce que Monsieur le Duc de Villahermosa informera Monsieur le Prince d'Orange de la part de Son Excellence le Comte de Monterrey concernant les munitions et provisions de l'armée de Flandres", "Sin lugar ni fecha") is the clear of the French cipher memorandum on f. 291r-v; f. 166r-v (viewer images 170 R and 171 L) was fetched from BNE Digital on 20 Dec (`sources/raw/villahermosa_finish_2026-12-20/`).
- **Transcriptions.** f. 175r: reader X (blind to every key, decode and reading) and the lead agent; two places settled on the image (`transcription/settling/0916_translation_f175r_*`). f. 166r-v: reader X (pivot, `transcription/raw/0901_memoire_f166_X.tsv`) and the lead agent (`..._L.tsv`); differences not decided on the image are holes in the reading. f. 281r-v (23 Sep clear): reader H (6 Dec, pivot) and reader X (20 Dec); three places settled on the image (`transcription/settling/0923_clear_f281_*`).
- **Key v4** (304 codes; 18 values changed from key v3, 34 codes added): the key v3 procedure (`scripts/em_align.py`, LMAX 10, seeds `key_build/seed_v2.json`, 30 iterations) on the key v3 pairs + the H3 held-out + 23 Sep copy 2 against f. 281 (reader H's text) + the French memorandum against f. 166 (reader X) (`key_build/pairs_v5.json`, `scripts/build_pairs_v5.py`). Some values move toward French (130 comte, 76 et).
- **Held-out tests H4 and H5** (protocol `verification/PROTOCOL_v4.md`, stamped 19:48:44 UTC before key v4 was built; manifest `MANIFEST_v4.sha256` stamped 20:32:07 UTC; each measured once): the 16 Sep letter (516 groups, reader R1 with R4's gutter groups, then f. 177r) against f. 175r. **H4, key v3: char 0.8189** against a best of 200 controls of 0.2276 (pass). **H5, key v4: 0.8464** against 0.2408 (pass).
- **Readings from the clears** (`scripts/make_clear_reading.py`, specs in `reading/clear_specs/`): 16 Sep 222 of 224 words, 23 Sep 317 of 326, 1 Sep memorandum 476 of 495. Holes: words lost in a clear's binding, and words on which the two readers of a clear differ. These are readings from translations and decipherments of the time made in the Duke of Villahermosa's secretariat, not independent solutions.
- **Recount** (`scripts/count_v4.py`): nine documents, **1,574 of 1,824 words (0.863)**; the six letters with no clear keep their key v3 readings (559 of 779, 0.718). Key-only figure of 3-6 Dec: 1,243 of 1,779 (0.699), `scripts/count.py`.
### Two shares kept apart, and why the denominator changed (20 Dec 2026)

- **Read from the clears of the time (a collation; credit to the Duke of Villahermosa's secretariat, not an independent solution):** 1,009 of 1,039 words (0.971): 16 Sep 216 of 218 (f. 175r), 23 Sep 317 of 326 (f. 281r-v), 1 Sep memorandum 476 of 495 (f. 166r-v).
- **Read by our key on cipher with no clear:** 565 of 785 words (0.720): the six bare letters with key v3, 559 of 779, plus the six words the 16 Sep cipher has and the translation leaves out ("en ese campo", "de su Magestad"), read with key v3.
- **Denominator 1,779 → 1,824 (+45).** The ten key readings of 3-6 Dec counted each unread stretch as one word, though a stretch often hides several words. Where a clear exists, the clear's own words replace the estimate: 16 Sep 171 + 49 = 220 → 224 (+4, of which 6 cipher-only words added and the two readings merged); 23 Sep 317 → 326 (+9); 1 Sep memorandum 463 → 495 (+32). The six bare letters are unchanged (779). The rule is the same throughout: one count unit per word of the text as written; a word broken at a line end counts once per half (this target's convention since 2 Dec), in the key readings and in the clears alike. The new denominator is larger, not smaller.
- **The six bare letters re-read with key v4** (reader W4, Claude Opus 5.5, the helper that had been the blind reader X, after its transcription tasks; `reading/keyv4_reread/`): 546 strict words, 195 with a departure, 39 unread stretches, against 559, 181 and 39 with key v3. Key v4 is worse on Spanish text: the French memorandum pulled some values toward French (153 ince for principe, 130 comte for conde, ~100 seigneurpr, 171 ey, 4 i), and every such place is an emendation. The key v3 readings stay the counted ones. A key built from the Spanish pairs only (key v3 pairs + 16 Sep + 23 Sep, without the memorandum) is the next extension; it would need its own held-out test before counting.
- **Departure.** The protocol names reader H's 23 Sep text; the pairs use H's text before the three settled places were corrected (`transcription/settling/0923_clear_f281_decisions.tsv`). This changes no code's value class but is recorded.

### Second follow-up of 20 Dec 2026: key v5 from the Spanish letters only, held-out test H6

Done 20 Dec 2026 (about 20:55-21:30 UTC) by a lead AI agent (Claude Opus 5.5) that had not worked on this target before. No person has checked it, and no agent that did not build it has checked it yet.

- **Protocol** `verification/PROTOCOL_v6.md`, stamped by FreeTSA at 20:56:45 UTC before key v5 was built: key v5 from the Spanish pairs only (the nine key v3 pairs, the H3 held-out, the 16 Sep 1674 letter against f. 175r; nothing from 23 Sep or the French memorandum), by the key v3 procedure unchanged (`scripts/build_pairs_v6.py`, `key_build/pairs_v6.json`); held-out the 23 Sep 1674 letter, copy 2 (reader R3), against its clear f. 281r-v as settled, lines 284R4 to the end (`scripts/build_holdout_v6.py`; 728 groups, 1,408 reference letters).
- **Key v5** (`verification/key_v5.tsv`, 282 codes): 6 values differ from key v3 (81 ba→ua, 4 quatro→i, 28 im→in, 2 a→null, ~72 pe→ne, ~184 simosenory→imosenory), each on a near-tie of the alignments; 12 codes added. Manifest `MANIFEST_v6.sha256` frozen and stamped 21:13:15 UTC, committed, then measured once.
- **H6, key v5: char 0.8622** against a best of 200 controls of 0.2296 (mean 0.1444, z 23.06): **pass**. For comparison only (not a test): key v3 scores 0.8388 on the same two files.
- **The six letters with no clear, re-read with key v5** (`reading/keyv5_reread/CHANGES.md`, decodes beside it; method and choice rule fixed in the protocol): 557 strict words against 559 with key v3; key v5 closes no hole and costs two words ("quatro" in 04xx, where code 4 now gives "i"; "Hoensbroeck)" in 09xx_f247, where the parenthesis now decodes "para"). By the rule fixed beforehand, the key v3 readings stay counted. The count is unchanged: **1,574 of 1,824 (0.863)**; clears 1,009 of 1,039 (0.971); our key on bare cipher 565 of 785 (0.720).
- **Why a better key does not help these six letters.** Their 220 holes are codes seen once or never in any training letter (~80, ~13, 74, ~111, 234, n4, the λ number mark) and sense emendations where the training letters fix a value the other way. More training on the same letters cannot close them; a clear of the time or further 1674 letters of this system with clears would. The Inventario (VII, Mss/2408-2415, split into its 1,384 items) lists no other Monterrey cipher of 1674 with a translation beyond those already used, and no Monterrey cipher from Brussels in another year.

## What the letters say

Spring and summer 1674: troop moves between Ypres, Nieuwpoort, Dixmude, Bruges, Ghent and Dendermonde as Dutch regiments arrive; the Prince of Condé at Tournai; news of the French in Franche-Comté (Besançon); the imperial army under Souches and the Marquis of Grana; the Prince of Orange. September 1674: the Spanish tercios to be taken from the allied army for Flanders and Brabant; Monterrey's quarrel with the Prince of Orange (27 Sep, in the period clear: a copy of the Prince's letter sent so that Villahermosa and the Baron of Hoensbroeck, as eyewitnesses, may say in secret whether it fits the facts). Per-letter summaries are at the head of each file in `translation/`. Identifications in round brackets there are ours and are not checked against a printed source.

New with the reading of 26 Dec 2026 (full English and lists of the changes in `translation/`):

- **9 May:** Condé camps towards "the bridge of Needra" (it was read as "bridge of stone"). "Needra" is not identified, and "piedra", stone, is possible if the
  clerk wrote ne for pi. Villahermosa is to come by Antwerp so as to be better covered. Enghien took the posts "at the first". The rest (Vaudémont at Besançon, Bourgomayne at Dole,
  the trench that would not be opened until the fourth) was in the earlier English and is now given by the key.
- **April:** word goes four ways to the duke, and to the prince with the news that he is made general of the cavalry. Grana comes to settle the operations of the
  campaign, not "rations" (the first half of the word is cut). The Prince of Orange's «troops» arrive every day and are of good quality to look at. The regiment of Westerlo goes to Cambrai,
  and another probably to Valenciennes (only "-ncianas" is given).
- **September:** the men whom the Prince of Orange has not detached are five thousand (the figure is known only from the sense). The «provision» is reduced to «six» squadrons; both
  words are supplied. Monterrey will pass to Ghent if the reports on Condé «ask» it. The Duke of Arschot's second letter is about wounded soldiers left in a town.

## Follow-up of 21 Dec 2026: fresh third calls on reader disputes

The fifth Villahermosa round (lead Claude Opus 5.6, stopped by a safeguard) had a blind helper agent, reader T, make a fresh
third call at 129 older reader disputes across the series (rule stamped 21 Dec 2026 21:01:12 UTC: a call settles a place when
it equals one of the two readings). The sixth round (lead Claude Opus 5.5) applied the calls: where a dispute was a word's only
departure and the call settled it to the reading the word was built from, the word is now plain
(`reading/third_calls_2026-12-21.tsv`, 48 words in this target: 9 May 26, 29 Jun 5, April f. 337 4, September f. 247 13; most
are the 97/47 and 93/43 naming of the same codes). Recount (`scripts/count_v4.py`): **1,622 strict words of 1,824 (0.889)**;
was 1,574 (0.863). Calls that matched neither reading leave their places open; nothing else changed. No agent other than the
one that applied them has checked these changes.

## Follow-up of 26 Dec 2026

**What was wrong.** Many holes came from the transcription, not from missing codes. The old readers had one name for signs with different values: three forms of g, two
of f, three of t. They also mixed 4 and 9. Key v5 therefore had wrong values for two codes: 97 was "que" (it is fe) and 99 was
"co" (it is fo).

**New transcription.** Two AI agents (F1, F2) read the counted pages again from the images, mixed with translated control pages. They had neither the
key nor the text and described shapes only. Their readings were joined with the old one by a rule written and hashed first (`verification/RULE_reread.md`). The letter
of May (335R) was not in this round: the agent that made key v6 read it from the image, so not blind. The checking agent later transcribed it again before seeing those groups (see "The second check").

**Key v6.** The translated letters were aligned again with their translations, letting one group stand for up to ten letters
(`key_build/v6/`). Suspect codes were left out of the starting values. Fourteen values changed (~70 among them), 21 entries are new, and five old sign
names are gone. `verification/key_v6_evidence.tsv` lists every change with its evidence.

Where the two blind readers differed but had one sign in common, the script that joined the readings had first settled two words
(161L l24, 252L l2) and one sign in a word already lost (341L l6) against the hashed rule; this was found before posting, and both words are now holes.

**The blind test.** The values of the look-alike signs were predicted and hashed before the control pages were read (`verification/PREDICTION_1674.md` and
its addendum). The rule for adopting a sign was at least 85% of at least four translated places. On the first three control pages no
value was contradicted, but some signs had too few places, so a third blind reader (V2) listed the signs on eight more
(`scripts/test_signs.py`):

| sign | value | V2, places as predicted | F1 and F2 |
|---|---|---|---|
| g, loop, no bar | a | 46 of 47; three more marked doubtful were all me | 9 of 9 |
| g, loop and bar | me | 13 of 13, and 12 of 13 marked doubtful | 1 of 1 |
| g, straight tail and bar | ta | 30 of 33 | none |
| f long, two bars | ma | 28 of 29 | 6 of 6 |
| f small, one bar | ti | 23 of 24 | 2 of 2 |
| t two bars | to | 27 of 27 | 7 of 7 |
| t one bar and dot | mo | 20 of 20 | 2 of 2 |
| t tall, thin | pa | 16 of 16 | 1 of 1 |
| 59 | o | 19 of 21 | 3 of 3 |
| 97, 98, 96, 99 | fe, fi, fa, fo | 5 of 5, 8 of 8, 6 of 6, 9 of 9 | 99: 1 of 1 |

The repeat sign ~8 fits all seven of its translated places (counted by the agent that made key v6). The hashes were made on our own computer and have no outside time
stamp. The original hash files named a working path; only the file name in them was changed.

**What failed or was corrected.**
- The hashed prediction told the two barred g signs apart by the place of the bar. That was wrong. The blind readers show that the tail
  decides: loop = me, straight = ta. The values were right, the description was not.
- A g with a straight tail and no bar was i in only 7 of about 10 places. It was not adopted. In the April letter (340R l18) it stands where "Bourgomayne" wants y, so that word stays a hole.
- ~7 is used here as a repeat sign like ~8 (two places, 252L l7 and 341L l8), because it looks and stands the same. This is not proven. One counted word rests on it, "manana" at 341L l8.
- The check found one g with two bars that had been taken for the sign with one (251R l8). It has no value.
- The bar that tells 42 from ~42 and 36 from ~36 was often missed in the old transcription. It was looked at again on the image at every counted place of 42 and 36.

**The check.** An AI agent that had not made the reading counted it again with a counter of its own and looked at six lines
on the images. It did not check the blind readers' files line by line, the control tests, or 335R, 340R and 252L group by group.

**The second check.** After the folder was finished, another AI agent that had built none of it went through it and listed 36 points for this folder and
monterrey1675. It reran the scripts, read the Spanish against the English, and looked at some pages. What it found here:
- It transcribed the May page (335R) again before opening our groups: 68 of 69 groups agree, the other has the same value, and all 32 words hold.
- "dias" (341L l6) also rests on the sense, so there are five such words, not four.
- Some points that we had called new were in the earlier English, and some supplied words were not marked. Both are corrected.
- It confirmed ~70 = gouernador in both copies of the letter of 23 Sept. It did not check the blind readers' files line by line.

**The count, and the second figure.** Image alone: **751 of 822 (0.914)**. A word broken at a line end counts as two words, as before; with the
halves joined the share is a little lower (the checking agent worked it out). At four places the binding has left one figure of a
group, and only one code that begins with it makes a word that fits: "en" and "para" and "a" in the September letter, "a" in the April letter. For "para" the figure is a 1,
and 52 codes begin with 1, so the sentence carries more of the weight there. `scripts/cut_groups.py` lists the codes for each place and the
places turned down. With these four and "pi-" (252L l2, ~n or ~72; "pidieren" is the only word that fits): 756 of 822 (0.920). "Mastrique" (161L l24) is left out,
because the number looks barred on the image and ~13 has no value; the name is doubtful. This rests on the sentence as well as the image, so it is kept apart.

**Added after the check.** ~70 is gouernador. The letter of 23 Sept. 1674 (copy 2, 267L l7) has ~70 + y for "gouernadores", and its clear of the time (285L l3) says so. Key v5 had only
"goue", the beginning. With it "los gouernadores de esa prouincia" on 9 May (160R l14) is given by the key; it adds one word.

## Remaining gaps

71 of the 822 words of the six letters are holes (9 May 15, 29 Jun 3, April 21, September 27, 29 Apr 5, May none).

- 27 words cut by the binding at the line ends (9 May 4, April 13, September 10) - blocker: needs-physical-access; the volume, or images taken with the binding opened, would settle them. For four of them one figure is left and only one value fits (`scripts/cut_groups.py`).
- 26 words with a code that has no value: 74 (in "fixo", "Dixon", "axustar"), 123 (campana), ~80, ~102, ~111, ~361, 144, 158, 234, 480, 581, ~45, ~e, ~u, 6, `mir`, `yuz`, the double f sign and the g with two bars - blocker: no-key-material; none has a settled value in the letters with a clear or a translation of the time. The Inventario lists no clear for these six letters. A key sheet or another 1674 letter in this cipher with its clear would settle them.
- 16 words whose groups are legible but do not spell the word the sentence wants (9 May 4, 29 Jun 3, April 3, September 5, 29 Apr 1), among them the name "Lineuhe" - blocker: no-key-material; slips of the clerk, codes seen once, or bars that did not come out in the image. The sender's draft or a decipherment of the time would settle them. None is known.
- two words with one sign on which the readers differed between two shapes: "Mastrique" (9 May, 161L l24, 13 or ~13) and "pi-" (September, 252L l2, ~n or ~72) - blocker: needs-physical-access; a sharper image or the volume would settle them.
- 30 holes in the three letters read from clears (16 Sep 2, 23 Sep 9, 1 Sep memorandum 19): words lost in the binding of f. 175r, f. 166v and f. 281v, and words on which the two readers of a clear differ - blocker: needs-physical-access; a gutter-safe image or the volume.
- 16 Sep, f. 176r, the faded copy - blocker: illegible; the fresh copy f. 177r and the translation f. 175r carry the text.

## Escalation

- [x] siblings: the volume's other systems sampled (Monterrey 1675, Constable of Castile): different keys
- [x] clear-pages: clears of 27 Sep (H2), 7 Sep, 6 Sep and both 2 Apr letters found and used (3 Dec 2026); the 23 Sep clear on f. 281r-v (6 Dec 2026); the f. 174 translation on f. 175r and the French memorandum's clear on f. 166r-v (20 Dec 2026); the Inventario lists no clear for the six remaining letters
- [n/a] known-keys: no key of this system is known in DECODE, the repository or print (upstream vetting of 6 Nov)
- [x] print: no edition found (vetting of 6 Nov; two web searches and a full-text search of the Colección de documentos inéditos vol. 67, 3 Dec 2026); not exhaustive
- [x] key-rebuild: key v3 from seven letters (eight cipher texts), tested on a held-out letter (H3, passed); key v5 (20 Dec 2026, H6, passed); key v6 (26 Dec 2026) from a new alignment, its look-alike signs tested by blind readers on translated pages, not on a new letter
- [x] retry: the six letters with no clear transcribed again and read with key v6 (26 Dec 2026); the eight bare letters re-read with key v3 (3 Dec 2026); the 1 Sep cipher read with key v3 (6 Dec 2026)

## Maintainer review (3 Dec 2026, PR #1199)
Integrated from PR #1199 (Andrew Beling) with these fixups, each a decision by Daniel Bourdeau, 3 Dec 2026, applied by
Claude (AI agent) for Daniel Bourdeau:

- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau: **A** for the three letters with a period clear (30 Mar
  from the Duke's decipherment, 8 Apr and 27 Sep from the clear copies of the time), whose text is that of the period;
  **B** for the eight bare letters read with key v2: coherent sentences in context (for example 29 Jun continues the
  clear sentence on Marignian's regiment, "marche azia la Villa de «Diesmude»"), every departure marked in place, but
  heavy with supplied values and settled disputes (strict read shares 0.51-0.73). The readings were read as sentences
  against their translations; the transcriptions were not compared with the images here.
- **Held-out tests.** H1 0.775 against a best control of 0.250 and H2 0.791 against 0.227, each against a bar of 0.70
  fixed in its protocol beforehand. Neither freeze was posted to the freeze registry (issue #1023), so under
  CONTRIBUTING both freezes count as notices; the FreeTSA (RFC 3161) stamps show the time independently.
- **Headers.** `key.tsv` and five reading files (04xx, 0509, 0629, 0916_f174, 0916_f176) called key v2 "untested"; they
  were written before H2 and now say that key v2 passed H2. The frozen copies (`verification/key_v2.tsv` and the
  manifests) are unchanged.
- **Method step 1** corrected: lead 2253's verdict is `partly_read` (see the bracketed note there).
- **Credit.** The `new cipher` credit for lead 2253 now names issue #254, where the lead was reported, beside issue
  #969, the rule for finders' credits.
- **Write-up held**: Status is in progress. The gaps on the translated letters, the re-decode, image 344, the 23 Sep
  decipherment images and print have no outside blocker, so under the stopping rule "read in part" is not yet a
  stopping point; they are listed under Remaining gaps as not-attempted, and Andrew Beling is asked on the pull request
  whether he plans to align the translated letters and re-decode.
- **Lead 2253** stays closed (`partly_read`), its note amended through `docs/_check_catalogue.py --close`; the other
  three systems are re-issued as leads through `research/issue_leads_2026-12-03_lead2253_split/candidates.json` and
  `merge.py`: 3981 Constable of Castile (Madrid 1673-75), 3982 Monterrey (Madrid/Aranjuez 1675), 3983 Borja (Madrid
  1673/1679).


## Maintainer review, round 5 (3 Dec 2026, PR #1219)
Integrated from PR #1219 (Andrew Beling) by Claude (AI agent) for Daniel Bourdeau, maintainer review (round 5):

- **The follow-up asked for on #1199 is delivered.** The translated letters of 2 Apr (both), 6 Sep and 7 Sep are
  aligned and key v3 (270 codes) is built from seven letters; held-out H3 passed (0.9041 against a best control of
  0.3342; `tools/holdout/check.py`: valid, three results). The eight bare letters are re-read with key v3: 906 of
  1,286 words strictly (0.705), recomputed with `scripts/count.py`. Print: a further short search found no edition.
- **English translations** of the four newly aligned letters were written in review (`translation/0907.md`,
  `0906.md`, `0402a.md`, `0402b.md`), from the Spanish of the time as transcribed; that gap is closed.
- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau: **A** for the four new letters with a text of the time;
  **B** for the eight bare letters re-read with key v3 (coherent in context, every departure marked, strict shares
  0.53-0.80). Key v3 gives a few values these letters reject (97 = que, ~47 = que), emended back and marked. An unread
  stretch counts as one hole word, so where it covers more than one word the strict share is slightly high.
- **Write-up still held** (Status: in progress): the 1 Sep (?) cipher has not been read as a bare letter, and the rest
  of the volume has not been paged for the 23 Sep decipherment and the f. 174 translation. Neither has an outside
  blocker, so "read in part" is not yet a stopping point.

## Maintainer review, round 17 (5 Dec 2026, PR #1334)
Integrated from PR #1334 (Andrew Beling) by Claude (AI agent) for Daniel Bourdeau, maintainer review (round 17):

- **Checked.** `sh scripts/check_all.sh` runs through; `scripts/check_0505.py` gives 28 of 30 strict words and two readers agreeing on 67 of 69 groups; `scripts/check_0923_clear.py` reproduces the three scores of key v3 against the 23 Sep clear (0.774 to 0.794, best shuffled 0.1970); the target-wide count 1,243 of 1,779 (0.699) recounted with `scripts/count.py`; `_check_profile.py`: valid; `tools/holdout/check.py`: valid (the three earlier results; this PR adds none). The 23 Sep comparison is retrospective, as the PR says, and is not a held-out test.
- **Reading reviews**, grade B for the 1 Sep French memorandum and for the May passage on Trier (`outcome.texts`).
- **Not checked.** The claim that the translation listed for f. 174 is not among the 588 views paged; the Trier restorations rest on the f. 174v parallel only.

## Transcription doubts

Four places of 9 May that Brice Dudout asks about (issue #5313, 30 December 2026). He looked at each once, without the expected word; only one of his three control signs came out right, so his choices do not count, and nothing is changed. In this round we asked BNE Digital for the pages by script and it refused, so we did not look.

- ~x (9 May, 160R l6, sign 4) - read: ~x (te), a hole; checked: image, decode, transcription; the sentence wants t1 ("motibo")
- ~85 (9 May, 160R l12, sign 8) - read: ~85 (nou), a hole; checked: image, decode, transcription; 85 without a bar would give "buena"
- ~13 (9 May, 161L l24, sign 8) - read: ~13, a hole; checked: image, decode, transcription; see the next entry
- ~u (9 May, 161R l1, sign 4) - read: ~u, a hole; checked: image, decode, transcription; ~11 would give "tuue"

- 13 / ~13 (9 May, 161L l24) - read: ~13 by the rule, a hole; checked: image, decode; both readers wrote both signs and the number looks barred on the image; "Mastrique" would need 13.
- ~n / ~72 (September, 252L l2) - read: ~72 by the rule, a hole; checked: image, decode; one reader wrote ~n, the other both; the image looks like ~n, and the sentence wants it ("pidieren").
- forms of g, f and t (all six letters, 26 Dec) - read: by the form of the tail and the number of bars; checked: image, decode, transcription; `transcription/reread_2026-12-26/disputes.tsv` lists each place where the two blind readers used different names.
- 4 / 9 (all six letters, 26 Dec) - read: as both new blind readers wrote them; checked: image, decode, transcription; tested on translated pages.
- 251R l8, g with two bars - read: a separate sign, no value; checked: image, decode; one blind reader also wrote two bars.
- 252L l16, 59 or ~59 - read: 59; checked: image, decode; the faint line is show-through.
- barred x at 341L l6 and l10 - read: as; checked: image, decode, transcription; one blind reader told it from ~x = te, and only "dias" (l6) is counted on it.
- 343R l2, ampersand-like sign - read: 82, a hole; checked: image, decode; it is not a number.

- date of the 6 Sep 1674 cipher (image 303 L) - read: 6 Sep; checked: image, decode, transcription; reader RA read "6 de Feb.o", reader RB2 "6 de 8bre?"; its translation (image 300 R) is dated 6 Sep 1674 and pairs with it (key v2 decode 0.586 against shuffled keys up to 0.19). Read: 6 Sep.

The 7 Sep copies (one reader each) were not settled; where the copies differ the alignment takes each as read.

Round 5 settler notes (`transcription/settling/`, `verification/settler_notes.md`): 97 against 47 and 94 decided by the open head of the writer's 4; barred 21, 31, 41 against 24, 34, 44 by the crossed 1; #tl/t, g^/gi, l/( and #sbar/ff are one sign under two names.

- 4 or 9 (all letters) - read: as each reader wrote it, `?` kept; checked: image (H2 places), decode, both transcriptions; the hand's 9 with a straight tail looks like its 4 (e.g. 27 Sep 277 R 21 first group, 54 or 59, left to the pivot reader).
- 7 written ")" (all letters) - read: 7; checked: image, decode; key v5 has 27 (en) and 77 (y); "27" against "77" at 277 R 11 not decided, pivot reader's 27 kept.
- t / ~t, t^ / ~t^ (27 Sep, five places) - read: unbarred where the crossbar is the normal short one; checked: image, decode (277 R 7, 17; 278 L 14); key v5 gives both forms the same value (to, mo), so nothing turns on it; a t with a double bar read ~t (278 L 18).
- barred n-shaped sign (27 Sep, five places) - read: ~n (one reader wrote ~k); checked: image, decode (277 R 10); key v5 has ~n (pi) and ~k (mu).
- ~a / ~o, ~d / ~o, ~x / x (27 Sep 277 R 6, 277 R 20, 278 L 4) - read: ~a, ~d, ~x; checked: image, decode. Key v5 has a different value for each form (ha, po, ho; te, s).
- 13 places (and half of a 14th) of the 27 Sep cipher not decided on the image (strike or not on g and t; 97 or 47; 57 or 53; ~t, ~z or #tl) - read: pivot reader R_B; checked: image, decode, both transcriptions; key v5 gives 97 and 47 the same value (que), the others different ones; listed with "pivot" in `verification/h2_settle_decisions_v2.tsv`.

1 Sep cipher (f. 291r-v), 6 Dec settling with the third reader: read and checked as in `transcription/settling/0901_decisions_H.tsv`. Not decided on the image, majority of three readers taken: 4 or 9 at 294R17, 25, 28, 29, 295L10, 12; the strike of 11 under the library stamp (294R1); the last groups at the gutter of 295L5 and 295L23 (lost). Doubts kept with the 3 Dec text: 294R14 "77" (looks "27" to the 6 Dec settler), 294R9 "g" after ~10 (S-shaped, perhaps #sbar), 294R29 "~71" (H and RC read 71; the reading needs "x" there, "bateaux", and marks the word as a departure).

8 Apr and bare letters: reader differences are listed and settled in each reading file (`disp` entries) and in `verification/heldout_settled_raw_v1.txt`'s source `settle_heldout.py`; not re-checked on the image here.

## Credit

- **Follow-up of 26 Dec 2026.** Andrew Beling, with AI agents: three blind readers, one lead who made key v6 and the readings, one checker of the reading, and one agent that checked the finished folder.
- **Lead.** Brice Dudout found lead 2253 (4 Nov 2026, issue #254), with the period translations noted for the 30 Mar and 8 Apr letters.
- **Period readings.** The Duke of Villahermosa's decipherment of 30 Mar, the clear copies of 8 Apr and 27 Sep, and the translations or decipherments of 7 Sep (ff. 283r-284r), 6 Sep (ff. 297r-298r) and both letters of 2 Apr (f. 303r-v and f. 333r) are readings made at the time. Every word of those seven letters rests on them, not on our key; the keys were rebuilt from them. The clear text of 23 Sep on f. 281r-v is also of the time; it was not used for the key or the reading, only to check key v3 (6 Dec 2026).

## Checks

- **26 Dec 2026.** `sh scripts/check_reread.sh`: rebuilds the merge, the group files, the key, the decryptions, the test of the signs and both counts from the blind readings, and checks the hashes of the rule and the predictions. An AI agent that had not made the reading reproduced the count with its own counter; its corrections are in the figures above. A second AI agent that had built none of it checked the finished folder; see "The second check" above. The older keys, frozen files and `key.tsv` (key v3) are unchanged.
- **Independent check of 22 Dec 2026 (after the profiles and translations were brought up to date).** An AI agent of ours that built none of it reran the count scripts and reproduced every count; compared the profile with these NOTES field by field and the new English with the counted Spanish word by word. Its corrections to the profile, the English and these NOTES are applied. It also found that three of the fifth round's third calls match a reading but were not applied, because the calls file and the merged files write joined groups and "no group" differently (9 May 161R l11, K0509-47; 29 Jun K0629-03 and K0629-05), and that at 9 May 160R l11 the judge credited «de» from the tail of "uizconde"; it estimated 599-600 of 797. **Corrected the same day.** `scripts/build_m1674.py` now matches a call of two groups written "14 47" to the side "14+47" and a call of "-" (nothing written) to the side "_": nine more calls are applied, 76 of 88 (the six of "-" settle "[lost]|_" and similar disputes as nothing written); the calls files are now in `transcription/judge/third_calls/`. The word judge was made stricter for all three targets: `scripts/judge.py` now aligns each letter as one stream: every group of a judged line belongs to a word, so a word whose group was dropped at a line edge is a hole; the last word of a line and the first of the next may share the groups around the line end (only where the two lines follow each other in the transcription with no clear text between them), so a word broken across a line end, whether the reading writes it in halves or whole on one line, is judged with the groups on both sides; a final m is read as n only before the next half of a broken word; a reader dispute between punctuation and nothing gives no letters; where two alignments give the same count, the one whose strict words spell more groups is listed. «de» at 160R l11 is now a hole. Count: 616 of 797; with the two corrections of the independent rerun (next entry), 607 of 784 (0.774). The rise from 598 is mostly words broken across a line end that these readings write whole on one line (e.g. "con" at the end of 161R l10, whose n is the first group of l11), which the earlier judge could only count as holes: 8 words became holes and 25 strict, and two unread stretches of April that had been read as 15 words are one hole each (`reading/strict_count_changes_2026-12-22.tsv`). The 12 third calls that match neither reading (9 May 3, April 3, f. 247 6) stay open, as under `## Remaining gaps`.
- **Independent rerun of the strict count (22 Dec 2026).** An AI agent of ours (Claude Opus 5.5) that built none of it reran the count scripts and the 1674 merge and checked every letter with a verifier of its own (its own token preparation, key lookup and alignment): no strict word is left unspelled by its groups, every group of a judged line is taken exactly once, only the last word of a line and the first of the next share groups across a line end, and its own optimum equals the judge's count in every letter. It checked every 1674 and 1675 change and 27 of the Constable's against the reading, the transcription and the key and found them right under the rule; several are same-count swaps chosen by the tie-break, none a net gain. It found two faults older than the strict count, both corrected: in the April reading two unread stretches hold square brackets (341L l7 "[38]", l10 "[\~8/]") and the judge ended each at the first "]", reading the rest of the note as words (8 false strict, 5 false holes); the judge now takes one level of brackets inside an unread stretch (April 103/132, was 111/145). And the third call K0509-07 ("t") had been applied to the first dispute on 160R l5 that could take it (t|t^) instead of the one its context names (#tl|t after "t 86 68"); `scripts/build_m1674.py` now chooses by the call sheet's before and after groups (9 May 178/239, was 179/239; no other call moves, and its result is byte-identical to the checker's own corrected file). Count after both: **607 of 784 (0.774)**. It also noted two runs that cross a line end where clear text lies between the two lines but the transcription leaves the clear rows out (20 Nov 1675 80L l11 to 80R l10; in 1674 the merged files drop clear rows, so the rule cannot see them); only null groups cross there and no count changes.
- `sh scripts/check_all.sh`: reruns the settling of 30 Mar and 8 Apr from the raw readings, the H1, H2 and H3 held-out and reference files, the H2 and H3 settling, the settling of the new training letters (6 Sep, 2 Apr) from their raw readings and the settler's decisions, all manifests, the key v2 and key v3 alignment inputs, key.tsv against the frozen key v3, and the decryptions, and compares each with the file kept here; then prints the counts (`scripts/count.py`).
- `sh scripts/build_key.sh`: reruns the key v2 alignment (about 6 minutes) and compares with `verification/key_v2.tsv`: every value is the same. `sh scripts/build_key_v3.sh`: rebuilds key v3 from `scripts/build_pairs_v4.py` (about 25 minutes) and compares with `verification/key_v3.tsv`: every one of the 270 codes has the same value (0 differences).
- `python tools/holdout/check.py monterrey1674`.
- `python3 -I scripts/check_0923_clear.py` (about 50 seconds): key v3 against the 23 Sep clear text of f. 281 (6 Dec 2026). `check_all.sh` step 5c rebuilds the 1 Sep settled text from the three raw readings and both decision files.
- `python3 -I scripts/pairing_check.py`: reproduces the pairing figures of the 3 Dec follow-up.
- **Cold check of the follow-up** (3 Dec 2026, about 09:00-09:15 UTC) by an AI agent of ours (Claude Opus 5.5) that did none of the work, from the commit alone: `check_all.sh` twice and `build_key_v3.sh` (0 differences) pass; H3 recomputes exactly (0.9041) with measure.py's own functions; the v3 stamp order and imprints hold; four places on the images (two H3 disputes, one 6 Sep dispute, the 29 Apr date line) match. Verdict: ready after fixes. Its points are fixed in this version: the 9 May count included a clear salutation (3 words; now 906 of 1,286); three plain words the decode does not give are now departures; the 1 Sep, 23 Sep-decipherment and f. 174 gaps are not-attempted, not no-key-material; the contemporary credit names all seven letters; the pairing check has a script; wording (seeds, times, counts).
- **Cold check** (2 Dec, about 21:58-22:05 EST) by an independent AI agent of ours (Claude Opus 5.5, which did none of the work), from the commit alone: all the checks above pass; the key, held-out, decode and agreement counts, scores, z values and stamp order recompute; the 27 Sep cipher lines 1-2, three image decisions, the 27 Sep clear's date line and image 279 R were checked on the images and match. It found four faults, all corrected in this version: the April reading's strict words (90, not 112), the H2 settling counts, a missing `.gitattributes`, and this record. It also corrected folio numbers (April letter, fragment) and the start of the folio shift.

## Files

- Follow-up of 26 Dec 2026: `transcription/reread_2026-12-26/` (blind readings, merge, corrections, prepared groups; its README explains each); `verification/key_v6.tsv`, `key_v6_evidence.tsv`, `RULE_reread.md`, `PREDICTION_1674.md`, `PREDICTION_1674_ADD.md` and their hashes; `key_build/v6/`; `reading/*_keyv6_reading.md`; `decryption/*_keyv6.txt`; the English of the six letters in `translation/`; `scripts/check_reread.sh`, `merge_reread.py`, `prepare_keyv6.py`, `build_key_v6.py`, `decode_keyv6.py`, `test_signs.py`, `count_keyv6.py`, `cut_groups.py`.
- `key.tsv`: key v3 (code, value, occurrences, agreeing, other values). `verification/key_v1.tsv` to `key_v5.tsv`: the frozen keys; key v5 passed H6. The counted key is now key v6 (`verification/key_v6.tsv`).
- Counted share (22 Dec 2026): `scripts/judge.py`, `scripts/count_judge.py`, `scripts/build_m1674.py`; `transcription/judge/*_merged.tsv` (the two blind readings with disputes kept as a|b), `transcription/judge/third_calls/` (the fifth round's call sheet and calls, which `scripts/build_m1674.py` applies), `reading/strict_count_changes_2026-12-22.tsv` (the words whose judgement the strict count of 22 Dec 2026 and the nine further calls changed), `reading/judge/*.md` (the readings judged), `reading/keyv5_reread/` (key v5 decodes and the list of changes from key v3).
- `verification/`: protocols, addenda, manifests with RFC 3161 stamps, held-out and reference files, results, settling scripts; `h2_readings/` and `h3_readings/` the blind readings of the 27 Sep and second 2 Apr held-out letters; `training/` the files frozen with key v3.
- `transcription/`: the settled 30 Mar, 6 Sep and 2 Apr (first letter) ciphers and the 30 Mar decipherment; `settling/` the disputes and image decisions of the 3 Dec letters; `raw/` every blind reading (`<date>_<image or part>_<reader>.tsv`).
- `decryption/`: unedited output of key v3 on the bare letters and on the 27 Sep letter (the key v2 output is in the git history; the key v5 output is in `reading/keyv5_reread/`).
- `reading/`: the readings as sentences, re-read with key v3 by W3a and W3b (23 Sep copy 1 still the key v2 reading of W2); `reading/W3/` their aligned v2/v3 code tables and counting scripts. In the older text (W1, W2), with the decode beside each line where W2 read it. Paths inside them (`reading/0509.txt`, `bare_R1/...`) are those of the working folder: `reading/X.txt` is `decryption/X.txt` here, and `bare_Rn/<file>.tsv` is `transcription/raw/<file>_Rn.tsv`.
- `transcription/0901_cipher_settled.tsv`, `transcription/settling/0901_*_H.tsv`, `0901_settled_3dec.tsv`, `transcription/raw/0901_cipher_H.tsv`, `0923_clear_f281_H.tsv`, `reading/0901_reading.md`, `decryption/0901.txt`, `translation/0901.md`, `scripts/compare_readers_0901.py`, `apply_settler_0901_H.py`, `decode_lines_0901.py`, `check_0923_clear.py`: the follow-up of 6 Dec 2026.
- `translation/`: English translations. Those of the six bare letters follow the key v6 readings of 26 Dec (`reading/*_keyv6_reading.md`).
- `scripts/`, `key_build/`.
