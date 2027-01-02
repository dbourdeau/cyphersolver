# sosa1554: Álvaro de Sosa to the officials at Seville, Nombre de Dios, 4 July 1554 (catalogue 2192, letter 1 of 5)

Work by WAINUT (lccompany), 12 Nov 2026, with AI language-model agents viewing the images. No human palaeographer has
checked the text. An independent AI language-model agent reviewed the work blind on 12 Nov 2026 (see "Independent
review"); the changes made after it are listed there.

Status: **read** (letter 1: issue #6017, reviewed at PR #6064, 2 Jan 2027). The five letters and the account of the Council of War of summer 1555: 5,133 of 5,199 cipher words (98.7%, strict count, 1 Jan 2027): letter 1 494 of 504, letters 2-5 4,035 of 4,085, the account 604 of 610 (`guerra1555/`, catalogue 7043, PR #5943).
Letter 1 was **decoded, not read** until 1 Jan 2027, when it was copied again from its two cipher copies (Álvaro Lozano Murciego, issue #6017). The key was first rebuilt by WAINUT from the clear copy and validated on held-out paragraphs.
Letters 2-5 are the work of Carlos Ortega (coforfe, issue #5486); see "Letters 2-5" below. What stays open is torn or hidden on the paper, or a slip of the clerk.

## Documents

- **Cipher:** AGI, Indiferente General 737, N.171 (PARES description 300401), images 1-2: the first of the five cipher
  letters. A two-line heading, four paragraphs and a signature flourish; 41 transcribed lines.
- **Clear copy (crib):** AGI, Panama 29, R.6, N.23 (PARES 381859), images 1-2: "Copia de la carta que el gou[ernad]or de
  tierra firme escrivio a los officiales de Sevilla", the same four paragraphs, signed Alvaro de Sosa, "del nombre de dios
  a iiij de jullio de 1554". Transcribed in `clear_panama29_R6_N23.txt`. Image 5 there is a second clear copy and images
  8-9 are a second cipher copy; neither was used in this first work (both were on 1 Jan 2027, see "Letter 1 read").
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

[This section describes the first transcription. Since 1 Jan 2027 letter 1 is read from both cipher copies: see "Letter 1 read" and `letter1/`.]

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

## Letter 1 read; the doubtful words of letters 2-5 looked at again (Álvaro Lozano Murciego, issue #6017, 1 Jan 2027)

Work of Álvaro Lozano Murciego (elloza) with Claude Opus 5.6 (AI), on the suggestion made when PR #5943 was merged. All the steps, those that failed too, are in [WORKLOG.md](WORKLOG.md). No person has checked the readings.

### Letter 1

Files in `letter1/`: segmentation_a.txt and segmentation_b.txt (the signs of the two copies, word by word), key.tsv, decode.py, reading.md (edited text and words), places.md (the words that copy A does not give by clear signs, and where the copies differ), translation.md, COUNT.txt and controls/.

- **Two cipher copies.** A is Indiferente 737 N.171, images 1-2, the copy that WAINUT worked on. B is Panama 29 R.6 N.23, images 8-9, which had not been used. Both were copied anew, sign by sign, with the list of shapes of `guerra1555/`.
- **Key.** It is the key of `guerra1555/`: 46 of the 54 values come from there. Seven are new: `di` = t and `H` = p (both before another consonant), `p` = fr, `v` = y, `&c` = etc.; in copy A only, `np` = a, and `de` = rr besides ñ. One word sign, *Vuestra Magestad* in the papers addressed to the king, is *Su Magestad* here.
- **Count (strict).** Copy A: 494 of 504 words by clear signs (98.0%). Copy B: 486 of 506 (96.0%). The ten words that fail in copy A are clear in copy B, and those that fail in copy B are clear in copy A. So clear signs give every word of the letter at least once, and 474 words in both copies (94.0%).
- **Against the clear copies** (`letter1/controls/CLEAR.txt`). Copy A has 2,071 of the 2,117 letters of the clear copy, in order (97.8%), and 97.0% of a second clear copy. Copy B has 96.3% and 95.5%. The best of 1,000 shuffled keys has 48.2%. A similar measure gave 79.8% and 76.1% for the first transcription.
- **Statistical test** (`docs/_validate.py` on copy A): pass. Reading −2.038 per letter; random keys −4.265 (best −3.694); keys fitted to shuffled text −2.777 (best −2.747). Its negative control does not pass.
- **It is not a blind test.** The reader knew the key and had the clear text. The checks that do not depend on the reader are the second cipher copy and the check by machine below.
- **What the cipher gives.** The text was known from the clear copy, and nothing of substance is new. The cipher has its own wording in a few places, for example *viene navio* where the clear copy has *vienen navios*, and *se arrojaron de golpe* where it has *se acogeron de golpe*. CLEAR.txt lists every difference.
- **The second clear copy** (Panama 29, image 5) has a note: "Vino en cifra en Brus[ela]s a 2[.] de março 1555", with the day corrected and not certain. It came in cipher, then, and was put in clear at Brussels (our inference).

### Letters 2-5

- **What was done.** Each of the 143 doubtful words of 30 December 2026 was looked at again on enlarged photographs, and so were the four backs (images 8, 12, 16 and 28). 96 are settled, 42 stay open, and the other five are words of the six margin notes of page 14, which were copied again. 17 more places that nobody had marked were corrected. `letters2-5/corrections.tsv` gives the signs and the word before and now for every place, and the reason.
- **Count (strict).** 4,035 of 4,085 words (98.8%), from 3,913 of 4,056.

| Letter | 30 Dec 2026 | 1 Jan 2027 |
|---|---|---|
| 2 | 492 of 515 (95.5%) | 502 of 516 (97.3%) |
| 3 | 880 of 895 (98.3%) | 889 of 895 (99.3%) |
| 4 | 616 of 659 (93.5%) | 673 of 685 (98.2%) |
| 5 | 1,925 of 1,987 (96.9%) | 1,971 of 1,989 (99.1%) |

- **Words that change the sense.** *Grillos* for the ship master called Granillo elsewhere (5.11); *como se pensó* for *como se hizo* (11.16); *faltan por cumplir* and *faltan por comprar* for *están* (13.19, 13.24); don Alonso *Pexón* (13.08, 13.12); *Alegría*, *Alegrías* for *Alellia* (18.03, 20.23, 23.05); *Barreda* (18.17; the same man is *Barrera* in 22.08); *Muruena* (19.07), which had been left open; *Moldero* (21.16); *Cinturión* (18.25); *horrio* for *horro* (26.16; perhaps a storehouse, the sense is not sure); *sobrello* (12.01).
- **Signs.** (1) `DR` is not a sign. It is the sign of *c*, which without a mark is *d* (now `rd`), and then the sign of *r* (15 places). (2) `X` is *s* alone, and its vowel is the next sign: `X g` sa, `X 7` si. (3) `GR` (gr) stands in *Grillos* and *Alegría*. (4) The small filled mark is *u*: *nueva*, not *noeva*; *resumido*, not *resomido*. (5) Two points cancel a sign above or below it, and they cancel its own mark with it. (6) The exception of 30 December (`c:` before `R` is *da*) goes: in the three places there is one point, not two.
- **Margin notes of letter 4.** Carlos Ortega had read them in notes 6 to 8 of his edition. They are now in the transcription and in the count (lines 13.m1-13.m4, 14.m1-14.m6). No page of letters 2-5 has other cipher text that was not copied.
- **What stays open.** 50 words: 31 at a torn edge or in the fold; 10 slips of the clerk, whose signs are clear; 8 with a mark or a stroke that the picture does not settle; one surname with clear signs, *Segrira* (24.10), not identified.

### A check by machine

A small neural network learned to name the signs cut out of the photographs. It read each page after training on the other pages only. It served to find errors, not to measure the copies.

- **First version.** The same sign with the same mark as the copy in 75 to 88% of the signs of letters 2-5, by groups of pages; on letter 1, trained on letters 2-5 alone, 84.9% (copy A) and 81.5% (copy B). Most misses came from signs cut out a little to one side.
- **Second version.** Every sign was cut again where the network saw it best, with the copy in hand: 89 to 94% in letters 2-5, 91.3% on copy A and 88.6% on copy B. These figures are a little too high, because the cut was chosen to suit the copy.
- **Errors found.** 44 disagreements of the first version in letters 2-5 and 116 of the second were looked at on the photographs. Twelve were errors of the copy (5.14, 9.21, 9.23, 11.14, 11.15, 17.10, 17.13, 18.25, 19.05, 19.22, 20.23, 23.16), now corrected. Only two of them came from the second list.
- **Control with planted errors.** 1,350 wrong signs were put into the copy of letters 2-5 on purpose, in three runs. 77% of them (75 to 78% by run) would have stood in the part of the list that was looked at, and 98% showed as some disagreement. So few errors should be left. Real slips may be harder to find than planted ones.

### What did not work

- A local language model (Qwen) naming the shapes from pictures: about half right. Not used.
- Comparing each sign with the most similar pictures: 72 to 83% the same sign, too weak to decide anything.
- A blind second copy by other AI readers (Gemini) was set up for letter 1 and for pages of letters 2-5. The four tasks failed for lack of quota, so there is no blind copy of these letters except the one of Carlos Ortega's test.

## Transcription doubts

- letter 1, 1.06 `i u, o` or `i w o`, `g r a" c q` or `a" a, q` - read: `i, uv` *peru* and `g r' a' c' q` *acabadas* (names of letter1/); checked: image, decode, transcription; settled 1 Jan 2027, copy B has the same signs
- letter 1, 1.21 `D' D N | c B 1` or `D N c B | 1`, `s o s y,` or `w o s y` - read: `d' R cb / A'` *quando la* and `sv s y,` *fuese*; checked: image, decode, transcription; settled 1 Jan 2027, copy B has the same signs
- letter 1, 2.07 (6th line of image 2; now 2.06) `/` after `c r` or a dotted i, `e' q` or `c' q` - read: a slash with two points, and `P' q` *-tras* in *vuestras*; checked: image, decode, transcription; settled 1 Jan 2027
- letter 1, ten words of copy A with a lost or unclear sign (1.03, 1.06, 1.14, 1.15, 1.18, 1.19, 1.20, 1.21, 1.22, 1.23) - read: in brackets in letter1/reading.md; checked: image, decode, transcription; each is clear in copy B
- letters 2-5, 27 words with a doubtful or torn sign, `[word*]` in letters2-5/reading.md (63 until 1 Jan 2027) - read: as copied; checked: image (two readers), decode; the others are settled in letters2-5/corrections.tsv
- letters 2-5, 5.11 "tillos" or "cillos" for Granillo; 13.08 and 13.12 Pejón; 18.03, 20.23, 23.05 Alellia; 19.05 Albañir; 21.16 Noldero; 22.25 Butillo; 24.10 Segrira - read: Grillos, Pexón, Alegría (Alegrías in 20.23), albañir, Moldero, Butillo, Segrira; checked: image (two readers), decode; settled 1 Jan 2027, Segrira is not identified and stays a hole
- letters 2-5, the end of 12.01, at the torn edge - read: `B u, V? A?` *sobrello*; checked: image, decode; the last two signs are seen in part

## Remaining gaps

- Letters 2-5: 31 words at a torn edge or in the fold of the paper (letter 2 13, letter 3 4, letter 4 10, letter 5 4) - blocker: needs-physical-access; the lost signs are not on the photographs. Most of these words can be guessed from the sentence, and the guess is marked
- Letters 2-5: 8 words with a mark or a stroke that is not clear at 864 px, the largest size served (10.07, 10.24, 13.18, 13.m2, 17.28, 19.15, 24.27, 25.22) - blocker: illegible; the other signs of each word are clear
- Letters 2-5: the surname *Segrira*, 24.10 - blocker: needs-physical-access; the signs are clear, and the registers of the fleet may have the man
- Lohmann Villena, "Cifras y claves indianas" (1954) - blocker: needs-physical-access; may print this key or a related one

Ten more words of letters 2-5 count as holes and have nothing left to work on: they are slips of the clerk, with clear signs (6.08, 17.10, 17.22, 18.03, 18.08, 18.22, 21.23, 21.26, 22.22, 25.22).

## Gaps closed on 1 January 2027

- Sign readings of letter 1 at 864 px: settled by the second cipher copy.
- Second cipher copy of letter 1, Panama 29 R.6 N.23, images 8-9: copied and compared.
- Letter 1 with the corrected key: copied again from both copies and read.
- Letters 2-5, 80 words with a slip, a cut margin or a doubtful surname, and 63 words on a sign copied with doubt: all looked at on the photographs; 96 are settled.

## Escalation

- [x] siblings: letters 2-5 are read with the key of letter 1, corrected and completed.
- [x] clear-pages: the clear copy of letter 1 gave the key; the Simancas draft confirms letter 3.
- [x] known-keys: not needed once the key of letter 1 was corrected.
- [x] print: no print found by web searches of 12 Nov and 30 Dec 2026; Lohmann Villena (1954) not seen.
- [x] key-rebuild: letters2-5/key.tsv.
- [x] retry: letter 1 copied again from both cipher copies (1 Jan 2027); the 143 doubtful words of letters 2-5 looked at again.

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
- `letter1/` (1 Jan 2027): letter 1 from both cipher copies. `python letter1/decode.py` writes the count, `python letter1/controls/clear.py` the comparison with the clear copies. It takes the place of the files of letter 1 above, which stay as the record of the first work.
- `letters2-5/`: see "Letters 2-5" of 30 Dec 2026; `corrections.tsv` has the changes of 1 Jan 2027.
- `guerra1555/`: the account of the Council of War. Its `controls/SHAPES.txt` explains the names of the signs in `letter1/`.
- `replay.py`, `replay.tsv`, `replay.json`: `docs/_replay.py` over letter 1 (copy A) and letters 2-5. `WORKLOG.md`: the steps of 1 Jan 2027.

## Images

- Cipher: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/300401 (letter 1: images 1-2; letter 2:
  images 5-6, docket on image 8)
- Clear copy: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/381859 (images 1-2 and 5; cipher copy on
  images 8-9)
- Letters 3 to 5: images 9-11, 13-15 and 17-26 of description 300401; the backs on images 12, 16 and 28
