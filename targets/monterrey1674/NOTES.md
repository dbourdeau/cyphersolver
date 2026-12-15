# monterrey1674: the Count of Monterrey to the Duke of Villahermosa, Brussels 1674 (BNE Mss/2408, lead 2253)

Status: in progress (write-up held by Daniel Bourdeau at the integration of PR #1199 until the translated letters were aligned and the bare letters re-decoded; both are done in the follow-up of 3 Dec 2026, see "Follow-up of 3 Dec 2026"; the 1 Sep cipher was read and the volume paged in the follow-up of 6 Dec 2026, see "Follow-up of 6 Dec 2026"). Read in part: the key was recovered from the decipherments and translations of the time in the same volume ("key recovered based on adjacent plaintext") and passed three frozen held-out tests on letters it was not built from (H1 key v1, H2 key v2, H3 key v3: 0.9041 against a best control of 0.3342). Ten readings made with key v3 give 1,243 strict words out of 1,779 (0.699). This includes the 23 September letter, for which a contemporary clear was found after the reading. Among the other nine, 994 of 1,462 words (0.680) are strict. The May passage on f. 332r contributes 28 of 30 words, and the French memorandum associated with 1 September contributes 309 of 463.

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
- **Images.** BNE Digital record https://bnedigital.bne.es/bd/card?oid=0000010219; viewer of volume 1: `https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=N` (each page is also served as a one-page PDF, `.../bd/es/pdf?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=N`). BNE Digital gives the licence as CC BY 4.0. Image numbers below are the viewer's page numbers; no image is in this folder.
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

- A syllabic nomenclator with homophones: 184 codes in key v2, 16 of them nulls. Numbers stand for letters or syllables (58 n, 67 r, 87 de, 47 que), some for words or names (172 regimiento, 152 Ypre, 120 Bruxas, 159 para). Letter-like signs are codes too (x s, g a, t to, t^ mo).
- A bar through a number usually marks another code (~36 la, ~39 lo, ~87 Neoporte, ~90 holand-, ~53 Dixmuda); a few barred groups are nulls. 8 is a null. Several letters open with nulls (7 . 9 . 8).
- The two copies of 23 Sep were enciphered separately: only 81% of their groups are the same, yet their decodes agree on 91.8% of letters. The differing groups are homophones that decode to the same text.
- All these statements are inferred from the alignment, not from a key sheet of the time; none was found.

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

## What the letters say

Spring and summer 1674: troop moves between Ypres, Nieuwpoort, Dixmude, Bruges, Ghent and Dendermonde as Dutch regiments arrive; the Prince of Condé at Tournai; news of the French in Franche-Comté (Besançon); the imperial army under Souches and the Marquis of Grana; the Prince of Orange. September 1674: the Spanish tercios to be taken from the allied army for Flanders and Brabant; Monterrey's quarrel with the Prince of Orange (27 Sep, in the period clear: a copy of the Prince's letter sent so that Villahermosa and the Baron of Hoensbroeck, as eyewitnesses, may say in secret whether it fits the facts). Per-letter summaries are at the head of each file in `translation/`. Identifications in round brackets there are ours and are not checked against a printed source.

## Remaining gaps

- codes not in key v3: 106 groups across the ten texts read with key v3 (8, 0, 8, 0, 7, 12, 21, 6 in the eight bare letters by the table's order, 43 in the 1 Sep memorandum and 1 in the May letter) and 3 codes of the H3 held-out - blocker: open-codes; every translated letter found in the volume is aligned
- 103 unread stretches in the ten texts (74 in the eight bare letters, 29 in the 1 Sep memorandum, among them the bearer's name, code ~48, six times) - blocker: open-codes
- 16 Sep, f. 176r: the faded copy - blocker: illegible; 29 of its groups are doubtful; the fresh copy f. 177r carries the text
- the translation of f. 174 that the Inventario mentions - blocker: needs-physical-access; the translation was not identified in the 588 viewer images at the resolution used. Consulting the original could distinguish a missed or misbound leaf from one absent in the digitization

## Escalation

- [x] siblings: the volume's other systems sampled (Monterrey 1675, Constable of Castile): different keys
- [x] clear-pages: clears of 27 Sep (H2), 7 Sep, 6 Sep and both 2 Apr letters found and used (3 Dec 2026); the 23 Sep clear text found on f. 281r-v and used to check key v3 (6 Dec 2026); the 1 Sep cipher is a French memorandum with no clear of the time; the readers did not identify the f. 174 translation in the 588 viewer images
- [n/a] known-keys: no key of this system is known in DECODE, the repository or print (upstream vetting of 6 Nov)
- [x] print: no edition found (vetting of 6 Nov; two web searches and a full-text search of the Colección de documentos inéditos vol. 67, 3 Dec 2026); not exhaustive
- [x] key-rebuild: key v3 from seven letters (eight cipher texts), tested on a held-out letter (H3, passed)
- [x] retry: the eight bare letters re-read with key v3 (3 Dec 2026); the 1 Sep cipher read with key v3 (6 Dec 2026)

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

- Date of the 6 Sep 1674 cipher (image 303 L): reader RA read "6 de Feb.o", reader RB2 "6 de 8bre?"; its translation (image 300 R) is dated 6 Sep 1674 and pairs with it (key v2 decode 0.586 against shuffled keys up to 0.19). Read: 6 Sep.
- The 7 Sep copies (one reader each) were not settled; where the copies differ the alignment takes each as read.
- Round 5 settler notes (`transcription/settling/`, `verification/settler_notes.md`): 97 against 47 and 94 decided by the open head of the writer's 4; barred 21, 31, 41 against 24, 34, 44 by the crossed 1; #tl/t, g^/gi, l/( and #sbar/ff are one sign under two names.

- 4 or 9 (all letters) - read: as each reader wrote it, `?` kept; checked: image (H2 places), decode, both transcriptions; the hand's 9 with a straight tail looks like its 4 (e.g. 27 Sep 277 R 21 first group, 54 or 59, left to the pivot reader).
- 7 written ")" (all letters) - read: 7; checked: image; "27" against "77" at 277 R 11 not decided, pivot reader's 27 kept.
- t / ~t, t^ / ~t^ (27 Sep, five places) - read: unbarred where the crossbar is the normal short one; checked: image (277 R 7, 17; 278 L 14); a t with a double bar read ~t (278 L 18).
- barred n-shaped sign (27 Sep, five places) - read: ~n (one reader wrote ~k); checked: image (277 R 10).
- ~a / ~o, ~d / ~o, ~x / x (27 Sep 277 R 6, 277 R 20, 278 L 4) - read: ~a, ~d, ~x; checked: image.
- 13 places (and half of a 14th) of the 27 Sep cipher not decided on the image (strike or not on g and t; 97 or 47; 57 or 53; ~t, ~z or #tl) - read: pivot reader R_B; checked: image, both transcriptions; listed with "pivot" in `verification/h2_settle_decisions_v2.tsv`.
- 1 Sep cipher (f. 291r-v), 6 Dec settling with the third reader - read and checked as in `transcription/settling/0901_decisions_H.tsv`. Not decided on the image, majority of three readers taken: 4 or 9 at 294R17, 25, 28, 29, 295L10, 12; the strike of 11 under the library stamp (294R1); the last groups at the gutter of 295L5 and 295L23 (lost). Doubts kept with the 3 Dec text: 294R14 "77" (looks "27" to the 6 Dec settler), 294R9 "g" after ~10 (S-shaped, perhaps #sbar), 294R29 "~71" (H and RC read 71; the reading needs "x" there, "bateaux", and marks the word as a departure).
- 8 Apr and bare letters: reader differences are listed and settled in each reading file (`disp` entries) and in `verification/heldout_settled_raw_v1.txt`'s source `settle_heldout.py`; not re-checked on the image here.

## Credit

- **Lead.** Brice Dudout found lead 2253 (4 Nov 2026, issue #254), with the period translations noted for the 30 Mar and 8 Apr letters.
- **Period readings.** The Duke of Villahermosa's decipherment of 30 Mar, the clear copies of 8 Apr and 27 Sep, and the translations or decipherments of 7 Sep (ff. 283r-284r), 6 Sep (ff. 297r-298r) and both letters of 2 Apr (f. 303r-v and f. 333r) are readings made at the time. Every word of those seven letters rests on them, not on our key; the keys were rebuilt from them. The clear text of 23 Sep on f. 281r-v is also of the time; it was not used for the key or the reading, only to check key v3 (6 Dec 2026).

## Checks

- `sh scripts/check_all.sh`: reruns the settling of 30 Mar and 8 Apr from the raw readings, the H1, H2 and H3 held-out and reference files, the H2 and H3 settling, the settling of the new training letters (6 Sep, 2 Apr) from their raw readings and the settler's decisions, all manifests, the key v2 and key v3 alignment inputs, key.tsv against the frozen key v3, and the decryptions, and compares each with the file kept here; then prints the counts (`scripts/count.py`).
- `sh scripts/build_key.sh`: reruns the key v2 alignment (about 6 minutes) and compares with `verification/key_v2.tsv`: every value is the same. `sh scripts/build_key_v3.sh`: rebuilds key v3 from `scripts/build_pairs_v4.py` (about 25 minutes) and compares with `verification/key_v3.tsv`: every one of the 270 codes has the same value (0 differences).
- `python tools/holdout/check.py monterrey1674`.
- `python3 -I scripts/check_0923_clear.py` (about 50 seconds): key v3 against the 23 Sep clear text of f. 281 (6 Dec 2026). `check_all.sh` step 5c rebuilds the 1 Sep settled text from the three raw readings and both decision files.
- `python3 -I scripts/pairing_check.py`: reproduces the pairing figures of the 3 Dec follow-up.
- **Cold check of the follow-up** (3 Dec 2026, about 09:00-09:15 UTC) by an AI agent of ours (Claude Opus 5.5) that did none of the work, from the commit alone: `check_all.sh` twice and `build_key_v3.sh` (0 differences) pass; H3 recomputes exactly (0.9041) with measure.py's own functions; the v3 stamp order and imprints hold; four places on the images (two H3 disputes, one 6 Sep dispute, the 29 Apr date line) match. Verdict: ready after fixes. Its points are fixed in this version: the 9 May count included a clear salutation (3 words; now 906 of 1,286); three plain words the decode does not give are now departures; the 1 Sep, 23 Sep-decipherment and f. 174 gaps are not-attempted, not no-key-material; the contemporary credit names all seven letters; the pairing check has a script; wording (seeds, times, counts).
- **Cold check** (2 Dec, about 21:58-22:05 EST) by an independent AI agent of ours (Claude Opus 5.5, which did none of the work), from the commit alone: all the checks above pass; the key, held-out, decode and agreement counts, scores, z values and stamp order recompute; the 27 Sep cipher lines 1-2, three image decisions, the 27 Sep clear's date line and image 279 R were checked on the images and match. It found four faults, all corrected in this version: the April reading's strict words (90, not 112), the H2 settling counts, a missing `.gitattributes`, and this record. It also corrected folio numbers (April letter, fragment) and the start of the folio shift.

## Files

- `key.tsv`: key v3 (code, value, occurrences, agreeing, other values). `verification/key_v1.tsv`, `key_v2.tsv`, `key_v3.tsv`: the frozen keys.
- `verification/`: protocols, addenda, manifests with RFC 3161 stamps, held-out and reference files, results, settling scripts; `h2_readings/` and `h3_readings/` the blind readings of the 27 Sep and second 2 Apr held-out letters; `training/` the files frozen with key v3.
- `transcription/`: the settled 30 Mar, 6 Sep and 2 Apr (first letter) ciphers and the 30 Mar decipherment; `settling/` the disputes and image decisions of the 3 Dec letters; `raw/` every blind reading (`<date>_<image or part>_<reader>.tsv`).
- `decryption/`: unedited output of key v3 on the bare letters and on the 27 Sep letter (the key v2 output is in the git history).
- `reading/`: the readings as sentences, re-read with key v3 by W3a and W3b (23 Sep copy 1 still the key v2 reading of W2); `reading/W3/` their aligned v2/v3 code tables and counting scripts. In the older text (W1, W2), with the decode beside each line where W2 read it. Paths inside them (`reading/0509.txt`, `bare_R1/...`) are those of the working folder: `reading/X.txt` is `decryption/X.txt` here, and `bare_Rn/<file>.tsv` is `transcription/raw/<file>_Rn.tsv`.
- `transcription/0901_cipher_settled.tsv`, `transcription/settling/0901_*_H.tsv`, `0901_settled_3dec.tsv`, `transcription/raw/0901_cipher_H.tsv`, `0923_clear_f281_H.tsv`, `reading/0901_reading.md`, `decryption/0901.txt`, `translation/0901.md`, `scripts/compare_readers_0901.py`, `apply_settler_0901_H.py`, `decode_lines_0901.py`, `check_0923_clear.py`: the follow-up of 6 Dec 2026.
- `translation/`: English translations.
- `scripts/`, `key_build/`.
