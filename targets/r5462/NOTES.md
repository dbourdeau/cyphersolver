# r5462: an undated letter on peace, 30,000 Rhenish florins and a march from Basel, Sforza chancery papers (ASMi cart. 1597 no. 162; DECODE R5462; from catalogue 2407)

Status: read in part. Key recovered from ciphertext-only (contributed). R5462 deciphered with a key that Jakub Frąckiewicz (KubaFracek, issue #2603, 17 Dec 2026) recovered from the ciphertext alone, with Claude; the review of #2603 re-ran the key recovery independently from the ciphertext and reached the same text. **93 of 103 cipher words read (90.3 %)**; the 10 holes are three name codes in four places (`Li` 2, `Lt`, `Le`) and six words where the cipher has no sign for a letter, or the wrong one (clerk's slips; the letter supplied is certain from the word). No key sheet was found in cart. 1597 or in Albertoni 97 (below). Folded in on 17 Dec 2026 by an intake agent for the maintainers; written up the same day.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**The folder name is the DECODE record number** (`r<id>`, as r1212 or r7475), because the leaf has no date. The contributor notes that the letters of cart. 1597 read so far are of the 1450s; that is a weak lead and does not date this leaf. The review of #2603 suggested a later date from the content (Orange, Basel); that is an unverified guess and was not used. `profile.json` keeps the year "unknown". *Lorengia* (Lorraine or Orange?) and *monsignore de Brosa* are not identified.

**The reading comes from one AI-assisted reader** (the contributor, with Anthropic Claude, who made the sign list from the DECODE image). There is no blind second transcription. Rows 1, 2 and 6 were checked by eye on the image by the review of #2603.

## The document
- **R5462:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Cancelleria segreta, Chiavi e cifrari, cart. 1597, no. 162 ([DECODE R5462](https://de-crypt.org/decrypt-web/RecordsView/5462)). One page, 16 rows: a clear opening *Rm Signori mi*, a clear Latin phrase *bibere calicem* in row 6, the rest in cipher with a comma or point after nearly every word. Unsigned, undated, no address.
- **Catalogue:** R5462 was one of the two records of catalogue 2407 (sign family I of `targets/sforza1597/`, split from catalogue 1310 on 6 Nov 2026). The review of #2603 compared the local DECODE images of the two (`targets/sforza1597/png/IMG_R5453_I30489_P1_0.png`, `IMG_R5462_I30502_P_0.png`): R5453 is a continuous run of q, g, barred h, 7, r and b shapes with no word stops, in another hand; R5462 is d-, 2- and cross-signs with small letters above and word stops. They are different ciphers, and prabal-rje's key of R5453 (PR #825, #928) cannot be R5462's. Catalogue 2407 is narrowed to R5453 (shared ledger edit of 17 Dec 2026), and R5462 leaves the catalogue for this folder, as R5493 did for `targets/capituli1520/`.
- DECODE images are not reproduced here or on the page (the image came to the contributor by research access, and DECODE serves it behind a login; as for `targets/capituli1520/`, no crop is published). The page prints the cipher as transcribed signs.

## Files
- `signs_r5462.txt`: the contributor's sign list (a copy of `outside_KubaFracek_2026-12-17/signs_r5462.txt`, identical to the block of the issue). `/` word stop, `{...}` clear text, `?` doubtful.
- `key.tsv`: the key (31 labels; a copy of his `key.tsv`).
- `validation.tsv`: the sign list with its readings, for `docs/_validate.py`.
- `r5462_decryption.txt`: the unedited key output, word stops left out, written by `decode.py` (`python decode.py key.tsv signs_r5462.txt r5462_decryption.txt`). Equal to the decode rows of the issue on all 16 rows (17 Dec 2026).
- `reading.md`: his reading with marks, by row, English and doubtful places; `translation.md`: the English alone.
- `outside_KubaFracek_2026-12-17/`: his files, unchanged (experiment exp38_sforza_basilea and docs/sforza_basilea.md at commit dab8534b64d7a513f0cd1b29742c0510e8f06dbe), MIT licence (README there).

## The cipher
A simple substitution with a few extra signs for *r*, *s* and *l*. Most signs are a *d*, a *2* or a cross with a small letter written above; the small letter does not give the value (*d* with *a* above is *d*, with *e* above *h*, with *o* above *i*, with *u* above *g*, with *i* above *f*). Other signs: two crossed strokes *t*, three *u*/*v*, *b* with a crossed upright *a*, *4* with a tail *m*, *d* with a barred foot *c*. Word and code signs: a large *8* = *che* (3 times), *2* with *a* above = *qu*, and three name codes, an *L* with *i*, *t* or *e* above (`[Li]`, `[Lt]`, `[Le]`). Two signs (`2i3`, `zi_`) occur once, in *oportet*, and take their values from the Latin. `--measure` on `signs_r5462.txt`: 537 tokens, 51 distinct (word stops, clear words and doubt marks included), IC 0.073; the review's decoder counts 425 signs on 27 non-code labels, 4 name codes and 3 *che* signs.

## 17 Dec 2026: contributed reading (issue #2603)
- **Key recovery (contributor).** Letter values tried for the commonest signs by a program that kept the most Italian-like runs of four letters; its best result read *bisogna sostenire più cara la pace* and *trenta mi?a florini da reno*, with one rare sign still wrong. The rare signs were set by hand from the words. His control: letter pairs of four other Sforza editions score the decode at −2.32 a letter; the best of 200 keys with shuffled values −3.24.
- **Reproduced (review of #2603).** The reviewer's decoder on the issue's key and sign rows gives his decode on 16 of 16 rows; every departure of the edition is marked (*comp[r]endo* twice, *h[a]vere*, *monsig[n]ore*, *h[a]bia*, *u[n<p]o*); the rest is word division only. Re-done here with `decode.py` (17 Dec 2026): every row equal.
- **Independent ciphertext-only re-run (review of #2603).** The review's own annealer (`it-cinquecento` order 4, no spaces, word stops not used, 12 restarts of 200k moves, his values not used): the best key gives his text (*io vedo he compendo chiaramente ... bisogna sostenire piu cara la pace per bene et utilita ...*). Agreement with his values: 407 of 425 signs (95.8 %), 20 of 27 labels. The seven labels that differ are rare or word signs: 8 = *che* and 2a = *qu*, which a one-letter alphabet cannot give; d6 *b* (6 times); di *f* (2); fl *l* (3); 2i3; zi_. LM score: his key −2.10 a letter, the solver's best −2.03 (it overfits the rare signs). The script is in the review's scratch folder and is not kept here.
- **Image check (review of #2603).** Rows 1 and 2 fit his tokens; the clear *bibere calicem* is in row 6; row 12 is the short line *speranza*; 16 rows in all. Nothing else was checked.

## 17 Dec 2026 (write-up): key sheets looked over, none found
- **Cart. 1597.** All 115 key records of cart. 1597 looked over in the contact sheets `targets/sforza1597/sheets/k00-k22.png` (main checkout, git-ignored). One sheet has R5462's construction: **cart. 1597 no. 96 (DECODE R5396)**, heading lost, a pencil hash at the top; names include *Papa*, *Collegio de cardinali*, *Conte Hieronimo*, *Re Ferrando*, *Duca d'Urbino*, *S. Roberto*, *Venetiani*, *Fiorentini*, *Genovesi*, *Suyceri*, *S. de Rimini*, *S. de Pesaro*, *Duca di Ferrara*, *Marchese di Mantova*, *Re di Franza*, *Re d'Ungaria*, *el Turco*. Its alphabet is built of d-, S/8-, t-, h- and q-bases with small letters above that do not give the value, and its names are an L with a letter above, as in R5462. Read at full size from the local image (`keypng/R5396__P_0.png`): the values differ (*d* with *o* above is *f*, with *u* above *f*, with *i* above *e*; R5462 has *i*, *g*, *f*), and R5396 has no 2-series, no crossed strokes for *t* and *u* and no barred *b* for *a*. Not the key. Its name signs cannot be carried over to `[Li]`, `[Lt]`, `[Le]` without the alphabet matching; that was not tried.
- **Albertoni 97.** The 216 DECODE images of Cremona, Biblioteca Statale, ms. Albertoni 97 (R2853; the register of keys from which the keys of `targets/montefeltro1458/` and `targets/ottocarretto1458/` came) fetched with the DECODE cookie into the scratch folder (not kept) and viewed as strips of the top fifth of each spread (P14-P215), with candidates opened at full size. Keys of the same construction (bases with small letters above that do not give the value): P49 (Francesco Pelizono, October 1450), P122, P130, P135, P139, P169, P197 (Giovanni Battista d'Anguillara, 24 March 1473), P202 (20 Aug 1474) and P204 (Giovanni Pietro Pangerola, 2 Feb 1475). None has R5462's values (in P197 *d* with *a* above is *h*, with *e* above *i*) or its 2- and cross-series. Not found. Keys written lower on a page than the strips cover were not looked at.
- **What it means.** The construction was in use in the Milanese chancery over several decades (1450-1475 in Albertoni 97, and the undated R5396), so it does not date R5462. The key stays a ciphertext-only recovery, with no evidence from outside the text, so the "read in part, open avenues" tier does not apply and every gap below has a blocker.

## Count (17 Dec 2026, from the bold cipher text of `reading.md`, review of #2603, recounted here)
103 cipher words (clear text left out): 93 plain; 4 name-code tags (`[Li]` 2, `[Lt]`, `[Le]`); 6 words with a supplied letter (*comp[r]endo* 2, *h[a]vere*, *monsig[n]ore*, *h[a]bia*, *u[n<p]o*). Unmarked 93 of 103 = **90.3 %**. Counting the supplied-letter words as read, 99 of 103 (96.1 %). The bar counts supplied letters and codes as holes (README Conventions, 19 Nov 2026): **read in part**.

## Content
The writer tells his lords that peace must be held dear for the good of [Li], who needs the favour of the [Lt] (plural, *de li [Lt]*) to have his troops against [Le]. *Oportet bibere calicem*: one must drink the cup and be patient. He expects the matter to end as with "that sum of thirty thousand Rhenish florins", and thinks that *monsignore de Brosa* has already given hope of it. The prince of *Lorengia* has left Basel with six thousand men to march against [Li]; "it will be a fly on a rudder". (The contributor's summary.)

## Remaining gaps
- `Li` [Li] (2), `Lt` [Lt] (1) and `Le` [Le] (1): name codes without a value - blocker: open-codes; no key sheet found in cart. 1597 or Albertoni 97 (R5396 has the same kind of L-codes with another alphabet); the parties are the one the peace helps and the prince marches against, a plural ally and the enemy of [Li]
- *comp[r]endo* (rows 1, 7), *h[a]vere* (6), *monsig[n]ore*, *h[a]bia* (11), *u[n<p]o* (15): a letter missing or wrong in the cipher - blocker: illegible; nothing more can be read: the cipher has no sign there (or the *p* sign for *n*), a clerk's slip in the encipherment, and the letter supplied is certain from the word

## Open checks (not unread pieces)
- The sign list is by one AI-assisted reader; rows 1, 2 and 6 were checked on the image by the review of #2603. A blind second transcription of a sample has not been made.
- The date and the people: *Lorengia*, *monsignore de Brosa* and the prince are not identified; no source was consulted.

## Transcription doubts
Checked at the write-up (17 Dec 2026) on a 600-dpi render of the DECODE PDF (`targets/sforza1597/pdf/IMG_R5462_I30502_P.pdf`, native image 1758 x 1451 px, main checkout, git-ignored).
- `fl?` (row 1, first cipher sign, *lio*) - read: l (*lio*), perhaps *io* with a stray mark; checked: image, decode; the sign is a long *s* with a cross bar, as transcribed, and the key gives it *l*; whether it belongs to the word or is a flourish after *Rm Signori mi,* the image does not settle; the word reads either way
- `2i?` (row 15, *u[n<p]o*) - read: n (the key gives p for 2i); checked: image, decode; on the image the small letter over the 2 is a closed, inked loop, more like *o* than *i*: if it is *o*, the sign is 2o = n and the cipher writes *uno* with no slip. Kept as a supplied letter in the count until a better image or a second reader settles it
- `2i3`, `zi_` (row 6, *oportet*) - read: p, r; checked: image, decode, transcription; both shapes are on the image as transcribed (2 with i above and a small mark below; z with i above and a stroke down to the left); each occurs once and takes its value from the Latin word

## Escalation
- [x] siblings: R5453, the other record of catalogue 2407, is a different cipher (review of #2603, both images compared); no other record of cart. 1597 is known to share this sign set (`targets/sforza1597/` family list).
- [x] clear-pages: the only clear words on the leaf are *Rm Signori mi* and *bibere calicem*; no clear copy is known.
- [x] known-keys: all 115 key records of cart. 1597 and the 216 images of Albertoni 97 (R2853) looked over on their alphabet rows (17 Dec 2026); R5396 (cart. 1597 no. 96) and nine Albertoni 97 keys have the same construction with other values; none is the key.
- [n/a] print: no edition can be chosen without a date or names; the contributor did not search printed editions and claims no priority.
- [x] key-rebuild: key recovered by the contributor; re-run independently from the ciphertext by the review of #2603 (407 of 425 signs agree, same text).
- [x] retry: the doubtful signs and the six slips retried against the decode; the name codes have nothing to retry against without a sheet.

## Prior art
See `PRIOR_ART.md`. Nothing earlier known.

## Credits
Jakub Frąckiewicz (KubaFracek, Historical Cipher Decipherment Laboratory): sign list, key recovery, reading and translations, with Anthropic Claude (issue #2603). Files copied under the MIT licence of his repository. DECODE: the image (Milan State Archives); research access granted to the contributor by Beáta Megyesi. The key-sheet search: this project (write-up session, 17 Dec 2026).
