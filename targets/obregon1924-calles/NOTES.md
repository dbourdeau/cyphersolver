# obregon1924-calles: President Obregón to General Calles, Hamburg, 23 August 1924

Status: no write-up: the text was known in clear in its own time (class **already solved**), so there is no page; recorded in the ledgers on 2 January 2027.

State of the work: read. 74 of 74 cipher words (100.0%): 66 straight from the key, 8 with a slip that the clear text of the time puts right. Andrew Beling, with AI agents, 1-2 January 2027. **The text was known in the office at the time**: the sender's own clear draft in the same file, PDF p. 8. No first reading is claimed. Two copies of the cipher were made, the second without sight of the first, the key or any reading. Independent AI check; no person has compared the readings with the scans.

[Reading](reading.md) · [English](translation.md) · [clear text of the time](contemporary.txt) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [copy](transcription.txt) · [second copy](transcription_second.txt) · [doubtful shapes](doubts.tsv)

> {C.P.Combinada} acabo [recibir] de Doctor Dillon {si guiente mensaje.-Le agradezco infinito sus dos cablegramas;acabo} de [visitar] estadistas franceses [españoles] {regreso a Londres} para ponerme a [las] órdenes de [Calles] si me lo {permite telegrafíele} cargo del Consulado Mexicano {en Londres,el quin ce de Agosto informándole} que llego el diez y siete al Savax Hotel {presentarele} con gusto McDonald [que] estará ya {en Esco cia y con} otros estadistas europeos {Consul Mexicano recibió datos de la Secre taría de Relaciones} para mi pero no me los entrego {diciendo} que no sabía mi paradero {si aludidos datos} son los prometidos destinados a [McDonald] {ruégole atentamente} me los mande a Londres a mi Banco {como siempre." Y hele contestado lo que copio a continuación:-"Ya transcríbole} Gral. Calles para que [conozca] buena {disposición de Usted}

> I have just received from Doctor Dillon {the following message: "I thank you infinitely for your two cablegrams. I have just} visited French and Spanish statesmen. {I am returning to London} to put myself at the orders of Calles, if he {will allow me. I telegraphed him} in care of the Mexican Consulate {in London on the fifteenth of August, informing him} that I would arrive on the seventeenth at the Savax Hotel. {I will introduce him} with pleasure to McDonald, who will by then be {in Scotland, and to} other European statesmen. {The Mexican Consul received data from the Ministry of Foreign Affairs} for me, but did not hand them to me, {saying} that he did not know my whereabouts. {If the said data} are those promised, meant for McDonald, {I beg you kindly} to send them to me in London, to my bank, {as always." And I have answered what I copy below: "I am already passing it on to} General Calles, so that he may know your good {disposition."}

{ } = in clear on the page. [ ] in the Spanish = the key does not give every letter.

## How it was read

The two pages are a faint typed copy, 445 numbers. The search over the two letter bands needs only the numbers (`solve.py`). That gives 52 of the 100 values, and 41 of the 66 words that come out need no more. The rest came from the sense. 27-52 fell between the words, and ten numbers from 80 to 99 took their letters from the words around them: 80 A, 82 C, 83 D, 84 E, 89 I, 94 N, 95 O, 97 R, 98 S, 99 T. They run in order but not without a break: 80 to 84 and 97 to 99 count from A = 80, while 89, 94 and 95 are one letter behind. The ten other numbers of this row occur nowhere. The key was frozen; then the clear draft on p. 8 was opened. It has the same message. The draft also has *y* before *españoles* and *a* before *cargo*, which the cipher does not send.

## Count

| Text | cipher words | straight from the key | with the words the clear text of the time shows | holes | first copy, preferred shapes only | no doubtful shape |
|---|---:|---:|---:|---:|---:|---:|
| 23 Aug 1924 | 74 | 66 (89.2%) | 74 (100.0%) | 0 | 63 | 25 |

The words with a slip are *recibir* (one figure without ink), *visitar* (one letter not sent), *españoles*, *las*, *Calles*, *que*, *McDonald* (the second time) and *conozca*. The draft shows them all.

## Weak points

- The print is faint. 3 and 8, and 0, 6 and 9, are hard to tell apart: 102 numbers are marked doubtful by at least one copy, and only 25 words hold none. Where the first copy preferred a shape that makes no sense, another was taken only if both copies had listed it before decoding (doubts.tsv). The draft confirms every word.
- The extra H before *órdenes* (09.12) may be 36, a blank, rather than 06; then *las* has no slip.
- "Savax" is typed so in the draft too; probably the Savoy Hotel.

## What we knew before

On 27 December 2026 another session of this project had opened the whole August 1924 file, the clear copies included (not posted). It noted the heading, "two-digit numbers" and the place of the clear draft, and made no key. The session that solved the telegram, on 1-2 January 2027, had read those notes. It opened the draft only after it had frozen the key.

## The source

August 1924: record hq37vq84x of El Colegio de México (https://repositorio.colmex.mx/concern/archival_documents/hq37vq84x), 37 pages. An AI agent opened El Colegio's public repository in Andrew Beling's own Chrome browser, with his permission, on 27 December 2026, one page at a time and without a script, and downloaded the PDF with the site's own button. Nothing more was opened there for this work. All 37 pages were looked at; every cipher in the file is in one of the six folders named below. This repository closed El Colegio to scripts and agents on 23 December 2026 and changed that on 27 December: submissions that use its files are accepted, whatever tool was used to open them (`research/hunt_2026-12-23/mexico/README.md`). The site gives the licence of the scans as CC BY-NC-ND 4.0. No image is in this folder: the record is linked, and the words of the telegrams are transcribed.

- 23 Aug 1924: El Colegio de México, Biblioteca Daniel Cosío Villegas, Fondo Fernando Torreblanca, 2.10 Telegramas, MX CM_FCE 0009_2_2.10_0795_2_2, PDF pp. 9-10 (clear draft p. 8, SP.F.1286). 23 August 1924. Typed draft in clear, SP.F.1286, PDF p. 8, with the words to be enciphered underlined in pencil.

The other telegrams of August 1924 are in other keys, each in its own folder: [ferreira1924](../ferreira1924/NOTES.md) (San Diego), [dillon1924](../dillon1924/NOTES.md) (London), [carrillo1924](../carrillo1924/NOTES.md) (London, second key), [zuno1924](../zuno1924/NOTES.md) (Guadalajara), [gualgarcia1924](../gualgarcia1924/NOTES.md) (Mérida).

Searched on 1 and 2 January 2027, in this repository (targets, catalogue, leads, pull requests and issues) and in the Zenodo papers on Mexican ciphers: no reading of these telegrams. This repository's hunt of 23 December 2026 came first to the files: its list of telegrams held back because a clear copy lies beside them (`research/hunt_2026-12-23/mexico/held.json`) names the record of August 1924, with "Dillon in London", and its README names p. 5 of the record of November 1925 as flagged but not opened. It gives no reading or key for these telegrams.

## Transcription doubts

102 signs have more than one possible shape. Each is in [doubts.tsv](doubts.tsv) with the shapes that the two copies allow, the one taken and why; 3 were settled by the sense. Whether these places were looked at again on the image after the key was known is not stated by the contributor. The maintainers compared no scan: El Colegio de México is not fetched, by rule.

## Remaining gaps

- The letters that differ from the key. Blocker: needs-physical-access. They are typed so on the only known copy. The sending form, or the sender's own copy, would show whose slip each one is. Neither was found in the files seen.
- The values of 79, 81, 85-88, 90-93, 96 and 00. Blocker: no-key-material. These numbers are not used in the only telegram known in this key. Another telegram headed "C.P. Combinada" would show them.
