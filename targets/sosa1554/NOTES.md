# sosa1554: Álvaro de Sosa to the officials at Seville, Nombre de Dios, 4 July 1554 (catalogue 2192, letter 1 of 5)

Work by WAINUT (lccompany), 12 Nov 2026, with AI language-model agents viewing the images. No human palaeographer has
checked the text. An independent AI language-model agent reviewed the work blind on 12 Nov 2026 (see "Independent
review"); the changes made after it are listed there.

Status: **read in part, open avenues**. Letters 2-5 and the account of the Council of War of summer 1555: 4,517 of 4,666 cipher words (96.8%, strict count, 1 Jan 2027): letters 2-5 3,913 of 4,056, the account 604 of 610 (`guerra1555/`, catalogue 7043, PR #5943). Letters 2 to 5 are read; notes in the margin of letter 4
are cut off. Letter 1 is **decoded, not read**: the key is rebuilt from the clear copy and validated on held-out paragraphs, but the
mechanical text does not build clean sentences. Letters 2-5 are the work of Carlos Ortega (coforfe, issue #5486); see "Letters 2-5" below.

## Documents

- **Cipher:** AGI, Indiferente General 737, N.171 (PARES description 300401), images 1-2: the first of the five cipher
  letters. A two-line heading, four paragraphs and a signature flourish; 41 transcribed lines.
- **Clear copy (crib):** AGI, Panama 29, R.6, N.23 (PARES 381859), images 1-2: "Copia de la carta que el gou[ernad]or de
  tierra firme escrivio a los officiales de Sevilla", the same four paragraphs, signed Alvaro de Sosa, "del nombre de dios
  a iiij de jullio de 1554". Transcribed in `clear_panama29_R6_N23.txt`. Image 5 there is a second clear copy and images
  8-9 are a second cipher copy; neither was used.
- **Image route:** `catalogo/show/<id>` with a cookie jar gives the list of `(txt_id_imagen, dbCode)` pairs. Then
  `ViewImage.do?accion=42&txt_descarga=1&dbCode=<d>&txt_id_imagen=<n>&txt_zoom=10&...` returns an 864 px JPEG, the largest
  size served. Both values must match: a dbCode alone returns image 1. Scans are not in git.

## System

The cipher is a letter substitution written in Latin-looking signs, with word gaps kept. A consonant sign takes a dot above
for a following *a* and a dot below for a following *e* (`c'` = da, `c,` = de, `co'` = ta, `m,` = ne, `3'` = va,
`r'` = ca, `N'` = ma, `g'` = ha). Other vowels have their own signs: e = `s`, i = a free dot, o = `B`/`ah`, u =
`o`/`w`/`3h`, a = `nh`/`g`. `D` with a dot, above or below, is *que*. There are some homophones (n = `m`/`N`,
c = `x`/`r`, l = `L`/`1`). No nulls or code words were found in this letter. The cipher writes numbers out in words where
the copy uses numerals. Five shapes (`2`, `b`, `d`, `e`, `p`; 49 tokens) had no value when letter 1 was worked, and 7 tokens are unidentified. Letters 2-5 give more values, and two dots cancel a sign (see "Letters 2-5" of 30 Dec 2026).

## Key and held-out test

- The key was built from paragraphs 1-2 (lines 1.03-1.28) against the copy. I made a draft by hand from word pairs
  (`key_draft.tsv`), then tallied which letters each token aligns to (`scripts/em.py`, a Needleman-Wunsch letter
  alignment). The key was frozen as `key_frozen.tsv` (36 entries plus the two mark rules) before anything else was scored.
  `key.tsv` is the working key; it equals the frozen key (no change after freezing).
- Agreement with the copy, counted as letters of the copy matched by the mechanical decryption:
  - training, P1-P2: 1124 / 1408 = 79.8%;
  - **held out, P3-P4: 447 / 587 = 76.1%**, with P4 scored against the copy's numerals written out as words (P4n in
    `clear_panama29_R6_N23.txt`). Against the copy as written it is 400 / 535 = 74.8%.
  - The two-line heading is not part of the copy's letter text and was not used to build the key. It decrypts to
    `?pia de l cart qeu governdor deuie??a eirma escrivio alos oeiuaicials de vi?a`, which is the copy's title "Copia de
    la carta que el gobernador de tierra firme escrivió a los oficiales de Sevilla".
- Most misses come from my sign readings at 864 px (dots, `o` against `s`, `N` against `m`), not from the key.

## Reading

- `decryption_ind737_letter1.txt`: the mechanical output, with no repairs (`scripts/decrypt.py`).
- `reading_ind737_letter1.md` (`scripts/reading.py`): each cipher word is written either as its mechanical output or as
  `{mechanical/clear}` where it departs from the copy. `scripts/check_marks.py` passes (39 lines of paragraphs 1-4,
  0 unmarked departures).
- Word counts, by cipher word: **409 words, 161 read verbatim from the signs, 248 gloss-only.** A gloss-only word is one
  where the mechanical output departs from the copy and the reading writes the copy's form (many differ by one letter or
  a shifted word boundary). The signs do not give those words; their form and sense come from the copy. The reading
  shows 0 holes only because every miss is filled from the copy.
- `docs/_check_reading.py --file` on the mechanical decryption: auto-detect 40 sentences, 0 clean, hole rate 0.599;
  forced to Spanish, 37 sentences, 0 clean, hole rate 0.611. **Clean share 0.0.** The reading file scores higher only
  because it carries the copy's words inside the marks and the copy's paragraphs; that is not a reading from the signs.
- **State: decoded, not read** (confirmed by the independent review). The letter's text is already known from the copy,
  so this document adds the key and its validation, not new content.
- `translation_ind737_letter1.md` translates the clear copy, not the cipher.
- The amount in P4 is my reading of the copy's "ccLxxvU" as 275 thousand. The cipher's spelled-out number decrypts to
  `dosientos y setnta y cin co ni? pesos`, so the "mil" there rests on a partly unread word.

## Independent review (12 Nov 2026)

An AI language-model agent that did not take part in the work reviewed it blind. It copied four lines (1.06, 1.21, 1.32,
2.07) from its own 4x crops of the scans before it opened the transcription, re-ran the scripts, and re-measured the
held-out test.

- Signs: roughly 85% of base shapes agree; the differences are mostly dots and a few sign identities (listed under
  Remaining gaps). This fits the quarter of letters that fail.
- `scripts/check_marks.py` passes; `scripts/decrypt.py` with `key_frozen.tsv` rebuilds the decryption exactly.
- Held-out: P1 651/810, P2 473/598, P3 260/333, P4n 187/254, P4 140/202, so 447/587 = 76.1% and 400/535 = 74.8%, as
  claimed. Every key entry occurs in P1-P2; no key token occurs only in the held-out lines. With pass 1 alone (made
  before the key) the held-out score is 443/587 = 75.5%, so pass 2 did not inflate the test.
- Baselines with the same scorer: the correct decryption against the wrong part of the copy scores 0.39-0.41; 20 shuffled
  keys score 0.384 on average (0.419 at most). 76% is far above chance.
- The heading of letter 1 decrypts to the copy's title, and the same key gives a partly legible heading for letter 2, in
  another hand. Both are independent support for the key.
- State: decoded, not read, agreed. Letter 2 is not a decoded document and is recorded only as an attempt (below).

Changes made after the review: the 248 repaired words are described as gloss-only words (here, in `profile.json` and in
the reading's header); letter 2 is folded into this folder as an attempt, not a separate text; `profile.json` is put into
the repository schema, with the clear copy credited as "key or decipherment used"; the reviewer's different sign
readings and the unused second cipher copy are recorded as open points. No sign, key value or mark was changed.

## Other letters in the unit

- **Letter 2 (images 5-6, another hand): attempt on the heading only.** The docket on image 8 begins in clear "Relación
  de los navíos de la flota". One transcription pass of lines 1-8 of image 5, decrypted with `key_frozen.tsv` unchanged,
  is in `work/letter2_attempt/`. The heading decodes in part (mechanical output): `relcion delos navios enquevinia ...
  ylos navios que han ar? ... re no han uerado ... enla mar ... enla mapnera sig?`. Lines 5-8 do not decode, because the
  second hand forms several signs differently (`w`, `s c o g`, the reversed c) and their values are open. This is
  evidence for the letter-1 key, not a decoded document.
- The letters on images 9-11, 13-15 and 17-26 (lists and accounts) were not transcribed.

## Integration check (12 Nov 2026)

Checked by a reader who did not take part; nothing was changed in the texts, and no page was written (the target is
not finished: see Escalation and Remaining gaps).

- **Scores re-run** (`python scripts/em.py key_frozen.tsv P1,P2`, `P3,P4n`, `P4`): P1 651, P2 473, P3 260, P4n 187, P4 140
  matched letters, so training 1124/1408 = 79.8%, held out 447/587 = 76.1% and 400/535 = 74.8%, as stated.
  `scripts/check_marks.py`: 39 lines, 0 failures. The scorer is a global letter alignment of the decryption against the
  copy, so it is generous: the wrong part of the copy scores 0.39-0.41 and shuffled keys 0.38 (reviewer's figures, not
  re-run), against 0.76 held out.
- **What the held-out test is.** The key was frozen before P3-P4 were scored (by the contributor's record, one commit);
  the clear copy is of the same letter, so the test validates the key against the known text, not a reading.
- **Images.** PARES answered HTTP 429 to curl twice (20 s apart); the transcription was not compared with the scans.
- **Why no page.** `Status: in progress` stays: four Escalation boxes are open and five gaps are not-attempted (second cipher
  copy, signs without a value, letter 2, letters 3-5, Lohmann Villena), and a page needs a cipher snip from the scans.
  Catalogue 2192 stays an open lead.

## Letters 2-5: frozen-key test by Brice Dudout, 2 Dec 2026 [contributor's report, not checked here]

Brice Dudout, in https://github.com/dbourdeau/cyphersolver/pull/468#issuecomment-7358725438 (2 Dec 2026, 21:03 UTC), tested
WAINUT's `key_frozen.tsv` unchanged, with its dot rules, on letters 2-5 of catalogue 2192 (PARES 300401 images 6, 10, 13 and
18; the first 7-9 lines of each; 1,354 tokens; four blind AI transcriptions; FreeTSA stamp 2 Dec 2026 15:09:07 GMT).
Lexical share 0.118, against 0.092 for the best of 200 shuffled keys; his bar was 0.85 and a margin of 0.30, so the test
**fails**. Seen after the measure (post hoc): letter 5 (image 18, an account) shows sense in about 40 of 81 words (Rodrigo de
Avila, tesorero don Francisco, pesos, marcos, herederos de Baltasar, Juan Lopez). He puts the failure mostly on his readers'
sign naming (the 2-shape as k or z; B / D / N) and on the vowel dots at the 864 px PARES maximum, and asks for no change.

Not checked here: his frozen files (pre-registration, transcriptions, scorer, timestamp files) are on his side and were not
pushed, so the stamp and the figures rest on his statement; the PARES images were not looked at. Recorded as his report
(decision by Daniel Bourdeau, 3 Dec 2026); WAINUT's key and letter 1 do not change.

## Letters 2-5: key corrected and completed, letters read (Carlos Ortega, issue #5486, 30 Dec 2026)

Files in `letters2-5/`: transcription.txt (signs of images 5-6, 9-11, 13-15 and 17-26), key.tsv, decode.py, decryption.txt, reading.md, words.tsv,
edition.md (the contributor's Spanish with modern punctuation) and translation.md.

- **Corrected rule:** two dots above cancel a sign. They had been taken for a following *a*. One exception: `c:` before `R` is *da*, three times out of three.
- **New signs:** 25 found before the contributor's test, 3 after it. Some stand for two consonants (`t` tr, `P` pl, `F` fr, `T` pr). Words: `PARA` para, `VM` V. M., `DUC` ducado, `c a` dicho.
- **Why the test of 2 Dec 2026 failed:** the key lacked these signs, and the two dots gave stray syllables.

| Letter | Images | Date | Cipher words | State |
|---|---|---|---|---|
| 2 | 5-6 | Seville, 10 Feb 1555 | 492 of 515 (95.5%) | read |
| 3 | 9-11 | about 26 Feb 1555 | 880 of 895 (98.3%) | read |
| 4 | 13-15 | Valladolid, 26 Feb 1555 | 616 of 659 (93.5%) | read; the notes in the margin are cut off |
| 5 | 17-26 | after 16 Mar 1555 | 1,925 of 1,987 (96.9%) | read |

`python letters2-5/decode.py count` prints the count. A word is a hole if the key does not give every letter (80 words), or if one of its signs was copied with doubt (63 words).
The contributor counts more than 99% as read, because he keeps the sense.

A draft in clear of most of letter 3 is in the Archivo General de Simancas, CCA,DIV,40,67 6 (PARES 2203706). The contributor found it after he had saved the reading.
By his count 0.975 of the letters agree. The last paragraph is not in the draft.

Checked in the review (30 Dec 2026): our own decoder over all signs gives the posted text; the commits of the contributor's repository stand in the order he states
(protocol, table, copies of the test pages, test); `docs/_replay.py` reproduces letters 2-5. The new rule for two dots was tried on letter 1: 1,509 of 1,901 letters match
against 1,524 of 1,948 before, which decides nothing.
Not checked: the photographs (PARES answered 403 to one plain request, and we stopped); the Simancas draft; the contributor's tests, which we read but did not run. No person has checked the readings.

## The Council of War's account, summer 1555 (`guerra1555/`, catalogue 7043, PR #5943, 1 Jan 2027)

Work of Álvaro Lozano Murciego (elloza), with Claude; found by Brice Dudout (issue #1519). Simancas, Archivo General, Guerra y Marina, legajo 19, f. 118 ([PARES 4735509](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/4735509), images 366-369). It came as a target of its own and was moved here, because it is in the same cipher.

- **What it is.** The list of what the Council of War gave the money to that four ships brought from New Spain in June 1555: 20 sums, 210,000 ducats. Of eleven of them it says that they are too small.
- **The key was found a second time.** The contributor made it from the clear notes and figures in the margin, and then saw that it is the cipher of these letters. In 353 words that stand in both, 579 of 599 signs agree (96.7%). The two copies name the signs differently, so each keeps its own key file.
- **Count.** 604 of 610 (99.0%): the contributor has 609; five words whose doubled vowel the signs do not give are holes here. The 20 sums written in cipher equal the 20 figures in the margin.
- **Does it help with letters 1-5?** No gap of letters 2-5 closes: every sign there has a value, and the 80 words that miss are slips of the pen, cut margins and surnames. Letter 1 has to be copied again first. The account confirms independently the rule that two dots cancel a sign, and *V. M.*
- Not compared with the images by us.

## Transcription doubts

- letter 1, 1.06 `i u, o` or `i w o`, `g r a" c q` or `a" a, q` - read: both kept; checked: image (two readers), decode
- letter 1, 1.21 `D' D N | c B 1` or `D N c B | 1`, `s o s y,` or `w o s y` - read: both kept; checked: image (two readers), decode
- letter 1, 2.07 (6th line of image 2) `/` after `c r` or a dotted i, `e' q` or `c' q` - read: both kept; checked: image (two readers), decode
- letters 2-5, 63 words with a doubtful sign, `[word*]` in letters2-5/reading.md - read: as copied; checked: image (contributor), decode
- letters 2-5, 5.11 "tillos" or "cillos" for Granillo; 13.08 and 13.12 Pejón; 18.03, 20.23, 23.05 Alellia; 19.05 Albañir; 21.16 Noldero; 22.25 Butillo; 24.10 Segrira - read: as copied, counted as holes; checked: image (contributor), decode

## Remaining gaps

- Sign readings at 864 px, letter 1 - blocker: illegible; dots above and below are hard to see, and lines 1.01-1.28 and 2.07-2.10 had one pass only. The blind reviewer read these places differently, and both readings are kept open (listed under Transcription doubts)
- Second cipher copy of letter 1, Panama 29 R.6 N.23 images 8-9 - blocker: workable; not compared; the cheapest way to settle the doubtful dots
- Letter 1 with the corrected key - blocker: workable; the signs have to be copied again with the shape list of letters 2-5
- Letters 2-5: 80 words with a slip, a cut margin or a doubtful surname - blocker: workable; listed in letters2-5/words.tsv
- Letters 2-5: 63 words on a sign copied with doubt - blocker: illegible; every letter fits
- Lohmann Villena, "Cifras y claves indianas" (1954) - blocker: needs-physical-access; may print this key or a related one

## Escalation

- [x] siblings: letters 2-5 are read with the key of letter 1, corrected and completed.
- [x] clear-pages: the clear copy of letter 1 gave the key; the Simancas draft confirms letter 3.
- [x] known-keys: not needed once the key of letter 1 was corrected.
- [x] print: no print found by web searches of 12 Nov and 30 Dec 2026; Lohmann Villena (1954) not seen.
- [x] key-rebuild: letters2-5/key.tsv.
- [ ] retry: letter 1 against the second cipher copy, with the shape list of letters 2-5.

## Prior art (checked 12 Nov 2026)

- Catalogue vetting, 4 Nov 2026: the letters are not on DECODE, there is nothing in Tomokiyo's pages, and no study of
  Indiferente 737 N.171 was found.
- One web search on 12 Nov 2026 ("Alvaro de Sosa" Tierra Firme 1554 cifra carta cifrada Indiferente 737) found no edition
  or decipherment. The clear copy in Panama 29 is named in the archive's own description, and it is the crib used here.

## Files

- `transcription_ind737_letter1.txt` (reconciled), `_pass1.txt`, `_pass2.txt` (held-out lines only); `SIGN_CONVENTIONS.md`.
- `clear_panama29_R6_N23.txt`: the clear copy, by paragraph (P4n with the numerals written out, for scoring).
- `key_draft.tsv`, `key_frozen.tsv`, `key.tsv`.
- `decryption_ind737_letter1.txt`, `reading_ind737_letter1.md`, `translation_ind737_letter1.md`.
- `scripts/`: `decrypt.py`, `em.py` (alignment and scores: `python scripts/em.py key_frozen.tsv P1,P2,P3,P4n,P4`), `reading.py` (marked reading), `check_marks.py`, `common.py`.
  Run from this folder.
- `work/letter2_attempt/`: letter 2, lines 1-8 of image 5, one pass and its mechanical decryption.

## Images

- Cipher: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/300401 (letter 1: images 1-2; letter 2:
  images 5-6, docket on image 8)
- Clear copy: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/381859 (images 1-2 and 5; cipher copy on
  images 8-9)
