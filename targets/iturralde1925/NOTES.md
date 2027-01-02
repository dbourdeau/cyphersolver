# iturralde1925: Governor Iturralde of Yucatán to President Calles, 2 November 1925

Status: no write-up: the text was known in clear in its own time (class **already solved**), so there is no page; recorded in the ledgers on 2 January 2027.

State of the work: read. 72 of 76 cipher words (94.7%): 71 straight from the key, 1 with a slip that the clear text of the time puts right. Andrew Beling, with AI agents, 1-2 January 2027. **The text was known in the office at the time**: written in pencil between the lines of the received form. No first reading is claimed. Two copies of the cipher were made, the second without sight of the first, the key or any reading. Independent AI check; no person has compared the readings with the scans.

[Reading](reading.md) · [English](translation.md) · [clear text of the time](contemporary.txt) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [copy](transcription.txt) · [second copy](transcription_second.txt) · [doubtful shapes](doubts.tsv)

> {Honrome manifestarle ayer le comuniqué haberse verificado elecciones sin novedad todo Estado, explicandole incidentes ocurridos esta capital  punto Autoridades judiciales y procurador Ge neral Justicia trabajan activamente respecto incidentes expresados para fines de justicia punto.- Continua el orden en todo el Estado y esta Capital manifestandole} [con] pena que Ancona Albertos y [Miguel] Cantón {encuentranse} local [Centro] Cantonista con grupo individuos armados {los mismos que} cometieron [atropellos] y fueron causa incidentes ocurridos pero como general Ortega se ha puesto de parte de ellos he creído prudente para evitar fricciones pues ha demostrado parcialidad en sus actos comunicárselo a Ud. {punto considero que} terminadas [elecciones] no tiene razón {ni se explica} la existencia de ese grupo de individuos que tienen armas {punto suplico a Vd. se sirva} dictar las órdenes que estime convenientes para evitar fricciones con Jefatura Operaciones {Afectuosamente.- El Gobernador Cont. del}

> {... I inform you} with regret that Ancona Albertos and Miguel Cantón {are at the} premises of the Centro Cantonista with a group of armed individuals, {the same who} committed outrages and were the cause of the incidents that occurred; but as General Ortega has taken their side, I have thought it prudent, to avoid friction, since he has shown partiality in his acts, to report it to you. {I consider that,} the elections being over, there is no reason for, {nor can one explain,} the existence of that group of individuals who have arms. {I beg you to be so good as} to issue the orders you think fit to avoid friction with the Military Command (Jefatura de Operaciones). {Affectionately. The Constitutional Governor of the State, J. Iturralde.}

{ } = in clear on the page. [ ] in the Spanish = the key does not give every letter.

## What it is

A telegram of three sheets on the form of the Telégrafos Nacionales, no. 56 from Mérida, 2 November, 493 words. The first part is in clear: the elections passed without trouble in the whole State, and the courts are working on the incidents in the capital. Then come 427 two-figure numbers in six passages, between words in clear.

## How it was read

1. The numbers were copied by a reader told not to look at the pencil letters, then a second time from images with the pencil covered. The two copies agree in the preferred figure at all 427 places; 19 places are marked doubtful (doubts.tsv).
2. `solve.py` tries every setting of a disk with four bands. One setting stands alone: 3, 4, 3, 7 places.
3. The key was frozen. Then the pencil was opened. It gives the same letters. At 24 in *atropellos* the key gives A; the pencil writes the L that the word needs.

## Count

| Text | cipher words | straight from the key | with the words the clear text of the time shows | holes | first copy, preferred shapes only | no doubtful shape |
|---|---:|---:|---:|---:|---:|---:|
| 2 Nov 1925 | 76 | 71 (93.4%) | 72 (94.7%) | 4 | 71 | 53 |

Five words differ from the key by one letter: *con* (28 = F), *Miguel* (01 = D), *Centro* (62 = M), *atropellos* (24 = A), *elecciones* (24 = A). The figures are plain on the form. The pencil mends only *atropellos*, so the other four are holes.

## Weak points

- The year is not on the form; it comes from the file (telegrams of November 1925) and from Iturralde and Calles being in office.
- The telegram names living people of 1925 and accuses them; nothing outside this file was looked up.

## What we knew before

A session of ours that sorted the file on 26 December 2026 saw that the numbers have pencil letters over them and noted the heading, sender and date. It made no key and noted no text. The session that solved the telegram had those notes, and the pencil stayed covered until the key was frozen.

## The source

November 1925: record pk02cc84b of El Colegio de México (https://repositorio.colmex.mx/concern/archival_documents/pk02cc84b), 28 pages. Andrew Beling opened the record himself on 26 December 2026 and saved the PDF by hand; we worked from that file. All 28 pages were looked at. The ciphers are on pp. 2-4 ([iturralde1925](../iturralde1925/NOTES.md)) and pp. 5-9 ([zuno1924](../zuno1924/NOTES.md)). This repository closed El Colegio to scripts and agents on 23 December 2026 and changed that on 27 December: submissions that use its files are accepted, whatever tool was used to open them (`research/hunt_2026-12-23/mexico/README.md`). The site gives the licence of the scans as CC BY-NC-ND 4.0. No image is in this folder: the record is linked, and the words of the telegrams are transcribed.

- 2 Nov 1925: El Colegio de México, Biblioteca Daniel Cosío Villegas, Fondo Fernando Torreblanca, 2.10 Telegramas, MX CM_FCE 0009_2_2.10_0810, PDF pp. 2-4. 2 November (1925: the file holds November 1925). Pencil letters written above every number on the form, hand unknown.

A disk with other settings is used in [gualgarcia1924](../gualgarcia1924/NOTES.md), also from Mérida.

Searched on 1 and 2 January 2027, in this repository (targets, catalogue, leads, pull requests and issues) and in the Zenodo papers on Mexican ciphers: no reading of these telegrams. This repository's hunt of 23 December 2026 came first to the files: its list of telegrams held back because a clear copy lies beside them (`research/hunt_2026-12-23/mexico/held.json`) names the record of August 1924, with "Dillon in London", and its README names p. 5 of the record of November 1925 as flagged but not opened. It gives no reading or key for these telegrams.

## Transcription doubts

19 signs have more than one possible shape. Each is in [doubts.tsv](doubts.tsv) with the shapes that the two copies allow, the one taken and why; none was settled by the sense. Whether these places were looked at again on the image after the key was known is not stated by the contributor. The maintainers compared no scan: El Colegio de México is not fetched, by rule.

## Remaining gaps

- con, Miguel, Centro, elecciones: one letter each differs from the key. Blocker: needs-physical-access. The figures are plain on the received form and the pencil decipherment keeps the wrong letters. The form handed in at Mérida would settle them.
