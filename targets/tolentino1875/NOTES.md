# tolentino1875: General Tolentino, Tepic, to the Minister of War, 29 August, 6 and 14 September 1875

Status: read in part. Three telegrams: 29 August and 14 September 1875 are read with the help of clear texts of the time; 6 September is decoded, not read. Found and first decoded by Andrew Beling, with AI agents, 26 Dec 2026. The key alone gives 11 of 33 cipher words in the two telegrams of September (7 of 33 from the image alone); 4 of 14 on 6 September (2 from the image alone), 7 of 19 on 14 September (5). Since 1 January 2027 the clear text of the repeat of 21 September 1875 (issue #5895) gives ten more words of 14 September: 17 of 19. The message of 6 September is known whole from its repeat of 21 September in another key ([tolentino1875b](../tolentino1875b/NOTES.md)); its sentences here are built from that repeat, not from this key. The copies are full of wrong letters. On 6 September all the other words are mended and stay holes, on 14 September two; most mends have support from outside the telegram (the repeat for the first telegram, printed reports of the same fight in other words for the second). The place name of 14 September is *Ixcatón*, probably Ixcatán. The folder is offered as a first decoding and as key material: the key, its tests and the evidence for each word are below. No person has checked the images.

1 January 2027: 1 more telegram (issue #5895; 1 read), in the section "One more telegram in the mislaid key, 29 August 1875". All 3 texts of the folder: 2 read, 1 decoded, not read; 27 of 29 cipher words (93.1%), the decoded ones left out.

| | reading | English | output of the key | word by word | transcription |
|---|---|---|---|---|---|
| 6 September | [reading](reading_0906.md) | [English](translation_0906.md) | [decryption](decryption_0906.txt) | [words](words_0906.tsv) | [letters](transcription_0906.txt) |
| 14 September | [reading](reading_0914.md) | [English](translation_0914.md) | [decryption](decryption_0914.txt) | [words](words_0914.tsv) | [letters](transcription_0914.txt) |

[Key](key.tsv) · [second copy](transcription_second.txt) · [control](control.py) · [wrong letters](errors.py) · [place names](place.py)

**6 September.** Colonel Yparra asks to be separated from the 23rd, probably the battalion. His letter leaves tomorrow. If the Government says no, it had better summon the colonel to Mexico City by telegraph.

**14 September.** An auxiliary force from Ixcatón in the sierra, on its way to join an operation, attacked the federal garrison of Santiago (Ixcuintla) at six in the morning and was beaten. Tolentino asks for troops by way of La Yesca.

## The documents

- Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), exp. XI/481.4/10844, on Memórica: 6 September, [PDF p. 31](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=31); 14 September, [p. 28](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=28) and [p. 29](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=29). The scans are linked, not copied. Memórica serves the file as an open PDF, with no account or order; its terms ask that the source be cited and bar commercial and political use, and its records for other files of the series give "Uso educativo no comercial" (the record for 10844 was not seen). Nothing was signed or clicked to agree.
- Clerk's copies on forms of the government telegraph in the National Palace. The telegram of the 6th came in on the 13th at 6 p.m., that of the 14th on the 19th at 9.40 p.m.
- Marks that are not letters, on p. 31 (6 September): a small cross above the o that is the 3rd letter of line 3 (the 3rd of `mbobekr`) and above the o that is the 10th letter of line 4 (the 5th of `gkelolmfbe`), each a little above and to the right of its letter (both marked o's are smaller and darker than the others), and a capital M in the left margin beside line 4. We do not know who made them or why. Both marked o's give r, as the reading wants.
- Cipher words stand among clear words. On 6 September the letters stand apart, with no word division; elsewhere most words are divided.
- Not in the catalogue.

## Who could read them at the time

The ministry could not read the telegram of the 6th. Under it stands the draft of a reply signed Mejía (Ignacio Mejía, Minister of War):

> C. Gral. F. Tolentino. = Tepic Setbre 14 - Ayer recibí su telegr.a fha 6. Repítalo con la clave que tiene V. con el Sr. Presidente, pues la en que viene se ha estraviado.

(The second letter of *estraviado* is read s: a small pointed letter with no crossing stroke, like Mejía's s in *se* and *Presidente*. One of our three looks at it read x, and at this resolution x is not excluded, so the spelling may be *extraviado*.)

"Yesterday I received your telegram dated the 6th. Repeat it in the key that you have with the President, because the one it comes in has been mislaid." Tolentino did so on 21 September: [tolentino1875b](../tolentino1875b/NOTES.md). The telegram of the 14th is in the same lost key. No decipherment stands on it, and we do not know whether anyone in Mexico City read it.

## How the cipher works

One letter for one letter, in no order that we can see. The letter for *i* also stands for *y* (*Yparra*, *Yesca*).

| plain | a | c | d | e | i, y | l | n | o | p | r | s | t | u | x | f | g | m | q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cipher | l | m | h | k | f | r | e | b | a | o | g | d | i | x | *t* | *n* | *u* | *s* |

The last four, in italics, rest on mended words only: *fuerza*; *Santiago*, *persiguen*; *mañana*, *llame*; *tranquilidad*. No counted word uses them. Not known: b (*i* stands in *pueblos*, the letter for u), v (*o* stands in *evitar*, the letter for r), z (*x* in *fuerza*), ñ (the word *mañana* is garbled), ll (*e* in *llame*).

Example: `h k o o b d l h l` = d-e-r-r-o-t-a-d-a, *derrotada*.

**Cover words.** In the clear part some words do not mean what they say; see below. A pair of numbers stands for a number: *19, 16* is *veintitrés* in the repeat.

**Changed on 1 January 2027** by the clear text of the telegram of 29 August (issue #5895): `j` = f (*formada*, *fuerzas*) and `z` = z go into the key ([key_5895.tsv](key_5895.tsv)); `t` = f above rests on slips only. `n` = g and `u` = m are confirmed. Open: `s` is q in *tranquilidad* but m in *moverlas* and *elementos*; `u` is v in *moverlas*; `x` = z (*Fuerza*) is a doubt.

## How it was found, and could it be an accident?

By a search over all substitutions on the ciphertext alone, then by the sense of each word. [control.py](control.py) repeats it.

1. **Search.** On the 226 letters the best key of a free search scores -4.79 and gives the value of our key for 162 of 220 letters. On 40 shuffled copies, searched with the same effort (12 starts each), the best is -5.25 (mean -5.47, sd 0.09). The real text stands about 4.9 sd above the best shuffled copy and 7.4 sd above the mean: a wide margin.
2. **Parallel text, 6 September.** Eleven words of 6 September have the same number of letters in cipher as the words that the telegram of 21 September gives in clear or in its other key. Set letter against letter, one single key satisfies 56 of 70. The words of 21 September were used as its key gives them, not mended (so *coronel* enters as *corvnel*). With the letters shuffled 1,000 times it never satisfies more than 26.
   - The four words that stand in clear on 21 September (*solicita*, *accedía*, *pretención*, *instancia*) owe nothing to either key. Alone they give 29 of 34, against 17 at most with shuffled letters. This tests this key and the alignment of the two telegrams, not the second key.
3. **Parallel text, 14 September.** Three words that the printed clear telegram of 13 September shares with the cipher telegram (*restos*, *persiguen*, *tranquilidad*): 25 of 27, against 17 at most with shuffled letters. The print is a different message on the same fight (below), so these are shared words, not a clear text.

`docs/_validate.py` returns *pass*.

**What is independent.** The words that the second key gives (*carta*, *sale*, *mañana*, *se llame*, *a esa* ...) are not independent evidence for this key: the second key is itself tested against this one ([tolentino1875b](../tolentino1875b/NOTES.md)), so the two support each other. The evidence from outside both keys is the free search against its shuffled copies, the clear words of 21 September, the three words shared with the print, and `docs/_validate.py`.

## The two telegrams of 6 and 21 September, word by word

| 6 September (this key) | gives | 21 September (second key) | gives | |
|---|---|---|---|---|
| en `mlotl` | carfa | por `rogto` | **carta** | exact on the 21st |
| que `glrk` | **sale** | que `ioas` | **sale** | exact on both |
| `ulperl` | ma?nla | `bococo` | **manana** | exact on the 21st |
| `mbobekr` | **coronel** | `reglcsa` | corvnel | exact on the 6th; on the 21st an l written over another letter |
| `falool` | **iparra** | y `goggo` | rarra | exact on the 6th |
| `gbrfmfdl` | **solicita** | solicita | in clear | |
| `gkelolmfbe` | senaracion | `ispogortec` | separacton | a wrong letter in each, in different places |
| del 19, 16 | | `dsa lsxctotgsi` | del veintatres | one wrong letter |
| `lmmkhka` | accedep | accedía | in clear | |
| `u lokdkemfde` | m aretencitn | su pretencion | in clear | |
| se `eluk` | name | `is llobs` | **se llame** | exact on the 21st |
| `a lgl` | p asa | `o sio` | **a esa** | exact on the 21st |
| `fegdlemfe` | instancin | instancia | in clear | |

So 13 of the 14 words of 6 September are given whole by one telegram or the other, and the fourteenth, *separación*, letter by letter by the two together. The strict count stays at 4 of 14, because it asks what this key gives for the letters as sent.

## The mended words of 14 September

*Recount of 1 January 2027.* The telegram of 21 September 1875 in the key of [tolentino1875b](../tolentino1875b/NOTES.md) (11134 pp. 94-95) repeats this message and has a clear text of the time (p. 96). Of the twelve words below it gives ten: *Fuerza*, *Ixcatón*, *Santiago* (twice), *persiguen*, *tranquilidad*, *evitar*, *ramificación*, *Yesca* and *secciones*. Two stay holes, because the repeat is garbled there: the first *sierra*, and *pueblos* (repeat: *pues*). What it settles of the points that were open here:

| open here | the repeat of 21 September |
|---|---|
| place name `axmbdle` | *Ixcatón*, in cipher and in the clear copy; probably Ixcatán |
| *felices* | *muertos* (dead) |
| *suerte* | *prisionero* (prisoner) |
| *mgos y ruido* | *armas y caballos* (arms and horses) |
| *cuidado* | *combinación* (combined operation) |
| *víctimas* | probably *batallón*; the repeat has `colofje`, garbled |
| 20, 14 and 19, 15 | 14 and 25 |
| the date | the repeat calls it the telegram "of the thirteenth" |

Colonel *Yparra* of 6 September is probably Colonel Juan N. Ibarra, who signs in the same file (contributor). The table below is the state before the recount.

| word | cipher | the key gives | what is wrong | support |
|---|---|---|---|---|
| Fuerza | Ti8oxl | fu?rxa | 8 for k; x for z | "viniendo con fuerza que se le pidió" in print |
| sierra (1st) | gtkool | sferra | t for f | the same word is exact lower down |
| Santiago (1st) | gldflmb | satiaco | an e lost; m for n | in print |
| persiguen | akogtuike | persfmuen | t for f; u for n | in print |
| Santiago (2nd) | glcdslnd | sa?tqagt | c for e; s for f; d for b | in print |
| tranquilidad | dolesinctclh | tranqug?f?ad | n and t for f; c for r and h | in print; right length |
| evitar | kofdlo | eritar | o for v, whose letter is not known | sense only |
| ramificación | olcfffmbmbcfbe | ra?iiicoco?ion | 14 letters for 12; about five wrong | sense only: probable, not sure |
| pueblos | aikirbg | pueulos | i for b, whose letter is not known | sense only |
| Yesca | fkgnil | iesgua | n and i for one m | "Isabel Gonzalez de Yezca" in print |
| secciones (2nd) | gkmmfbfkg | seccioies | f for e | the same word is exact higher up |

**Is there a system in the wrong letters?** We looked for one in 26 pairs of letter wanted and letter written, from the mended words of both telegrams ([errors.py](errors.py) lists them and checks each against the word tables).

- **Plain i is the letter most often wrong, in both keys.** In this key its letter f is written t three times, and s, n and k once each. In the second key its letter x is written t once and o once; only one of the three places where plain i stands in that telegram has the letter the key gives, so x = i rests on that one letter of a mended word. Otherwise d stands for b twice, and l and a change places.
- **Morse.** Slips in American Morse would explain some of it: the pairs are a little closer in that alphabet than letters drawn at random (p = 0.055), but not closer than the same letters shuffled among the pairs (p = 0.17). International Morse explains nothing.
- **Handwriting (a hypothesis, not tested).** Many pairs are classic confusions of cursive letters, of the kind an operator at Tepic could make in reading a handwritten draft: u for n, c for e, l for e and e for l, t for f (three times) and for x, *ni* for m (in *Yesca*), g for p. On the Mexico City copy the wrong letters are written plainly, as transcribed. We looked again on enlargements: the t's are this hand's short crossed t, distinct from its looped f, and the u of `akogtuike` has the pointed tops of the u in the clear *Nuestras* above it. So the slips were made before this copy, at Tepic or on the line, and are not our misreadings. The copying hand itself shows how close such shapes come: its g and q cannot be told apart, and its final s can look like x (*pertenecientes*, p. 28, line 2). We cannot test the idea without a sample of the hand that the Tepic operator read, and any list of "easily confused" letters drawn up now would be drawn up after seeing the pairs.

We found no rule, so no mended word is counted. A rule would not change that: a mended word stays a hole in the count.

**The place name `axmbdle`** (the key gives *pxcotan*) was open until 1 January 2027: it is *Ixcatón* in the repeat of 21 September. The force came "from" it and it belonged to the sierra. [place.py](place.py) enciphers place names of the region with this key and counts the changes needed. Its list comes from a search of the capitalised words in Nathaniel Morris's thesis, "'The World Created Anew': Land, Religion and Revolution in the Gran Nayar Region of Mexico" (DPhil, Oxford, 2015), which ran on a copy that is not in this repository, and from names added by hand. *Ixcatán* (San Pedro Ixcatán), *Ocotán* and *Peyotán* (San Juan Peyotán) each need two changes, and so does *Jocotán*. Nothing decides among them.

## What was happening

The fight was reported in the press at the time, in clear. We found no print of the two cipher telegrams themselves. The newspaper pages are linked to the open viewer of the Hemeroteca Nacional Digital de México (UNAM), which needs no account; its footer says that the page may be reproduced for non-profit purposes if it is not altered and the full source and address are cited.

- **Tolentino's clear telegram to the governor of Jalisco**, handed in at Tepic on 13 September: [*El Estado de Jalisco*, 20 September 1875, p. 4](https://hndm.iib.unam.mx/consulta/pagina/visualizar/650dca830d19e2326484beea). "Ayer derrotó comandante Reyes en Santiago, á Isabel Gonzalez de Yezca, que viniendo con fuerza que se le pidió, revelose contra Gobierno, atacando aquella plaza: hiciéronsele veinte muertos y un prisionero [...] Quitáronsele tambien armas y caballos. Quedó restablecida tranquilidad y se persiguen restos." It is a different message: it reports the same fight in different words to another addressee. It shares *Santiago*, *fuerza* (in another phrase), *persiguen*, *restos* and *tranquilidad* with the cipher telegram, and names González as "de Yezca". It tells the first half differently (in the print González rebels against the Government; in the cipher an auxiliary force on its way to an operation attacks), and it has nothing of the second half: sections to the interior of the sierra to stop the trouble spreading, troops by way of La Yesca, the auxiliaries to join their chief. So the reading of the cipher telegram is a first reading, and the words mended with the help of the print stay holes.
- **His official letter no. 87** of 13 September with the report of Major (*comandante*) Bernardo Reyes, the commander on the spot: [*El Monitor Republicano*, 29 September 1875, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a35a57d1ed64f16bad710); also [*El Eco de Ambos Mundos*, same day, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a37877d1ed64f16d9f75b). Forty men of the 23rd battalion and forty of the 6th cavalry were attacked at dawn on 12 September in the town hall of Santiago by Isabel González with 200 men, whom headquarters itself had called up. Ten of the attackers were killed at Corral de Piedra and eleven in Santiago; one was taken. Reyes lost four dead and thirteen wounded. Thirteen horses and several arms were taken.
- *El Siglo Diez y Nueve*, [12 October, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a3e387d1ed64f171748d2), and *La Voz de México*, [13 October, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a36ef7d1ed64f16d0712f), repeat the news from Guadalajara; there González is "de la Yesca".

**What this suggests for the cover words (inference).** 21 *felices* are probably the dead: Reyes's report has 10 + 11 = 21, but Tolentino's own clear telegram says *veinte* (twenty), which is against it. One *suerte* is probably the one prisoner. *mgos y ruido* are probably the arms and horses; which is which we cannot say. These are inferences from the numbers and the sentence; no key to the cover words is known. *Cuidado* is probably an operation or campaign: a guess. *Víctimas*, 20, 14 and 19, 15 are open; if 19, 16 is 23, then 19, 15 may be another number in the twenties. "El gefe de él" (*its* chief) suggests that the number names a corps.

**Two versions of the fight.** General F. O. Arce telegraphed in clear from Mazatlán on 18 September ([PDF p. 27](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=27)): news from Rosario said that a band of 150 had taken Santiago, beaten the federal garrison and made it prisoner. Tolentino's telegram, his letter and Reyes's report all say that the garrison won. Arce passes on a report from another town; the other three come from the command concerned. We found no source from outside the army.

**The date.** All the prints put the fight on 12 September. The cipher telegram says "yesterday" and is headed the 14th. It was probably written on the 13th, like the clear one, and sent on the 14th; that is our inference.

**Yparra.** Not identified. Men of the 23rd battalion were at Santiago under Reyes on 12 September. In November a paper reported, from Guadalajara, that the force of a "coronel Ibarra" had risen in Álica and killed its colonel ([*El Pájaro Verde*, 4 November 1875, p. 2](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a33387d1ed64f16922746)). Whether this is the same officer we do not know; the cipher has p, not b.

Later traffic of the same general is in [ogazon1877](../ogazon1877/NOTES.md) (a word code of 1877). Another key reported as mislaid: [diezgutierrez1878b](../diezgutierrez1878b/NOTES.md).

## What was checked

Models: the first copy, the key search, the tests, the reading and this folder were made by Claude Opus 5.6 (Anthropic) on 26 Dec 2026. A second agent, also Claude Opus 5.6, copied both telegrams from the images before it saw the first copy or the key ([transcription_second.txt](transcription_second.txt)). The two copies were compared, and every difference was looked at again on an enlargement. Another agent, Claude Opus 5.5, then reviewed the folders cold and made the fixes that followed (the doubtful letters looked at again on enlargements, the controls rerun with equal effort, errors.py and place.py added). A third agent, also Claude Opus 5.5, then checked the doubtful places on its own enlargements, writing its readings down before it saw ours; its points were applied (among them *estraviado* restored and the place of the crossed o's made exact). These are AI checks; no person has checked the images. Every reading rests on these AI readers only.

Without the words that hold a letter of doubtful shape the count is 7 of 33 (2 of 14 and 5 of 19).

The telegram of 6 September is counted at 14 words: *algl* is two words, *a* and *esa*.

## Transcription doubts

- 6 September, every letter given as g - read: g; q equally possible: in this hand g and q have the same straight tail, as the q of the clear *que* just before `glrk` on the same line and in the line above, and the g of the clear *telégrafo* (line 8), show; the second copy has q. g gives *sale*, *solicita* and *esa*. The value g = s is fixed independently of these words by *restos*, *secciones* and *sierra* of 14 September, and only s gives sense here. Under the rule for doubtful signs (few shapes on the image, a key fixed elsewhere, one sensible reading) *sale* and *solicita* are counted; checked: image, decode, independent transcription. The count from the image alone leaves them out.
- 6 September, the o's that are the 3rd letter of line 3 (the 3rd of `mbobekr`) and the 10th letter of line 4 (the 5th of `gkelolmfbe`) - read: o, with a small cross above and to the right of each; the letter itself is not in doubt and gives r as wanted; the mark is not explained; checked: image, decode, independent transcription. Neither transcription recorded it at first; both are noted now.
- 6 September, clear word *expreso* (line 1) - read: expreso, as the first copy had it; the transcription had *espreso*, which is the spelling of the repeat of 21 September; checked: image, independent transcription, decode does not apply (a clear word). Not counted.
- 14 September, 1st word `Ti8oxl`, fifth letter - read: x; a possible (the first copy has a, the second x or a); the repeat of 21 September gives the word, *fuerza*; checked: image, decode (neither letter gives its *z*), independent transcription.
- 14 September, 2nd word, third letter - read: x; s possible; x gives *auxiliar*; checked: image, decode, independent transcription.
- 14 September, *gkmmfbekg*, seventh letter - read: e; c possible; e gives *secciones*; checked: image, decode, independent transcription.
- 14 September, *axmbdle*, last letter - read: e; c, s or o possible; the word is *Ixcatón* in the repeat; checked: image, decode, independent transcription.
- 14 September, *glcdslnd*, *dolesinctclh* and *olcfffmbmbcfbe*, the letters given as c - read: c; e possible in the first and the last; the words are holes in any case; checked: image, decode, independent transcription.
- 14 September, *fkgnil* - read: n and a dotted i; m is wanted; checked: image, decode, independent transcription. The word is a hole.
- 14 September, clear word *mgos* - read: mgos; migas or mgas possible; not a cipher word; checked: image, decode, independent transcription.

## One more telegram in the mislaid key, 29 August 1875 (issue #5895)

Added on 1 January 2027 from issue #5895 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5895.md) · [English](translation_5895.md) · [transcription](transcription_5895.txt) · [word by word](words_5895.tsv) · [check](decode_5895.py) · [new signs](key_5895.tsv)

It is the earliest known in this key and has a clear text of the time. It confirms `n` = g and `u` = m, and gives `j` = f and `z` = z. Four of its ten words come straight from the key and six from the clear text. Cover words here: *movimiento* for *recursos*, *espigas* for *gavillas*, *viento* for *telégrafo*. Open: whether `s` is m (*moverlas*, *elementos*) or q (*tranquilidad*), and whether `u` is also v (*moverlas*).

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11134 p. 87](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11134.pdf#page=87) | Gen. Francisco Tolentino to the Minister of War | Tepic, 29 August 1875 | p. 86 | 65 | 10 | 4 | 6 | 0 | read |

Together: 65 signs, 10 cipher words, 4 from the key, 6 more from a clear text of the time, 0 holes (10 of 10, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11134 p. 87: *fuerzas* (fuerzazn), *auxiliares* (autil?res), *listas* (lisoas), *moverlas* (qomerlas), *elementos* (leqentos), *por* (fuor)

Checks:

- The key was run over all the signs by script (decode_5895.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5895): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- **12 mended words** (10 of 6 September; *sierra* and *pueblos* of 14 September) - blocker: needs-physical-access; the wrong letters stand plainly on the only known copies. Tolentino's own drafts or the Tepic telegraph office's copies would settle them. We know of none online. Searched: exp. 10844 (all 63 pages) and 10846 (39 pages), and the AHSEDENA files on Memórica that we looked through for the Tepic and Lozada campaigns (10903, 10904, 10905, 10944, 10973, 10982, 11723, 11724, 11725, 11730; all of 1873-1874) and most of the neighbouring files 10840-10854 (10841 and 10842 only in part); none holds Tepic traffic of 1875 besides 10844. Not looked through: 10830 and 10833 (telegrams of Jalisco, 1869-1881), 11875 (orders to General Bernardo Reyes) and 11216 (military lines, 1875).
- **The cover word *víctimas*** - blocker: no-key-material; probably *batallón*. The other cover words and the number pairs are closed. They stand in the clear part and are not in the count.

## Escalation

- [x] siblings: the telegram of 21 September is in [tolentino1875b](../tolentino1875b/NOTES.md); this key does not read it. The cipher telegrams of exp. XI/481.4/10846 (39 pages) were looked through: none is Tolentino's.
- [x] clear-pages: pp. 27-31 have no decipherment. The clear parallel is in print (above).
- [x] known-keys: the 1877 word code of ogazon1877 is of another kind. The other Tolentino items in the catalogue are codes of 1877 and 1878 (11497, 11498, 11482) and a telegram of 3 June 1879 (11503) that ends in the letter groups *joksgs, pljlxge, Gsgav*; this key gives *?reqsq ?a?axsn sqsp?* for them, so it is not that key ([control.py](control.py)). The other cipher telegrams in exp. 10844 (pp. 18-19, 44-58) are number ciphers of 1871-1872, of another kind.
- [x] print: the newspapers of the Hemeroteca Nacional Digital de México were searched for Tolentino, Tepic, Santiago Ixcuintla, Yesca, Ixcatán, Parra and Iparra, 1875-1876. The search depends on machine-read text, so a print can have been missed. Web searches gave nothing. Not reached: the UNAM theses on Tepic in these years.
- [x] key-rebuild: free search and shuffled controls (control.py).
- [x] retry: on 1 January 2027 with the clear text of the repeat; before, every mended word was tried again from the image and the key before this was written.
