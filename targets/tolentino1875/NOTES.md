# tolentino1875: General Tolentino, Tepic, to the Minister of War, 6 and 14 September 1875

Status: read in part (Andrew Beling, with AI agents, 26 Dec 2026). 11 of 33 cipher words come straight from the key: 4 of 14 on 6 September, 7 of 19 on 14 September. The copies are full of wrong letters. All the other words but one are mended, and most of the mends have support from outside the telegram: a repeat in a second key ([tolentino1875b](../tolentino1875b/NOTES.md)) for the first, printed reports of the same fight for the second. One place name is open. No person has checked the images.

| | reading | English | output of the key | word by word | transcription |
|---|---|---|---|---|---|
| 6 September | [reading](reading_0906.md) | [English](translation_0906.md) | [decryption](decryption_0906.txt) | [words](words_0906.tsv) | [letters](transcription_0906.txt) |
| 14 September | [reading](reading_0914.md) | [English](translation_0914.md) | [decryption](decryption_0914.txt) | [words](words_0914.tsv) | [letters](transcription_0914.txt) |

[Key](key.tsv) · [second copy](transcription_second.txt) · [control](control.py)

**6 September.** Colonel Yparra asks to be separated from the 23rd, probably the battalion. His letter leaves tomorrow. If the Government says no, it had better summon the colonel to Mexico City by telegraph.

**14 September.** An auxiliary force from the sierra, on its way to join an operation, attacked the federal garrison of Santiago (Ixcuintla) at six in the morning and was beaten. Tolentino asks for troops by way of La Yesca.

## The documents

- Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), exp. XI/481.4/10844, on Memórica: 6 September, [PDF p. 31](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=31); 14 September, [p. 28](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=28) and [p. 29](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=29). The scans are linked, not copied.
- Clerk's copies on forms of the government telegraph in the National Palace. The telegram of the 6th came in on the 13th at 6 p.m., that of the 14th on the 19th at 9.40 p.m.
- Cipher words stand among clear words. On 6 September the letters stand apart, with no word division; elsewhere most words are divided.
- Not in the catalogue.

## Who could read them at the time

The ministry could not read the telegram of the 6th. Under it stands the draft of a reply signed Mejía (Ignacio Mejía, Minister of War):

> C. Gral. F. Tolentino. = Tepic Setbre 14 - Ayer recibí su telegr.a fha 6. Repítalo con la clave que tiene V. con el Sr. Presidente, pues la en que viene se ha estraviado.

"Yesterday I received your telegram dated the 6th. Repeat it in the key that you have with the President, because the one it comes in has been mislaid." Tolentino did so on 21 September: [tolentino1875b](../tolentino1875b/NOTES.md). The telegram of the 14th is in the same lost key. No decipherment stands on it, and we do not know whether anyone in Mexico City read it.

## How the cipher works

One letter for one letter, in no order that we can see. The letter for *i* also stands for *y* (*Yparra*, *Yesca*).

| plain | a | c | d | e | i, y | l | n | o | p | r | s | t | u | x | f | g | m | q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cipher | l | m | h | k | f | r | e | b | a | o | g | d | i | x | *t* | *n* | *u* | *s* |

The last four, in italics, rest on mended words only: *fuerza*; *Santiago*, *persiguen*; *mañana*, *llame*; *tranquilidad*. No counted word uses them. Not known: b (*i* stands in *pueblos*, the letter for u), v (*o* stands in *evitar*, the letter for r), z (*x* in *fuerza*), ñ (the word *mañana* is garbled), ll (*e* in *llame*).

Example: `h k o o b d l h l` = d-e-r-r-o-t-a-d-a, *derrotada*.

**Cover words.** In the clear part some words do not mean what they say; see below. A pair of numbers stands for a number: *19, 16* is *veintitrés* in the repeat.

## How it was found, and could it be an accident?

By a search over all substitutions on the ciphertext alone, then by the sense of each word. [control.py](control.py) repeats it.

1. **Search.** On the 226 letters the best key of a free search scores -4.79 and gives the value of our key for 162 of 220 letters. On 40 shuffled copies the best is -5.31 (mean -5.51, sd 0.08).
2. **Parallel text, 6 September.** Eleven words of 6 September have the same number of letters in cipher as the words that the telegram of 21 September gives in clear or in its other key. Set letter against letter, one single key satisfies 57 of 70. The words of 21 September were used as its key gives them, not mended. With the letters shuffled 1,000 times it never satisfies more than 26.
3. **Parallel text, 14 September.** Three words of the printed clear telegram of 13 September (*restos*, *persiguen*, *tranquilidad*): 25 of 27, against 17 at most with shuffled letters.

`docs/_validate.py` returns *pass*.

## The two telegrams of 6 and 21 September, word by word

| 6 September (this key) | gives | 21 September (second key) | gives | |
|---|---|---|---|---|
| en `mlotl` | carfa | por `rogto` | **carta** | exact on the 21st |
| que `glrk` | **sale** | que `ioas` | **sale** | exact on both |
| `ulperl` | ma?nla | `bococo` | **manana** | exact on the 21st |
| `mbobekr` | **coronel** | `regecsa` | **coronel** | exact on both |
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

**Is there a system in the wrong letters?** We looked for one in 24 pairs of letter wanted and letter written. The letter f is wrong most often (t three times, s, n and k once each), d stands for b twice, and l and a change places. Slips in American Morse would explain some of it: the pairs are a little closer in that alphabet than chance (p = 0.05), but not when the written letters are shuffled among the pairs (p = 0.26). The international alphabet explains nothing. We found no rule, so no mended word is counted.

**The place name `axmbdle`** (the key gives *pxcotan*) is open. The force came "from" it and it belonged to the sierra. We compared the word with every capitalised word of five to ten letters in Nathaniel Morris's thesis on the peoples of the Nayarit sierra. *Ixcatán* (San Pedro Ixcatán), *Ocotán* and *Peyotán* (San Juan Peyotán) each need two changes, and so does *Jocotán*. Nothing decides among them.

## What was happening

The fight was reported in the press at the time, in clear. We found no print of the two telegrams themselves.

- **Tolentino's clear telegram to the governor of Jalisco**, handed in at Tepic on 13 September: [*El Estado de Jalisco*, 20 September 1875, p. 4](https://hndm.iib.unam.mx/consulta/pagina/visualizar/650dca830d19e2326484beea). "Ayer derrotó comandante Reyes en Santiago, á Isabel Gonzalez de Yezca, que viniendo con fuerza que se le pidió, revelose contra Gobierno, atacando aquella plaza: hiciéronsele veinte muertos y un prisionero [...] Quitáronsele tambien armas y caballos. Quedó restablecida tranquilidad y se persiguen restos." It is the cipher telegram almost sentence by sentence.
- **His official letter no. 87** of 13 September with the report of Major (*comandante*) Bernardo Reyes, the commander on the spot: [*El Monitor Republicano*, 29 September 1875, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a35a57d1ed64f16bad710); also [*El Eco de Ambos Mundos*, same day, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a37877d1ed64f16d9f75b). Forty men of the 23rd battalion and forty of the 6th cavalry were attacked at dawn on 12 September in the town hall of Santiago by Isabel González with 200 men, whom headquarters itself had called up. Ten of the attackers were killed at Corral de Piedra and eleven in Santiago; one was taken. Reyes lost four dead and thirteen wounded. Thirteen horses and several arms were taken.
- *El Siglo Diez y Nueve*, [12 October, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a3e387d1ed64f171748d2), and *La Voz de México*, [13 October, p. 3](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a36ef7d1ed64f16d0712f), repeat the news from Guadalajara; there González is "de la Yesca".

**What this gives for the cover words.** 21 *felices* = the 21 dead (10 + 11). One *suerte* = the one prisoner. *mgos y ruido* = arms and horses; which is which we cannot say. These are inferences from the matching numbers and the matching sentence; no key to the cover words is known. *Cuidado* is probably an operation or campaign: a guess. *Víctimas*, 20, 14 and 19, 15 are open; if 19, 16 is 23, then 19, 15 may be another number in the twenties. "El gefe de él" (*its* chief) suggests that the number names a corps.

**Two versions of the fight.** General F. O. Arce telegraphed in clear from Mazatlán on 18 September ([PDF p. 27](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=27)): news from Rosario said that a band of 150 had taken Santiago, beaten the federal garrison and made it prisoner. Tolentino's telegram, his letter and Reyes's report all say that the garrison won. Arce passes on a report from another town; the other three come from the command concerned. We found no source from outside the army.

**The date.** All the prints put the fight on 12 September. The telegram says "yesterday" and is headed the 14th. It was probably written on the 13th, like the clear one, and sent on the 14th; that is our inference.

**Yparra.** Not identified. Men of the 23rd battalion were at Santiago under Reyes on 12 September. In November a paper reported, from Guadalajara, that the force of a "coronel Ibarra" had risen in Álica and killed its colonel ([*El Pájaro Verde*, 4 November 1875, p. 2](https://hndm.iib.unam.mx/consulta/pagina/visualizar/558a33387d1ed64f16922746)). Whether this is the same officer we do not know; the cipher has p, not b.

Later traffic of the same general is in [ogazon1877](../ogazon1877/NOTES.md) (a word code of 1877). Another key reported as mislaid: [diezgutierrez1878b](../diezgutierrez1878b/NOTES.md).

## What was checked

A second AI agent copied both telegrams from the images before it saw the first copy or the key ([transcription_second.txt](transcription_second.txt)). The two copies were compared, and every difference was looked at again on an enlargement. Without the words that hold a letter of doubtful shape the count is 7 of 33 (2 of 14 and 5 of 19).

The telegram of 6 September is counted at 14 words: *algl* is two words, *a* and *esa*.

## Transcription doubts

- 6 September, every letter given as g - read: g; it has a straight tail and could be q; the second copy has q; no q stands beside it in this hand to compare; g gives *sale*, *solicita* and *esa*, and the g of 14 September has a plain loop; checked: image, decode, independent transcription. *Sale* and *solicita* are left out of the lower count.
- 14 September, 2nd word, third letter - read: x; s possible; x gives *auxiliar*; checked: image, decode, independent transcription.
- 14 September, *gkmmfbekg*, seventh letter - read: e; c possible; e gives *secciones*; checked: image, decode, independent transcription.
- 14 September, *axmbdle*, last letter - read: e; c, s or o possible; the word is open in any case; checked: image, decode, independent transcription.
- 14 September, *glcdslnd*, *dolesinctclh* and *olcfffmbmbcfbe*, the letters given as c - read: c; e possible in the first and the last; the words are holes in any case; checked: image, decode, independent transcription.
- 14 September, *fkgnil* - read: n and a dotted i; m is wanted; checked: image, decode, independent transcription. The word is a hole.
- 14 September, clear word *mgos* - read: mgos; migas or mgas possible; not a cipher word; checked: image, decode, independent transcription.

## Remaining gaps

- **21 mended words** (10 of 6 September, 11 of 14 September) - blocker: needs-physical-access; the wrong letters stand plainly on the only known copies. Tolentino's own drafts or the Tepic telegraph office's copies would settle them. We know of none online.
- **The place name `axmbdle`** - blocker: needs-physical-access; the same drafts, or a list of the auxiliaries that Tolentino had called up in September 1875.
- **The cover words *cuidado*, *víctimas*, *mgos*, *ruido* and the pairs 20, 14 and 19, 15** - blocker: no-key-material; another telegram in Tolentino's key of 1875, or the key itself. They stand in the clear part and are not in the count.

## Escalation

- [x] siblings: the telegram of 21 September is in [tolentino1875b](../tolentino1875b/NOTES.md); this key does not read it. The cipher telegrams of exp. XI/481.4/10846 (39 pages) were looked through: none is Tolentino's.
- [x] clear-pages: pp. 27-31 have no decipherment. The clear parallel is in print (above).
- [x] known-keys: the 1877 word code of ogazon1877 is of another kind.
- [x] print: the newspapers of the Hemeroteca Nacional Digital de México were searched for Tolentino, Tepic, Santiago Ixcuintla, Yesca, Ixcatán, Parra and Iparra, 1875-1876. The search depends on machine-read text, so a print can have been missed. Web searches gave nothing. Not reached: the UNAM theses on Tepic in these years.
- [x] key-rebuild: free search and shuffled controls (control.py).
- [x] retry: every mended word was tried again from the image and the key before this was written.
