# Alonso Sánchez (Venice) to Charles V, 1522 — RAH Salazar 9/23–9/26, DECODE R9593–R9657

Status: in progress
**27 Dec 2026, two letters of 1524 in this key**: Venice, 6 May and 1 September 1524 (BNE MSS/20214/42), found by Carlos Ortega (issue #4437), are in [venice1524/](venice1524/NOTES.md) with their own profile. They are not in the counts below.
**30 Dec 2026, holes checked on the image (Brice Dudout, Claude Opus 5.6)**: **R9618** 276 of 288 cipher words sure (95.8 %, was 267) and R9651's postscript of 13 Nov, the copy counted for R9655, 129 of 138 (93.5 %, was 127): words that the key spells exactly but that had been counted as holes. No sign or key value changed. fraction_read: 23,196 of 25,668 = 0.904. Clear texts of the time also show `nuc` nada, `toc` exercito, `no` mucha and `zub` Adorno; these are proposed, not entered (`dudout/count-3012/README.md`).
**24 Dec 2026, maintainer decision (Daniel Bourdeau, review of PR #3518)**: R9616 (1,950 of 2,167 cipher words sure, 90.0 %) and R9638's cipher letter (639 of 726, 88.0 %) are raised from "decoded, not read" to **read in part** and counted. fraction_read: 23,185 of 25,668 = 0.903. Lines below that call them "decoded, not read" are older.

**24 Dec 2026, the last three letters copied by form (Brice Dudout, Claude Opus 5.6)**: R9638 (cipher letter), R9643 and R9655 copied again by sign form and read with the adopted table, no value changed: 639 of 726 (88.0 %), 1,071 of 1,190 (90.0 %) and 131 of 149 (87.9 %) cipher words sure. **fraction_read stays 0.904**: R9643 is the second copy of R9640 (97.9 % of letters align) and R9655 the same text as R9651's postscript (95.2 %), each counted once by the other copy; R9638 stays decoded, not read, by the review of PR #2838. No other duplicate found among the letters copied by form (`dudout/THREE-LETTERS-2412.md`).
**24 Dec 2026, eight more letters copied by form (Brice Dudout, Claude Opus 5.6)**: R9607, R9610, R9633, R9636, R9639, R9640, R9647 and R9651 copied again by sign form from the images and read with the adopted table, no value changed: 88.2 to 92.1 % of cipher words sure, all read in part (R9633 was decoded, not read). **fraction_read 0.786 -> 0.904** (20,596 of 22,775). **R9651's letter of 8 Nov is a second copy of R9647** (98.9 % of letters align): counted once. Dates corrected from the clear lines: R9647 8 Nov, R9640 23 Oct. R9638, R9643 and R9655 not converted, no image at hand (`dudout/ELEVEN-LETTERS-2412.md`).
**24 Dec 2026, adopted sign table applied (Brice Dudout, Claude Opus 5.6)**: `sign_table_forms.tsv`, run unchanged on **R9614** against **R9613's decipherment of the time**, agrees at 1,721 of 1,821 sign letters (94.5 %; best of 1,000 mixed keys 40.4 %), no form contradicted; the codes are not tested, 26 of them come from this pair. Applied to the fourteen letters copied by form: **fraction_read 0.671 -> 0.786** (17,422 of 22,162). R9616 and R9628 stay decoded, not read. Six code values entered **from sense alone**, their words counted as probable: `paf` manda, `xog` dezi, `pil` miento, `no` mucha, `mug` palabra, `dog` viniese. Eleven letters whose transcriptions merge look-alike forms are not converted (`dudout/TABLE-ADOPTED-2412.md`).
**24 Dec 2026, maintainer decision (Daniel Bourdeau)**: the one-value-per-form sign table (Table B) is **adopted**. It is to be applied to the letters, with new counts, in a separate pull request. The figures below still use the old table.
**24 Dec 2026, test of the one-value-per-form sign table (Brice Dudout, Claude Opus 5.6)**: pre-registered, one run on **R9616** (26-30 June, CSP 439-440). **All four criteria pass**: 0 of 1,000 exchanged tables as good, no single value contradicted, 1,903/2,118 words sure (89.8 %), 0.5 % corrected; isolated looped g = q and crossed looped x = x confirmed on masked places. The second copy, R9617, agrees at 354 of the 362 places where two different signs, or two letters, face each other. **The table is not applied**, `fraction_read` is unchanged; R9616 is entered as decoded, not read (`dudout/TABLE-B-TEST-2412.md`).
**24 Dec 2026, fourth batch (Brice Dudout, Claude Opus 5.6)**: **R9594** (15 March, CSP 396) 794/1,304 sure (60.9 %) and **R9631** (27 Aug., CSP 470, Pace's reception) 1,851/2,980 (62.1 %), both read in part, key and sign table unchanged. **fraction_read 0.683 -> 0.671** (14,864 of 22,164). Proposed, not applied: `no` = mucha (15 of 16 places), `dog` = viniese (10 of 10) (`dudout/LOT4-2412_notes.md`).
**24 Dec 2026, third batch (Brice Dudout, Claude Opus 5.6)**: **R9630** (27 Aug.) 210/331 sure (63.4 %), read in part. **R9628** (15 Aug., leaf with holes) 276/461 (59.9 %), under the bar by one word: decoded, not read, not counted. **fraction_read 0.684 -> 0.683** (12,219 of 17,880). `paf` `pil` gives *mandamiento* (`dudout/LOT3-2412_notes.md`; nothing applied).
**24 Dec 2026, second batch (Brice Dudout, Claude Opus 5.6)**: same method, same result for **R9612** (11 June) 543/851 sure (63.8 %), **R9618** (26-30 June) 197/288 (68.4 %), **R9620** (10 July) 280/418 (67.0 %), **R9623** (7-8 Aug., DECODE says 19 July) 283/444 (63.7 %). **fraction_read 0.689 -> 0.684** (12,009 of 17,549). R9623's last cipher paragraph, repeated in clear in the letter, agrees and shows `paf` = manda-, not *menda* (`dudout/LOT2-2412_notes.md`; nothing applied).
**24 Dec 2026, later (Brice Dudout, Claude Opus 5.6)**: four more letters read in part from images collected on 12 Nov 2026, key and sign table unchanged, each with one pre-registered measure passed: **R9603** (2 May) 659/971 sure (67.9 %), **R9604** (3 May) 409/607 (67.4 %), **R9609** (26 May) 764/1,124 (68.0 %), **R9611** (4 June) 301/479 (62.8 %). **fraction_read 0.693 -> 0.689** (10,706 of 15,548). The form-by-form table proposed on R9608 was tested on them unchanged: all 14 of its values hold, and it would give 89.6 % (`dudout/LOT-2412_notes.md`, with six code values to look at; nothing applied).
**24 Dec 2026 (Brice Dudout, Claude Opus 5.6)**: **R9608** (21 May 1522, 9/24 ff. 96r-97r) read in part from images collected on 12 Nov 2026: 486 of 724 cipher words sure (67.1 %), key and sign table unchanged, one pre-registered measure passed (z 6.09). **fraction_read 0.695 -> 0.693** (8,573 of 12,367). A form-by-form reading of Tomokiyo's drawn alphabet gives 90.2 % on this letter; it is proposed, not applied (`dudout/R9608_notes.md`). "None has an image at hand" below is no longer true of this letter, nor of 17 others whose images the contributor holds: R9594, R9603, R9604, R9609, R9611, R9612, R9616, R9617, R9618, R9620, R9623, R9624, R9626, R9628, R9630, R9631, R9632.
**23 Dec 2026 (review of PR #2838)**: the reading of **R9638's cipher letter** was graded C (441 of 722 cipher words sure, 61.1%; the sense depends on the probable words). It is now *decoded, not read* and is not counted: **fraction_read 0.690 -> 0.695** (8,087 of 11,643). Nine letters are read in part. Entries below written before this date still count it.
**20 Dec 2026, Part B (Claude, AI agent with AI sub-agents; read-only images in the main checkout's `img/`)**: the six records with images at hand transcribed sign by sign (blind to the key, not frozen), decoded with `dec2026/decode_signs2.py` and read under the strict markup: **R9636** (30 Sept-3 Oct, CSP 482) 754/1,193 sure (63.2%), **R9639** (15 Oct, CSP 488) 1,349/2,227 (60.6%), **R9638** cipher letter (11 Oct, CSP 487) 441/722 (61.1%), **R9651's letter of 8 Nov** (CSP 500) 685/1,099 (62.3%): read in part, counted; **R9643** (23 Oct, CSP 491) 703/1,186 (59.3%), the duplicate of R9640, and **R9633** (ff. 4r-7v, undated, early Sept?) 1,032/1,755 (58.8%): decoded, not read, not counted. **R9637 is a copy of R9636's postscript of 3 Oct.** R9655 recounted 91/146 (62.3%; lone punctuation had been counted). **fraction_read 0.744 -> 0.690** (8,528 of 12,365; adding letters near 60% lowers the share). 33 Sánchez records left unworked, none with images at hand (DECODE placeholder). The CSP abstracts agree in gist with every calendared reading.
**20 Dec 2026, later the same day (Claude, AI agent; triaged records)**: **R9655 (13 Nov) transcribed sign by sign and read in part**, 102 of 157 cipher words sure (65.0%; `R9655_signs.txt`, `R9655_decode.txt`, `R9655_reading.txt`, `R9655_en.md`). It is the copy ("es treslado de otra") of **R9651's cipher postscript of 13 Nov** (f. 278r-v), compared line by line (`R9655_vs_R9651.md`): the Pope to change the nuncio at Venice and send one Albergate, who was in Spain for Pope Leo (CSP Spain 2 no. 500 has the gist); nothing heard of Geronimo Adorno; the French party saying the French will be in Italy before Christmas. **`tac` = *escrive* entered** (R9651's writer put the same phrase in clear, "el qual me escrive"; slot between *escrevi* and *exercito*; builds in R9653 and R9655 l. 7). Counted once with R9651's postscript: `tac` also fills R9607 65v.23 and 66v.06 (*me escrive Prospero*; 1,130 -> 1,132 sure). **fraction_read 0.746 -> 0.744** (5,310 of 7,135; adding a letter at 65% lowers the figure). **DECODE's filesrv now returns its 17,947-byte forbidden placeholder to a script** (same day, a few hours after the triage fetch); only R9633, R9636, R9638, R9639, R9643, R9651 among the 39 left have images in the main checkout's `img/`. No other triaged record was reached.
**20 Dec 2026, December pass (Claude, AI agent; `dec2026/README.md`)**: **27 code values from R9613's decipherment
entered in `key_codes.tsv`** (tag `dec2026`): R9614's reading aligned with the decipherment of the same letter, each pairing
tested against the group's slot in the nomenclator's alphabetical order (16 of the pairings were minimumnz's trial,
`r9610/court.md`); `ref` Italia, `hod` Rey de Inglaterra, `pod` manera, `nid` negocia-, `xec` consulta-, `ni` mucho (also
under R9621's own decipherment), `reg` junta, `hac` quiere, `ci` doze and 18 more; `mif` = *Papa?* entered as sense and
slot only (its words stay probable); `vun`, `zoc` left out (slot contradicts), `muc` left out (paired with *nada* once and *opinion* once); `xip`, `zap`, `na` are not CVC groups of the table and stay out. **Not covered by the R9632 held-out
test** (not frozen and measured anew: a `tools/holdout/` test needs the freeze pushed first). Applied to the code-group
holes of R9607, R9610, R9640, R9647 where they build the sentence (46 places, `dec2026/*_reading.txt`; 24 places left):
sure words 1,121 -> 1,130, 691 -> 693, 702 -> 712, 653 -> 666. **R9621 read** from the decipherment written under its
cipher on f. 56r (missed by the r2i triage; 45/45 cipher words, checked against the cipher). **R9637 decoded, not read**
(imaged after all; 13 lines transcribed sign by sign). R9635's *bastar* and *tenido* regraded as read on the full-size
image. **DECODE's full-size images were served to a plain script without a login** on this date; every not-attempted
record is imaged except R9654 (R9606, R9637, R9655 included). The Lope Hurtado records are worked in
`targets/lopehurtado`. **fraction_read measured for the first time: 5,995 of 8,232 cipher words of the counted texts =
0.728**, and **5,206 of 6,978 = 0.746** after R9614 was counted once with R9613 (maintainer decision below) (strict, sure words only; R9593, R9653, R9637 decoded, not read, not counted); on the same basis before this pass
0.722. The 0.75 of 23 Oct was an estimate on another basis. 40 Sánchez records triaged on the full-size images (`dec2026/TRIAGE_40.md`: all in Sánchez's cipher, none with a decipherment on its images), not decoded; the look-alike
words of the five sign-transcribed letters need a person's blind sign check (owner rule of #917).
**23 Oct 2026, r2o (Claude Opus 5.5)**: **CSP Spain 2 rechecked entry by entry** (british-history.ac.uk, nos. 380-515
with date and Salazar folio): R9593 (5 March) is not calendared; **R9594 (15 March, A. 23 ff. 73-75v) = no. 396**, which
Bergenroth abstracted from a contemporary decipherment in the Gayangos papers while calling the cipher "not extant" (it
is R9594); the other matches are as in the table below (abstracts give the gist, not the Spanish). **R9593 read sign by
sign** with Tomokiyo's key on the two DECODE images (`R9593_signs.txt`, 53 lines, 1,248 tokens, 520 code groups;
reading `R9593_reading.md`, English `_en.md`, log `R9593_reread_log.md`): Don Juan Manuel's and Geronimo Adorno's
letters sent on; the Signoria audience on the **lansquenets' passage of Val Camonica** (Andrea Gritti's officer, damage
denied); the **French have taken Caravaggio**; the Swiss at **Monza** said to be 16,000 and 4,000. Key values adopted:
`gim` = *suyos* (R9635's decipherment and four contexts here; Tomokiyo's "suquos?"), `fef` = *toda* (*todavia* here and in
R9653, *todas*); `ril` = *lansquenetes?* entered flagged (sense and slot, five contexts). About twenty groups stay open;
f. 27r ll. 26-33 and f. 27v ll. 11-13 do not build sentences. v2_score 0.614 explicit holes (27/44), plain 0.136, hole
rate 0.13; look-alikes ~2.5%: **kept decoded, not read**. The other 48 records (R9594 onward in date order) were
not reached: gap not-attempted with the list. fraction_read 0.93 -> 0.75 (reading-body words of the five letters worked,
estimated).
**23 Oct 2026, r2i (Claude Opus 5.5)**: **R9635's tear filled from its own cipher**: the ten torn words of f. 22r ll. 9-11
stand in cipher on f. 20r ll. 11-14 and read sign by sign with Tomokiyo's key (*en la dicha capitulacion. Repliqueles que
las tierras estavan en poder del señor infante, y respondieron que quien quiera que los tuviese ...*; `hec` = quiera,
`vac` = dicha, `gta` = l + `ta` = les); no second copy exists on the record or its neighbours. R9635 0.833 -> 0.913
(v2_score, explicit holes). **Every DECODE record of the Sánchez run R9593-R9657 fetched and every image opened** (52
records, 163 images; `research/reading_audit/r2i_fetch.py`, scratchpad `reread/r2i/`): two more contemporary
decipherments found and read: **R9613** (18 June 1522; clear copy ff. 206r-207v of the same record; `R9613_reading.md`,
0.99) and **R9641** (27 Oct 1522; clear copy ff. 187r-188r filed under R9642, which is the letter's duplicate cipher;
`R9641_reading.md`, 1.0; new value `vad` = duque). Both checked against their cipher with Tomokiyo's key. The other
~40 Sánchez letters carry no decipherment on DECODE (the "Inline Cleartext" flag marks clear opening/closing paragraphs
and postscripts) and were not read: gap not-attempted (sign-by-sign reading with the key, 2-15 pages each). R9654 has
no images. fraction_read 0.67 -> 0.93 on the four letters worked (estimated, plaintext words).
**23 Oct 2026, re-read (REREAD_BRIEF b23)**: **R9635 read** from its own contemporary decipherment, a clear court-hand
copy on f. 22r (DECODE image P3, right page) that no earlier pass had opened; checked against the cipher of ff. 20r-20v
with Tomokiyo's key, all checks agree (the old edition's "darian" is *pagarian*; `hec` = Inglaterra withdrawn). Reading
`R9635_reading.md` / `_en.md`, log `R9635_reread_log.md`, transcription `R9635_decifrado_f22r.txt`; 0.833 clean on
explicit holes. **R9653 stays decoded, not read**: its "illegible head paragraph" is the bleed-through of eleven
legible cipher lines on f. 299v, now read sign by sign with the foot lines (`R9653_cipher.txt`, partial reading
`R9653_reading.md`, log `R9653_reread_log.md`): the first paragraph builds sentences (letters from France of 26-27 Oct
from Saint-Germain; English ships lost on the way home, the rest driven ashore in Brittany, "nuevas sin fundamento"),
the second (Adorno, the protonotary, Juan Manuel) does not (cipher-only 0.455 on explicit holes). Proposed key values
(not yet in `key_codes.tsv`): from the decipherment `deg` visto, `feb` tanto, `gim` suyos; sense-only, for review: `tac`
tenian?, `fef` toda, `ref` Italia, `zub` Adorno. Sign values: `∝` = m, `ꞔ`/`∂` = e, `g#` = u/v, `ẗ4` = n, `q` = t, `3` = d,
bold `∞` = g; `Ꝁo`/`Lo` are s/t look-alikes. Class not read -> read in part, method read from existing decipherment,
fraction 0 -> 0.67 (estimated, plaintext words).
**22 Oct 2026, reading audit** (George Lasry's test: can a reader build coherent sentences and translate them?):
R9635 and R9653 are **decoded, not read**: f. 20r is a table of phrase fragments between untranscribed letter runs, and
R9653's cipher gives one phrase; what reads as sentences is clear text (the Rhodes news, the Pace paragraph on f. 21),
not decipherment. Class read in part -> not read, method -> not solved (Tomokiyo's key kept as a part); 0.6 withdrawn.
The "Reading so far" line below is superseded.
Reading so far: read in part (R9635 f. 20r and R9653 f. 299r; the cipher itself was already solved by Tomokiyo 2025)

Catalogue entry "Alonso Sánchez (Venice) to Charles V, 29 ciphertexts" (Tomokiyo list, scored B).
Worked 2026-09-20.

## Prior art: the cipher was already reconstructed

**S. Tomokiyo, "Correspondence in Cipher of Imperial Ambassadors Alonso Sanchez and Juan Manuel (1522)",
<https://cryptiana.web.fc2.com/code/AlonsoSanchez.htm>, first posted 6 September 2025, last modified
9 September 2025.** Saved here as `tomokiyo/AlonsoSanchez.htm` / `.txt` / `.png`.

He reconstructed Sánchez's 1522 cipher from the contemporary decipherment attached to DECODE R9605,
after spotting `vog veg` = "en el" near the end. The article gives:

- the substitution alphabet, as a hand-drawn table (`tomokiyo/AlonsoSanchez.png`): homophones for
  a–z plus a null group, with `q`-with-double-bar as the plural ending `-s`;
- a nomenclature of ~177 three-letter codes and 17 two-letter codes (transcribed here to
  `key_codes.tsv`);
- the deciphered **opening lines only** of R9593–R9632, plus two longer passages (R9621 entire,
  R9623 last paragraph).

So the cipher itself is solved, and solved before this project touched it. That is the contamination
answer for the profile: a full reading of the system existed publicly from 6 September 2025.

Tomokiyo also reconstructed the parallel cipher of **Juan Manuel** (imperial ambassador at Rome,
DECODE R9499–R9529); that key is in the same article and in `key_codes.tsv`'s sibling section of the
saved text, not used here.

## What the catalogue entry got wrong

The catalogue entry said "RAH, Signatura 9/24 (29 items)", 1522–23, ending at the treaty of July 1523.
From the DECODE records themselves (`decode/rec*.htm`, metadata table below):

- the run is **9/23, 9/24, 9/25 and 9/26**, not 9/24 alone;
- every record in R9603–R9657 carries a 1522 date. **Nothing here reaches 1523**, so the July 1523
  treaty is outside this group;
- a third of the tail is not Sánchez at all but **Lope Hurtado de Mendoza** (R9634, R9644–R9646,
  R9648–R9650, R9652, R9656; and R9657, by Dudout's lot-2 triage);
- almost every record has DECODE's `Inline Cleartext: Yes` — a contemporary decipherment is bound with
  the ciphertext. These letters were never really unread; they are unedited.

## Structure of the nomenclature

Codes are consonant–vowel–consonant over C1 ∈ `z y x v t s r p n m l h g f d c b` (16, running
backwards through the alphabet as the plaintext runs forwards), V ∈ `a e i o u`, C3 ∈ `b c d f g h l m n`
(9) — 720 slots, of which Tomokiyo recovered ~177. Sorting by (C1, C3, V) puts the plaintext in
alphabetical order, so an unassigned code is bracketed by its neighbours: `zid zod zud | zef zif | zog
zug | zel | zem zom | zen zun` gives a(h)un, ahun, al, allende, algun, alla, alli, antes, aqui,
aquell, arma, assi. The alphabetisation is the scribe's own and is loose at the edges (allende before
algun, cosa before concorda), so the bracket is a range, not a point.

The 17 two-letter codes are the highest-frequency words: `xa` con, `ta` es, `re` hombre, `ne` muy,
`ho` que, `lu` por, `do` venecia, `ma` occorie, `ge` rompe, ...

This is the 1496 Ferdinand-and-Isabella type of Spanish cipher; the vocabulary is large for the date.

## The records

Fetched from DECODE 2026-09-20 (`decode/getrec.py`, `decode/fetch.py`, bordeaux cookie).
Images in `img/`, git-ignored; RAH material, permission needed to republish.

| DECODE | RAH Salazar | date (1522) | pp | DECODE status | decipherment bound in | author |
|---|---|---|---|---|---|---|
| R9603 | 9/24, f. 13-14 | May | 6 | Non-decrypted | Yes | Sánchez |
| R9604 | 9/24, f. 18-19 | May | 4 | Non-decrypted | Yes | Sánchez |
| R9605 | 9/24, f. 39-44 | May | 11 | Decrypted | No | Sánchez |
| R9606 | 9/24, f. 44-45 | May | 2 | Non-decrypted | No | Sánchez |
| R9607 | 9/24, f. 65-68 | May | 8 | Non-decrypted | Yes | Sánchez |
| R9608 | 9/24, f. 96-97 | — | 3 | Non-decrypted | No | Sánchez |
| R9609 | 9/24, f. 107-109 | May | 6 | Non-decrypted | Yes | Sánchez |
| R9610 | 9/24, f. 132-134 | Jun | 6 | Non-decrypted | Yes | Sánchez |
| R9611 | 9/24, f. 139 | Jun | 2 | Non-decrypted | Yes | Sánchez |
| R9612 | 9/24, f. 167-169 | Jun | 6 | Non-decrypted | Yes | Sánchez |
| R9613 | 9/24, f. 203-206 | Jun | 11 | Decrypted | Yes | Sánchez |
| R9614 | 9/24, f. 208-210 | Jun | 6 | Non-decrypted | Yes | Sánchez |
| R9615 | 9/24, f. 218-219 | Jun | 4 | Non-decrypted | Yes | Sánchez |
| R9616 | 9/24, f. 224-228 | — | 9 | Non-decrypted | Yes | Sánchez |
| R9617 | 9/24, f. 241-245 | Jun | 9 | Non-decrypted | Yes | Sánchez |
| R9618 | 9/24, f. 246 | Jun | 2 | Non-decrypted | Yes | Sánchez |
| R9619 | 9/25, f. 16-17 | 10 Jul | 3 | Non-decrypted | Yes | Sánchez |
| R9620 | 9/25, f. 24 | Jul | 2 | Non-decrypted | Yes | Sánchez |
| R9621 | 9/25, f. 56 | 19 Jul | 1 | Non-decrypted | Yes | Sánchez |
| R9622 | 9/25, f. 75 | 19 Jul | 1 | Non-decrypted | Yes | Sánchez |
| R9623 | 9/25, f. 133-134 | 19 Jul | 4 | Non-decrypted | Yes | Sánchez |
| R9624 | 9/25, f. 135-136 | — | 4 | Non-decrypted | No | Sánchez |
| R9625 | 9/25, f. 137-139 | Aug | 4 | Decrypted | Yes | Sánchez |
| R9626 | 9/25, f. 141-144 | — | 9 | Non-decrypted | Yes | Sánchez |
| R9627 | 9/25, f. 145-148 | — | 4 | Non-decrypted | No | Sánchez |
| R9628 | 9/25, f. 156-157 | — | 2 | Non-decrypted | Yes | Sánchez |
| R9629 | 9/25, f. 158-159 | Aug | 3 | Non-decrypted | Yes | Sánchez |
| R9630 | 9/25, f. 180 | Aug | 2 | Non-decrypted | Yes | Sánchez |
| R9631 | 9/25, f. 182-189 | Aug | 15 | Non-decrypted | Yes | Sánchez |
| R9632 | 9/25, f. 198-205 | Aug | 18 | Non-decrypted | Yes | Sánchez |
| R9633 | 9/26, f. 4-7 | — | 8 | Non-decrypted | Yes | Sánchez |
| R9634 | 9/26, f. 14-16 | Sep | 6 | Non-decrypted | Yes | **Lope Hurtado** |
| R9635 | 9/26, f. 20–22 | — | 5 | Non-decrypted | Yes | Sánchez |
| R9636 | 9/26, f. 68–71 | — | 7 | Non-decrypted | Yes | Sánchez |
| R9637 | 9/26, f. 76 | Oct | 1 | Non-decrypted | Yes | Sánchez? |
| R9638 | 9/26, f. 104–108 | 11 Oct | 8 | Decrypted | Yes | Sánchez |
| R9639 | 9/26, f. 111–115 | Oct | 10 | Non-decrypted | Yes | Sánchez |
| R9640 | 9/26, f. 139–141 | Oct | 6 | Non-decrypted | Yes | Sánchez? |
| R9641 | 9/26, f. 173–174 | Oct | 4 | Non-decrypted | Yes | Sánchez? |
| R9642 | 9/26, f. 184–188 | — | 8 | N/A | Yes | Sánchez? |
| R9643 | 9/26, f. 189–191 | Oct | 6 | Non-decrypted | Yes | Sánchez? |
| R9644 | 9/26, f. 237–243 | 1 Nov | 14 | Decrypted | Yes | **Lope Hurtado** |
| R9645 | 9/26, f. 243–244 | Nov | 4 | Non-decrypted | Yes | **Lope Hurtado** |
| R9646 | 9/26, f. 252 | — | 2 | Non-decrypted | Yes | **Lope Hurtado**? |
| R9647 | 9/26, f. 257–259 | — | 6 | Non-decrypted | Yes | Sánchez? |
| R9648 | 9/26, f. 260–265 | 9 Nov | 12 | Non-decrypted | Yes | **Lope Hurtado** |
| R9649 | 9/26, f. 266–268 | 9 Nov | 6 | Non-decrypted | Yes | **Lope Hurtado**? |
| R9650 | 9/26, f. 269–272 | — | 10 | Decrypted | Yes | **Lope Hurtado** |
| R9651 | 9/26, f. 276–279 | — | 8 | Non-decrypted | Yes | Sánchez? |
| R9652 | 9/26, f. 295–296 | Nov | 2 | Partially decrypted | Yes | **Lope Hurtado** |
| R9653 | 9/26, f. 299–300 | 20 Nov | 4 | Non-decrypted | Yes | Sánchez |
| R9654 | 9/26, f. 301–302 | 20 Nov | 4 | Non-decrypted | Yes | Sánchez |
| R9655 | 9/26, f. 303 | Nov | 2 | Non-decrypted | Yes | Sánchez |
| R9656 | 9/26, f. 334–335 | Nov | 4 | Non-decrypted | Yes | **Lope Hurtado** |
| R9657 | 9/26, f. 354–355 | — | 3 | Non-decrypted | No | Sánchez? |

Generated by `decode/meta.py` into `decode/metadata.md`. "Decipherment bound in" is DECODE's
`Inline Cleartext` flag. Nine of the 55 records name **Lope Hurtado de Mendoza** as author.

## Work in this session

- Prior-art search; Tomokiyo's article found and saved.
- DECODE metadata for R9603–R9657 pulled and tabulated; shelfmark, date and authorship errors in the
  catalogue entry corrected above.
- Nomenclature transcribed to `key_codes.tsv` and its ordering verified.
- Images fetched for the 9/26 tail (R9633–R9657), the part Tomokiyo's article does not cover.
- **The c-block numerals settled.** Tomokiyo has `cob` xviii, `cub` xix, `cad` xx … `cud` xxiv, `caf`
  xxv, and leaves the rest blank. The ordering fills the run: `cef` xxvi, `cif` xxvii, `cof` xxviii,
  `cuf` xxix, and below, `cab` xv, `ceb` xvi, `cib` xvii. `cef` and `cif` are then **confirmed in
  text** (see below); this also resolves the uncertain "[xxviii?]" in his reading of R9598 as `cof`.
  Added to `key_codes.tsv`, flagged as this project's.
- **R9653 read in part** (`read_r9653.md`), a record outside Tomokiyo's range. f. 299r is a mixed
  letter: six lines of cipher at the head, some thirty lines in clear, two lines of cipher at the
  foot. The clear middle is the news of the siege of Rhodes — five assaults to 10 October, mines and
  underwater mines, twenty thousand Turks dead by the Venetians' count and fifty thousand by a
  secretary of the Signoria's, the Sultan said to have withdrawn to the mainland, and a thousand
  infantry enough to save the island. (Rhodes capitulated a month later.) The foot cipher paragraph
  reads in part "**cartas de Francia de xxvi y xxvii del passado de …**". The head paragraph is
  defeated by ink bleed from the facing leaf at the resolution DECODE serves.

- **R9635 read in part** (`read_r9635.md`), 16 Sept 1522, Salazar 9/26 f. 20–22, also outside Tomokiyo's
  range. f. 20r is a full page of cipher in a clean hand with a *patchy* contemporary decipherment
  between the lines. Read: "das cartas de vuestra magestad", "los de esta republica", "del señor
  infante", "ducados allende de los otros xviii mil", "**mas de xv mil ducados**", "todos los … mil
  ducados luego de esto", with the glosses *obligados … fuessen restituydas sus bienes*. The subject is
  the sums owed by the Signoria under the capitulation and the restitution of goods seized from
  imperial vassals — the same business R9638 (11 Oct) carries entirely in clear. [Corrected later: the gloss is
  *sus tierras*, the towns to be restored to Venice, not goods; see "Calendared in CSP Spain 2", no. 476.]
- **`cab` = xv attested**, in "ped xig cab pol9 vud+s" = *mas de xv mil ducados*. That is a third
  predicted numeral confirmed in text (with `cef`, `cif`), and none of the seven is contradicted.
- Notation settled: `pol9` = `pol` (mi) + the letter sign for **l** = *mil* (the `l` sign reads as a `g`
  in this hand); `gɣ lal` = letters *r-e* + `lal` (publica) = *republica*; the opening nulls are padded
  with the meaningless clear words *como* / *quien*, which is what Tomokiyo's "como quierr" note under
  the nulls column means.
- `decode_tokens.py` resolves a token string against the key and brackets unknown codes by their
  alphabetical neighbours.

## The letter alphabet, and why the spelled runs are still open

Tomokiyo gives the substitution alphabet only as a hand-drawn table
(`tomokiyo/AlonsoSanchez.png`). Read off at high zoom it is about thirty signs over twenty-two
letters (a b c d e f g h i l m n o p q r s t u x y z), most letters having two or three homophones:

| a | b | c | d | e | f | g | h | i | l | m |
|---|---|---|---|---|---|---|---|---|---|---|
| n, ʒf | ᵹ | z, Ә | ∞, 3, ɸ | 4, ʒ | P | ∞(bold), L | x, m∞ | a₄ | 9 | β, ✗ |

| n | o | p | q | r | s | t | u | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|
| ᶻ, ᵺ₄ | #, ǂ | a₀, tt | 8, ϙ | Ɋ | ǂ(q-crossed), ✗ₒ, P | q, Lo | m, ʃ# | o, ʑ | ʒ | A |

Two things this settles:

- **The "q with a double bar" is the letter `s`.** It is not a separate plural marker: the plural
  ending is simply the letter s written after a code group. Tomokiyo's guess ("may well be the plural
  ending -s") is right for the wrong reason.
- **`r` is a different sign** — a q with a loop — and the two are easy to confuse in this hand.

`alpha.py` holds the map in the transcription labels used for the code groups and spells a run out.
It verifies on runs taken from R9635 f. 20r: `nx#gn` = **ahora**, `ttn#n` = **nada**.

**Why the spelled runs are nevertheless not yet read continuously.** Tomokiyo transliterates the code
groups with latin labels (`zid`, `vog`, …) drawn from a set that includes `v`, which is not one of the
twenty-two plaintext letters; so the code labels and the alphabet do not share one transliteration, and
each sign has to be matched to both by eye. At the resolution DECODE serves, distinguishing the
homophone pairs — `Ɋ` (r) from `ǂ` (s), `9` (l) from `Ɋ` (r), `∞` (d) from bold `∞` (g) — is a
judgement call per occurrence. Getting it wrong silently produces plausible-looking Spanish that is not
what the page says, so the runs are left marked rather than filled in.

The way through is the one the glosses offer: collate the patchy interlinear decipherment on R9635
f. 20r word by word against the signs beneath it, which pins each homophone in *this* scribe's hand,
and then the unglossed lines and the rest of the group follow. That is edition work against a published
key, not cryptanalysis.

## R9605 gives ground truth, and it changes two things

R9605 (9/24 f. 39-44, 7 May 1522) is the record Tomokiyo broke the cipher from, and its images show
why: the **cipher and the clerk's full contemporary decipherment sit on facing leaves**. Fetched here
and aligned at the end of the letter (`calibration_r9605.md`):

> *plegue adios* `nuf` `pac` `ɡɣβ4q4` `vog` `veg` `zn·β·aɥ` `nuf` = "plegue a Dios **no lo yerre en el
> camino**"

`vog veg` = *en el* is Tomokiyo's own way in, met here in situ. Two things follow that the key alone
could not give:

1. **Code groups are used for syllables, not only whole words.** `nuf` is *no* the adverb, and in the
   next breath the final syllable of *cami-no*. A reading that assumes one group = one word will
   mis-segment.
2. **The lookalike signs separate.** *camino* needs `β` = **m**; *ahora* (`nx#Ɋn`, R9635 f. 20r) needs
   `Ɋ` = **r**; the bold `∞` is **g**. All three are a "g"-shape at DECODE's resolution and they are
   the single largest source of error in the spelled runs.

This is the calibration route: align the whole of R9605's cipher against its decipherment - several
hundred signs of ground truth - to fix each homophone in this scribe's hand, then carry it to the
unglossed pages. That is the next session's work.

### The calibration begun, and a correction to the published key

Continuing the same passage of R9605 f. 44 against the clear *"la venida del visorey **con todas las
postas**, que despacho y escrivo"*:

- `xel def` = *del visorey*; `ded xof` = *veni*+*da* = *venida* — verbatim, and more code groups
  carrying syllables.
- **`va` = *despacho*, not "desponho".** Tomokiyo's table gives `va` = *desponho*, which is not a
  Spanish word; the clear reads *que despacho y escrivo* with `ho` = *que* and `va` in that slot. It
  also explains his puzzled "me desponho x-e-r-o-n que" in R9623. Corrected in `key_codes.tsv`.
- The spelled run for *escrivo* is seven signs for seven letters, fixing `z` = c, `ɡ` = r, `aɥ` = i,
  `m` = **v**, `#` = o with ground truth beneath them. This is the method working.
- `pog` = *mesmo*, `suf` = *hago*, in "y lo mesmo hago".

One check came out **inconclusive** and is recorded as such: the clear at "que fue a …" stands over
the group `cud`, which Tomokiyo reads "xxiv?". Had the clear read *xxv*, the c-block series would
shift by one. It does not settle it — the date is written over a correction and reads as something
like *xxv y xxvij*, two dates, so it cannot be matched to one group. `cab`, `cef` and `cif` do not
depend on it: each was confirmed in its own context, independently of where the run starts.

### The opening of R9605 read straight through, and the sign table it fixes

f. 39r is R9605's first cipher page and f. 42 the first page of the clerk's decipherment; they align
from the first word. Clear: *"Ya dixe a V. Mag. que el embaxador de Hungria fue respondido de los
desta republica con buenas palabras…"*. Cipher:

| cipher | plaintext |
|---|---|
| `cig` | **ya** (code) |
| `vu`·o·ɣ | **di**+x+e = *dixe* |
| `dom pud` `ho` `veg` | vuestra magestad que el |
| `vam` `vuc`·ɡ | **embaxa**+**do**+r = *embaxador* |
| `n·℔·∞` `ɡ·aɥ` | Hun-gria, spelled across the line break |
| `sa` | **fue** |
| `ɡ·ɣ·q·ao·#·&` `vu` `vuc` | r-e-s-p-o-n + **di** + **do** = *respondido* |
| `xig vum` `ɡ·ɣ lal` | de esta + r-e + **publica** = *desta republica* |
| `xa` `yuc`·n+s | con **buen**+a+s = *con buenas* |

Nothing there is a guess: the clerk's plaintext stands over every group on the facing leaf. It fixes,
against ground truth rather than by eye: `n`=a, `ɣ`=e, `ɡ`=r, `aɥ`=i, `o`=x, `#`=o, `q`=s, `ao`=p,
`&`=n, `m`=v, `z`=c, `β`=m, `ɋ`=s. (`q`=s here against Tomokiyo's alphabet column `q`=t — two similar
glyphs, the pair to watch next.) The table is carried in `alpha.py`, ground-truth values marked.

**Reading R9605 is not itself a new reading** — the Emperor's clerk deciphered it in 1522. Its value
is the sign table, which is what the genuinely unread pages of the 9/26 tail need; carrying it to
R9635 f. 20r and the rest is now mechanical rather than a matter of judgement.

## The edition pass: the model of the writing was wrong

The earlier failure here came from a wrong model of the page, now corrected. **Everything is written
in ordinary latin-looking cursive.** The two systems are told apart by shape-length and context:

- **three-letter latin trigrams are nomenclator codes** (`xig`, `vog`, `dom`, `pud`, `lig`, `nuc`),
  read straight off Tomokiyo's table;
- **single letters and short runs between them are the substitution alphabet**, where letterform and
  value differ: `n`=a, `y`=e, `g`=r, `o`/`✗`=x, `#`=o, `ao`=p, `m`=u/v, `z`=c, `β`=m, `9`=l, and the
  q-with-double-bar = s;
- three nulls open each paragraph, padded with the clear words *como* and *quien*.

Verified on R9605 f. 39r l. 1 against the clerk's plaintext on the facing leaf: `cig vu·o·y n dom pud
ho veg` = "Ya dixe a vuestra magestad que el", with `vu`(di)+`o`(x)+`y`(e) = *dixe*.

With that, R9635 f. 20r reads. The edition is `edition/r9635_f20r.md`; ll. 2-3 run continuously:

> `lig vog vom nuf gad lel` ao-y-g-`xig`-g `nuc` … `xa pac`+s `xig vum` g-y-`lal`
> = **"pues en esto no se puede perder nada … con los de esta republica"**

Two things in that sentence are new. **`lel` = *puede***, a code Tomokiyo never recovered, bracketed
between `lal` *publica* and `lol` *pudi* and fixed by sense. And *perder* is written p-e-r + `xig`
(*de*) + r — a code group used mid-word for a syllable, the pattern R9605 showed with *cami* +
`nuf`(*no*) = *camino*.

Coverage of the page: ll. 2-3 continuous, plus the passages at ll. 6, 7, 14, 22; l. 1 partly; about a
third in all. The remaining lines are the same work at the same zoom, cryptanalytically unremarkable,
and are left untranscribed rather than filled in by inference.

## What is left

The other 27 records. Most of them have a contemporary decipherment bound in — though R9635 shows the
glossing can be patchy — so the work there is transcription and edition, not cryptanalysis: the cipher is Tomokiyo's, and this folder's key file is
enough to check any passage. The Lope Hurtado de Mendoza letters are **not** in Sánchez's cipher — see below.

## Lope Hurtado de Mendoza writes in a third cipher

R9648 (9/26 f. 260–265, 9 Nov 1522) is Lope Hurtado to Charles V, and mixes clear and cipher inline
within the sentence, in the same general style. But his code groups take finals that Sánchez's key
does not have. Sánchez's third position is strictly C3 ∈ `b c d f g h l m n`; Lope Hurtado's leaf
gives `tep`, `tap`, and groups ending in `z`. Juan Manuel's Rome cipher, by contrast, does use
`p r s t z` as finals (`jap` papa, `jir`, `jus`, `boz`, `qat`).

So Lope Hurtado's key is a third member of the same family, not Sánchez's. Whether it is Juan
Manuel's own is not settled here: none of the groups legible on f. 260v (`ton`, `tep`, `tap`, `xul`,
`xild`, `zar`, `xurzun`) has a value in Tomokiyo's Juan Manuel table either, but that table is itself
only a partial recovery, so absence does not decide it. The nine Lope Hurtado records deserve
their own target.

f. 260r opens in clear: "La carta de V. M[agestad] recebi de xxvj de octubre; don Juan era ya ydo
quando yo llegue aqui; yo yua para el duque a Mariño donde estaua, para hazer con el lo que V. M. me
embio a mandar que hiziese con don Juan si aqui estouiera; y el duque vino a su S[eñoria] con las
cartas de V. M., y bolui con el, que le tope en el camino. Parecele que yo deuia residir aqui
continuamente para seruir mejor a V. M. …" — the same letters of 26 October that R9653's foot cipher
paragraph reports arriving at Venice.

## Calendared in CSP Spain 2 (Bergenroth 1866)

Checked 2026-09-21. Text from british-history.ac.uk, *Calendar of State Papers, Spain*, vol. 2 (1509-1525),
pages pp380-386 to pp510-519, fetched and grepped for "Alonso Sanchez" and "Salazar. A. 23-26". Bergenroth's
source line (date, "M. Re. Ac. d. Hist. Salazar. A. n. ff.") sits before each entry number. His "A. 24-26" =
RAH signatura 9/24-9/26. Matches by volume, folio and date:

| DECODE | Salazar ff. | CSP no. (page) | CSP date, ref | note |
|---|---|---|---|---|
| R9613 | 9/24 f. 203-206 | 429 (p. 435) | 18 June 1522, A.24 ff. 203-206 | exact |
| R9616/R9617 | 9/24 f. 224-228 / 241-245 | 439 (p. 443) | 26 and 30 June, A.24 f. 229; cipher copy ff. 241-250 | letter to Gattinara |
| R9619 | 9/25 f. 16-17 | 444? (p. 449) | 10 July, A.25 ff. 20-22 | date matches, folio near |
| R9621/R9622 | 9/25 f. 56 / 75 | 447? (p. 451) | 19 July, A.25 ff. 58-60 | date matches, folio near |
| R9627 | 9/25 f. 145-148 | 462 (p. 467) | 7 Aug, A.25 ff. 145-148 | exact |
| R9631 | 9/25 f. 182-189 | 470 (p. 473) | 27 Aug, A.25 ff. 182-190 | exact; the long Pace-reception despatch, 15 pp |
| R9632 | 9/25 f. 198-205 | 473 (p. 479) | 31 Aug, A.25 ff. 202-206 | overlap |
| **R9635** | 9/26 f. 20-22 | **476 (p. 482)** | 16 Sept, A.26 ff. 20-22 | exact |
| R9636 | 9/26 f. 68-71 | 482 (p. 484) | 3 Oct, A.26 ff. 68-72 | exact |
| R9638 | 9/26 f. 104-108 | 487 (p. 491) | 11 Oct, A.26 ff. 107-109 | overlap, same date |
| R9639 | 9/26 f. 111-115 | 488 (p. 491); 489 is its cipher duplicate (A.26 [f.] 116) | 15 Oct, A.26 ff. 111-121 | exact |
| R9643 | 9/26 f. 189-191 | 491 (p. 497) | 23 Oct, A.26 ff. 189-192 | exact |
| R9642 | 9/26 f. 184-188 | 495? | 28 Oct, A.26 f. 187 | the heading is 494's (Lannoy abstract, f. 187); probable |
| R9651 | 9/26 f. 276-279 | 500 (p. 502) | 8 and 13 Nov, A.26 ff. 276-280 | exact |

Other 1522 Sánchez entries outside this folder's records: 367, 380, 382, 389 (A.21-22), 396-397 (A.23, March),
450 and 464 (Pascual de Gayangos papers, not Salazar), 436 (C. 71), 471 (abstract), 515 (Adorno and Sánchez,
28 Dec, A.26 f. 413). **Not calendared:** the whole May-June 9/24 run R9603-R9612 and R9614-R9615, R9618,
R9620, R9623-R9626, R9628-R9630, R9633, R9637, R9640-R9641, R9647, and **R9653-R9655 (20 Nov)**. The Lope
Hurtado records match his own entries (475 = R9634, A.26 ff. 14-18; 497 = R9644, ff. 237-241).

Every Sánchez entry says "Autograph in cipher. Contemporary deciphering." So for these fourteen the content
has been in print in English since 1866, abstracted from the court decipherments. They are abstracts, not
transcriptions: no Spanish text and no code values.

**No. 476 against R9635.** Bergenroth: Sánchez asked the Venetians to pay the 20,000 ducats due under the
truce of 1 Sept 1521 "together with the 18,000 ducats left unpaid last year"; they asked that their towns be
delivered to them first; Richard Pace gave him the enclosed memoir and asks for letters to the Pope and to
Don Juan; news from Constantinople. This **confirms** `cob pol9` = xviii mil ("ducados allende de los otros
xviii mil") and the Pace paragraph of f. 21. It **corrects the gloss's subject**: *fuessen restituydas sus
tierras* (f. 21) is the Venetians' condition that their towns be restored, not goods of imperial vassals as
suggested on f. 20r above. It **fills** the gist of the unread lines (the 20,000-ducat instalment, the
Constantinople news) but does not supply the words, and "mas de xv mil ducados" is not in the abstract.
The new-reading claim for R9635 is therefore reduced to the Spanish text and the code values, not the content.

Closed items (moved out of Remaining gaps):
- R9635 f. 22r tear across ll. 9-11 - closed 23 Oct 2026 (r2i): filled from the cipher of f. 20r ll. 11-14, read sign by sign


## Maintainer decisions, 20 Dec 2026

Delegated by Daniel Bourdeau to the coordinating session; no one was contacted.

- **R9614 is counted once with R9613**, as R9642 is with R9641: it is the second cipher copy of the letter of 18 June
  whose decipherment of the time (R9613, ff. 206r-207v) is read. Two copies of one letter do not count twice. The cipher
  reading of R9614 (`dudout/R9614_reading.txt`) stays as a check of the key and the transcription. fraction_read
  0.728 -> 0.746 (5,206 of 6,978 cipher words), a change in counting, not a new reading.
- The look-alike-sign words of the five sign-transcribed letters are left for a person's blind sign check (owner rule of
  #917). The checker has no blocker type for "needs a person's check", so that gap stays `not-attempted`.
- **R9655 is counted once with R9651's postscript of 13 Nov** (two copies of one text, as R9614 with R9613). R9651's 8 November letter is not read and is not counted. (Later, 20 Dec 2026.)
- **R9651's copy checks R9655, it does not promote its words.** Where R9651 writes a word in clear (*Sessa*, *en especial*) or with other signs, the R9655 word keeps the class its own signs give (probable for a look-alike); the clear copy was used only to settle doubts and to enter `tac`. Conservative choice; a person may decide otherwise.
- **`tac` = *escrive* entered in `key_codes.tsv`** (tag dec2026): the clear words of the other copy of the same sentence, the alphabetical slot, and two further sentences it builds (R9653, R9655 l. 7). Not covered by the R9632 held-out test.
- **Open groups in R9655 stay holes**: `tab` España?, `yob` Bolonia?, `zub` Adorno?, `lud` presente? (slot against), `nag` (no proposal). Sense and slot only (grade I).
- **R9613's text entry covers R9614** (`outcome.texts[].doc` = R9613 + R9614), so the profile's documents and texts agree with the decision above; R9614's own transcription and reading stay in `dudout/` and are not shown as a separate text on the page.
- **The look-alike gaps and the 38 unworked records keep the blocker `not-attempted`**, as decided above; so `_check_writeup.py sanchez1522` still reports "read in part is justified" as missing (it did before this session's work). Clearing it needs the 38 records worked or a person's sign check, not a relabelled blocker.
- **Claims review of the page applied (20 Dec 2026, later)**: the run R9593-R9657 counted from these notes holds 55 Sánchez records and 10 by Lope Hurtado (R9657 included; the "52" of the r2i fetch and "nine" were stale); 39 unworked records, not 38 (the list always had 39, R9651 counting for its 8 November letter); the 27 dec2026 values are 26 from R9613's decipherment plus `mif` from sense and slot; R9651's postscript is clear only to "el qual me escrive" (`R9655_vs_R9651.md` row 01), `dec2026/README.md` section 6 corrected; R9655's dittography is printed as written ("por el Papa, por el Papa Leon") rather than bracketed, since square brackets mean supplied; in R9653 `tac` is marked `[?escrive]` (not covered by the held-out test, three of five R9607 places do not build), and R9653 stays decoded, not read; minimumnz credited "key corrected" for `pem` (his own note, `../sanchez1523/august_key_check.md`), Tomokiyo "prior solution" for R9621, printed entire in 2025.
- **R9643 (23 Oct, CSP 491) is the duplicate of R9640 (22 Oct)** and is counted once with it, by R9640's figure (712/1,200); R9643's own reading (703/1,186 = 59.3% sure) is under 60%, so it is decoded, not read, and would not be counted in any case. The two copies were not collated to promote words (as R9651 with R9655). R9640 itself is at 59.3%, under the 60% line given for new documents; it was counted before this pass and is left counted (a lower overall figure), for the maintainer to decide.
- **R9637 is counted nowhere**: it is a second copy of R9636 f. 70v.09-23 (postscript of 3 Oct), which is counted with R9636.
- **Part B transcriptions (R9643, R9636, R9639, R9638, R9633, R9651's 8 Nov letter) were made by AI sub-agents** from the main checkout's `img/` (fetched 23 Oct 2026), blind to the key, not frozen; decoded by `dec2026/decode_signs2.py`, which adds the new labels at the value of the reference sign they vary (cf = 3f a, iT/T = ⊥ r, z3 = Z, Qc = Q, Pcap = P) and leaves p, p=, b=, b-, bt, y=, Ko unvalued; a b-initial group not in the key is tried as v (marked °, probable). Readings by AI sub-agents under the strict markup; counts rechecked with lone punctuation dropped.
- **R9655's count corrected**: `count_reading.py` counted 11 lone punctuation marks of `R9655_reading.txt` as sure words; R9655 is 91 of 146 cipher words sure (62.3%), not 102/157 (65.0%).
- **New sign labels for R9655** (`e9` c, `E` e, `xm` m, `3f` a; all in Tomokiyo's table and `alpha.py` or `R9653_cipher.txt`) are declared look-alikes, so words written with them count probable. `dec2026/decode_signs.py` is `decode_lot3.py`'s table plus these four.
- **Second claims review applied (20 Dec 2026, later)**: R9651's letter of 8 November, "not read" in the R9655 decision above, was since deciphered in part (685/1,099, Part B) and is counted; its postscript stays counted once, with R9655. Lope Hurtado's records are ten, not nine. `cab` = xv is attested (R9635), not only predicted. R9635's gloss is *sus tierras* (the towns), not *sus bienes*; the R9638 sequestrations (clear letter ff. 105r-v) are another matter (`edition/r9635_f20r.md` corrected). R9643's 28 October is a postscript ("Somos a xxviij del dicho", 191r.19), not a sealing date. R9593: `ni` = *mucho* also occurs among the dec2026 values; kept probable. The page's "labelling habit of the transcribers" sentence was cut (not tested). R9643 and R9633 take the same DECODE queue state (decoded, not read).

## Remaining gaps

Counts of probable words in the items below are from the old sign table where an item does not say otherwise. With the table adopted on 24 Dec 2026 (`dudout/TABLE-ADOPTED-2412.md`, `ELEVEN-LETTERS-2412.md`, `THREE-LETTERS-2412.md`) 84.4 to 92.7 % of the words of each counted letter are sure; what is left is code groups without a value, words touched by a doubtful sign, and codes that stand for several words. No person has checked the signs.

- R9647 258r.17 and 258v.23–24 - blocker: open-codes. Check the ending after lot and the words before the proposed *no moria* at full resolution. See [the calendar comparison](r9610/titles.md).

- R9614 f. 210r.12, R9607 ff. 66r.1, 25 and 66v.18, R9610 133v.11 and R9647 258r.29 - blocker: open-codes. See [six exceptions to the court-copy trial](r9610/court.md). In particular check fud before pod against *en gran manera*.

- R9607 f. 67r.28, ci fug before the distance - blocker: open-codes. The [court-copy comparison](r9610/numbers.md) supports ci = doze in R9614 and R9610, and [Sanuto supports tres millas](r9610/enclosure.md) here. The preceding ci remains open.

- R9610 f. 133v.1, 4, 27 and R9614 f. 210r.22, [the two sons](r9610/README.md) - blocker: open-codes. Check x versus xa on P2 and cu against other dated letters. The court copy omits the date.
- R9653 f. 299v, [November trial](r9610/genoa.md) - blocker: open-codes. Check xug, zi, nu and bravsa against the deciphered paragraph catalogued at A-26 f. 306 (RAH no. 3385). The second paragraph still has qef, a stain and disputed signs on lines 8–10.
- R9653 second copy (f. 300v) and R9654 (ff. 301-302, same date) - blocker: needs-physical-access; f. 300v only as faint bleed-through, R9654 not imaged on DECODE (rechecked 23 Oct 2026); 20 Dec 2026: both R9653 images rechecked at full size, f. 300v only mirrored bleed-through, R9654 still no files
- R9635 three uncertain words of the decipherment ([?devia], written *dema*, l. 12; [?Menorami]; [?Lucerna]) - blocker: illegible; regraded 20 Dec 2026 on a 1:1 crop of the full-size image, where *bastar* and *tenido* read; the name and the place are not identified
- R9613 and R9641: three and two uncertain words of their decipherments ([?nescia], [?nemora], [?sus pagos]; [?conversacion], [?vera]) - blocker: illegible; fast cursive at DECODE's resolution
- R9593 (5 March 1522) f. 27r ll. 26-33, f. 27v ll. 11-13 and about twenty open code groups (xe, vub, lud (probable presente), la, lif, ni, fu, sag, nif, ram, tag, zom, fag, pil, dug, nad, mug, tem, nog, ca, ce) - blocker: no-key-material; read sign by sign 23 Oct 2026 (r2o), groups absent from the published key and mostly met once, no decipherment bound or imaged, not in CSP Spain 2; 20 Dec 2026: la = platica (from R9613) does not fit its two places here; ni = mucho (dec2026, also R9621) is the provisional value the reading already gives at f. 27r l. 14 (*dolia [?mucho]*), kept probable; no other open group is among the dec2026 values
- the other Sánchez records of 9/23-9/26, 18 records (some duplicates: R9624/R9626/R9627, R9629 = R9628; R9625 mostly clear): R9595, R9596, R9597, R9598, R9599, R9600, R9601, R9602, R9606, R9615, R9619, R9622, R9624, R9625, R9626, R9627, R9629, R9632 - blocker: not-attempted; all triaged on 20 Dec 2026 (`dec2026/TRIAGE_40.md`: every one in Sánchez's cipher, none with a decipherment of the time on its images); none has an image at hand: DECODE served the full-size images without a login on 20 Dec 2026 and a few hours later returned only its 17,947-byte forbidden placeholder to a script (record pages still served), so each needs a fresh DECODE login or a browser session; no outside blocker otherwise; each readable sign by sign with the key; R9594 = CSP 396 (decipherment in the Gayangos papers), R9632 has a water-damaged decipherment at Salazar A-25 ff. 206-208 (`../sanchez1523/august_key_check.md`), neither imaged. Worked on 20 Dec 2026 and off this list: R9621, R9637, R9655, and (later, from the main checkout's `img/`) R9643, R9636, R9639, R9638, R9633 and R9651's 8 November letter; R9657 is Lope Hurtado's.
- R9655 (= R9651 postscript of 13 Nov): open code groups `lud` (del <lud>), `tab` (en <tab>), `yob` (<yob> por governador), `nag` (me enbio a <nag> la carta), `zub` (De Geronimo <zub>) - blocker: open-codes; values by sense and slot only (España?, Bolonia?, Adorno?; `lud`'s slot after *principal* argues against *presente*); no decipherment of either copy imaged
- R9655 303r.08-09 `g g n t4` before `yob`, 303r.10 `U o g Yo` after *anque*, 303r.12 `l 3` after *espero*, and *segun <de>* (303r.09) - blocker: open-codes; the copy in R9651 differs on one letter in two of them (`R9655_vs_R9651.md`); the sense does not settle them
- R9655: 44 spelled words settled by sense between look-alike signs ({w}, {w†}) - blocker: not-attempted (needs a person's blind sign check, maintainer decision of 20 Dec 2026 as for the five letters below); about twenty are written with other signs in R9651's copy, which agrees
- R9608: 29 words on code groups without a value (mad, ve, pug, cu, nad, da, fac, ruc, lad, dud, nog, sec, sud, zan, pim, zim, rub, him, muc, pab, pul, nof, tem, pob, cub, sob) - blocker: open-codes; met once or twice, no decipherment imaged
- R9608: 209 probable or corrected words, most of them on look-alike signs - blocker: not-attempted (needs a person's sign check, or a decision on the form-by-form table in `dudout/R9608_notes.md`)
- R9603, R9604, R9609, R9611: 110 words on code groups without a value (fec, dud, cag, sob, led, zap, yum, sud, vuf, vef ...; every place is marked `<...>` in `dudout/R96*_reading.txt`) - blocker: open-codes; no decipherment imaged; six other values look wrong by the sense (`dudout/LOT-2412_notes.md`)
- R9603, R9604, R9609, R9611: 938 probable or corrected words, most of them on look-alike signs - blocker: not-attempted (needs a person's sign check, or a decision on the form-by-form table in `dudout/R9608_notes.md` and `dudout/LOT-2412_notes.md`)
- R9612, R9618, R9620, R9623: 89 words on code groups without a value (marked `<...>` in `dudout/R96*_reading.txt`) - blocker: open-codes; no decipherment imaged; proposals in `dudout/LOT2-2412_notes.md`
- R9612, R9618, R9620, R9623: 609 probable, corrected or partly illegible words, most of them on look-alike signs - blocker: not-attempted (needs a person's sign check, or a decision on the form-by-form table)
- R9628, R9630: 38 words on code groups without a value - blocker: open-codes; no decipherment imaged
- R9628, R9630: 268 probable, corrected or partly lost words - blocker: not-attempted (needs a person's sign check, or a decision on the form-by-form table; for R9628 also a collation with R9629, the same letter, no image at hand)
- R9594, R9631: 156 words on code groups without a value - blocker: open-codes; no decipherment imaged (one of R9594 is recorded in the Gayangos papers)
- R9594, R9631: 1,483 probable, corrected or partly lost words - blocker: not-attempted (needs a person's sign check, or a decision on the form-by-form table)
- R9616 (= R9617), read in part: 103 words on code groups without a value - blocker: open-codes; no decipherment imaged
- R9616: 217 words not sure with the adopted table, the 103 above included - blocker: not-attempted (needs a person's sign check); the whole-letter measure of the repository key was not run, the test allowing one measure only
- R9607, R9610, R9614, R9640, R9647: code groups absent from the key (about 120 groups at 235 places, an upper bound: some are spelled fragments) - blocker: open-codes; 46 places filled on 20 Dec 2026 from R9613's decipherment (`dec2026/README.md`), 24 left where those values do not build the sentence; the rest met once or twice with no decipherment (lif, dud, lud, dug, him, nof, vug, sod, seb ...; tac = escrive filled R9607 65v.23 and 66v.06 later on 20 Dec 2026, three tac places left)
- R9607, R9610, R9614, R9640, R9647 and the Part B records (R9643, R9636, R9639, R9638, R9633, R9651 8 Nov): spelled words settled by sense between look-alike signs ({w}) or reading after one sign is relabelled ({w†}) - blocker: not-attempted (needs a person; the checker has no blocker type for that, maintainer decision of 20 Dec 2026); they count as holes until a person checks the signs blind on the DECODE images (owner rule of #917: an AI's choice between look-alike shapes counts as probable). The full-size images are now served without a login, so the check is workable but needs a person; R9614's words are also given by R9613's decipherment (same letter). Earlier: the R9614 sign plates of 25 Nov 2026 (PR #1204) settle the y/l and figure-eight labels, 69 + 12 of their places seen by the AI agent alone; R9640 ff. 140r-141r have no second pass; 15 R9640 dagger words (z/d, xo/x, 3/c) are a question of the table; Part B (20 Dec 2026): AI transcriptions with systematic relabel classes (9 as y, q as l, t4 as a, cf as e, oo as g, 3 as c, Z as d, g# as v, p= as o, b= as x; see Transcription doubts), each settled by a person's look at a few places of the class on the images
- R9643, R9636, R9639, R9638, R9633, R9651 (8 Nov): code groups absent from the key (sod, sob, him, lud, nag, seb, vug, luf, fag, nab, xe, fec, tab, pul, ved, yec, gog, nol, zub ...) and the unvalued labels p, p=, b=, b-, bt, y=, Ko - blocker: open-codes; met once to a few times, no decipherment imaged on these records (the CSP Spain 2 abstracts 482, 487, 488, 491, 500 give the gist only); proposals by sense and slot are in each record's `_en.md` notes, none entered; their places are holes
- R9633 (ff. 4r-7v, 89.9 % sure, read in part): the date - blocker: no-key-material; settled as far as the sources go: 5 September 1522 (closing day). The clear postscripts give 'a iiij del dicho' and 'cerrada a v del dicho', without the month; the printed inventory of the Salazar y Castro collection, entry 3264 (A-26, ff. 4-8), gives "1522.09.05. Venecia" without saying where the date comes from (Mikael Hammarlind, issue #4563; the inventory's PDF refused our request, so the entry was not seen here). The day agrees with the postscript, and the content had already suggested early September. Not in CSP Spain 2. Entry 3265 of the inventory is another letter (Ferdinand of Austria, 7 September 1522)
- R9643 and R9640 (both 90.0 %), one letter in two copies - blocker: not-attempted; the readings were not collated word by word, only aligned by sign (`dudout/THREE-LETTERS-2412.md`) (maintainer decision, as R9651 with R9655); a collation by a person could settle look-alike words of one copy by the other's signs
- Lope Hurtado records R9634, R9644-R9646, R9648-R9650, R9652, R9656, and R9657 - blocker: no-key-material (for this target); a third cipher, not Sánchez's; R9634-R9656 are worked in their own target, `targets/lopehurtado` (key rebuilt from a contemporary decipherment, with its own gaps), and are not this target's documents; R9657 (Lope Hurtado by Dudout's lot-2 triage) is not yet in that target's list

## Escalation
- [x] siblings: R9603-R9657 metadata tabulated; R9605 facing decipherment aligned; R9648 examined
- [x] clear-pages: R9605 clerk's decipherment aligned as ground truth; R9635 interlinear glosses used
- [x] known-keys: Tomokiyo 2025 Sánchez key; Juan Manuel key compared for the Lope Hurtado leaves
- [x] print: done 2026-09-21 — Bergenroth CSP Spain vol. 2 (1866) grepped by Salazar folio; 14 of the DECODE records here are calendared as "Autograph in cipher. Contemporary deciphering" (English abstracts made from the bound decipherments). R9635 = no. 476 confirms the reading; the May 9/24 run and R9653 are not calendared. See "Calendared in CSP Spain 2" below
- [x] key-rebuild: c-block numerals by alphabetical bracket (cab, cef, cif confirmed), lel = puede, va = despacho; sign table from R9605
- [x] retry: 23 Oct 2026 (b23) — every DECODE image reopened (R9635's f. 22r decipherment found, R9653's f. 299v cipher found); R9653 re-read sign by sign and regraded (still decoded, not read); R9635 read
- [x] print: redone 23 Oct 2026 (r2o) - CSP Spain 2 entry by entry (nos. 380-515): R9593 not calendared, R9594 = no. 396 (decipherment in the Gayangos papers, cipher called not extant)
- [x] key-rebuild: 23 Oct 2026 (r2o) - gim = suyos and fef = toda adopted on every occurrence; ril = lansquenetes? flagged
- [x] retry: 23 Oct 2026 (r2o) - R9593 read sign by sign on line crops at 2-3.5x (decoded, not read, 0.614)
- [x] retry: 23 Oct 2026 (r2i) - R9635 tear read in the cipher of f. 20r; all 52 Sánchez records of R9593-R9657 fetched and every image opened; decipherments of R9613 (ff. 206-207) and R9641 (ff. 187-188, under R9642) found and read
- [x] key-rebuild: 20 Dec 2026 - R9614 aligned with R9613's decipherment, 27 values entered with an alphabetical-slot check (dec2026/README.md); not covered by the held-out test
- [x] retry: 20 Dec 2026 - the dec2026 values tried on every code-group hole of R9593, R9607, R9610, R9640, R9647 and R9653 (46 places filled); R9635's uncertain words regraded on the full-size image
- [x] clear-pages: 20 Dec 2026 - R9621's decipherment found under its cipher (f. 56r) and read; R9606's first image has a clear page on the left (f. 43v), probably the end of R9605's decipherment (ff. 42-43), not read here
- [x] siblings: 20 Dec 2026 - DECODE images rechecked for every unread record (R9606, R9637, R9655 imaged; R9654 not); Lope Hurtado records referred to targets/lopehurtado
- [x] siblings: 20 Dec 2026 (later) - R9655 matched to R9651's postscript of 13 Nov (two copies of one text), compared line by line (`R9655_vs_R9651.md`)
- [x] clear-pages: 20 Dec 2026 (later) - R9651's clear opening of the postscript ("el qual me escrive", "en especial") aligned with R9655's cipher: `tac` = escrive
- [x] print: 20 Dec 2026 (later) - CSP Spain 2 no. 500 (R9651) checked against R9655: another nuncio, formerly in Spain under Pope Leo
- [x] retry: 20 Dec 2026 (later) - DECODE filesrv re-tried for the triaged records (R9599, R9611, R9622, R9655): forbidden placeholder; images at hand listed under Remaining gaps
- [x] retry: 20 Dec 2026 (Part B) - the six records with images at hand (R9643, R9636, R9639, R9638, R9633, R9651's 8 Nov letter) transcribed sign by sign, decoded and read; DECODE not retried in this pass (the placeholder of earlier the same day)
- [x] siblings: 20 Dec 2026 (Part B) - R9643 = duplicate of R9640; R9637 = copy of R9636's postscript of 3 Oct (70v.09-23); CSP 489 (A.26 f. 116) is R9639's cipher duplicate, not imaged
- [x] print: 20 Dec 2026 (Part B) - CSP Spain 2 nos. 482, 487, 488, 491 and 500 (british-history.ac.uk) read against R9636, R9638, R9639, R9643 and R9651 as a check of sense only; R9633 is not calendared

## R9607 read in part, and the key measured on a held-out passage, 12 Nov 2026 (Brice Dudout)

DECODE lot 1 (R9594, R9607, R9616, R9617, R9626, R9631, R9632, R9633, R9636, R9639, R9651; 55 images) was triaged
(`dudout/TRIAGE_lot1.md`): R9616/R9617 are one letter in two copies, R9626 has its copy in R9627, DECODE serves R9632's
P2 twice (one opening missing), R9636 and R9651 are mixed with full clear passages, R9594 (= CSP 396) has a surviving
contemporary decipherment; only R9607 and R9633 are uncalendared. Before any decoding, a PREREG was frozen by SHA-256
with one measure on a held-out passage, R9632 f. 200r ll. 7-25 (386 tokens transcribed blind, R9632 used for no key
adjustment): this folder's key, unchanged, scores 593 decoded characters at -2.471 per character (4-gram, Don Quijote)
against 400 controls (permuted keys and token shuffles) with mean -3.106 and best -2.766, z = 5.68: PASS on the pre-set
thresholds (`dudout/protocol/`). R9607 (14 May 1522, 9/24 ff. 65r-67v, 146 cipher lines, no decipherment imaged) was then
transcribed blind by sign shape, frozen, decoded with the key unchanged and read by sense: 1,121 sure, 116 probable,
2 restored, 316 unresolved of 1,555 words = 79.5 %, read in part (`dudout/R9607_reading.md`, `_text_es.md`, `_en.md`):
Venice arming galleys after the French defeat, French soldiers from Milan at Padua, Cremona, Lautrec and Prospero
Colonna, Sánchez's demand that the Signoria declare itself released from its French capitulation, the Turk's fleet
reported from Corfu, the Hungarian ambassador's departure. Tomokiyo's printed opening line agrees. Most unresolved words
are spelled runs mis-transcribed on look-alike signs; 63 code groups absent from the key are listed there, none added.
For the gap list: R9607 moves from not-attempted to read in part; the other ten lot-1 records are triaged, not read.

## Lot 2 triaged, R9610 read in part, R9607 re-checked, 12 Nov 2026 (Brice Dudout)

DECODE lot 2 (17 records, 43 images) was triaged (`dudout/TRIAGE_lot2.md`): every Sánchez letter in it is uncalendared
and carries no imaged decipherment, except R9624, marked "triplicada", a third copy of the 7 Aug letter (R9626/R9627,
CSP 462); R9628 is a copy of R9629; R9612 is mixed with long clear passages; R9623 is dated in clear 7 [?] Aug (not
19 July) and calls itself a triplicate, and its last paragraph, given by Tomokiyo as decrypted, is in clear in the
letter; R9657 is not Sánchez but Lope Hurtado de Mendoza, in another cipher. R9606, R9637 and R9655 have no image
online. A second PREREG (`dudout/protocol/PREREG_lot2.md`) was frozen before decoding: key unchanged, nothing added, so
no new measure. R9610 (2 June 1522, 9/24 ff. 132r-134r, 130 cipher lines) was transcribed blind, frozen, decoded with
the key unchanged and read by sense: 691 sure, 211 probable, 2 restored, 233 unresolved of 1,137 words, read in part
(`dudout/R9610_reading.md`, `_text_es.md`, `_en.md`). By the README rule only the 691 sure words are read on the signs
(a probable word is a look-alike sign settled by sense): **60.8 %**; the contributor's sure + probable is 79.3 %. 96 of
the unresolved words read only after correcting a sign label after decoding and are counted as holes. Content: 24,000
ducats sent by the Viceroy of Naples for Prospero Colonna through Venetian lands with an escort from Verona,
safe-conducts for the Viceroy, the King of France's letters from Lyon (he blames Lautrec and sends the Admiral), Lautrec
leaving for France, Cremona, the Turk's ambassador as a spy and the Turk arming a hundred sails, the Turks before Knin.
R9607's unresolved runs were re-checked by a rule frozen in that PREREG: 5 words accepted as probable, so sure words
stay 1,121 (**72.1 %**); the contributor's figure goes 79.5 % -> 79.9 % (`dudout/R9607_recheck.md`). Proposed codes,
none added: dud = vino, sod = govierno, lud = presente, cid = xxii. For the gap list: R9610 moves from not-attempted to
read in part.

## Lot 3 and the second pass, 12 Nov 2026 (Brice Dudout, second commit of PR #479)

Three more letters were transcribed blind and frozen before any was decoded (`dudout/protocol/SHA256SUMS`): R9614
(18 June 1522, ff. 208r-210v), R9640 (22 Oct, ff. 139r-141r) and R9647 (7 Nov by its clear date, ff. 257r-258v). Then
`dudout/protocol/PREREG_lot3.md` was frozen (by the contributor's record): **one measure of the four proposed code
values** (dud = vino, sod = govierno, lud = presente, cid = xxii) on a fresh held-out portion, R9647 f. 257r (654
tokens, 1,185 characters), 600 controls, adopted only if the gain over the key beats at least 190 of 200 random value
sets. **Result: FAIL.** Only `dud` occurs (twice) and its gain beats 75 of 200; nothing is added to the key, and the sign
label rules (q/g to l and others) were not adopted either. The key itself passes on this passage again (S -2.3308 per
character, controls mean -2.9295, best -2.6051, z 6.18). A second, independent blind transcription of R9610 (by the
contributor's record, an agent that had seen neither the first transcription nor the reading) was used by a rule frozen
in that PREREG: a dagger word is confirmed if the sense-chosen word can be spelled by whole tokens of the second
transcription on the lines around it, key unchanged; 33 of 96 confirmed, control on a shifted window 3 of 94 (3.2 %).
The confirmed words are counted probable, not sure. The three new letters, read by sense with the key unchanged (sure
words only, the README rule; the contributor's sure + probable in brackets): R9614 785 of 1,258 = **62.4 %** (77.3 %),
R9640 702 of 1,203 = **58.4 %** (71.5 %), R9647 653 of 1,072 = **60.9 %** (75.6 %); R9610 after the second pass stays
60.8 % sure (contributor's 82.2 %). All four letters are read in part. R9614 is a second copy ("treslado", sent by
Genoa) of R9613, which this target already holds from its contemporary decipherment; aligned word by word with that
decipherment, 674 of 785 sure words (85.9 %, 88.4 % with near spellings) agree: a check of the transcription and the key
on a text whose plaintext is known, by the contributor's record not used to settle any word. R9640 (England's detention
of Venetian goods, the French ambassador's threats, Geronimo Adorno's plan, Rhodes) and R9647 (the Signoria's answer to
Sánchez and the English ambassador, no obligation left to France) are new text; their English files are summaries, not
translations.

### Integration check (12 Nov 2026)

Reproduced: `dudout/protocol/measure.py` on the frozen held-out file and `key_codes.tsv` gives 593 characters, S -2.4714,
controls mean -3.1056, sd 0.1116, max -2.7660, z 5.68, PASS (run with a Gutenberg Don Quijote text fetched for the check, not
the contributor's file, whose hash 27f5064a... I could not match; the figures agree to four decimals). The four frozen
SHA-256 values match the files, and `key_codes.tsv` and `alpha.py` still hash to the values the PREREG quotes, so the key
was unchanged. R9607 per-page counts in `dudout/R9607_reading.md` sum to 117 probable and 315 unresolved (total row 116 and
316); my own tokenization of the reading lines gives about 1,267 sure, 167 probable, 2 restored, 317 unresolved (fragments
counted apart), the same band. Corrections: strict share 72.1 % (sure only) as the headline, 79.5 % labelled the
contributor's; the order of events is by the contributor's record. Not checked: the blind transcription of R9607 and of
the held-out passage against the DECODE images (login). R9607 is read in part and the other ten lot-1 records are triaged,
not read; no other Sánchez record is attempted by this PR.

### Integration check of the second commit (12 Nov 2026, round 4)

Reproduced: the 13 SHA-256 values of `dudout/protocol/SHA256SUMS` match; `decode_lot2.py` and `decode_lot3.py` give the
committed decodes of R9610, R9614, R9640 and R9647 byte for byte, and my own decoder from the same table gives R9610's
127 lines identically; `count_reading.py` gives 691/211/96/2/137 (R9610 first pass), 935 S+P after the second pass,
785/187/131/0/155, 702/158/104/0/239, 653/157/119/0/143; `pass2_check.py` gives 33 of 96 confirmed, control 3/94;
`recheck_r9607.py` gives the same 625 runs; `cmp9613.py` gives 674 of 785 sure words equal (85.9 %); `measure_lot3.py`
on `R9647_signs.txt` f. 257r with a Gutenberg Don Quijote text gives the stated FAIL (G +0.00041, beats 75/200) and key
S -2.3308, z 6.18. Corrections: the strict share (sure words only) is the figure of record for every letter (R9607 72.1 %,
R9610 60.8 %, R9614 62.4 %, R9640 58.4 %, R9647 60.9 %); the contributor's figures are labelled as his; the FAILED lot-3
measure is stated as failed; the profile of the PR carried no `texts` entries for R9614, R9640 and R9647 and no steps for
the second commit, added. Not checked: every transcription against the DECODE images (the application page is a login
shell); the second transcription's independence and the order of events rest on the contributor's record.

## R9614 sign plates and R9640 second reading, 3 Dec 2026 (Brice Dudout, PR #1204; maintainer review round 5)

PR #1204 resends the two R9614 sign plates of PR #989 (closed 1 Dec with three points open) with all three answered, and
adds an independent second transcription of R9640 ff. 139r-139v by Fable (Anthropic API). Details in
`dudout/PROPOSAL-2511.md`, `dudout/RECOMPTE-2511.md`, `dudout/RECOMPTE-2511b.md` and `dudout/README.md`.

- **R9614.** Plate 2511 splits the y-sign (small g-like sign, new label `gp` = y, the y of the `(r|y)` pair already in the
  table) from the looped g, and the stem sign of *ellos* (l) from the q of *escritura*; plate 2511b reads the closed
  figure-eight as `OO` = g. Controls 3/3 on each plate. Words resting only on places the AI agent looked at alone (69 of
  78, 12 of 22) are braced as probable (rule #917). **789 of 1,254 = 62.9 % sure** (was 785 of 1,258 = 62.4 %), sure +
  probable 84.4 % (was 77.3 %). Still read in part. Key unchanged; one line added to the sign table of
  `dudout/scripts/decode_lot3.py` (`'gp':'y'`).
- **R9640.** Fable's blind pass of ff. 139r-139v moves 19 dagger words to probable (none to sure): 702 of 1,203 = 58.4 %
  sure unchanged, sure + probable 71.5 % -> 73.1 %. 15 dagger words where both passes see the same shape are left.

### Integration check (3 Dec 2026, round 5)

Reproduced: the 18 values of `dudout/SHA256SUMS-2511`; plate 2511's answers rescored from its now-committed key give
`sign_check_2511/results.tsv` (controls 3/3, A 5/5, B 4/4); both patches apply in order and `count_reading.py` gives
789/269/45/0/151 of 1,254 for R9614 and 702/177/85/0/239 of 1,203 for R9640; `cmp9613.py` gives 682 of 789 sure words
equal to R9613's decipherment. The PR carried the plate changes as two patch files; this review **applied them** to
`R9614_signs.txt`, `R9614_decode.txt`, `R9614_reading.txt`, `R9614_vs_R9613.txt`, `dudout/README.md` and
`scripts/decode_lot3.py` (the patch files are kept as the record). `R9614_signs.txt` and `scripts/decode_lot3.py` are
listed in `dudout/protocol/SHA256SUMS` (frozen 12 Nov 2026): their frozen versions are kept byte for byte in
`dudout/protocol/frozen/` (SHA-256 335600be… and ded3db96…, the values of SHA256SUMS), so `sha256sum -c` now fails on
those two paths by design. The patched `decode_lot3.py` decodes R9640, R9647 and the patched R9614 to the committed
decodes byte for byte. The sure words that move rest on places Brice Dudout
saw on the plates (the "y" of 208r.02, .03, .08, .12, .13; "les" 208r.17; *gana* 208v.12; *ge* 210r.26; *al-gunas*
208r.16). Not checked: the signs on the DECODE images; `dudout/R9614_text_es.md` and `dudout/R9614_en.md` were not
regenerated after the plates.

## December 2026 supplement to the shared key

The August 1523 court copies supply `pem` = *mos*. On 7 November 1522 it completes *lo que les havíamos de dezir* and *y ahun lo sabíamos* (R9647, f. 257r, ll. 24 and 28). The December comparison records all nine occurrences in the 1522 transcriptions examined and the older key needed to reproduce the November measurements. [Cipher groups, translations and reproduction](../sanchez1523/august_key_check.md)

## R9610, the Venetian and the procurator, 13 December 2026

[Comparison and full trial](r9610/README.md) by minimumnz with OpenAI Codex GPT-6.
The second pass gives the same four signs twice for probable *hijo*.
Sanuto reports the detention of a son of Simplicio Rizo and the succession
of Marco da Molin to his father's office. The sum for the jewels remains
unresolved. The separate trial retains 691 sure words and splits two gaps.

## Numerical groups in the two June letters, 13 December 2026

At R9614 209v.23, groups 10 and 17 align with *seiscientas* and
interlined *doze* in R9613. See [the comparison](r9610/numbers.md)
for the same pair of figures in Sanuto, the application to R9610 133r.19,
and all five trial substitutions. The reported jewel value remains open.

## Court-copy vocabulary, 13 December 2026

The [alignment](r9610/court.md) proposes 16 values at 44 places in the
June duplicate and tests them at 37 more positions. The October letter
has four occurrences of *consultado*. The raw R9614 trial reduces
unmapped groups from 72 to 28. The earlier counts in these notes still
refer to the reviewed edition.

## The English king and the Pope, 13 December 2026

[Additional vocabulary and corrections](r9610/titles.md). R9613 line 26
identifies hod in R9614. In R9640 139r.20 the complaining ambassador
appears to be English. Mif gives the Pope on 139v. The October and
November documents have substantial parallels in CSP Spain II nos.
491 and 500 on other leaves, with different dates. The August parallel
supports *muerte del Papa Leon* in November. No change to the original
held-out measures.

### The March enclosure

[R9593 f. 27r.4](r9610/enclosure.md) repeats the seven groups of
*treslado de una carta* in R9614 209v.21–22, matched to the clerk's
line 72. Updated the Spanish and English March readings. The original
score refers to the October version. No change in classification.

### March report from Monza

[The Venetian and the numerical estimates](r9610/monza.md). Joining
do and nuf at 27v.19 gives *veneciano*, as at R9610 133v.2. The March
reading now marks *mucho*, *fortaleza*, *numero* and both limits of
the proposed range as conjectural. The passage after Caravagio still
has gaps.

### The Adda and the warning to Adorno

[March 27v.4–6 and 12](r9610/adda.md). The Spanish now carries *Ada*
after *passado* and *deven de yr sobre si* in the warning. The crossing
point remains open. The reading marks *enbargante* and *palabras*
as tentative.

### Noun endings and the Alpine pass

[The ending pil and the stem lif](r9610/endings.md) compare two
June court readings, the October reference to Adorno's plan and
all seven May instances of lif. The second March occurrence still
fails. The March reading marks *proveer* and *tratamento* tentative.

### Piero and the reply about Cremona

[May f. 65v.3–7 and the provisions question](r9610/cremona.md).
Piero fits the five transcribed letters. Reports of his departure
and the size of his company suggest Piero Longena. The surname
remains open in the separate trial. Check the fourth sign of
*cinquenta*, the division of req and the punctuation after *suya*.

### Who reported the truce in May?

[The Bastard of Savoy, Gritti and Montmorency](r9610/savoy.md).
Three supposed ambassador references in R9607 repeat the title
in R9610 133r.17. The new trial also joins Memoranci and reads
the report of Pizzighettone's surrender. See the comparison for the
disagreement about when the news arrived and the tentative letter
joins. The original translations and benchmarks remain unchanged.

## Five code words shown by R9613's decipherment, 2 January 2027 (issue #6013)

Mikael Hammarlind set R9614 (`dudout/R9614_forms_reading.txt`) beside the decipherment of the time (`R9613_decifrado_f206.txt`).
Checked here word by word; each code faces one clear word:

| code | value | R9614 | R9613 | proposed before by sense | in R9633 |
|---|---|---|---|---|---|
| `fec` | tengo | 209v.13 *pero <fec> creydo* | l. 65-66 *yo tengo*; the clear copy then goes on with other words | `dudout/R9612_en.md`, `R9638_en.md` | 5v.22, 5v.23, 7v.04 |
| `sud` | gran | 209r.23 *un <sud> postigo*, 210r.12 *en <sud> manera* | l. 53, 86 | `r9610/corfu.md`, `R9639_en.md` | 4r.13 |
| `gog` | siempre | 209v.06 *hauia <gog> ayudado* | l. 60 | `r9610/titles.tsv`, `R9638_en.md` | 7v.10 |
| `muc` | opinion | 209v.13 *tienen esta <muc>* | l. 65 | `r9610/banisio.md`, `R9633_en.md` | 6r.26, 7r.02 |
| `sod` | govierno | 210r.16 *gente del <sod>* | l. 89 | `dudout/R9610_reading.md` (Brice Dudout) | 6v.03 |

- `fec` also stands at the place of *tengo* in R9641, f. 174r ll. 3-4, *todo esto tengo dado aviso* (`R9641_reading.md`).
- The old objection to `muc` (*nada* at 209r.04) is gone: both later copies of R9614 by sign form have `nuc` there, not `muc`.
- `sod`: *Señoria* had also been proposed; the decipherment of the time has *govierno*.
- The eight places in R9633 make sense with these values (*no tengo duda*, *cosa de gran momento*, *de mi opinion*). They would take
  it from 1,559 to 1,567 of 1,734 words (90.4%). **Not entered**: `key_codes.tsv` and all counts are unchanged, because the same codes
  stand in many other letters and would have to be counted together, with `nuc`, `toc`, `no` and `zub` (`dudout/count-3012/README.md`).

## Corfu and the June parallels, 13 December 2026

[Evidence and translation](r9610/corfu.md) by minimumnz with OpenAI Codex GPT-6.
The May trial reads *tiene cient velas* and *labran en la*.
Three sud sites suggest *gran*. The June court text distinguishes
two readings of transcribed fud. Both R9610 passes support Dudout's
*de un tesoro del Turco*. The price remains unresolved.

## The Hungarian envoy's itinerary, 13 December 2026

[Seven tests of him](r9610/rome.md) by minimumnz with OpenAI Codex GPT-6.
Sanuto XXXIII col. 219 supports the earlier suggestion of Roma.
The May trial identifies Ferara and leaves tog open. November's
second addressee after Juan Manuel matches the October Sesa sequence.

## The podestà of Crema and safe passage, 13 December 2026

[Comparison and trial](r9610/crema.md) by minimumnz with OpenAI Codex GPT-6.
Two spellings of potestad, a trumpeter and the passage about travel
through Venetian territory. The new translation treats the French
doing no harm as a requested condition. Check oo at 66r.23–24.

## A guarantee for the carriers, 13 December 2026

[June transit comparison](r9610/banisio.md) by minimumnz with OpenAI Codex GPT-6.
Both passes support fia/dores on 132r.21–22. The trial also proposes
el Mantuano and a mi opinion, with a counterexample to muc = opinion
in the June court alignment. The possible courier name remains open.

## The Ottoman envoy, 13 December 2026

[June comparison](r9610/envoy.md) by minimumnz with OpenAI Codex GPT-6.
Compare gid at 133v.13 with the envoy's remarks in Sanuto XXXIII
col. 267. The next line gives a different figure. The trial joins
the two door-watch lines and proposes Montmorenci on 134r.3.

## Lautrec and the journey through Bergamo, 13 December 2026

[Report and sign comparisons](r9610/bergamo.md) by minimumnz with OpenAI Codex GPT-6.
The recurrent cavall- stem links May and June. The new division puts
cient with the preceding sentence. Sanuto XXXIII cols. 272–273
disagree with the cipher's reported departure date. Keep fol open.

## Lodi and the news from Knin, 13 December 2026

[Sign checks and competing reports](r9610/lodi.md) by minimumnz with OpenAI Codex GPT-6.
At 132v.15 reading Z as d twice yields de la perdida de Lodi.
The 134r.4 departure and the 2 June report in Sanuto support the
chronology. The 133v.20 range remains open because of R9635.

## The May decipherment and Innsbruck, 13 December 2026

[Inventory cross-reference and trial](r9610/ispruc.md) by minimumnz with OpenAI Codex GPT-6.
RAH inventory 3090 and Addenda al apéndice B no. 28 locate a separate
contemporary decipherment of R9607 in the Gayangos papers, 18690-128.
Catalogue only. At 66r.5–6 the signs give Ispruc directly. The title
and the proposed destinations Triest and Goricia remain conjectural.

## The French debt, 13 December 2026

[May trial and evidence](r9610/swiss.md) by minimumnz with OpenAI Codex GPT-6.
The French obligation at 67r.18–22 fits the report of the Swiss
leaving with money still due in Sanuto XXXIII, cols. 236–237.
Check gim as suyços against the two uncertain or conflicting court
parallels. RAH Addenda B 19, 20, 27 and 28 share reference 18690-128.

## Prospero's postscript, 13 December 2026

[Combined May trial and comparisons](r9610/postdata.md) by minimumnz with OpenAI Codex GPT-6.
R9607 f. 66 uses both posdata and postdata. The June court text
supports en este medio and the reading of xog g. Keep the proposal
of amigos and the inference about the Venetian answer provisional.

## The alleged letters from camp, 13 December 2026

[Paired sign tests](r9610/fingi.md) by minimumnz with OpenAI Codex GPT-6.
At R9607 65r.25–65v.2 try fingiendo and fingi, with havisavan in
between. The alternative sinti is possible if oo gives t. At 65r.21
de miedo explains vuc. The proposed names on 65r.13 lack surnames.

## Asti and the petition, 13 December 2026

[Proposed readings](r9610/asti.md) by minimumnz with OpenAI Codex GPT-6.
The June court text supports no rod as mucha importa- at 209r.9.
The second no is in the May report of arrivals at Ast. The number
conflicts with Sanuto under the proposed extrapolation. Keep ca open.
The petition and the later report about Lautrec share the stem atorg-.

## Klis or Rhodes, by minimumnz with OpenAI Codex GPT-6

[June comparison](r9610/klis.md) proposes Clisa at 210r.01 with two sign exceptions. The parallel reads Rodas in transcription and omits the date that could constrain the jewel valuation. Both need image checks.

## Office payments, by minimumnz with OpenAI Codex GPT-6

[Two June passages](r9610/molin.md) suggest por dineros for lu vog Q. Check vog against vo on the manuscripts. The ballot lists 15,000 ducats for Marco da Molin. The Rizo claim in Sanuto XXXIV is in aspri. Both cu readings stay unresolved.

## The English ambassador and Genoa, by minimumnz with OpenAI Codex GPT-6

[October comparison](r9610/pace.md) tests v for all five Utt? and e for all three cf? in the second transcription of f. 139. Check the six Q? # pairs in the first pass. Proposed sob as Genova also fits the two open groups in R9653 lines 11a and 12a.

## Genoa, by minimumnz with OpenAI Codex GPT-6

[November comparison](r9610/genoa.md) and [full sign alignment](r9610/genoa.tsv).
Marín's letters 104 and 105 place Juan Manuel in Genoa on 10 November,
supporting pe as llegó and ca as ten. The result favours the regular
number series but does not settle cu. Check f. 306 alongside the
existing Madrid request ar-088. No claim to have seen that leaf.

## Transcription doubts

- `ql?` (R9618 246r.18, *les*) - read: ql, l; checked: image, decode; round head and plain tail, as in *responderle* 246r.24; the t-sign has a stroke at the foot (246r.21)
- `ql?` (R9651 278r.19, *leon*) - read: ql, l; checked: image, decode, transcription; R9655 303r.04 has the same sign in the same word
- `bb` (R9618 246r.12, "toberar") - read: bb, b; checked: image, decode; the stem is barred, unlike the plain b of 246r.10; the sense wants *tolerar*; kept as a hole
- `tt m bb hk` (R9618 246r.22, "pube") - read: as filed; checked: image, decode; the sense wants *duce*; kept as a hole
- `vad?` (R9655 303r.07, first letter torn) - read: vad, *duque*; checked: image, decode, transcription; R9651 f. 278r has `veg vad pef tac` in the same place; counted probable (torn)
- `ho?` (R9655 303r.14, stained, looks like `no`) - read: ho, *que*; checked: image, decode, transcription; R9651 `ho Q # &` (*que son*); counted probable
- `e9` curl (R9655 303r.01-02, 03, 05, 08, 09, 12, 16) - read: c; checked: image, decode, transcription; R9651 writes *cinco* and *cada* with z (c, R9605 ground truth); a look-alike of 3 (d|e), so its words count probable
- `xm` (R9655 303r.02, 11, 17) - read: m; checked: image, decode, transcription; *mudasen*, *Geronimo*, *mentiras*, R9651 has the same sign in all three; a look-alike of X (h), counted probable
- `Z` as d (R9655 303r.02, 12, 16) - read: d; checked: image, decode, transcription; *mudasen*, *cada* twice; R9651 *cada* = z n xof (da); marked †
- `z` as n (R9655 303r.16, *sostener*) - read: n (Tomokiyo's second n, small z); checked: image, decode; R9651's copy is written differently there and does not settle it; marked †
- `Lo` as s (R9655 303r.01 *Sessa*, 303r.12 *deseo*, 303r.16 *sostener*) - read: s; checked: image, decode, transcription; *Sessa* is in clear in R9651; marked †
- `b ai Q` (R9655 303r.10, *enbio*) - read: enbi[o], supplied; checked: image, decode, transcription; R9655 writes the s-sign where R9651 has # (o); restored, a hole
- `g g? n` + `t4` (R9655 303r.08-09) - read: unread, kept as a hole (perhaps *yra*, "will go"); checked: image, decode, transcription; R9651 `9 g n` + `4`; kept as a hole
- `U #? g Yo` (R9655 303r.10) - read: unread, kept as a hole; checked: image, decode, transcription; R9651 has Q for #; kept as a hole
- `9 3?` (R9655 303r.12) - read: unread, kept as a hole (perhaps *le*); checked: image, decode, transcription; the same two signs in R9651; kept as a hole
- `=Con?` and the struck run (R9655 303r.08) - read: a clear word in the margin, then `vog rug m? e9 ai # &` struck through by the writer; checked: image, decode, transcription; R9651 has the run unstruck (*en la ...cion*); not counted
- `9` as y (R9643 189r.02 *y ahun*, 49 places; also 9 as i in *proveidos* 189v.28, 190r.10) - read: y; checked: decode, transcription, R9640; marked †
- `q` as l (R9643 189r.27 *ellos* x10 `veg q mod`, *le* x7, *les*, *tal*, *ello*, *mil* x7 `pol q`, *dolerse*, *Leon* x2, *salvo*) - read: l; checked: decode, transcription; marked †
- `t4` as a (R9643 189r.09 *havia* `sam t4` x9, *havian*, *a* x9, *francesa*, *buena*, *aquella*, *era*, *una*, *vera*, *sea*, *abra*, *hara*, *estara*) - read: a; checked: decode, transcription, R9640 (where the same words have Z or n); marked †; t4 still gives n in *goviernan*, *tienen*, *dizen*, *don ioan*
- `p=` (unvalued) as o (R9643 189v.14 *escrito*, 189v.16 *escrevio*, 189v.21 *escrivo*; also in *dixo* 189r.28, *respondieron* 189r.29, *cinco* x3, *comunicarlo*, *replicome*, *nuevos*) - read: o; checked: decode, transcription; marked † where it is the only relabel, else kept <...>
- `b=` (unvalued) as x (R9643 189v.04 *dixo*, 189v.13 *dixe*, 190v.05, .24; also in *enxenplo*, *afloxar*, *dixesse*, *explicome*) - read: x; checked: decode, transcription; marked † where it is the only relabel
- `oo` as g (R9643 189r.03 *goviernan*, *digan*, 190r.18 *Geronimo*, 191r.16 *segun*; also in *galeras* x3, *castigarian*, *siguiese*, *peligro*, *Grimani*) - read: g; checked: decode, transcription; marked †, two-relabel words kept <...>
- `3` as c (R9643 189r.01 *detencion*, 189r.14 *pocos*, *descubrir*, *contencion*, *ahorcar*, *creencia*, *parecia*, *parecido*, *parecio* x2, *pareciendo*, *cargo*, *Centurion*) - read: c; checked: decode, transcription; marked †
- `Z` as d (R9643 189r.06 *verdad*, *medio*, *reduzira*, *dia*, *podian*, *podia*, *podria* x2, *respondieron*, *Rodas*, *Esdin*, *mudar*) - read: d; checked: decode, transcription; marked †
- `cf` as e (R9643 189r.15 *detener*, 189v.27 *tener*, 190r.11 *sostener*, 190r.27 *esperar*, *tiene*, *proponer*) - read: e; checked: decode, transcription; cf is given a (3f) by decode_signs2.py, and in this hand stands for e as often; marked †
- `X` as m or x (R9643 190v.09 *mano*, 190v.15 *tomado*, 191r.04 *momento*, 191r.06-13 *sumario* x2; X as x in *dixe* 189v.13) - read: m / x; checked: decode, transcription; marked †
- `mo` as i (R9643 189r.25 *sabio*, 190v.08 *enbiar*, 190v.11 *sabio*) - read: i; checked: decode, transcription; marked †
- `Lo` as s (R9643 189v.08 *mirasen*, 189v.11 *supiesen*, 189v.24-25 *serenisimo*, 190v.13 *enbiasen*) - read: s; checked: decode, transcription; marked †; *Sessa* (two Lo, 189v.21) kept <teta>
- `g #` as U (R9643 189r.04 *todavia*, 190r.07 *via*, 190v.29 *va*, 191r.15 *Urbino*) - read: v/u (two signs as one); checked: decode, transcription; marked †; two-relabel *todavia* 191r.11 kept <...>
- single relabels outside the classes: `Q` as o (*poderoso* 189r.26), `p` as s (*cosas* 189r.19), `n` as u (*ruynar* 189v.08), `g` as q (*quitar* 190r.12), `Q` as t (*tomar* 190v.17), `Yo` as m (*armada* 190r.08) - read as given; checked: decode, transcription; marked †, image not rechecked
- `pat?` (189v.21) beside `pac` (lo) and `xa` written above 190r.28 - read: unresolved; checked: transcription; kept <pat>, <xaabove>
- `3` as c (R9636 68r.02 *Palencia*, 68v.23 *alcado*, *cerco*, 70r.03 *capitan*, 69r.11 *instancia*, 69v.26 *suficiente*, 70v.17 *confederacion*, 70v.18 *constancia*, 70r.11 *forcados*, 68v.16 *sacado*, 68v.03 *renunciara*; about 25 places, the rest with a second change) - read: c; checked: decode, transcription; marked † where it is the only change, else kept <...>
- `oo` as OO = g (R9636 68r.02 and 68r.17 *agosto*, 68r.04, 69r.16, 69v.22 *tengo*, 68r.09 *seguido*, 70r.05, 70r.10, 70r.22 *gente*, 70r.12 *gastos*, *gastar*, 70r.13 *guera*, 70r.24 *gastaran*, *gasto*, 70r.19 *descargo*, 69r.16 *conmigo*, 68v.18 *tregua*; about 20 places; 69r.20 *tengo* has OO as transcribed) - read: g; checked: decode, transcription; marked †
- `q` as 9 = l (R9636 68r.06 *culpa*, 68r.08 *triplicadas*, 68r.22 *conclusion*, 68r.26 *tales*, 68r.27 *facilmente*, 68v.13 *buelta*, 68v.27, 69v.22, 70v.20 *ellos*, 69r.05 and 69r.19 *salvo*, 69r.12 *soltar*, 70r.01 *mil*, 70r.19 *suplico*, 70r.26 *palabras*, 70v.03 *Ysabel*, 68r.16, 70v.16, 70v.18 *les*, 70r.09 *le*; about 25 places) - read: l; checked: decode, transcription; marked †
- `g #` as U = v (R9636 68r.03 and 68r.04 *via*, 68r.09 *venida*, 69r.01 *nuevas*, 69v.24 *viendo*, 69v.28 and 70v.06 *ver*, 70r.01 *nuevo*, 70r.04 *estava*; 9 places, plus 68v.21 and 68v.26 *nuevas* with cf) - read: v; checked: decode, transcription; marked †
- `cf` as e, not a (R9636 68r.01 *recebido*, 68v.09 *tiene*, 69r.17 *detener*, 70r.08 *proveer*, 70r.14 *escrive*; with a second change in *nuevas* x2, *le* (q cf) x3, *recelo* x2, *resolverse*, *guera*, *proveyeron*) - read: e; checked: decode, transcription; marked † (NOTES 799 already tests e for cf?)
- `Z` as d (R9636 68r.22 *medio*, 68v.02 *cedir*, 68v.07 *duce*, 68v.18 *medios*, 69r.05 *conduto*, 69r.19 *reducir*, 70r.12 *podran*, 70r.15 *pueda*; 8 places, plus 68v.13 and 69r.28 *Picardia* with 3) - read: d; checked: decode, transcription; marked †
- `Lo` as s (R9636 68r.10 *deseo*, 68v.06 *pase*, 69r.14 *toviese*, 70r.03 *priesa*, 70r.05 *fuese*; 5 places) - read: s; checked: decode, transcription; marked †
- `g m` before i reads qu (R9636 70v.12 *quisiese*, 70v.17 *quitar*, 70v.21 *quisiera*; 3 places), and `g g m Z` after `3 4` reads *cerca* (69r.11, 69v.30, 70r.10, 70r.22; 4 places) - read: qu, c; checked: decode, transcription; kept <...> (two labels for one sign?)
- `Yo # Q n g` *tosar* (R9636 68r.18 *tosaran*, 68r.21 *tosar*; sense *tomar*, 2 places) and `Yo # oo n vuc` *todado* (68v.24, 69r.16; sense *tomado*, 2 places) - read: open; checked: decode, transcription; kept <...>
- `l?` at the end of 69v.23 as g = r (R9636 69v.24 *descubrirse*, 1 place) - read: r; checked: transcription; marked †
- `Q` as B = r (R9636 69v.30 *tieras*, 1 place; 70r.07 and 70r.23 have B) - read: r; checked: decode, transcription; marked †
- `mo` in *difheren* (R9636 68r.15, 1 place; sense *difieren*) - read: open; checked: decode, transcription; kept <...>
- `pac pac` *lo lo* (R9636 68r.28, 1 place) and `sam Q n Q n g` *havisasar* (70r.20, 1 place): dittography in the cipher or the transcription - read: lo lo kept, havisasar kept <...>; checked: transcription
- `vuc t4 g n` *donya* and `gad t4 g n` *senyala* (R9636 70v.03, 68r.16): ny for ñ as in the clear *manyana* (69r.24) - read: y; checked: decode, clear; marked probable
- `g` as l, the 9-shape (R9639 111r.05 *ellos* `veg g mod`, 24 places, also 112r.04-05 across the line; no `9` label anywhere in this transcription, 534 `g`) - read: l; checked: decode, transcription, R9643 (same words with q); marked †
- `q` as l (R9639 111r.06 *consulto*, 111v.13 *total*, 111v.17 *le*, *les* x9 `q ta`, 111r.25 *declararse* x5, *finalmente*, *realmente*, *letrados*, *plazido*, *platicado*, *tal*, *tales*, *libres*, *hazerles*, *ello*, *declaren*, *buelto*) - read: l; checked: decode, transcription; marked †, with a second relabel kept <...> (*especial*, *dificultad*, *Londres*, *declarasen*, *ingleses*, *falsa*)
- `3` as c (R9639 111r.23 *modificaciones*, 111v.12 *seca*, *desesperacion* x2, *negociacion* x4, *obligacion* x3, *capitulacion* x2, *instancia*, *parecia*, *pareciendo*, *parecio*, *procurar*, *procuran*, *procuren*, *acuerdan*, *escoceses* x2, *Escocia*, *caso*, *cabe*, *forcados*, *acordaremos*, *abracar*, *sacar*, *recuerdo*, *cometido*) - read: c; checked: decode, transcription; marked †; *cinco* (two 3) and *servicio* (with mo) kept <...>
- `X` as x (R9639 111r.16 *dixo* x4, *dixe* x3, *dixome* x3, *dixeron* x5, *dexaron*, *dexar*) and as m (*materias*, *mismo* x2, *miedo*, *fama*, *promesa*, *primero*, *determinado*, *determinaran*) - read: x / m; checked: decode, transcription; marked †; `vu X p=` *dixo* (two relabels, 4 places) kept <dih·p=>
- `Lo` as s (R9639 111v.12 *fuese* x3, *esperase*, *pensar*, *pensado*, *pensariamos*, *pienso*, *piensen*, *deseo*, *deseamos*, *defension*, *asentar*, *hiziesen* 112r.11) - read: s; checked: decode, transcription; marked †; *declarasen*, *hiziesen* x3 (with mo), *estoviese* kept <...>
- `Z` as d (R9639 111v.03 *podian* x4, *podria* x2, *podrian*, *poder*, *medio* x2, *medianero*, *verdad*, *respondi*, *respondieron*, *respondiera*, *dieron*, *duro*, *quedamos*, *dada*) - read: d; checked: decode, transcription; marked †
- `cf` as e (R9639 111r.07 *referido*, 111r.26 *rezios*, *tener* x4, *tenemos*, *saber* 113r.09, *se* 112r.01, *bolver*) - read: e; checked: decode, transcription; cf is given a by decode_signs2.py; marked †; `q cf` (*le*/*les*?, about 10 places) kept <(s|t)a>
- `oo` as g (R9639 111r.09 *fatiga*, 111r.29 and 113r.20 *ningun*, 113v.25 *ningunna*, *agora*, *algo*, *larga*, *haga*, *segun*, *seguramente*, *tengan*, *tengo*, *amigo*, *negaron*) - read: g; checked: decode, transcription; marked †; *comigo* x2, *amigos*, *ingleses* kept <...>
- `mo` as i (R9639 111r.03 *recibio*, 111r.05 *senoria*, 111r.22 *interponer*, *debian*, *debia*, *hizieron*) - read: i; checked: decode, transcription; marked †; *servicio* x3 (with 3) kept <...>
- `g #` as U = v (R9639 112r.19 *viniendo* x2, 112v.15 *viendo*, 113r.02 *vino*, *verian*, *vernia*, *estavan*, *estava*) - read: v (two signs as one); checked: decode, transcription; marked †; *estoviese(n)* (with Lo, cf) kept <...>
- `p=` (unvalued) as o (R9639 111r.04 *negociacion*, *cosa*, 114r.05 *Ioan*, 114r.22 *o*; with a second relabel in *dixo* x4, *hovieron*, *comision*, *proposicion*, *juzgo*, *comigo*, *parecio(me)*) - read: o; checked: decode, transcription; marked † where it is the only relabel, else kept <...>
- `p` (unvalued, plain p) as s or r (R9639 111r.16 *las galeras*, 111r.18 *son*, 111r.03 *pero* `ao 4 p? #`) - read: s / r; checked: transcription; marked †, shape doubtful (`p?`)
- `xof Z n` / `xof Z Z` after *fue* (R9639 111v.23, 112r.02, 112r.24 *dada* + one extra a-sign) - read: *dada* (Z as d at 111v.23, extra sign kept <(a|s|c)> at 112r.02, 112r.24); checked: decode, transcription; probable/open
- `X # m ai 4 g g p= &` (R9639 111r.01-02, *hovieron* with a doubled g) and `X # m ai 4 Lo cf` *hovieta* (111r.12, 112r.28; sense *hoviese*, two relabels) - read: open; checked: decode, transcription; kept <...>
- `lof` *puisio??* (R9639 112v.23, sense *provision*) and `zif?` *algun* (112v.25, shape doubtful) - read: kept <puisio??> / {algun}; checked: decode, transcription
- `9` as y (R9638 107r.06 *y suplican*, 107r.20 *y acordaron*, 107r.21 *temor y sospecha*, 107v.16, .17, .23, .26, .27, 108r.10, .18; 14 places, all the word *y*; also 9 as i in *ir* 107r.18, 108r.15) - read: y / i; checked: decode, transcription; marked †
- `q` as l (R9638 107r.03 *les* x7 `q ta`, 107r.06 *suplican*, 107r.20 *mil* `pol q`, 107r.24 *le*, 107v.05 and 108r.16 *ellos* `veg q mod`, 108r.14 *suelen*; 13 places) - read: l; checked: decode, transcription; marked †; also in *leer* 107r.02 (with cf), kept <...>
- `X` as m or x (R9638 107r.05 *manos* (x?), 107r.21 *temor*, 107v.11 *tomar*, 108r.02 *amor*, 108r.07 *mentira*, 108r.09 *mayores*, 108r.14 *temen*; X as x in *dixe* 107r.16, 107v.06) - read: m / x; checked: decode, transcription; marked †; *mercadurias* x2 kept <...> (three relabels)
- `z3`/`Z` as d (R9638 107r.01, 108r.05, 108r.11 *dias*, 107v.17 *Esdin*, 107v.23 and 108r.07 *verdad*, 108r.01 *duda*, *reduziran*, 108r.06 *perdida*; 9 places, all z3) - read: d; checked: decode, transcription; marked †; *Picardia*, *Gera d'Adda*, *Alexandria* kept <...>
- `cf` as e (R9638 107r.08 *referira*, 107r.10 *aparejo*, 107r.13 *poner*, 107r.19 *fronteras*, 107r.28 and 107v.11 *tener*, 108r.09 *prosperas*) - read: e; checked: decode, transcription; cf still gives a in 107v.11 *a tener*; marked †
- `3` as c (R9638 107r.04 and 107r.14 *sustancia*, 107r.12 *caso*, 107r.27 *respecto*, 107v.20 *escoceses*, 107v.26 and 107v.28 *detencion*) - read: c; checked: decode, transcription; marked †; *certificado*, *Picardia*, *reciben* kept <...>
- `oo` as g (R9638 107v.03 *gasto*, 107v.28 and 108r.08 *tengo*, 108r.13 *segun*) - read: g; checked: decode, transcription; marked †; *Gera*, *diga*, *vulgo*, *galeaças* kept <...> (two relabels)
- `p=` (unvalued) as o (R9638 107r.03 and 107r.23 *escrevio*, 107v.22 *proposito*, 107v.24 *propio*) - read: o; checked: decode, transcription; marked †; the lone `p=` at 107v.02 kept <p=>
- `mo` as i (R9638 107r.07 *conosiendo*, 107r.14 *propia*, 108r.15 *viaie*) - read: i; checked: decode, transcription; marked †; *certificado* (with 3) kept <...>
- `&` as e (R9638 107v.04-05 *estaran*, 107v.05-06 *estar*, the word's first sign at a line end both times) - read: e; checked: decode, transcription; a new class, not seen in the earlier records today; marked †; could instead be *n[o] estaran*
- `Lo` as s (R9638 107v.23 *fuese*) - read: s; checked: decode, transcription; marked †
- `zom Q` (R9638 107r.19, *aquell* + s, no o) - read: [aquellos], supplied; checked: decode, transcription; restored, a hole
- `[..]` blot in `ao n g Yo ai [..] 4 g # &` (R9638 108r.11, *partieron*) - read: partieron with nothing in the blot; checked: decode, transcription; the word needs no sign there; counted probable (g)
- `b`-initial groups (R9638 bum 107r.01, buc x6, beg x5, bog x4, bad 107r.27, bec 107v.19, bic 107v.27) - read: as the v-groups esta, do, el, en, duque, dize, dicho; checked: decode, transcription; counted probable (°)
- `vam oo n Q Yo n xof 9` (R9638 107r.26) and `veg g n` (107v.24) - read: unread, kept as holes; checked: decode, transcription; *embaxa*- and *el* do not build a sentence there (vum *esta* and vag *echo*, giving *echara*, would); kept <...>
- `q` as l (R9633 4r.05 *les*, 17 places `q ta`; *ellos* `veg q mod` x9, *le* `q 4`/`q 3` x7, *la* `q cf` x3, *Leon* x2, *salvo* x3, *mil* `pol q`, *claro*, *concluyr*, *declarar*, *declarando*, *Londres* 7r.13, *ello*) - read: l; checked: decode, transcription; marked †; two-relabel words (*Londres* with z3, *valor* with g#, *replico* with 3) kept <...>
- `X` as x or m (R9633 4r.01 *dixe* x4, *dixeron* x4, *dixo* x3, *diximos*, *traxo*, *dexar*, *dexarian*; as m in *animo*, *mano*, *tomar* x2, *tomen*, *merced*, *mercaderias*, *primero*, *confirmo*, *confirmar*) - read: x / m; checked: decode, transcription; marked †
- `Lo` as s (R9633 4r.14 *toviesen* x2, *apartamos nos*, *considerasen*, *pensasen*, *pensase*, *pensaron*, *diesen*, *diesemos*, *enbiasen*, *mendase*, *fuesen* x2, *serviesen*, *asentadas*, *asiento*, *profesion*, *Bresano* x2) - read: s; checked: decode, transcription; marked †
- `3` as c (R9633 4v.23 *entonces*, *dilaciones* x2, *negociacion* x2, *relacion*, *reputacion*, *creencia*, *instruciones*, *prudecia*, *procure*, *satisfacia*, *fuerça*, *aborecen*, *corresponde*, *confianca*, *conozco*) - read: c; checked: decode, transcription; marked †
- `Z`/`z3` as d (R9633 4r.12 *podian*, *podia*, *pidio*, *pedia*, *poder* x3, *medio*, *pueda*, *dada*, *reduzir*, *admetido*, *condiciones*, *ayudar* 7r.19) - read: d; checked: decode, transcription; marked †; *Londres* (+ q as l), *respondiesen* (+ Lo as s), *vida* (+ g#) kept <...>
- `g #` as U (R9633 4r.01 *via*, 7v.02 *via*, 7v.08 *vias*, *va*, *van*, *ven*, *veo*, *viendo*, *davan*, *enbiavan*, *estavan*, *nuevo* x2, *Verones*) - read: v (two signs as one); checked: decode, transcription; marked †; the same pair gives r+o in *enbiaron*, *dixeron*, *respondieron*, *pero*, *nonbre* and was read so there
- `oo` as g (R9633 4r.11 *ningun*, *digo*, *segun*, *pongan* x2, *preguntaron*, *amigo*, *guiar*, *pagaron*) - read: g; checked: decode, transcription; marked †; two-relabel *acoger/acogieron* (4v.16, 4v.23, + 3 as c) kept <...>
- `cf` as e (R9633 7r.07 *retenidas*, 7r.08 *detener*) - read: e; checked: decode, transcription; marked †; the pair `q cf` (4v.13, 4v.26, 5r.04, 5r.07, 5r.17, 6v.05, 6v.11) is *la* (q as l) or *le* (two relabels) and is kept <(s|t)a> where the sense does not settle it
- single relabels outside the classes: `g` as c (*sustancia* 4r.06, *presentacion* 4r.05-06), `Q` as l (*salieron* 4v.15), `Q` as r (*harto* 6r.07), `Q` as o (*poderes* 6r.04-05), `n` as l (*consultar* 4r.16), `q` as r (*responder* 4r.12), `mo` as i (*querido* 6v.22), `Yo` as nothing in *asientan* - read as given; checked: decode, transcription; marked †, image not rechecked
- `e9?` (4r.01, "via c de") - read: unread, kept <c>; the same phrase at 7v.19 has `b?` for it; checked: transcription; image not rechecked
- `X?` (5r.09) between `suf Yo` and `n` - read: unresolved, kept <has(s|t)ha> (perhaps *hasta* with a stray sign); checked: transcription
- `dog` = *vimes* (4v.12, 5r.11, 5v.24, 7r.18) - read: the key value as given, plain; sense *viniese(n)*; checked: key_codes.tsv, decode; key entry looks wrong (no "?"), worth checking against R9640/R9647
- `neb` = *nuestra?* (5r.14, *neb t4*) - read: unresolved <nuestran>; sense *muestran*; checked: decode; the "?" key value is probably *muestra*
- `pol vud Q` (5v.13, "mi ducatos") - read: [mil] restored; checked: decode, transcription; *mil* is `pol q` elsewhere (6r.15); a hole
- `6r.13` `b g 4 Lo n nuf` (twice, 6r.13-14) - read: *Bresano* (Lo as s, *no* as the code nuf joined); checked: decode, transcription; place name, not checked against a source; marked †
# R9651 (8 Nov 1522) transcription doubts, 20 Dec 2026 (Claude, AI agent), for NOTES.md "## Transcription doubts"

- `9` as y (R9651 276r.02 *y este otro dia*, 48 places, nearly every *y* "and"; also *yr* 276r.20, *ayer* 276r.24, *seydo* 277r.01, *joyas* 277r.27, *periuyzio* 276v.05) - read: y; checked: decode, transcription; R9647 has the same class; marked †
- `3` as c (276v.04 *negociaciones*, 276v.10-11 *obligacion*, *capitulacion*, *procuran*, *procuren*, *cristianos*, *pestilencia*, *servicio*, *apostolica*, *confederacion*, *escrito*, *sacar*, *certinidad*, *cunplia*, *camino*, *nuncio* 277v.05; about 25 places) - read: c; checked: decode, transcription; marked †
- `g tt` as one sign U (v/u) (276r.03 *via*, 276v.22 *navios*, 277r.04 *viniendo*, 277r.06 *todavia*, 277r.21 *veo*, 277r.25 *vias*, 277r.26 *venden*, 277v.02 *hablava*, 278r.12 *va*; 9 places) - read: v; checked: decode, transcription (header already suspects one sign); marked †
- `Lo` as s (276r.23 *fuesemos*, 276r.26 *desean*, 276v.06 *advertiesen*, 276v.10 *mirasen*, 276v.14 *ofensa*, 278r.05 *declarasen*, *deseo* 276v.07, 277v.28, 278r.02, *pasion* 277v.18; 10 places; twice in *teta* = Sessa 277v.01, left open) - read: s; checked: decode, transcription; marked †
- `Z`/`z3` as d (276r.02, 276r.15, 278r.04 *dia*, *dias* 276r.19, 277r.14, *podria*, *podido* x4, *podamos*, *respondieron* x2; about 13 places) - read: d; checked: decode, transcription; marked †
- `X` as x (276v.09-10, 276v.27, 277r.08 *dixe(les)*, *dixeron* x3, *dixo*) and as m (276r.14 *prometido*, 277r.24 *amontonar*) - read: x / m; checked: decode, transcription; marked †
- `b-` (ƀ, one bar) as b (276v.02 *sabiamos*, 276v.16 *bivir*, 276v.23 *sabian*, 277v.12 *enbio*, 277v.20 *sabios*, 277v.24 *bolvieron*; 9 places, 3 in two-relabel holes) - read: b; checked: decode, transcription; unvalued label, marked †
- `U` (q joined to #) as to/so (276r.26 *tanto*, 276r.27 *reposo*, 277v.11-12 *sordo*; also *Londres*? 278r.07) - read: q+# = (s|t)o; checked: decode, transcription; the label's own description (q-head + #-stroke) suggests a ligature, not u; marked †
- `cf` as e (276r.11 *bravean*, 277r.25 *poner*; in holes *nuevas* 276r.07, *prosperas* 276r.09, *saber* 277v.21, *perezoso* 277v.12, *recebido* 277v.17) - read: e; checked: decode, transcription; marked †
- `oo` as g (276r.14 *pagar*, 276v.08 *segun*, 276v.14 *tregua*, 277r.05 *galeras*, 277v.09 *rogar*, 277v.14 *rogado*; in holes *galeras* 276v.21, *agradecer*, *Geronimo*) - read: g; checked: decode, transcription; marked †
- `g` as t (276r.03-04 *tienen*, 276r.14 *tiene*), as c (276r.13 *cuenta*; also in *cincuenta* 277r.07-08, open) and as l (276v.20 *dolieron*; *galeras* 276v.21, open) - read: t / c / l; checked: decode, transcription; a new class for g in this record, the image should be rechecked; marked †
- `p=` as o (277v.25 *tovo*; 277r.20 *conozco* = 3 as c + p= as o, open) - read: o; checked: decode, transcription; as R9643; marked †
- `mif` (Papa?) in *la mif universal* (277v.06) - read: [paz], restored; checked: decode, transcription; the sense needs *mef* (paz, 276v.07), so either a misread i/e or a writer's slip; restored
- `zud?` (276v.02, *y al lo sabiamos*) - read: [ahun], restored; checked: decode, transcription; the shape doubt points to *zid* (a(h)un), as R9647 "y ahun lo sabia"; restored
- `xa` (con) where the sense needs hi-/m- (276r.03 *conissos*, 276r.23 *conize*, 276v.13 *conizhet en*, 276v.19-20 *conismo*, 277v.11 *conizo*, 278r.10 *conizieta*; 6 places) - read: unread, kept as holes; checked: decode, transcription; R9647 reads *mesmos*, *hizieten*, *assimismo*, *hizo* there; an open question for the key (a homophone of xa?)
- çi xe (R9653 299v.8) – possibly ci xe[l] before lud. Checked the deposited reading against the date sequence and October xel lud. The edge needs an image check.
- qef, stain and ſ m m Ꝁo (299v.9–10) – unresolved in the deposited signs. The expected journey supplies context only.
- nu ♀ (299v.5) – [?muertos] after seydo. Checked two June parallels and Sanuto. Inspect f. 306 for the actual word.

### The Venetian galleys, by minimumnz with OpenAI Codex GPT-6

[September and November compared](r9610/restitution.md). Four fragments
support hag as restituy. Three November endings fit the Venetian demand
for the return of the galleys. The negative at 257v.18–19 changes the
location of the detention in the earlier summary to England.
