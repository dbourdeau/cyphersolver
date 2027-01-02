# galindo1915: Colonel R. N. Galindo, Orizaba, to General A. Millán, Gardel, 1915 (catalogue 11496): decoded, not read

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/316, vol. I, PDF p. 61-62. The scans are linked, not copied.

**Decoded, not read.** The key is recovered, but only 4 of 9 cipher words come from it without a slip or a doubtful figure (44 %).

[Proposed text](texts/t1_reading.md) ([scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_316_1.pdf#page=61))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Telegram, PDF p. 61-62 | 50 | 9 | 4 | 5 | 0 |

Sure: *guarnición, carece, con, diez*. In English the proposed text says that the garrison lacks .30-30 ammunition and that there are soldiers with ten cartridges.

## Key
Four runs of the alphabet a to z over the numbers 1-26, 27-52, 53-78 and 79-100 (00 = 100), starting at 1 = n, 27 = h, 53 = v, 79 = y. Full list in [key.tsv](key.tsv). Same table as carranza1915 (Prabal Gupta, 8 Nov 2026) and aguilar1915, with other starting letters.

Found by Bernardo Montalvo with a search over the four starting letters. In review another program and another language model gave the same four letters from the numbers alone.

Somebody wrote faint letters over the first eleven groups. The o over 72 is clear and is the letter of this key; the sign over 71 can be n or u (the key gives n); the others are not clear. No other page of the telegram has letters.

## The restored words
- *parque* (ammunition) - the form gives *caroue*: `83 81 75 95 78 62`. Two figures differ from the spelling with this key: 83 for 73 (p) and 95 for 97 (q). Montalvo proposed *cartuchos* here; that needs nine letters, and the form has six before `30 30`.
- *30-30* - `30 30` gives *kk*. We take it as the plain number, the calibre of the .30-30 carbine. A proposal, from the sense only.
- *hay* - the first group is 21 (h) or 31 (l).
- *soldado* - 46 (a) for 49 (d).
- *cartuchos* - 48 (c) for 78 (u); the h is 21 or 31.

## Transcription doubts
- `31?` (line 4, before 14) - read: 31, may be 21; checked: image, decode
- `31?` (last line) - read: 31, may be 21; checked: image, decode
- `77` (last line, first group) - read: 77, clear; checked: image, decode; Montalvo had 47
- the day - read: 3 or 5, with no month or year on the form; checked: image; January 1915 is the catalogue's date

## Remaining gaps
- parque, 30-30, hay, soldado, cartuchos - blocker: no-key-material; the figures on the form do not give the letters; the sender's draft is not in the file

## Escalation
- [x] siblings - pp. 60, 68, 78, 81 and 95 of the volume use other starting letters
- [x] clear-pages - pp. 61-62 opened; Montalvo's survey of the volume found no clear text
- [x] known-keys - same table as aguilar1915, other starting letters
- [n/a] print - not searched beyond the catalogue's check of 21 Dec 2026
- [x] key-rebuild - the table is regular and complete
- [x] retry - transcribed again from the scan in review: three groups changed or marked against Montalvo's

## Prior work
Catalogue 11496 (check of 21 Dec 2026): no decipherment known. No claim of a first reading.

## Credit
Catalogue entry: Daniel Bourdeau's vetting pass. Bernardo Montalvo (0xmontalvo), issue #3250: transcription, key and first proposed text, made with Claude. The transcription, key and first reading are taken from Bernardo Montalvo, Zenodo, https://doi.org/10.5281/zenodo.25546104, CC BY 4.0. Review: second transcription, *parque 30-30*.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [R. N. Galindo to A. Millán, January 1915](https://www.ww1ciphers.com/m/15262) (his count: 50 of 50 (deciphered)). 50% of his words stand without brackets; our key on our transcription gives 50% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [R. N. Galindo to A. Millán, January 1915](https://www.ww1ciphers.com/m/15262). 50% of the words of his text stand without brackets. Our own key on our own transcription gives 50% letter for letter. State kept: no more sure words than ours.
