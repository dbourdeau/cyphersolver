# rivera1908: three cipher telegrams of Colonel Miguel Rivera, Durango, to the commander at Chihuahua, 26 June 1908

Status: read in part. 44 of 53 word places (83.0%) by the strict count of the read bar, where a corrected word and an open code are holes. 45 of the 49 words spelt in letters are what the key gives (one of them, *noticia*, with a doubled number); 4 need a correction of one number; 4 code numbers above 63 are open.
Method: key recovered from ciphertext-only (cribs from the clear words between the numbers).
Catalogue: 11490.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional, Fondo Operaciones Militares, exp. XI/481.4/14710. [Scan (PDF)](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf), 118 pages, SHA-256 4641a49a4f3b69031eca78687cac22ed84ced402c53601fec0f92510483eedae. Colonel Miguel Rivera, Durango, to the General Jefe de la 2ª Zona Militar at Chihuahua.

| | Date, no. | PDF pages | Numbers |
|---|---|---|---|
| r1 | 26 June 1908, no. 1 | 12 | 44 |
| r15 | 26 June 1908, no. 15 | 13 | 42 |
| r13 | 26 June 1908, no. 13, four forms | 14-17 | 222 |

## What they say, and why it matters

In the night of 24 to 25 June 1908 a band of the Partido Liberal Mexicano rose at Viesca, Coahuila, close to the Durango line, and on the 26th another band attacked Las Vacas on the border ([UNAM IIH](https://historicas.unam.mx/publicaciones/publicadigital/libros/367/367_04_01_revolucion.pdf); [FRUS 1911](https://history.state.gov/historicaldocuments/frus1911/ch81)). These telegrams are the view from Durango the day after Viesca. The state government is raising a force "to prevent an invasion". The Jefe Político of Lerdo reports the Hacienda of Hornos besieged and fifty rebels moving toward Jimulco, perhaps into Durango; at Matamoros (Coahuila) townspeople fought the rebels and federal troops came off the train. Rivera has 2,050 cartridges, enough to give his men eighteen each.

## The cipher

Two figures for each letter, mixed with clear words, no word division inside the cipher. The letters run in two backward stretches and one forward one:

| numbers | letter | numbers | letter | numbers | letter |
|---|---|---|---|---|---|
| 1-2 | f | 22-24 | j | 41-42 | p |
| 3-5 | e | 25-27 | i | 43 | q |
| 6-7 | d | 28 | h | 45-47 | r |
| 8-9 | ch | 29-31 | g | 48-49 | s |
| 10-11 | c | 32-33 | m | 50-51 | t |
| 12-13 | b | 34-35 | n | 52-54 | u |
| 14-16 | a | 36-37 | ñ | 57-58 | v |
| 19-20 | l | 38-40 | o | 59 | x |
|  |  |  |  | 61-62 | y; 63 z |

f to a run down from 1; l to g run down from 19; m to z run up from 32. Numbers above 63 (73, 74, 91, 92) are code words. *ch* has its own numbers, *ll* is written *l l*.

## How it was read

1. Clear words gave cribs: after *Enterado superior telegrama de Ud. relativo* the ten numbers **47.4.58.39.19.51.40.49.38.48** occur four times in these telegrams and fit *revoltosos*; after *Jefes Políticos*, **31.52.14.7.15.19.53.42.5.62.11.54.3.34.10.15.32.4** is *Guadalupe y Cuencamé*.
2. Letters fell into short runs of numbers; the runs fill an alphabet that goes down then up, which gave the rest.
3. `control.py`: the key scores -2.653 against a mean of -4.704 and a best of -3.835 for 5,000 shufflings (z = 7.6). The key built from r13 alone scores -2.607 on r1 and r15 (z = 6.0). The split was chosen after the reading, so it is not a pre-registered test.
4. The pencil letters *p r e p* over the first four numbers of r13 (PDF 14) agree with the key.

Transcription by Anthropic Claude from the PDF at 170 dpi, one reader, not blind. No check by a person.

## Statistical validation

`docs/_validate.py` (22 Dec 2026), on `validation.tsv` (304 numbers with a letter value, 52 different numbers; the key's own output, corrections not used; written by `mk_validation.py`), model es-modern: **pass**. The key scores -2.322 per letter; 200 random keys of the same kind average -6.729 (z = 8.7); keys fitted to shuffled text reach -2.967 at best. The test was run after the reading and is not a held-out test. It supports the key, not the open code numbers or the corrected words.

## Transcription doubts

- `r1.p12` "listo", last number - read: `39`; the first transcription had 31, corrected in the review of PR #3159 on an enlarged image; checked: image, enlarged crop, decode
- `r1.p12` "noticia", 34.38.38 - read: `38` twice; checked: image, decode
- `r1.p12` "noticia", 10.27.16 - read: `27`, struck through on the page; checked: image, decode
- `r15.p13` "dos", "cartuchos" - read: `46` twice; the sense wants 48 or 49; 46 is *r* nine times elsewhere; checked: image, decode
- `r13.p14` "revoltosos", 49.13.48 - read: `13`; the sense wants 38-40; checked: image, decode
- `r13.p16` "revoltosos", 40.39.38 - read: `39`; the sense wants 48 or 49; checked: image, decode

## Remaining gaps

- code numbers 73, 74, 91, 92 - blocker: no-key-material; words of a code list that is not in the folder; the sense suggests 91 *march-*, 92 *march-* or *pas-*, 74 a sender of news, none certain
- corrected words (4) - blocker: no-key-material; the numbers on the page are wrong and the draft is not in the folder

## Escalation

- [x] siblings -; other senders in the same folder use other keys (#3083/#3084 Ballesteros, #3112 Sapién, gonzalezcosio1908 the ministry)
- [x] clear-pages -; the six pages of the entry and the pages next to them looked at; no decipherment
- [x] known-keys -; not the key of the ministry (gonzalezcosio1908) nor of Ballesteros
- [x] print -; see PRIOR_ART.md
- [x] key-rebuild -; every number up to 63 that occurs has a value
- [x] retry -; every misfit looked at again on the image

## Reproduce

    python docs/_replay.py rivera1908
    python targets/rivera1908/control.py lang/lexicons/es.json.gz

`decryption.txt` is the unedited output of the key; `reading.md` the reading; `translation.md` the English.

## Credit

William L. L. Williams V directed the work; Anthropic Claude transcribed, read and wrote it up. The entry was found and vetted by the project's own sweep of 21 December 2026.
