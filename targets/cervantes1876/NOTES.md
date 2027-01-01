# Julio M. Cervantes, Querétaro, to the Minister of War, 1 September 1876 (not in the catalogue)

Status: read in part. 15 of 18 cipher words whole (83.3%); every letter has a value. The three holes are slips in the telegram itself: "overa", "villaseñon", "nosotrod".

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Key and full reading by warrofua with Anthropic Claude (issue #4029; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026). This project had found the telegram and read three of the seven passages on 21 Dec 2026 (`research/hunt_2026-12-21/digital/held.json`).

## What it is

AHSEDENA, Operaciones Militares, exp. XI/481.4/11632, PDF pp. 20-21, https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11632.pdf#page=20. A telegram, partly in clear, with seven passages in cipher: 111 signs, 96 letters and 15 word spaces. General Mariano Escobedo had become Minister of War the day before.

## The key

A square of 25 letters in the order of the alphabet (without k and w, with ñ). The figure 5 to 1 gives the place in the row; the small letter gives the row: none a-e, d f-j, x l-o, n p-t, g u-z. 7g, 8r and 9m are word spaces. It is the square of [escobedo1876](../escobedo1876/NOTES.md) (printed by Roberto Narváez in 2015) with other labels. Nine letters do not occur in this telegram; their values follow from the order of the square.

## Checks

- PDF p. 20 was compared with the transcription in the review: all seven passages agree. P. 21 (the end of the telegram, in clear) was not viewed closely.
- `decode.py` gives the seven passages.
- All 14,400 squares of this kind were scored in the review with a 4-letter model of Spanish: this key is first (-141), the next -251. For four shuffles of the same signs the best was -311.
- Not checked: Narváez, Criptografía diplomática, política y militar en México.

## Names

Olvera is a correction; General Rafael Olvera and a Captain Olvera are both possible. Villaseñor is probably Francisco Villaseñor, governor of Querétaro. The telegram does not say what was suspended, or nine of what.

## Transcription doubts

- passage 6, first 3x of "connosotrod" - read: 3x; checked: image, decode; the x stands over another sign.

## Remaining gaps

- passage 1 "overa" - blocker: needs-physical-access: slip in the telegram; the sign for l seems left out; Olvera by the sense
- passage 3 "villaseñon" - blocker: needs-physical-access: slip in the telegram; 3x (n) for 3n (r)
- passage 6 "nosotrod" - blocker: needs-physical-access: slip in the telegram; 2 (d) for 2n (s)

## Escalation

- [x] siblings: catalogue 11501 (Cervantes, 27 October 1876) is in another cipher.
- [x] clear-pages: the clear words of the telegram.
- [x] known-keys: the square of Escobedo with other labels.
- [x] print: Narváez 2015 does not treat it; nothing else found.
- [x] key-rebuild: complete.
- [x] retry: done with the image.
- [ ] physical: the sender's draft, if one is kept, would show the three words.
