# rocha1873: G. García's telegram of 2 January 1873 as the Ministry of War sent it on to the minister at Veracruz, in General Rocha's cipher

Status: read in part. Three telegrams: two read, one (7 January 1873) read in part. The first, which gave the folder its name, was read by Andrew Beling, with AI agents, 26 Dec 2026: **5 of 5 cipher words**. Its fifth word, the number 121 = *fuerza*, was inferred then and is proved since 1 January 2027 by another telegram. The key comes from a telegram that the ministry deciphered at the time. No person has checked the images.

1 January 2027: 2 more telegrams (issue #5893; 1 read, 1 read in part), in the section "Two more telegrams of General Rocha, 31 December 1872 and 7 January 1873". All 3 texts of the folder: 2 read, 1 read in part; 204 of 245 cipher words (83.3%).

The same message in the governor's own cipher is in **[garcia1873](../garcia1873/NOTES.md)**: one folder per key.

[Reading](reading_rocha.md) · [English](translation_rocha.md) · [key](key_rocha.tsv) · [the key telegram, word by word](key_telegram_rocha.tsv) · [word by word](words.tsv)

> The Governor of Zacatecas says, in his cipher, which you did not take with you and which I put into Rocha's: There is a conspiracy. Send me some troops.

## The document

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, on Memórica México. Memórica serves these files as open PDFs, with no account and no order. Its record for the files (seen for 10908 and 11730) gives the licence "Uso educativo no comercial", and the site's terms and conditions (last updated 30 May 2024) say that each resource carries the licence its contributor set, that the source must be cited, that the resources may not be used for commercial purposes unless stated otherwise, nor for political and electoral purposes, and that browsing the site implies accepting the terms. Nothing was signed, registered or clicked to agree. The scans are linked here, not copied. Not in the catalogue.

| version | page | numbers | cipher words | straight from the key |
|---|---|---|---|---|
| The copy received at Veracruz on 3 January 1873 at 11:56, signed E. Benítez | [XI/481.4/10908, PDF p. 4](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=4) (draft beneath García's telegram on p. 3, same numbers) | 23 | 5 | 4 |

**How one text came to be in two ciphers.** The minister, Ignacio Mejía, was at Veracruz. Benítez, the ministry's chief clerk (*oficial mayor*), wrote under García's telegram: "El Gobernador de Zacatecas en su clave que no llevó V. y que yo traduzco á la de Rocha dice", and then the numbers. The minister had left García's cipher behind but had the one used with General Rocha, so Benítez deciphered and enciphered again.

**Who read it before us.** Benítez, who made it, and the minister, who answered on the 5th ([10908 p. 5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=5)). No clear text of it is in the file.

## How the cipher works

Letters are numbers below 30, one each, running roughly backwards through the alphabet (6 u, 8 s, 9 r, 10 o, 12 p ... 26 e, 28 a), and larger numbers are whole words, nearly in alphabetical order. The text opens with 253, *se*. `16 28 14 24 26 16 26` = m-a-n-d-e-m-e.

## Where the key comes from

`derive_key.py` builds [key_rocha.tsv](key_rocha.tsv) from General Sóstenes Rocha's telegram from Zacatecas, 28 March 1874 ([11019 pp. 3-4](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11019.pdf#page=3)), with the ministry's clear copy on [p. 5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11019.pdf#page=5): [key_telegram_rocha.tsv](key_telegram_rocha.tsv). It is fourteen months later but plainly the same table: it opens with the same 253, over which a clerk has written "se". A number gets a letter if at least two occurrences agree and they are more than half. It settles every letter of the three middle words; 16 = m and 18 = l rest on two occurrences each.

One word of that telegram, `26 8 10`, is not in the clear copy; the key gives *eso*. It is listed, but it does not vote.

## The word *fuerza*

The word is the single number 121. The word list is nearly alphabetical (109 *ejército*, 148 *la*, 150 *los*, 174 *manera*), so 121 should be a word between *ejército* and *la*. *Fuerza* fits, and it is the word of the governor's own version ([garcia1873](../garcia1873/NOTES.md)). Since 1 January 2027 it is proved: the telegram of 31 December 1872 (section below) uses 121 where its clear copies have *fuerza*. Before that it was counted as a hole.

## Could it be an accident?

[control.py](control.py) deals the values out at random to the same numbers 5,000 times and scores the result for Spanish words. No random key does as well as the real one. The version in García's cipher, decoded with a key from another telegram, gives the same four words.

## What was happening

See [garcia1873](../garcia1873/NOTES.md): the governor's alarm, the minister's answer of 5 January, and why the minister was at Veracruz.

## Is it in print?

We found no printed text. Web searches for the wording, the governor and a conspiracy at Zacatecas in January 1873 gave nothing.

## What was checked

The copy received at Veracruz was copied by one AI agent. Benítez's draft on p. 3 was copied by that agent and again by another that had neither key nor first copy ([transcription_second.txt](transcription_second.txt)). A third compared the received copy with the draft on the images. All numbers agree. An AI agent of ours that had not built the folder reviewed it and re-made its enlargements from the PDFs. The AI agents were Claude models made by Anthropic: Claude Opus 5.6 for the transcriptions, the key, the reading and the first version of this folder (26 Dec 2026), and Claude Opus 5.5 for the changes made after an internal review the same day. The copyists are of the same model family, so the second copy is independent in what it was given, not in model.

## Transcription doubts

- none: every number is plain on both sheets, and the draft and the copy received agree.

## Two more telegrams of General Rocha, 31 December 1872 and 7 January 1873 (issue #5893)

Added on 1 January 2027 from issue #5893 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5893.md) · [English](translation_5893.md) · [transcription](transcription_5893.txt) · [word by word](words_5893.tsv) · [check](decode_5893.py) · [new signs](key_5893.tsv)

The first has two clear copies of the time. It gives most of the table, and it confirms 121 = *fuerza*, which was inferred before. The second, to the President, has no clear text. The values that only its own sentence supports (131, 133, 161, 171, 186, 254, 290) are probable: they are not in the key file, and their words are holes. 150 is *lo* here and *los* in the older list; both may be right. 86 = *su* and 87 = *b* stand once each. The sentence on the money in the town (numbers 201 and 252) is not understood, and the English there is only a guess. The alarm is the one of [garcia1873](../garcia1873/NOTES.md), 2 January 1873. We found no earlier reading of the second telegram.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10907 pp. 6-7](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10907.pdf#page=6) | Gen. Sóstenes Rocha to the Minister of War | Durango, 31 December 1872 | pp. 8-11 | 369 | 133 | 112 | 18 | 3 | read |
| [10907 pp. 23-29](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10907.pdf#page=23) | Gen. Sóstenes Rocha to the President | Durango, 7 January 1873 | none | 413 | 107 | 69 | 0 | 38 | read in part |

Together: 782 signs, 240 cipher words, 181 from the key, 18 more from a clear text of the time, 41 holes (199 of 240, 82.9%).

Words that the signs do not give exactly (in brackets what the key gives):

- 10907 pp. 6-7: *reciba* (cela), *dinero* (inero), *antes* (entes), *más* (ma), *hay* (a), *en* (e), *el* (lel), *lienzo* (licn), *la* (z), *muchos* (mvchos), *salvar* (samva), *tan* (zan), *todos* (tadzo), *marchan* (marcha), *sin* (rin), *aquí* (afi), *mandando* (mandandl), *Palacios* (?) hole, *es* (el), *e* (e) hole, *modo* (modo) hole; signs left over: 28 1 (az)
- 10907 pp. 23-29: *que* (gr) hole, *[?]* (mdar) hole, *se* (yx) hole, *decirme* (deeirme) hole, *movimiento* (?) hole, *me* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *dicha* (dichh) hole, *[?]* (luy) hole, *[?]* (?) hole, *[?]* (mnpeo) hole, *han* (?) hole, *los* (loos) hole, *jefes* (gfes) hole, *oficiales* (sossficiales) hole, *la* (ns) hole, *tropa* (?) hole, *Su* (y?) hole, *subordinación* (suborainacion) hole, *su* (?) hole, *disciplina* (dcsiplina) hole, *silencio* (sinencio) hole, *ha* (?) hole, *producido* (groducxdo) hole, *terrible* (terriyle) hole, *me* (?) hole, *próximamente* (pro?imamenre) hole, *nuevo* (nuvs) hole, *ramificada* (emificada) hole, *[?]* (?) hole, *[?]* (?) hole, *nuestra* (?) hole, *situación* (situac?on) hole, *volar* (vñlar) hole, *[?]* (?) hole, *mejor* (mhjor) hole, *[?]* (ys) hole

Checks:

- The key was run over all the signs by script (decode_5893.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5893): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- 10907 pp. 23-29: 38 of 107 cipher words: not sure or not read. Blocker: open-codes; word numbers that only this sentence supports, and words with a slip; no clear text of the time was found.

## Escalation

- [x] siblings: all pages of 10908 and 11019 looked at.
- [x] clear-pages: no clear text of this version in 10908.
- [x] known-keys: [garcia1873](../garcia1873/NOTES.md), [corona1873](../corona1873/NOTES.md) and [corona1871](../corona1871/NOTES.md) are other tables.
- [x] print: web searches only.
- [x] key-rebuild: rebuilt from a clear text of the time.
- [x] retry: 121 bracketed by the alphabetical word list, then confirmed by 10907 pp. 6-11.

## Credit

Andrew Beling, with AI agents. The key rests on the Ministry of War's clear copy of Rocha's telegram of 28 March 1874 (11019 p. 5).
