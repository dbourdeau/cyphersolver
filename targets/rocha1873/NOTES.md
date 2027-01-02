# rocha1873: G. García's telegram of 2 January 1873 as the Ministry of War sent it on to the minister at Veracruz, in General Rocha's cipher

Status: read in part. Three telegrams: two read, one (7 January 1873) read in part. The first, which gave the folder its name, was read by Andrew Beling, with AI agents, 26 Dec 2026: **5 of 5 cipher words**. Its fifth word, the number 121 = *fuerza*, was inferred then and is proved since 1 January 2027 by another telegram. The key comes from a telegram that the ministry deciphered at the time. No person has checked the images.

1 January 2027: 1 more telegram (exp. XI/481.4/9309; 1 read), in the section "General Rocha against the governor of Coahuila, 5 September 1872". The Ministry's clerks read most of it at the time. Mark Vladimir Prizmic published a reading of it first, on 29 December 2026. With the earlier texts of the folder: 266 of 323 cipher words (82.4%).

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
- `12` or `13`, in `76 12 28 23 16` (9309 pp. 5-6) - read: 12; checked: image, decode, transcription; the second figure stands at the edge of the page; it belongs to *pacificacion*, which the clear copy gives
- `22` or `23`, in `13 22 6 26` (9309 pp. 5-6) - read: 22; checked: image, decode, transcription; the second figure is overwritten in heavy ink; it belongs to *persigue*
- `282` or `252` or `232`, in `14 282 181` (9309 pp. 5-6) - read: 282; checked: image, decode, transcription; the middle figure is narrow with a heavy top; it belongs to *pugna*, which the clear copy gives
- `110` or `1 10` or `160`, in `14 110 76` (9309 pp. 5-6) - read: 110; checked: image, decode, transcription; a gap after the first 1, the middle 1 joined to the 0; it belongs to *estado*

## Two more telegrams of General Rocha, 31 December 1872 and 7 January 1873 (issue #5893)

Added on 1 January 2027 from issue #5893 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5893.md) · [English](translation_5893.md) · [transcription](transcription_5893.txt) · [word by word](words_5893.tsv) · [check](decode_5893.py) · [new signs](key_5893.tsv)

The first has two clear copies of the time. It gives most of the table, and it confirms 121 = *fuerza*, which was inferred before. The second, to the President, has no clear text. The values that only its own sentence supports (131, 133, 161, 171, 186, 254, 290) are probable: they are not in the key file, and their words are holes. 150 is *lo* here and *los* in the older list; both may be right. 86 = *su* and 87 = *b* stand once each. The sentence on the money in the town (numbers 201 and 252) is not understood, and the English there is only a guess. The alarm is the one of [garcia1873](../garcia1873/NOTES.md), 2 January 1873. **Both were published before this section:** Mark Vladimir Prizmic, *Twenty-two cipher telegrams of the Mexican War Ministry, 1868-1880*, Zenodo, 29 December 2026 (https://doi.org/10.5281/zenodo.25750149; version 3 of the same day, https://doi.org/10.5281/zenodo.25753562). Until 2 January 2027 these notes said that no earlier reading of the second telegram had been found; that was wrong, because Zenodo had not been searched. He also uses the key of olvera1876 and reads places that are open here, among them 98 *en*, 201 *pero*, 252 *sí*, 254 *su* and, as very likely, 53 as 253 *se* with a figure lost; he leaves 355 and 371 open. His values are not taken over here, and the counts below are unchanged.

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
- No person has checked the images or the texts. Zenodo was searched on 2 January 2027 (Prizmic, above). The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5893): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## General Rocha against the governor of Coahuila, 5 September 1872

Added on 1 January 2027 from AHSEDENA exp. XI/481.4/9309. [Reading](reading_9309.md) · [English](translation_9309.md) · [transcription](transcription_9309.txt) · [word by word](words_9309.tsv) · [check](decode_9309.py) · [new values](key_9309.tsv)

**Who read it first:** the clerks of the Ministry of War, in 1872, whose clear text, with gaps, is in the same file. **Who published it first:** Mark Vladimir Prizmic, *"We are at odds and cannot go on like this"*, Zenodo, 29 December 2026 (https://doi.org/10.5281/zenodo.25754596). Our agents made the reading below on 1 January 2027 without sight of his paper and compared it on 2 January. So this is a second, separate reading, and not an independent solution. Key: Andrew Beling, with AI agents (26 December 2026), from a telegram deciphered at the time; tox5tox5 added to it (issue #5893). What this section adds is two copies of the cipher, the word-by-word count and the check script.

| page | from | place, date | received | clear text of the time | numbers | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|---|
| [9309 pp. 5-6](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9309.pdf#page=5) | Gen. Sóstenes Rocha | Saltillo, 5 September 1872 | 9 September | pp. 2-3, the Ministry's draft, with gaps and garbled places | 297 | 78 | 39 | 23 | 16 | read |

Together: 297 numbers, 78 cipher words, 39 from the key as it stood, 23 more from a clear text of the time, 16 holes (62 of 78, 79.5%).

The Ministry's draft is garbled where the numbers have slips (*rvostu todo gejero*, *al nicenci conferencia d óph*, *no go ahora emosegsirasi*). The clerk also gave values to five numbers that have none in our key: 78 *dice* (*acojen á nch dice*), 81 *diga* (*que diga esta jsll* and *digame pone*), 99 *esta*, 98 *ll* and 68 *conferencia*. They make no sense in these sentences, so the words stay open and the values are not in the key file. Words that go beyond the draft: *los que se acojen á ...*, *estorbos de todo género*, *no podemos seguir así*, *licenciado*. They rest on the sentence and not on a text of the time, so they are counted as holes. Prizmic published them first.

**The two readings compared (2 January 2027).** They agree nearly throughout, and both leave open `14 25 78`, `81 99 19 8 98`, the second `81` and the name of the murdered man. The differences:

- *licenciado*: he takes `24 10` (*do*) to it. That is better than our first division, which gave these signs to the next word and guessed *López*. The guess is withdrawn: only `12 20 1` (p, h, z) is left of the name.
- `154` before *irreconciliable*: a word number of its own (the draft has *logrado*). He reads it as 254 *su* with a wrong figure: "es su irreconciliable enemigo". Taken over as a hole with his word; it makes one more cipher word and one more hole.
- *aprisiona*: he reads *aprisionando*. The signs allow both.
- `282` after *pugn*: he reads 28 2, *a* and *y*: "en pugna y no podemos". Likely; here it stays inside *pugna*.
- `35 35`: he takes it for one three-figure place number with a figure lost (353 or 355), because the place names stand in alphabetical order from 350. Both readings give *Coahuila*.
- He takes 78, 81 and 68 from the ministry's copy as *dice*, *diga* and *conferencia*. We do not.

It is four months earlier than those of December 1872 and January 1873.

Holes (the word that the sentence asks for, and in brackets what the key gives; or the numbers):

- 9309 pp. 5-6: *y* (t), *aprisiona* (aprisind), *a* (d), *los* (lor), *que* (gr), `14 25 78`, `81`, `99 19 8 98`, *licenciado* (nicemci?do), `12 20 1`, `81`, *de* (tu), *genero* (gejero), *podemos* (go?cmos), *seguir* (egsir), *su* (`154`)

Checks:

- The key was run over all the numbers by script (decode_9309.py --check): the counts are in the table. A word with a wrong, missing or extra number is a hole, unless a clear text of the time gives it.
- An AI agent copied the cipher from the images; a second one copied it again without seeing the first copy, the key or the reading. Together with exp. 12099 they differed in seven places, each looked at again on the enlarged image.
- A third agent, which had not made the reading, checked the earlier word list and its count. The count here is stricter than the one it checked: a word that only the sentence supports is now a hole.
- A further agent, which had made neither the reading nor these files, copied the cipher again, counted from the key files with a script of its own, and compared the words with the clear texts. Its corrections are in the text and the counts above.
- No person has checked the images or the texts. Zenodo was searched on 2 January 2027 (Prizmic, above). The printed literature and DECODE were not searched for this telegram.

Credit: Mark Vladimir Prizmic: first published reading (29 December 2026). Andrew Beling, with AI agents: a separate reading with its copies, count and translation. The key and the Ministry's clerks: see the top of this section. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- 10907 pp. 23-29: 38 of 107 cipher words: not sure or not read. Blocker: open-codes; word numbers that only this sentence supports, and words with a slip; no clear text of the time was found.
- 9309 pp. 5-6: 14 25 78; 81 (twice); 99 19 8 98 - blocker: no-key-material; 78, 81, 98 and 99 have no value in our key, and the draft of the time has *nch dice*, *diga* and *esta jsll*, which make no sense there. The same code in [olvera1876](../olvera1876/NOTES.md) has 99 *está*, and Prizmic reads 98 as *en* in the telegram of 7 January 1873; "está [19 8] en" still gives no sense, and his reading leaves the place open too; another telegram of General Rocha with a clear copy, or his key sheet, would settle them
- 9309 pp. 5-6: eleven words with slips that only the sentence supports (list above), and the name in `12 20 1` - blocker: no-key-material; the draft of the time does not give them

## Escalation

- [x] siblings: all pages of 10908 and 11019 looked at.
- [x] clear-pages: no clear text of this version in 10908.
- [x] known-keys: [garcia1873](../garcia1873/NOTES.md), [corona1873](../corona1873/NOTES.md) and [corona1871](../corona1871/NOTES.md) are other tables.
- [x] print: web searches, and Zenodo on 2 January 2027: two papers of M. V. Prizmic, named in their sections.
- [x] key-rebuild: rebuilt from a clear text of the time.
- [x] retry: 121 bracketed by the alphabetical word list, then confirmed by 10907 pp. 6-11.

## Credit

Andrew Beling, with AI agents. The key rests on the Ministry of War's clear copy of Rocha's telegram of 28 March 1874 (11019 p. 5). Mark Vladimir Prizmic published the telegrams of 5 September 1872, 31 December 1872 and 7 January 1873 first (Zenodo, 29 December 2026).
