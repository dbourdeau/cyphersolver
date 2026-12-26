# Cipher leaf from the papers of Leona Vicario, "Mexico 23 de Mayo"

Status: read in part (26 December 2026). 12 of 18 words (66.7%) stand as the signs give them; the other six need a sign that does not fit the key, or one that is missing. A person has now looked at the open signs, and the printed plate gives no more. The original leaf is not located.
Key state: recovered. The order of the signs is on the plate; the letters were supplied.

Facsimile in Genaro García, *Leona Vicario, heroína insurgente* (Mexico, 1910), p. 109, "Clave y cifras encontradas entre los papeles de Leona Vicario"; [modern reissue](https://www.tese.edu.mx/documentos2004/13446_WBJWJBV.pdf), PDF pages 116 and 117. Not in the catalogue. The year on the leaf is struck out; the folder is named after the trial of 1813. The archive of the original is not named there. No image is copied here.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](texts/leaf_decryption.txt) · [Spanish](texts/leaf_reading.md) · [English](texts/leaf_translation.md) · [script](verification/reproduce_post.py)

## What it says

A sentence about hope, not a message: when will the heavens wish my hopes to be turned into possessions? I believe never. From the second line on it has the rhythm and rhyme of a seguidilla (*trasformen*, *posesiones*). The verse was not found in print.

## Who wrote it

Not known. In the trial papers (García, *Documentos históricos mexicanos*, vol. V, pp. 24, 30-31, 35, as cited by the contributor) Leona Vicario says that a ciphered paper is in the hand of Mariana Fernández, who says that she invented the ciphers for amusement. Whether that is this leaf is not established.

## Key

One sign for one letter, a to z. García prints two alphabets with letters on p. 109; they do not read this leaf. On p. 110, top right, a row of 11 and 12 signs stands without letters. The letters a to z laid on that row in order read the left column. The right column of the leaf is practice of the same signs, not text.

Open points of the key: two signs for o; x stands before u; b, g, h, j, x and z hardly occur in the text.

## Evidence

- Two AI readers copied the signs: 81 places agree, 8 differ, 3 were seen by one only. The key fits 80 of 90 signs of the first and 84 of 91 of the second. The second knew the hypothesis.
- The row was seen before the signs were read, so its order supports the reading but is not a separate test. No statistical control was run.
- The review ran the script again with the same counts and looked at both plates: the shapes and the row are as described. It did not copy all the signs again.
- Andrew Sabo looked at the doubtful signs on 26 December 2026, on enlarged crops of the book plate and of the Casasola photograph (INAH inv. 180508), with a general knowledge of the reading. Not a palaeographer. The answers are in the next section. The other signs have not been checked by a person.

## A person's look at the doubtful signs (26 December 2026)

| Sign | Seen | Effect |
|---|---|---|
| line 1, sign 3 | inverted v with a dot under the left foot | as copied; does not fit the a of *quanto* |
| line 1, sign 5 | two crossbars, a small dot left of the upper one | as copied by reader 1; not a t by the key |
| line 2, sign 3 | inverted v with a dot above | as copied; does not fit the a of *quando* |
| line 2, sign 5 | no foot bar, the same as the l signs of line 3 | by the key l, as reader 2 has it; *quando* has two doubtful signs |
| line 2, sign 7 | a dot at the foot | speaks for q in *querran*, as reader 2 has it |
| line 2, blot | probably ink where two signs touch | not a sign |
| line 5, start | three dots, no stroke | the t of *todas* is supplied, not seen |
| line 5, sign 2 | a heavier foot than the plain uprights | d, as copied |
| line 7 | 9 signs counted; the two readers have 13 | not resolved |

The count of words does not change.

## The second alphabet

The same plate p. 110 holds nine lines (*Cazador ... no caces en las cumbres*) and six lines (*Estimado hermano*) in a related second alphabet. That is another key, in its own folder: [`vicario1813b`](../vicario1813b/NOTES.md).

## Prior work

García prints no reading. Klaus Schmeh showed the leaf in 2021 without a solution. The replies under a post of INEHRM (April 2020) were not seen. DECODE was not searched for it.

## Transcription doubts

- line 1, signs 3 and 5: *quanto* needs a and t - read: T and qq or t; checked: image, decode, independent transcription; open.
- line 2, signs 3 and 7: *quando* needs a, *querran* needs q - read: ci, bb or rr; checked: image (a person's look, above), decode, independent transcription; open.
- line 5: the t of *todas* is not on the plate - read: odas; checked: image (a person's look: three dots only), decode, independent transcription.
- line 7: an extra v before *nunca*, and its first n read as A or H - read: v A or v H; checked: image (second AI reader), decode, independent transcription; open.

## Remaining gaps

- quanto, qu, quando, querran, todas, nunca - blocker: needs-physical-access (the printed plate is coarse; dots are one to three pixels, and the original leaf is not located)

## Escalation

- [x] siblings: the second alphabet of p. 110 is related, and does not settle these signs
- [x] clear-pages: none; the clear copy made for the judge in 1813 was not found
- [x] known-keys: the two lettered alphabets of p. 109 do not fit
- [x] print: García 1910, Schmeh 2021: no reading
- [x] key-rebuild: complete for the letters used
- [x] retry: two further readings of line 2 on 25 December, a person's look at the open signs on 26 December

## Provenance and licence

Transcription, key, reading and script: Andrew Sabo with Claude agents, issue #3917; text CC BY 4.0, script MIT. Words counted again in the review.
