# Jefatura civil y militar del Amazonas: cipher telegrams of the Leticia crisis, Sept 1932 (catalogue 1526)

Status: read in part (Brice Dudout). 4 Nov 2026: the alphabetic telegrams of GARV..2.2.4 are read (787 cipher words, 99.5%).
9 Dec 2026: the numeric telegram No. 143 (f. 151) is read with the War Ministry's Clave No. 1 found in GARV..2.3.1, after a
pre-registered, timestamped test; the Presidency key of June 1932 (GARV..2.2.1) is transcribed and six telegrams in it are read.
Overall 1189 cipher words, 1178 read (99.1%).

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, building on Daniel Bourdeau's vetting of 28 Oct 2026:
he transcribed the key (`research/latam_vetting/1526_key_garv114.tsv`) and read ff. 149 and 153 first (`1526_sample.txt`). Not
published on the site. Text only: the DataViva images carry no explicit licence and are not reproduced.

## Documents

AGN Colombia, Archivos Privados, Fondo General Amadeo Rodríguez Vergara, Asuntos militares, CO.AGN.AP.GARV..2.2.4, ff. 85-177
(DataViva 68e57156a1660dc4d1aa35ed). Seventeen cipher telegrams read here (copies counted once), Bogotá <-> Puerto Asís,
9-27 Sept 1932. Cipher telegrams between the Ministry of War in Bogotá and Gen. Amadeo Rodríguez Vergara, civil and military chief of the Amazonas, at Puerto Asís, 9-27 September 1932, the first weeks after the Peruvian seizure of Leticia (1 Sept 1932): ammunition from Bofors, the gunboats Cartagena, Santa Marta and Barranquilla, the state of the troops (499 men, corrected to 599), the move to Caucayá, the passage of Güepí, the Napo and the risk of a conflict with Ecuador, Peruvian reinforcements to Loreto, censorship of soldiers' letters.

Five of them have a contemporary clear text in the same file (f. 117 for No. 57, image Folio_127Recto for No. 83, f. 137 for
No. 110, f. 139 for No. 12599, f. 157 for No. 12.441) and f. 141 carries a pencil gloss of its last sentence: for those, this is a
verification of the period decipherment, not a new reading. The other eleven have no decipherment in the file.

## Documents added on 9 Dec 2026

- GARV..2.2.4 f. 151r, telegram No. 143, Lt-Col. Paz, Puerto Asís 25 Sept 1932 (144 numbers): `transcription_no143.txt`.
- GARV..2.3.1 f. 55r, Official No. 17 "Defensa Nacional", 2nd Lt. Alberto Lara, Pasto 14 Oct 1932 (360 numbers with clear words): `transcription_garv231_f55.txt`.
- Six telegrams in the Presidency key (`transcription_presidencia.txt`): GARV..2.2.1 f. 15r (Florencia, 15 June 1932, Col. Rodríguez to the
  Presidency telegraphist); GARV..2.3.2 f. 133r (No. 298, 22 Oct), ff. 134r-135r (Olaya Herrera, 23 Oct), f. 165r (No. 359, 27 Oct),
  f. 168r (the President, 30 Oct); GARV..2.4.1 f. 33r (Olaya Herrera, 17 Nov 1932). No contemporary decipherment of these was found.

## System and key

Sección I key of 31 Jan 1931 (GARV..1.1.4 f. 44r; rules f. 43r): seven simple-substitution alphabets, one per weekday, vowels to
vowels; day name and D (forwards) or R (reversed) in clear at the head. All telegrams seen are D. f. 134 is headed "Martes D" but
enciphered with the Lunes alphabet; ff. 109, 141, 170 have no heading (Lunes, Lunes, Martes). Many keying or transmission slips
(b/h, i/e/a, dropped letters). `key_garv114_f44.tsv` is Daniel's transcription, confirmed independently.

No. 143 and Pasto No. 17: "Clave No. 1 del Ministerio de Guerra para los Comandos superiores y demás Comandos de Unidades del
Ejército" (GARV..2.3.1 f. 5r: numbers 1-99 = letters, 2 to 5 homophones each, with RR, LL, Ñ; the "Para transmitir" and "Para
descifrar" tables agree to the last number; f. 6r: "Clave número 1 - Palabras", 100-209 = words, 166 blank and 178 missing; f. 4r is
the same word list in alphabetical order). `key_minguerra_clave1.tsv`.

Presidency key, "Clave de la Presidencia de la República con el Coronel Amadeo Rodríguez", Bogotá 7 June 1932 (GARV..2.2.1 f. 6r
"Para transmitir", f. 6v "Para traducir", f. 9r both, ff. 8r-10r the letter of the Presidency telegraphist José Rafael Ramírez M.
explaining its use): a periodic substitution with five alphabets (letter k of each group of five in column k), sent in groups of
ten. It is a letter cipher, not the key of No. 143. `key_presidencia_1932.txt`. Three findings: the "Para traducir" table has four
typing slips (F3, Q2, X2, Y2); on f. 9r the cell T/column 2 is corrected by hand from g to q, and Bogotá's telegrams follow that
correction (mode f9r in `scripts/dec_pres.py`); in June Rodríguez enciphered with the "Para traducir" table (the two tables
swapped, mode inverse), in October with the right one. These modes were chosen telegram by telegram after decoding, as the
one that gives Spanish; they were not fixed in advance.

A third key, "Clave con el telegrafista de la Presidencia ... José Rafael Ramírez M." (Florencia, 21 June 1932, GARV..2.2.1 f. 27r),
is a simple substitution on 27 letters (`key_ramirez_1932-06-21.tsv`); no telegram in it was found.

## Validation

`validation.txt`: one pre-registered measurement on a held-out telegram (No. 82, 661 letters): characters 0.977, words 0.854,
against 0.381 / 0.039 for the best of 200 permuted keys.

`validation_c02.txt` (9 Dec 2026): the transcription of No. 143 was frozen and RFC 3161-timestamped (DigiCert, 06:49:42 GMT) before
the key was found; the protocol, the key, the transcription of Pasto No. 17 and the scripts were then hashed and timestamped
(07:43:08 GMT) before any number was decoded. One measurement on the 504 numbers of both telegrams: S = 0.994 (f. 151: 144/144)
against 0.091 for the best of 200 keys with the plaintexts permuted among the numbers; criterion >= 0.85 and >= best + 0.30: PASS.
Scope of that PASS: the reference (`validation_c02_reference.txt`) was written from the decoding (3 tokens changed), so a score
near 1 for the true key was almost given; S mainly shows that random keys give nothing. The main evidence is the order of
operations: the 144 numbers of No. 143 were frozen at 06:49:42 GMT, before the key was found, and the Clave No. 1 found afterwards
fits them (numbers 1-99 plus 146, 159, 181 from the word range) and decodes them into connected Spanish with the names of the
front's posts. The Presidency key has no test of this kind; its decoding variants were chosen after the result (reading_1932b.md). The timestamp tokens are kept by the
contributor and can be supplied.

## Reading

`transcription.txt` (all telegrams, in order), `decryption.txt` (mechanical, per telegram), `reading.md` (Spanish, marked, with
the count per telegram), `translation.md` (English). 787 cipher words: 759 certain, 24 probable, 4 unresolved = 99.5%.
f. 138 was transcribed for this pull request; the other transcriptions date from the reading session.

Added on 9 Dec 2026: `decryption_1932b.txt`, `reading_1932b.md`, `translation_1932b.md`. No. 143: 26 words, all certain (167
letters, a short passage deciphered in full); Pasto No. 17: 59 words, 57 certain; together 85 words, 97.6% certain, 571 letters.
Presidency key: 317 words, 295 certain, 15 probable, 7 unresolved; ff. 134r-135r (2 unresolved) and 165r pass the 95% rule on their
own, f. 168r is a short passage, ff. 15r, 133r and 33r are read in part. No piece with an unresolved word is read in full.
No. 143 reads: the commander of the [Puerto] Ospina garrison reports that on the 17th a Peruvian seaplane landed on the water at
Güepí, "ordering the track from Güepí to Puerto Pantoja put in order to reinforce Güepí with troops and a gun, and constant
reconnaissance". Güepí and Puerto Pantoja were Peruvian in 1932: this is second-hand intelligence on Peruvian orders, most probably
brought by the seaplane, not an order of Paz.

## Remaining gaps

- Four unresolved words of the alphabetic telegrams (zeffe f. 107, pascama f. 153, hsla f. 159, gixhtlo f. 170) - blocker: illegible.
- Presidency key: GARV..2.2.1 f. 15r (very faint ink) and GARV..2.3.2 f. 133r keep 5 unresolved words; f. 134r line 6 has a group read
  with 11 letters - blocker: illegible; a re-read at full resolution may settle them.
- Not attempted on 9 Dec: the other cipher telegrams of these files - in the 1931 day key (GARV..2.3.1 ff. 41r-43r No. 170 with its
  contemporary clear ff. 44r-46r, 48r, 56r, 57r; GARV..2.3.2 ff. 77r, 169r; GARV..2.4.1 ff. 12r, 22r, 26r with its clear f. 27r, and
  others), in Clave No. 1 (GARV..2.3.2 ff. 75r-76r, Pasto 16 Oct, about 600 numbers; GARV..2.4.1 f. 46r), and in the War Ministry's
  transposition "Clave número 2" (GARV..2.3.1 ff. 24r-25r; GARV..2.3.2 ff. 92r, 116r, 156r, 158r, 162r; GARV..2.4.1 ff. 14r, 28r, 29r).
- GARV..2.2.1 f. 4r (Florencia, 4 June 1932, before the Presidency key): another key, not identified - blocker: no-key-material.

Also open, not blocking: the historiography of the Colombia-Peru war has not been searched beyond the catalogue's searches of 3 Nov.

## Escalation

- [x] siblings: the file's other telegrams were read; GARV..2.2.1, 2.3.1, 2.3.2, 2.4.1 opened on 9 Dec 2026 (keys found, Presidency
  telegrams and two numeric telegrams read, the rest inventoried above).
- [x] clear-pages: five contemporary clear texts in the file used as checks (ff. 117, 127, 137, 139, 157; gloss f. 141).
- [x] known-keys: the Sección I key of 1931 (GARV..1.1.4 f. 44r) for the alphabetic telegrams; the War Ministry's Clave No. 1
  (GARV..2.3.1 ff. 4r-6r) for No. 143; the Presidency key (GARV..2.2.1 ff. 6r-10r) for its telegrams.
- [x] print: no edition or study of these telegrams found (catalogue, 3 Nov 2026).
- [n/a] key-rebuild: not needed; every key is in the fonds.
- [x] retry: every unresolved or probable word re-decoded with the frozen key and regraded (notes in reading.md); f. 151 is outside this key.

## Prior work

Daniel Bourdeau: key and sample reading (above); catalogue verdict "open" ("key lookup"). No publication found (catalogue, 3 Nov
2026: DECODE, Cryptiana, Lasry, FRUS 1932 vol. V, web searches). Contemporary clear texts for five telegrams, as listed. Checked again on 9 Dec 2026: catalogue 1526 (as of 27 Nov) lists No. 143 as
open and GARV..2.2.1, 2.3.1, 2.3.2, 2.4.1 as not worked; no other pull request or issue on 1526, Leticia or GARV.

## Lot 2 (9 Dec 2026): the 1931 key tested against a contemporary clear; Clave No. 2 and twenty more telegrams read

Status: still read in part. With lot 2: 2081 cipher words, 2068 read (99.4%).

- GARV..1.1.4 ff. 33r-46r seen in full: the 1931 Sección I key (f. 44r, rules f. 43r) is the only key; the rest are Law 5 of 1931
  and decrees 492, 868, 761 of 1931. GARV..2.2.4 (lot 2) is the same set of images as before: nothing new.
- **Test C03** (`validation_c03.txt`): the 1931 key (Daniel Bourdeau's transcription, unchanged) frozen with the protocol, a
  telegram of another file (No. 170, GARV..2.3.1 ff. 41r-43r) and its contemporary clear (ff. 44r-46r), hashed and timestamped
  (DigiCert, 08:37:15 GMT) before the key was applied. One measurement: S = 0.989 vs best of 200 permuted keys 0.351: PASS.
- **Clave No. 2** (GARV..2.3.1 f. 24r): a diagonal transposition over rows of twenty letters (`key_clave2.md`, `scripts/clave2.py`,
  self-checked on the example of f. 24r). Nine telegrams read with it, among them No. 1639 (2.4.1 f. 14r), called "almost
  untranslatable" on f. 21r: the received copy repeats a pair of groups; removed, it gives the 24 groups announced.
- Read (`reading_lot2.md`, `translation_lot2.md`, `decryption_lot2.txt`; count in `reading_lot2_marked.txt`):
  - 1931 key: Nos. 170, 174, 182 (Martes), 189, 383, 446, 463, 468, the handwritten Viernes telegram of 7 Oct (2.3.1 f. 22r) and
    Diago's No. 306 (2.3.2 f. 92r): 553 words, 547 certain, 6 probable.
  - Clave No. 2: Nos. 181, 16, 14869, 14671, 14573, 1639, 16783, Rodríguez's 28-group telegram (2.4.1 f. 29r), #18025 (3.1.4
    ff. 178r-179r): 306 words, 302 certain, 3 probable, 1 unresolved.
  - Clave No. 1: Tunja No. 359 (3.1.4 f. 178r), Lara's ratings: 33 words, 29 certain, 3 probable, 1 unresolved.
  - No. 181 (Clave No. 2) and its repeat No. 189 (1931 key) give the same text; No. 468 agrees with its clear f. 27r (0.983).
- Not cipher: 2.4.1 ff. 5r, 9r, 20r, 21r (clear). Not yet done: 2.3.2 ff. 75r-76r and 2.4.1 f. 46r (Clave No. 1), 2.2.1 f. 4r
  (unidentified key). Fifteen doubtful signs (blots, over-strikes, handwriting) were proofread by Brice Dudout on
  9 Dec 2026 (proofreading_c03.txt): ten confirmed, four letters corrected (no change of reading class), one word downgraded:
  No. 359 '01' is really 01 (= s), so 'dirigido' is now {probable}. Lot 2: 892 words, 878 certain, 12 probable, 2 unresolved.
