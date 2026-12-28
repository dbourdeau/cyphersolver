# Brief of Pius IV on Navarre, 17 July 1561, in a Spanish cipher copy

Status: read. 1,384 of 1,416 words (97.7%) as the key gives them; the other 32 are slips of the copyist.
Key state: recovered in full for the signs used.

Catalogue 2860. Fundación Hospital de Benasque, Fundación Alcort, ES/FHB - CD/ALCORT/D/0055 ([DARA](https://dara.aragon.es/opac/app/item?i=764905), [PDF](https://opacaraimagenes.aragon.es/ba/c9/FHB_CD_ALCORT_D_0055.pdf)), six leaves, wholly in cipher. The images are CC BY-NC-SA 4.0 and are linked, not copied. The archive dates the piece to the 17th century; the text is of 1561 and the copy is later than 17 July 1561.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](texts/brief_decryption.txt) · [Latin and Spanish](texts/brief_reading.md) · [English](texts/brief_translation.md)

## What it says

In December 1560 Pius IV received the obedience of Antoine de Bourbon, duke of Vendôme, and Jeanne d'Albret as King and Queen of Navarre, in the *Sala Regia*. Philip II of Spain held most of that kingdom. The brief, "ad futuram rei memoriam", declares that the ceremony takes nothing away from Philip's rights.

It contains the record of a notary, Alessandro Peregrino, of 14 December 1560: first the Pope's protest in his private chamber, then the public consistory, with the opening of the oration of Marc-Antoine Muret and the answer of the secretary Antonio Fiordibello. A heading in Spanish and a note on the back say that this is a copy ("copia del breve").

## Key

A syllable is a consonant sign with a mark for the vowel.

- Bases: 1 b, 0 c, 4 d, 7 f, 8 g, 9 h, 12 l, 13 m, 14 n, 17 p, 18 qu, 19 r, 20 s, 21 t, 22 u/v, x, y; vowels alone 2 or L a, S e, 10 i, 15 o.
- Groups: p pr, P/ pl, b br, B bl, c cr, C cl, d dr, fr, f fl, g gr, t tr.
- Vowel marks after the base: p a, + e, - i, 6 o, ' u.
- Signs struck through with a cross are nulls or cancelled (121).
- Dates, *D.* and *etc.* stand in clear.

## How it was found

Lance Skarada recovered the key from pages 9 and 10 alone (806 signs), with a search over consonant and vowel signs scored with Latin letter groups. The contributor reports tests with shuffled signs and with half of the text; the review did not repeat them. The rest of the pages then opened with the same key.

## What was checked

- The review of 21 December 2026 wrote its own parser from the description of the key. All 304 lines give the contributor's text: 5,220 signs and 121 nulls, none left over. `decode.py` does the same.
- Compared with the scan: the heading and first line of page 1, and the date and signature on page 10. The review did not compare pages 2 to 9 sign by sign.
- Nithin Nagarajan, with Claude, had 530 signs copied blind from the scan (page 1, heading and lines 1-7; page 5, lines 1-4; page 9, lines 1-19) and the key sought again from them (issue #4496, 27 December 2026). The same system came out, and every value found agrees with `key.tsv`; the marks for *e* and *i* were first taken for one, and b, g, h, x, L and the consonant groups were not found. 477 of the 530 signs agree (90%). On a second look nearly all the differences go the way of the transcription here, and none is a correction. By that check *contiget* and *lemonicensis* are real slips of the copyist.
- Dates and names fit: 14 December 1560 was a Saturday, and 17 July 1561 is in the second year of Pius IV.

## Prior work

No decipherment of this copy was found (catalogue vetting; GitHub). The key sheet D/0042 of the same papers does not fit (Brice Dudout, issue #779). The Latin text of the brief may well survive in clear, in Rome or Simancas; no edition was searched for. Muret's oration is in print, and only its first words are quoted here. So only the decipherment of this copy is new.

## Transcription doubts

- P12_ADDR02, two struck signs before *Pio* - read: nulls; checked: image (contributor), decode; an abbreviated title (*Nro Sr*) is possible.
- P04_L17, a sign lost in a fold inside *contrariis* - read: null; checked: image (contributor), decode.
- slips of the copyist, all as written - read: sper (twice), ilorm, ixta, nlli, descernit, poit, sel, huismodi, admiteretr, sblata, sengulis, snctitatis, lemonicensis, nfrascripti, udelicet, fitque, heritque, filiose eese, iris, el (et), hbidem, fuerunnt, ioande, aga (una), siqnoque, isce, lavelinun, contiget, fust, maiesstad; checked: image (contributor), decode.

- P09_L18, *fust* - read: 7' 20 21; checked: image (issue #4496), decode; the second sign may be 10, which would give *fuit*; not settled at this resolution, still counted as a slip.
- P05_L26, *udelicet* - read: 22; checked: image (issue #4496), decode; perhaps 22-, which would give *videlicet*; still counted as a slip.

## Remaining gaps

- the 32 slips above - blocker: no-key-material (errors in the only copy; the sense is clear)

## Escalation

- [x] siblings: D/0056 and D/0086 of the same papers have other keys
- [x] clear-pages: none in the piece
- [x] known-keys: D/0042 does not fit
- [n/a] print: not needed for the reading; no edition of the brief was searched for
- [x] key-rebuild: complete for the signs used
- [x] retry: all pages transcribed, no sign left without a value

## Provenance and licence

Transcription, key, reading and translation: Lance Skarada with Antigravity (Gemini), issue #2958, CC BY 4.0 (github.com/lskarada/code-breaking). Texts laid out and words counted in the review.
