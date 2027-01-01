# fuero1876sep: General Carlos Fuero, Saltillo and Monterrey, to the Minister of War, September–October 1876 (catalogue 13031)

Status: **in progress** (decoded, not read: 49 of 93 cipher words, 52.7 %, over five telegrams). No page: under 60 %.

31 December 2026: 1 more telegram (issue #5730; 1 decoded, not read), in the section "One more telegram, 16 October 1876".

30 December 2026: Joshua Farrow (issue #5538) found the rule of the key. It corrects four letters of the table and gives most of the words that were garbled here before. The count by words is about the same (43 of 83 before), because many words still have a wrong letter on the only sheets we have.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [count](count.py)

## Provenance and images
- Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/11631, PDF pp. 74, 77-78 and 96; exp. XI/481.4/11510, PDF pp. 165 and 175, with the draft answer on p. 176. On Memórica México; linked in [sources.tsv](sources.tsv), not copied.

| telegram | place, date | sheet | letters | cipher words | from the key |
|---|---|---|---|---|---|
| 1 | Saltillo, 1876-09-08 | 11631 p. 74 | 102 | 26 | 18 |
| 2 | Saltillo, 1876-09-12 | 11631 p. 78 | 142 | 31 | 18 |
| 3 | Monterrey, 1876-10-16 | 11631 p. 96 | 38 | 6 | 3 |
| 4 | Monterrey, 1876-10-16 | 11510 p. 165 | 64 | 13 | 5 |
| 5 | Monterrey, 1876-10-24 | 11510 p. 175 | 104 | 17 | 5 |
| all | | | 450 | 93 | 49 |

A word counts only when the key gives it with no wrong, missing or extra letter.

## The key

One letter for one letter, 25 letters (no *k*, no *w*). The letters of FUERO, with *u* written *v* (*e, f, o, r, v*), stand for themselves. The other 20 move five places on in the alphabet:

| clear | a | b | c | d | e | f | g | h | i | j | l | m | n | ñ | o | p | q | r | s | t | u | v | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cipher | h | i | j | l | e | f | m | n | ñ | p | q | s | t | u | o | x | y | r | z | a | b | v | c | d | g |

The table of 28 December 2026 had *f = c, j = q, p = f, y = j* and no *u*. The cause was the copy: a letter like a long *f* without a cross stroke was entered as *f*. It is a *j*. On 11510 p. 175 the *j* has its dot, and a crossed *f* stands beside it. Four values (*c, g, u, y*) rest on the rule: they occur only in words with another slip.

That *e, f, o, r, v* spell FUERO is the contributor's reading of the rule. The sheets do not say so.

The number key of Fuero's telegram of 1 January 1876 (targets/fuero1876, catalogue 11500) is another one.

## What changed in the reading

- Telegram 3: *para apoderarse de la fami[li]a de usted* (to seize your family), not *capital del estado*.
- Telegram 5: *[?] Yg[l]esias para Gua[n]ajua[to] de acuerdo con Antillon que juicio se ha f[o]rmado V. de él*; *Conducta de [B]uz[o] sospechosa tambien*.
- *Buzo* is supported from outside the cipher: Escobedo's draft answer on the next sheet (p. 176) says *Buso se fué bien*. It also names Bustillos.
- *v d e* (11510 p. 175) and *c o n* (p. 165) are clear words and were taken out of the cipher.

## Slips

Many letters are wrong on the sheets, *l* for *t* and *j* for *ñ* more than others. The contributor explains several by the signs of American Morse. We did not test that. 11510 p. 165 has the pencil note *Se está rectificando*.

## Transcription doubts

- 11510 p. 165, *China*, fourth letter - read: t; checked: image, decode; an *l* with a bar above it.
- 11510 p. 165, *este*, last letter - read: e; checked: image, decode; could be *l*, as the contributor has it.
- 11510 p. 175, first letter of *Buzo* - read: a; checked: image, decode; a letter with a mark above, *a* or *i* (*i* would give *b*).
- 11510 p. 175, *Guanajuato*, fourth letter - read: f; checked: image, decode; could be *t*, which would be right.
- 11510 p. 175, *diciendo* - read: l j j ñ e t e o; checked: image; the contributor has an *r* after the *e*, which is not on the sheet.
- 11631 p. 78, second letter of the first run - read: f; checked: image; *f* or *p*.
- 11631 p. 78, *del gobierno* - read: l i q; checked: image; the second letter could be *e*.
- 11631 p. 74, *de* before *una* - read: l; checked: image, decode; written over in thick ink.

## Statistical control
- `control.py`, 5,000 random permutations of the key's plaintext letters, Spanish trigrams (lang/lexicons/es.json.gz): real -9.1036, mean of the others -12.4690 ± 0.4168, best -10.8662; none as high.

## What was checked
- docs/_replay.py reproduces the reading with every difference marked. It counts each unread letter as a word of its own, so its word count (115) is not ours.
- 30 December 2026 (review, AI agent): the rule gives all 25 values of the contributor's table; all six sheets and p. 176 seen on the scans and compared with both copies; the counts made again by script. The contributor counts 48 of 93: *este* is whole in our copy.
- The five telegrams were compared with the scans before, on 29 December 2026. That comparison entered the *j* as *f*.
- No person has checked the images or the text.

## One more telegram, 16 October 1876 (issue #5730)

Added on 31 December 2026 from issue #5730 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5730.md) · [English](translation_5730.md) · [transcription](transcription_5730.txt) · [word by word](words_5730.tsv) · [check](decode_5730.py)

It has no clear copy. It is read with the key of this folder as Joshua Farrow set it right (issue #5538): 12 of 23 words are exact, so it is decoded, not read.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11364 p. 129](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11364.pdf#page=129) | Gen. C. Fuero to the Minister of War | Monterrey, 16 October 1876 | none | 130 | 23 | 12 | 0 | 11 | decoded, not read |

Together: 130 signs, 23 cipher words, 12 from the key, 0 more from a clear text of the time, 11 holes (12 of 23, 52.2%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11364 p. 129: *no* (do) hole, *haga* (hjgj) hole, *nombre* (mbre) hole, *cuanto* (cuango) hole, *persona* (persoa) hole, *intereses* (cdteresne) hole, *nación* (cioh) hole, *luchando* (luchand) hole, *miseria* (mcseria) hole, *grandes* (grundes) hole, *cantidades* (cantdades) hole

Checks:

- The key was run over all the signs by script (decode_5730.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5730): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps
- eight passages with no reading (11631 p. 74: after *callendo*; p. 78: *sñrñe*, *jsh*; 11510 p. 165: *c*, *vhnh*, *zelar*; p. 175: *hñhze*, *hahppche*) and small words that are guessed - blocker: workable; the sheet of p. 165 has the note *Se está rectificando*, so a corrected copy may exist.
- the other words with a wrong, missing or extra letter - blocker: illegible; the slips stand on the only copies.
- 11364 p. 129: 11 of 23 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.

## Escalation
- [x] siblings: fuero1876 (1 January 1876) has another key, in figures.
- [x] clear-pages: no decipherment on the sheets; the draft answer to telegram 5 (11510 p. 176) gives two names.
- [x] known-keys: compared with the key tables of the Mexican folders (review, 28 December 2026): none is the same.
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] key-rebuild: the rule gives every letter.
- [ ] retry: search expediente 11510 for the corrected copy of p. 165.

## Credit
- Feng-Yi (Hamilton) Wang, with Gemini (28 December 2026): first copy, the table without the rule, first reading.
- Joshua Farrow (issue #5538, 30 December 2026; CC BY 4.0): second copy, the rule of the key, the new reading, the answer on p. 176.
- The project had noted the key on 23 December 2026 (catalogue 13031, `vetting.key_held`), without publishing it.
