# corella1872: D. Corella, San Luis Potosí, to the Minister of War, cipher telegram of 5 January 1872

Status: in progress. The write-up was held back on 22 Dec 2026: 16 of the 23 open code places are five repeated codes (61, 62, 114, 151, 179) whose values (*de*, *del*, *la*, *por*, *que*) fit wherever they occur, so rebuilding them from context is workable and comes next; then a same-key search in SEDENA files of 1871-72 other than 10846.
State so far: read in part. 49 of 75 word places (65.3%) are read by the strict count of the read bar. Of the words spelt out in letter numbers, 49 of 52 (94.2%) are exactly what the key gives and 3 need a correction. The telegram also uses code numbers above 29 for short words and names: 23 places, 13 different numbers, none known; they are left as `[..]` and count as holes.
Method: key recovered from ciphertext-only (crib from the clear words; the consonants run backwards through the alphabet).
Catalogue: 11476.

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional, Fondo Operaciones Militares, exp. XI/481.4/10846 ("Telegramas rezagados en cifra", Ministerio de Guerra y Marina). [Scan (PDF)](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10846.pdf), PDF 25-26. Telégrafo del Supremo Gobierno form, deposited at Potosí on 5 January 1872, received in Mexico City at 4.45 p.m., to the Minister of War, signed D. Corella. 307 numbers in 9 cipher runs between clear words.

## What it says, and why it matters

January 1872 is the middle of the La Noria rising, Porfirio Díaz's revolt against President Juárez (November 1871 - 1872). Corella reports from San Luis Potosí that he sent a column of seven hundred and some men toward Venado to drive off the bands roaming the district and let forage be brought in. The column marched back in the night on reports it received; the infantry scouts lost their way, the troops fired on each other, and in the confusion 130 men of the 14th and 70 (?) of the 3rd ran off, which Corella puts down to "the clumsiness of a commander". He sends General Cepeda to reinforce the post at La Estanzuela. It is a report of a night skirmish turned rout, sent in cipher because it was bad news.

## The cipher

Numbers 1-29 are letters. The consonants run backwards through the Spanish alphabet from 3: z 3, y 4, x 5, v 7, t 8, s 9, r 10, q 11, p 12, n 14, m 15, ll 16, l 17, h 19, g 20, f 21, d 22, c 25, b 26 (6, 13, 18 and 24 unused here, by the order w, ñ, j, ch). The vowels have places of their own: o 1, u 2, i 23, e 27, a 28 and 29. Numbers above 29 (58 to 215) are code words; from the context 61 is probably *de*, 62 *del*, 114 *la*, 151 *por*, 179 *que*, and 215 the syllable *um* in *col-215-na*, *columna*; none is certain and all are left as holes in the reading.

## How it was read

1. Crib: between *Ayer por la tarde y* and *en la misma noche* the twelve numbers 25.1.14.8.10.28.15.28.10.25.19.1 have the pattern of *contramarchó* (c o n t r a m a r c h o), which gave eight letters.
2. With those letters, *hombres*, *caballería*, *rompieron el fuego* and *torpeza* followed, and the consonants were seen to run backwards in order; the rest of the table followed from that order and the words.
3. `control.py`: the key scores -2.578 against a mean of -4.999 and a best of -3.610 for 5,000 shufflings of its letters among its numbers (z = 5.6).

Transcription by Anthropic Claude from the PDF at 150 dpi. One reader, not blind. No check by a person.

## Statistical validation

`docs/_validate.py` (22 Dec 2026), on `validation.tsv` (283 numbers with a letter value, 25 different numbers; the key's own output, corrections not used; written by `mk_validation.py`), model es-modern: **pass**. The key scores -2.159 per letter; 200 random keys of the same kind average -7.269 (z = 6.4); keys fitted to shuffled text reach -3.567 at best. The test was run after the reading and is not a held-out test. It supports the key, not the open code numbers or the corrected words.

## Transcription doubts

- `c.p25` "setecientos", 27.25.23 - read: `25`; the first transcription had 28, corrected in the review of PR #3163 on an enlarged image; checked: image, enlarged crop, decode
- `c.p25` "Venad nado", 14.28.22.1 after *Venad* - read: `14.28.22.1`, as written; the sense wants *Venado* once; checked: image, decode
- `c.p25` "Gucione", 20.2.25.23.1.14.27, also on c.p26 - read: `20.2.25.23.1.14.27`, as written; a name not identified; checked: image, enlarged crop, decode
- `c.p26` "extravió", 16 - read: `16`; the sense wants 10 (*r*); checked: image, decode
- `c.p26` "confusión", 19 - read: `19`; the sense wants 14 (*n*); checked: image, decode
- `c.p26` "setenta", 14.8.28 - read: `8`; the first transcription had 7, corrected in the same review; checked: image, enlarged crop, decode
- `c.p26` "..", clear word before 25.27.22 - read: struck through, not legible; checked: image, decode (no letter numbers there)

## Remaining gaps

- code numbers 58, 61, 62, 84, 86, 108, 114, 121, 128, 151, 179, 189, 215 (23 places) - blocker: no-key-material; the code list is not in the folder; context senses given above, none certain
- "Gucione" - blocker: no-key-material; probably a name, not identified in the sources searched
- corrected words (3) - blocker: no-key-material; the numbers on the page are wrong and the draft is not in the folder

## Escalation

- [x] siblings -; the other cipher telegrams of exp. 10846 come from other senders (Escobedo, Corona, Carrillo, Guerra, Rocha, Ceballos) and use other systems
- [x] clear-pages -; all 39 pages of the folder looked at as contact sheets, no decipherment of this telegram
- [x] known-keys -; not the 1878-79 keys of Canales, Mier y Terán or Treviño
- [x] print -; see PRIOR_ART.md
- [x] key-rebuild -; every letter number that occurs has a value
- [x] retry -; every misfit looked at again on the image

## Reproduce

    python docs/_replay.py corella1872
    python targets/corella1872/control.py lang/lexicons/es.json.gz

## Credit

William L. L. Williams V directed the work; Anthropic Claude transcribed, read and wrote it up. The entry was found and vetted by the project's own sweep.
