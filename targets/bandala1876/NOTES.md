# Telegram in cipher signed A. Bandala, Querétaro, 3 November 1876 (catalogue 12189)

Status: read under the floor for short texts. 9 words, 7 whole, 2 holes: "habló" (one doubtful sign) and "sigue" (written "sige").

1 January 2027: 3 more telegrams (issue #5892; 3 read), in the section "Three more telegrams, August and September 1876: the "Clave Chavero"". All 4 texts of the folder: 4 read; 95 of 105 cipher words (90.5%).

Key and reading by warrofua with Anthropic Claude (issue #4021; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026). The telegram was found and entered in the catalogue by this project (hunt of 21-23 Dec 2026).

## What it is

AHSEDENA, Operaciones Militares, exp. XI/481.4/11355, PDF p. 293 (stamp 000225), https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11355.pdf#page=293. Lieutenant Colonel Abraham Bandala wired at noon the same day (p. 280) that the message in cipher over his name was put by a young man whom the minister had sent. The minister was General Mariano Escobedo.

## The key

One letter for one letter, and the letters change places in pairs: a-b, c-m, d-s, e-f, g-t, h-r, i-x, j-l, n-v, o-p, u-z. The letters q and y are left over; in the telegrams of 1876 added below they stand for themselves. A telegram of General Condey of 26 August 1876 is marked "Clave Chavero": that is the name of this key. Key recovered from the ciphertext alone.

What had kept it shut: the project's first copy had eight t. On the image four of them have a cross-bar (t = g) and four have none and a small closed foot (b = a).

## Reading

Llegó Meléndez sin novedad. [?Habló] conmigo. Sigo. Sig[u]e marcha.

Who Meléndez was is not known.

## Checks

- The page image (500 x 630 pixels) was enlarged in the review. The text agrees. The four signs with a cross-bar and the four without are as the issue says.
- `decode.py` gives the letters of the reading.
- A solver for paired alphabets (4-letter model of Spanish, 400 starts) run in the review gave the same text except that a and e change places ("llagomalandaysinnovedad..."); it scores -106 against -110 for the reading. Only the reading gives the words Meléndez and novedad. Ten shuffles of the same letters came no higher than -140 (60 starts each). So the text itself is safe, and the choice between a and e rests on the words.
- Not checked: whether a contemporary decipherment exists elsewhere. The author searched the Porfirio Díaz archive edition, vol. XIII, by machine.

## Transcription doubts

- line 2, sign after "h a" - read: aj; checked: image, decode; a tall sign that may be a and j together, or q. With aj the word is "habló".
- line 1, last sign - read: c; checked: image, decode; c gives the m of Meléndez, e would not.

## Three more telegrams, August and September 1876: the "Clave Chavero" (issue #5892)

Added on 1 January 2027 from issue #5892 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5892.md) · [English](translation_5892.md) · [transcription](transcription_5892.txt) · [word by word](words_5892.tsv) · [check](decode_5892.py) · [new signs](key_5892.tsv)

General A. J. Condey used this key at San Luis Potosí. One of them is marked "Clave Chavero" (contributor), which gives the key its name of the time. In them the letters *q* and *y* stand for themselves. None has a clear text. Condey's other telegrams are in another key: [condey1876](../condey1876/NOTES.md).

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11288 pp. 149-150](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11288.pdf#page=149) | Gen. A. J. Condey to the Minister of War | San Luis Potosí, 26 August 1876 | none | 216 | 43 | 39 | 0 | 4 | read |
| [11288 p. 148](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11288.pdf#page=148) | Gen. A. J. Condey to the Minister of War | San Luis Potosí, 26 August 1876 | none | 105 | 23 | 23 | 0 | 0 | read |
| [11266 p. 79](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11266.pdf#page=79) | Gen. A. J. Condey to the Minister of War | San Luis Potosí, 19 September 1876 | none | 141 | 30 | 26 | 0 | 4 | read |

Together: 462 signs, 96 cipher words, 88 from the key, 0 more from a clear text of the time, 8 holes (88 of 96, 91.7%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11288 pp. 149-150: *ciudadela* (ciudadelaa) hole, *Fresnillo* (frsnillo) hole, *del* (de) hole, *Zacatecas* (zacaaecas) hole
- 11266 p. 79: *la* (a) hole, *dieciocho* (diecsocho) hole, *podido* (pod?a) hole, *ninguno* (nim?uno) hole

Checks:

- The key was run over all the signs by script (decode_5892.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5892): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- line 2 "habló" - blocker: illegible: the scan is too small to settle the sign
- line 3 "sige" - blocker: needs-physical-access: slip in the telegram; the u is not in the cipher

## Escalation

- [x] siblings: the key does not read catalogue 11501, 12190 or 12192 (author's test).
- [x] clear-pages: pp. 280, 284 and 295 of the same file fit the text.
- [x] known-keys: the pairs of Ceballos (Narváez 2015) are others.
- [x] print: nothing found.
- [x] key-rebuild: complete but for q and y.
- [x] retry: done with the image.
- [ ] physical: a better photograph of p. 293 would settle the doubtful sign.
