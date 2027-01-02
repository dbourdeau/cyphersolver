# bergeyck1676: the baron of Bergeyck, Madrid, to the Duke of Villahermosa, June to November 1676, five letters in French (BNE Mss/2413)

Status: no write-up (2 January 2027). Already solved at the time: each of the five letters has its clear copy or its decipherment in the same volume. New here are the key and the list of the letters; no text is a new reading. Carlos Ortega (coforfe), with Claude, issue #6033, 1 January 2027; texts CC BY 4.0, programs MIT, repository [carta-bergeyck-1676](https://github.com/coforfe/carta-bergeyck-1676). Method: key recovered based on adjacent plaintext.
Catalogue: none.

## The letters

Biblioteca Nacional de España, Mss/2413 (letters to the Duke of Villahermosa, governor of the Spanish Netherlands), [BNE Digital](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=78). Image N, right half, is f. N-3.

| letter | cipher | clear copy of the time | copied here |
|---|---|---|---|
| Madrid, 3 June 1676 | ff. 17r-20v | ff. 5r-9r | no |
| Madrid, 1 July 1676 | f. 75r and after | f. 107r and after | two passages, ff. 75v-76r |
| El Escorial, 22 October 1676 | ff. 208r-212r | ff. 204r-207r | the parts in cipher |
| November 1676 | ff. 258r-261r | f. 262r and after | no |
| signed by Bergeyck, in the volume after the one before | images 268 (right) to 270 (left) | beside the two struck-out blocks of cipher | no |

All seen by the contributor in the viewer. No image is in this folder, and none was opened in the review.

## What the copied parts say

- **1 July.** Bergeyck writes of Brabant and Flanders, two thirds of the country, and of saving "the first town of the Low Countries". He sends a copy of the memorial that he has given to the King. In the clear copy he also says, as the contributor reports (f. 108r), that he had asked Borja to put it in cipher for him. That memorial is in Borja's cipher (ff. 91r-96v): see [borja1675](../borja1675/NOTES.md).
- **22 October.** The Duke can no longer answer for the Low Countries without money and troops. Bergeyck has got no more than seventy thousand escudos, until the fleet comes. He reports on the men at court: the Constable sees that he has no part in the business of the cabinet, which Valenzuela keeps for himself.

## The cipher

- Numbers in rows of five, a consonant with a, e, i, o, u: 35-39 *la le li lo lu*, 130-134 *ra re ri ro ru*; a few rows give a vowel with its consonant (65 *as*, 66 *es*).
- A vowel and a consonant written together are one letter: `of` r, `uf` s, `ag` t, `ud` n. Single letters and the numbers 18 to 24 are letters too.
- Numbers from 154 to 282 are words and names: 162 *Flandre*, 241 *Roy*, 249 *S.M.*
- 269 to 281 are names that Bergeyck gives himself, in clear, in the margin of f. 107r: 269 and 270 Valenzuela, 271 and 272 Borja, 276 and 277 Don Juan.
- 105, 107, 108 and the numbers above 282 seem to have no meaning. This is a reading of the pattern and is only probable. 282 itself is a name, *Eguia*.

It is not the cipher of borja1675: there the signs have other values (comparison by the contributor).

`key.tsv`, 199 signs, each with its status:

| status | signs | meaning |
|---|---|---|
| seen | 152 | seen beside the clear copy of 22 October 1676 |
| row | 30 | completed from the series, never seen |
| sender | 13 | named by Bergeyck in the margin of f. 107r |
| probable | 4 | 105, 107 and 108 without meaning; 231 *Provinces*, from one place of 1 July |

231 and 108 were not in the contributor's closed table. They were added here after his test.

## How sure is the key

- **The contributor's test.** He closed the table on 31 December 2026 and applied it on 1 January 2027 to the two passages of 1 July, 175 signs. 234 of the 244 letters that it gives (95.9%) are in the clear copy in the same order; the best of 1,000 shuffled tables gives 47.8%. He copied the signs after he had seen the clear copy, so it tests the table, not a blind reading. Signs without a value are left out of the figure. These two figures were not counted again in the review.
- **Our check.** `decode.py` writes the output of `key.tsv` (`key_output_1676-07-01.txt`, `key_output_1676-10-22.txt`). In the passages of 1 July 13 of 175 signs have no value, in those of 22 October 6 of 1,804. F. 76r, which was not used for the table, gives `se co u ru e t sa u ve`, `la p re me e re vi l du pa is ba s` and `me mo ri al que ja y p re se n te a u [Roy]`: *secouru et sauve ... la premiere ville du pays bas ... Memorial que j'ay presente au Roy* in the clear copy.

## Transcription doubts

- `er?`, `eu?`, `os?` (1 July, ff. 75v-76r) - read: no value; checked: image (contributor), decode; doubtful signs.
- `15`, `16`, `81`, `141`, `167`, `170` (22 October, once each) - read: no value; checked: decode.

## Remaining gaps

- The letter of 3 June, the two of November and the rest of 1 July are not copied. Blocker: workable. The letter of 3 June is long and would test the rows and the signs without meaning.
- The ends of the lines in the binding on the versos. Blocker: needs-physical-access; the clear copies give the text.
- The images against the copies. Blocker: workable; one AI agent made them, and no person has checked.

## Escalation

- [x] siblings: the volume searched by the contributor; the petition of 1676 in it is in Borja's cipher
- [x] clear-pages: the clear copies of the time
- [x] known-keys: borja1675 compared by the contributor; the other key tables of this repository were not compared
- [ ] print: not searched
- [x] key-rebuild: the table of 22 October
- [ ] retry: the other three letters

## Prior work

No catalogue or leads entry names these letters. No search of the literature or of DECODE for them is recorded.

## Credits

The clear copies of the time. Brice Dudout found the correspondence of the Duke of Villahermosa in cipher (as credited in borja1675). Carlos Ortega found these five letters, copied two in part, and made and tested the key.

## Files

`transcription_1676-10-22.txt`, `clear_1676-10-22.txt`, `transcription_1676-07-01.txt`, `clear_1676-07-01.txt`, `test_contributor.py` and `test_result.json` (his; the script is made for the layout of his repository and does not run here), `key.tsv`, `decode.py`, `key_output_*.txt`, `translation_1676-07-01.md` (ours).
