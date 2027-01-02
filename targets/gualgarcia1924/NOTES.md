# gualgarcia1924: A. Gual García, acting Governor of Yucatán, to President Obregón, 28 August 1924

Status: no write-up: the text was known in clear in its own time (class **already solved**), so there is no page; recorded in the ledgers on 2 January 2027.

State of the work: read. 15 of 15 cipher words (100.0%): 12 straight from the key, 3 with a slip that the clear text of the time puts right. Andrew Beling, with AI agents, 1-2 January 2027. **The text was known in the office at the time**: typed clear copies of the time in the same file, PDF pp. 21-22. No first reading is claimed. Two copies of the cipher were made, the second without sight of the first, the key or any reading. Independent AI check; no person has compared the readings with the scans.

[Reading](reading.md) · [English](translation.md) · [clear text of the time](contemporary.txt) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [copy](transcription.txt) · [second copy](transcription_second.txt) · [doubtful shapes](doubts.tsv)

> {Clave Presidencia con Gobernación. Su respetable mensaje cifrado ayer punto} Gobernador Iturralde [embarcóse] ayer [para] ésa {efecto tratar} con usted asuntos {Gobierno Estado} no habiéndolo {hecho} antes por [falta] embarcación {Respetuosamente.El Srio.Gral.en Func.de Gob}

> {Cipher of the Presidency with the Interior. Your esteemed message in cipher of yesterday.} Governor Iturralde embarked yesterday for that city, {in order to deal} with you with matters of the {State Government}, not having {done so} before for want of a ship. {Respectfully. The Secretary General acting as Governor of the State, A. Gual García.}

{ } = in clear on the page. [ ] in the Spanish = the key does not give every letter.

## How it was read

`solve.py` tries every setting of a disk with four bands on the 90 numbers. The best gives Spanish at once. That settles the first three bands, and they alone give 11 of the 15 words. It does not settle the fourth band: only two numbers fall in it (85 and 86), and several settings score almost the same. The frozen key left that band blank. Then the clear copies on pp. 21-22 were opened. They agree with the first three bands, and *embarcación* fixes the fourth. Two words use it, *embarcación* and *para*. Two copies of the numbers have no difference and no doubtful figure.

## Count

| Text | cipher words | straight from the key | with the words the clear text of the time shows | holes | first copy, preferred shapes only | no doubtful shape |
|---|---:|---:|---:|---:|---:|---:|
| 28 Aug 1924 | 15 | 12 (80.0%) | 15 (100.0%) | 0 | 12 | 12 |

Three words differ from the key by one letter: *embarcóse* (26 = N), *para* (86 = B) and *falta* (24 = L). The clear copies show all three. They also have *a* before *efecto* and *de* before *embarcación*, which the cipher does not send.

## Weak points

- The fourth band rests on two numbers, and they disagree: with 85 = A, as *embarcación* needs, 86 is B, where *para* needs A.
- This disk setting is not the one Iturralde used in 1925 ([iturralde1925](../iturralde1925/NOTES.md)).

## What we knew before

On 27 December 2026 another session of this project had opened the whole August 1924 file, the clear copies included (not posted). It noted the heading, the sender and where the clear copies are, and made no key. The session that solved the telegram, on 1-2 January 2027, had read those notes. It opened the clear copies only after it had frozen the first three bands.

## The source

August 1924: record hq37vq84x of El Colegio de México (https://repositorio.colmex.mx/concern/archival_documents/hq37vq84x), 37 pages. An AI agent opened El Colegio's public repository in Andrew Beling's own Chrome browser, with his permission, on 27 December 2026, one page at a time and without a script, and downloaded the PDF with the site's own button. Nothing more was opened there for this work. All 37 pages were looked at; every cipher in the file is in one of the six folders named below. This repository closed El Colegio to scripts and agents on 23 December 2026 and changed that on 27 December: submissions that use its files are accepted, whatever tool was used to open them (`research/hunt_2026-12-23/mexico/README.md`). The site gives the licence of the scans as CC BY-NC-ND 4.0. No image is in this folder: the record is linked, and the words of the telegrams are transcribed.

- 28 Aug 1924: El Colegio de México, Biblioteca Daniel Cosío Villegas, Fondo Fernando Torreblanca, 2.10 Telegramas, MX CM_FCE 0009_2_2.10_0795_2_2, PDF p. 20 (clear copies pp. 21-22). 28 August 1924. Two typed clear copies of the President's staff, PDF pp. 21-22.

The other telegrams of August 1924 are in other keys, each in its own folder: [ferreira1924](../ferreira1924/NOTES.md) (San Diego), [dillon1924](../dillon1924/NOTES.md) (London), [carrillo1924](../carrillo1924/NOTES.md) (London, second key), [obregon1924-calles](../obregon1924-calles/NOTES.md) (Hamburg), [zuno1924](../zuno1924/NOTES.md) (Guadalajara).

Searched on 1 and 2 January 2027, in this repository (targets, catalogue, leads, pull requests and issues) and in the Zenodo papers on Mexican ciphers: no reading of these telegrams. This repository's hunt of 23 December 2026 came first to the files: its list of telegrams held back because a clear copy lies beside them (`research/hunt_2026-12-23/mexico/held.json`) names the record of August 1924, with "Dillon in London", and its README names p. 5 of the record of November 1925 as flagged but not opened. It gives no reading or key for these telegrams.

## Transcription doubts

No sign is marked as doubtful in either copy ([doubts.tsv](doubts.tsv) is empty). The maintainers compared no scan: El Colegio de México is not fetched, by rule.

## Remaining gaps

- The letters that differ from the key. Blocker: needs-physical-access. They are typed so on the only known copy. The sending form, or the sender's own copy, would show whose slip each one is. Neither was found in the files seen.
