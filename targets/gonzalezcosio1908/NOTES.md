# gonzalezcosio1908: ten cipher telegrams of the Ministry of War to the commander at Chihuahua, 27 June - 13 July 1908

Status: read in part. 151 of 181 word places (83.4%) by the strict count of the read bar, where a corrected word and an open code are holes. 152 of the 173 words spelt in letters (87.9%) are exactly what the key gives; 21 need a correction, nearly always one figure or one dropped letter; code numbers above 61 stand open in 9 places (7 different numbers), and 29 in one more. jl04 is the weakest (4 of 8 words).
Method: key recovered from ciphertext-only (cribs from the clear words between the numbers); the one decipherment of the time was used only as a check.
Catalogue: 11488.

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional, Fondo Operaciones Militares, exp. XI/481.4/14710 (2nd Military Zone, Chihuahua, 1908). [Scan (PDF)](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf), 118 pages, SHA-256 4641a49a4f3b69031eca78687cac22ed84ced402c53601fec0f92510483eedae. Telegrams from México to the General Jefe de la 2ª Zona Militar, signed by the minister Manuel González Cosío or by José María Mier.

| | Date, no. | Signed | PDF pages | Numbers |
|---|---|---|---|---|
| j27a | 27 June 1908, no. 70, urgent | G. Cosío | 19-20 | 104 |
| j27b | 27 June 1908, no. 315 | José M. Mier | 22 | 69 |
| jl02a | 2 July 1908, no. 89 | G. Cosío | 40-41 | 109 |
| jl02b | 2 July 1908, no. 65 | G. Cosío | 42 | 64 |
| jl03 | 5 July 1908, no. 11 | José Mier | 51-52 | 103 |
| jl04 | 4 July 1908, no. 172 | G. Cosío | 48 | 55 |
| jl06 | 6 July 1908, no. 219 | José M. Mier | 58-59 | 123 |
| jl09 | 9 July 1908, no. 10 | José M. Mier | 72 | 76 |
| jl10 | 10 July 1908, no. 22 | G. Cosío | 83 | 47 |
| jl13 | 13 July 1908, no. 202 | José M. Mier | 101-102 | 107 |

## What they say, and why it matters

These are the capital's side of the Palomas rising of June-July 1908, when bands of the Partido Liberal Mexicano struck across the border (Viesca, Las Vacas, then Palomas on 1 July). Other telegrams in the same folder, from the commanders in the field, are read in #3083/#3084 (Ballesteros, Ciudad Juárez) and #3112 (Sapién, Palomas); these are the orders that answered them.

On 27 June the ministry sends fifty men of the 18th to Casas Grandes "because a party of rebels seems to have appeared there", and lets the commander reinforce Ciudad Juárez with sixty more. On 2 July it calls the report of an attack on Juárez "by a thousand men" one "which this Ministry thinks unbelievable" (*inverosímil*) and wants its source. On 5 July 18,000 and 8,000 cartridges go north by rail. On 6 July fifty prisoners are to be brought from Casas Grandes under escort. On 9 July the ministry asks what the commander thinks of the record of Santana Pérez of Yepómera, district of Guerrero. On 13 July the Third Corps of Rurales is sent toward Casas Grandes because the Mexican consul in El Paso reports arms being smuggled in that way.

## The cipher

Two figures for each letter, mixed with clear words, no word division inside the cipher. Each letter has a run of one to three numbers in a row, in a mixed order of letters:

| numbers | letter | numbers | letter | numbers | letter |
|---|---|---|---|---|---|
| 1-3 | s | 22-23 | t | 44-46 | i |
| 4 | x | 24-25 | z | 47-48 | d |
| 5-6 | q | 26-28 | m | 49-50 | c |
| 8-10 | e | 31-33 | o | 51-52 | b |
| 11-12 | y | 35-36 | v | 53-55 | g |
| 13-14 | p | 37-39 | a | 56-57 | h |
| 15-17 | r | 40-41 | n | 58 | j |
| 18-20 | u | 42 | f | 60-61 | l |

Numbers above 61 stand for words: 79 is *Regimiento* (pencil over it on PDF 83, and the sense in jl02a, jl03); 73, 77, 78, 82, 85, 89 and 90 are open. 29 and 59 stand once each where no letter fits. The clerk often splits a word between cipher and clear: *se*-**s**-*en*-**ta hombr**-*es* is "sesenta hombres".

## How it was read

1. Clear words around the numbers gave cribs: **13.37.15.22.45.48.38** between *una* and *de* is *partida*; **16.10.35.32.60.23.33.2.33.3** after it *revoltosos*; **49.37.15.22.20.49.57.31.2** after *mil* is *cartuchos*.
2. Letters fell into short runs of numbers (p 13, a 37, r 15, ...), which gave most of the table above; the rest followed from words.
3. `control.py`: the key scores -2.565 against a mean of -4.805 and a best of -3.962 for 5,000 shufflings (z = 9.1). The key built from the first four telegrams only (47 numbers) scores -2.582 on the other six, against a best of -3.696 (z = 8.7). This split was chosen after the reading, so it is not a pre-registered test.
4. Check from outside: PDF 83 (jl10) has a pencil decipherment of the time over every number, and PDF 85 a pencil clear copy of the same telegram. Read after the key was fixed, it gives the same letters on all 47 numbers (*no es conveniente que disponga Ud. que el primer cuadro Regimiento se mueva de Durango*) and supplies *Regimiento* for 79. PDF 51 (jl03) has faint pencil letters over the first eight numbers, *e m b a r c a n*, which also agree with the key.

Transcription by Anthropic Claude from the PDF at 170 dpi; every misfit was looked at again on an enlarged crop (PDF 19, 40, 48, 51, 72, 101). One reader, not blind. No check by a person.

## Statistical validation

`docs/_validate.py` (rerun 25 Dec 2026), on `validation.tsv` (847 numbers with a letter value, 55 different numbers; the key's own output, corrections not used; written by `mk_validation.py`), model es-modern: **pass**. The key scores -2.242 per letter; 200 random keys of the same kind average -6.724 (z = 9.7); keys fitted to shuffled text reach -3.416 at best. The test was run after the reading and is not a held-out test. It supports the key, not the open code numbers or the corrected words.

## Transcription doubts

- `j27a.p19` "a Casas", 38.59.39 - read: `59`; the sense wants 49 or 50 (*c*); checked: image, enlarged crop, decode
- `j27a.p19` "cincuenta", 1.49.44.49.18 - read: `49.44.49`, no *n*; the sense wants 40 or 41 after 44; checked: image, enlarged crop, decode
- `j27a.p19` "dieciocho", 44.41.49 - read: `41`; the sense wants 31-33; also in "de acuerdo", last number `41`; checked: image, enlarged crop, decode
- `j27a.p19` "juez", 58.17.10.24 - read: `17`; the sense wants 18-20; checked: image, enlarged crop, decode
- `jl02a.p40` "su mando", first numbers - read: `2.19`, the 1 written over another figure; checked: image, enlarged crop, decode
- `jl02a.p40` "se ... irá", 29.15.36 - read: `29`; no letter wanted there; checked: image, enlarged crop, decode
- `jl02b.p42` "informar por", 17.13.31.15 - read: `17.13.31.15` (first read 14.13, *p* twice; corrected after review: the page has 17 = r), so *e informar por esta vía*; checked: image, decode, B. Dudout (independent reading)
- `jl03.p51` "ferrocarril", 31.50.16 - read: `50`; the sense wants 37-39; checked: image, enlarged crop, decode
- `jl03.p51` "dieciocho", 46.42.49 - read: `42`; the sense wants 31-33; checked: image, enlarged crop, decode
- `jl03.p51` "tercer", last number - read: `14`; the sense wants 15-17; checked: image, enlarged crop, decode
- `jl04.p48` "transporte", first number - read: `14`; the sense wants 22 or 23; checked: image, enlarged crop, decode
- `jl04.p48` "últimas", 22.42.26 - read: `42`; the sense wants 44-46; checked: image, enlarged crop, decode
- `jl04.p48` "Palomas", 13.37.37.10.26 - read: `37.10`; the sense wants 60 or 61 and 31-33; checked: image, enlarged crop, decode
- `jl06.p59` "destacamento", 17.49 - read: `49`; the sense wants 47 or 48; checked: image, decode
- `jl06.p59` "mandó", 50 - read: `50`; the sense wants 47 or 48; checked: image, decode
- `jl09.p72` "pueblo", 8.51.10 - read: `51.10`, then nothing; the sense wants *blo*; checked: image, enlarged crop, decode
- `jl09.p72` "Guerrero", "estado" - read: `53.18.9.17.15.10.17.31` and `10.2.23.39.47.32`; the first transcription had 3, 11, 21 and 44, corrected in the review of PR #3158 on an enlarged image; checked: image, enlarged crop, decode
- `jl03.p51` date - read: 5 July (first read 3); the figure has a flat top stroke made apart from the bowl, like the 5s in 15 and 50 on the same form, while the 3 of 37 there has a round top; checked: image at 400 dpi, decode (the text does not decide it, and the low number, 11, does not either)
- `jl13.p101` "Casas Grandes", 39.X.38 - read: a stroke read as `1`; and 53.2.37, read `2`, the sense wants 15-17; checked: image, enlarged crop, decode
- `jl13.p101` "cónsul", 31.41.2 - read: `41`, the second figure struck through; checked: image, enlarged crop, decode

Clear words are given as written, also where they look wrong: *es del Fosan* (jl09) seems to stand for "del José San-"; what was first read as the clear word *Hante* is the group 11 (*y*) followed by the clear *ante* (B. Dudout), so *formado y antecedentes*; *exc* (jl13) is struck through on the page; *es* after *Yepom* (jl09) may be a slip for *era*.

## Remaining gaps

- code numbers 73, 77, 78, 82, 85, 89, 90 (9 places) - blocker: no-key-material; words in a code list that is not in the folder; the sense suggests 73 *p*, 77 *Zona*, 78 *Batallón*, none certain
- 29, 59 - blocker: too-short; one number each, standing where the sense wants another letter or none
- corrected words (21) - blocker: no-key-material; the numbers on the page are wrong and the ministry's draft is not in the folder
- jl04 - blocker: no-key-material; 4 of its 8 cipher words need a correction, below the 60% bar for a document; it is counted as decoded, not read

## Escalation

- [x] siblings -; telegrams of other senders in the same folder use other keys (#3083/#3084, #3112); PDF 72, 83 and 101 of this sender have marks of the receiving office, PDF 83 a full decipherment
- [x] clear-pages -; contact sheets and the top of all 118 pages looked at, not every page read in full; no key sheet; PDF 85 is a pencil clear copy of jl10; PDF 118 is a typed report of the Comandancia at Villa Ahumada, in clear
- [x] known-keys -; not the key of Mier y Terán 1879 (exp. 9925) nor of Canales 1878 (exp. 9921)
- [x] print -; see PRIOR_ART.md
- [x] key-rebuild -; every number up to 61 that occurs has a value except 29 and 59
- [x] retry -; every misfit looked at again on an enlarged crop

## Reproduce

    python docs/_replay.py gonzalezcosio1908
    python targets/gonzalezcosio1908/control.py lang/lexicons/es.json.gz

`decryption.txt` is the unedited output of the key; `reading.md` the reading; `translation.md` the English.

## Credit

William L. L. Williams V directed the work; Anthropic Claude transcribed, read and wrote it up. The entry was found and vetted by the project's own sweep of 21 December 2026. A clerk of the 2nd Military Zone pencilled the decipherment of PDF 83 that confirms the key.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Mexico City to Chihuahua, 27 June 1908](https://www.ww1ciphers.com/m/4038) (his count: 15 of 15 (deciphered)). Already read in part; his text does not mark which words were in clear, so the share is not recounted.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Mexico City to Chihuahua, 27 June 1908](https://www.ww1ciphers.com/m/4038). 83% of the words of his text stand without brackets. Our own key on our own transcription gives 81% letter for letter. State kept: his record covers another part of the document, or cuts it differently.
- [Mexico City to Chihuahua, 4 July 1908](https://www.ww1ciphers.com/m/4043). 50% of the words of his text stand without brackets. Our own key on our own transcription gives 38% letter for letter. State kept: no higher state by our count.
