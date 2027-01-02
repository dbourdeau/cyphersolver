# carrillo1924: President Obregón to Consul Carrillo, London, 26 August 1924

Status: no write-up: the text was known in clear in its own time (class **already solved**), so there is no page; recorded in the ledgers on 2 January 2027.

State of the work: read. 19 of 19 cipher words (100.0%): 18 straight from the key, 1 with a slip that the clear text of the time puts right. Andrew Beling, with AI agents, 1-2 January 2027. **The text was known in the office at the time**: the clear draft of the same message, PDF p. 11 (SP.F.1284). No first reading is claimed. Two copies of the cipher were made, the second without sight of the first, the key or any reading. Independent AI check; no person has compared the readings with the scans.

[Reading](reading.md) · [English](translation.md) · [clear text of the time](contemporary.txt) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [copy](transcription.txt) · [second copy](transcription_second.txt) · [doubtful shapes](doubts.tsv)

> {SP F 1284 En mesaje cifrado de 23 deciale lo siguiente Usted debió haber localizado} a señor Dillon y entregado o {trasmitirle mensajes que recibió} para el pues su {excusa de ignorar paradero} dicho señor {no está} debidamente fundada ya {que un esfuerzo} suyo ligero {para localizarlo habría removido este esco llo Debe usted enviar datos que dieronsele a} Savax [Hotel] {Veintiuno Veintiuno}

> {In the cipher message of the 23rd I told you the following: You should have found} Mr Dillon and delivered or {passed on to him the messages you received} for him, since your {excuse of not knowing the whereabouts of} the said gentleman {is not} duly founded, as {a} small {effort} of yours {to find him would have removed this obstacle. You must send the papers that were given to you to the} Savax Hotel. {Veintiuno. Affectionately, the President of the Republic, A. Obregón.}

{ } = in clear on the page. [ ] in the Spanish = the key does not give every letter.

## How it was read

On 23 August Obregón cabled the consul in the "Dillon" key ([dillon1924](../dillon1924/NOTES.md)). Carrillo answered on the 26th (PDF p. 13): "Cable anterior imposible decifrarlo carezco llave Dillon Alemania honrareme cumplimentar ordenes". The same day the message went again with this key. What was in cipher the first time is partly in clear the second time, and the other way round. So each text opened the other. At that point 78 of 83 letters agreed, with EN in 14.07 taken for a clear word. When the draft had been opened, EN proved to be cipher, for the *su* of *pues su*, and the count rose to 84 of 85. 85 letters stand in six passages; they match *a señor Dillon y entregado o*, *para él, pues su*, *dicho señor*, *debidamente fundada, ya*, *suyo ligero* and *Savax Hotel* letter for letter.

## Count

| Text | cipher words | straight from the key | with the words the clear text of the time shows | holes | first copy, preferred shapes only | no doubtful shape |
|---|---:|---:|---:|---:|---:|---:|
| 26 Aug 1924 | 19 | 18 (94.7%) | 19 (100.0%) | 0 | 18 | 8 |

One word, *Hotel*, has a letter that another word contradicts. The draft shows it.

## Weak points

- **The key is made from the text it reads.** With 85 letters in five alphabets, most values are seen once. What supports it: the lengths of all six passages fit, and 29 letters come back in the same alphabet, 28 of them with the same value. With another number of alphabets, from 1 to 9, at least 7 change; with the text shuffled at least 22 (`control.py`).
- The repository's own test (`docs/_validate.py`) says "underdetermined", as it must for so few letters in five alphabets: the letters alone do not prove the key. The clear draft does.
- M, N and H are hard to tell apart in this type (doubts.tsv).

## What we knew before

On 27 December 2026 another session of this project had opened the whole August 1924 file, the clear copies included (not posted). It noted that p. 14 repeats the message of p. 12 in another cipher, and made no key. The session that found this key, on 1-2 January 2027, had read those notes. It opened the clear draft only after the first comparison.

## The source

August 1924: record hq37vq84x of El Colegio de México (https://repositorio.colmex.mx/concern/archival_documents/hq37vq84x), 37 pages. An AI agent opened El Colegio's public repository in Andrew Beling's own Chrome browser, with his permission, on 27 December 2026, one page at a time and without a script, and downloaded the PDF with the site's own button. Nothing more was opened there for this work. All 37 pages were looked at; every cipher in the file is in one of the six folders named below. This repository closed El Colegio to scripts and agents on 23 December 2026 and changed that on 27 December: submissions that use its files are accepted, whatever tool was used to open them (`research/hunt_2026-12-23/mexico/README.md`). The site gives the licence of the scans as CC BY-NC-ND 4.0. No image is in this folder: the record is linked, and the words of the telegrams are transcribed.

- 26 Aug 1924: El Colegio de México, Biblioteca Daniel Cosío Villegas, Fondo Fernando Torreblanca, 2.10 Telegramas, MX CM_FCE 0009_2_2.10_0795_2_2, PDF p. 14. 26 August 1924. The message is SP.F.1284 of 23 August again; its clear draft is PDF p. 11.

The other telegrams of August 1924 are in other keys, each in its own folder: [ferreira1924](../ferreira1924/NOTES.md) (San Diego), [dillon1924](../dillon1924/NOTES.md) (London), [obregon1924-calles](../obregon1924-calles/NOTES.md) (Hamburg), [zuno1924](../zuno1924/NOTES.md) (Guadalajara), [gualgarcia1924](../gualgarcia1924/NOTES.md) (Mérida).

Searched on 1 and 2 January 2027, in this repository (targets, catalogue, leads, pull requests and issues) and in the Zenodo papers on Mexican ciphers: no reading of these telegrams. This repository's hunt of 23 December 2026 came first to the files: its list of telegrams held back because a clear copy lies beside them (`research/hunt_2026-12-23/mexico/held.json`) names the record of August 1924, with "Dillon in London", and its README names p. 5 of the record of November 1925 as flagged but not opened. It gives no reading or key for these telegrams.

## Transcription doubts

13 signs have more than one possible shape. Each is in [doubts.tsv](doubts.tsv) with the shapes that the two copies allow, the one taken and why; none was settled by the sense. Whether these places were looked at again on the image after the key was known is not stated by the contributor. The maintainers compared no scan: El Colegio de México is not fetched, by rule.

## Remaining gaps

- The letters that differ from the key. Blocker: needs-physical-access. They are typed so on the only known copy. The sending form, or the sender's own copy, would show whose slip each one is. Neither was found in the files seen.
- The letters of the five alphabets that this telegram does not use. Blocker: too-short. 85 letters use about half of each alphabet. Another telegram with the code word Veintiuno would fill them in.
