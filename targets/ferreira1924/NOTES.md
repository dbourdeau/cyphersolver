# ferreira1924: Consul Ferreira, San Diego, and President Obregón, August 1924

Status: no write-up: the texts were known in clear in their own time (class **already solved**), so there is no page; recorded in the ledgers on 2 January 2027.

State of the work: read. 134 of 135 cipher words (99.3%): 119 straight from the key, 15 with a slip that the clear text of the time puts right. Andrew Beling, with AI agents, 1-2 January 2027. **All three texts were known in the office at the time**: typed clear copies and a clear draft in the same file, PDF pp. 3, 5, 25-27. No first reading is claimed. Two copies of the cipher were made, the second without sight of the first, the key or any reading. Independent AI check; no person has compared the readings with the scans.

[Reading](reading.md) · [English](translation.md) · [clear text of the time](contemporary.txt) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [copy](transcription.txt) · [second copy](transcription_second.txt) · [doubtful shapes](doubts.tsv)

**no. 393** (15 August 1924)

> {DIEZ ACTUAL DIJOME LOSANGELES} G. P. {COMILLAS HOY} salgo San [Francisco] para Hotel San Francis entrevistar [persona] comisión envío pertrechos López de Lara [aquí] Hotel Roslyn {COMPANIA} A. registróse [llegará] San Antonio {OPORTUNAMENTE DARE AVISO COMILLAS} anoche recibí otro San Francisco {COMILLAS} entrevista [de] persona encargada envío [pertrechos] {DICEME HAREMOS} embarque semana entrante de British Columbia {POSIBLE} embárqueme con pertrechos {AVISARELE OPORTUNAMENTE} su [destino] {INMEDIATAMENTE TELEGRAFIEME} E.G. P. Hotel San Francis mil dólares [estar] preparado [acompañarlo] {ESCRIBIERLE} detalles {COMILLES AUNQUE NO} garantizo veracidad [hechos] {DEJO A SUPERIOR} criterio [usted] el envío de cantidad {SOLICI TADA RESPETUOSAMENTE FOPURA FOPURA}

> {On the tenth of this month told me, from Los Angeles,} G. P.: {"Today} I leave for San Francisco, for the Hotel San Francis, to interview the person [on the] commission for the shipment of war material. López de Lara is here, Hotel Roslyn, {with} A.; he registered; he will reach San Antonio. {I will give notice in good time."} Last night I received another from San Francisco: {"}Interview with the person in charge of the shipment of war material; {he tells me we shall} ship next week from British Columbia. {Possibly} I shall embark with the war material. {I will tell you in good time} its destination. {Telegraph me at once:} E.G. P., Hotel San Francis, one thousand dollars, to be ready to go with him. {I will write you} the details." {Although I do not} guarantee the truth of the facts, {I leave to the higher} judgement of yourself the sending of the sum {asked for. Respectfully, Consul Ferreira.}

**SP.F.1007** (16 August 1924)

> {SP F 1007 Enterado su cable cifrado ayer En} algunos días {podremos} cerciorarnos de sinceridad {con que pue de} estar obrando P. {Afectuosamente Presidente Repú blica FULIRO FULIRO}

> {Informed of your cable in cipher of yesterday. In} a few days {we shall be able to} make sure of the sincerity {with which} P. may {be} acting. {Affectionately, the President of the Republic, A. Obregón.}

**no. 18** (30 August 1924)

> [G.] {DIJOME HOY POR TELEGRAMA} Vancouver {COMILLAS HASTA AYER ENCONTRE} M. regreso Victoria {COMINICAME} [orden] darme fondos regréseme {DICIENDOME NO CONSIGUIO} barco sin embargo opino comuniques Presidente prudente vigilancia costa Jalisco {PUNTO PREGUNTOME} habíate visto San Francisco notándolo reservado temo hayan descubierto {PUNTO IMPOSSIBLE} datos salida barco autoridades muéstranse esquivas [gobierno] {PUNTO} telegrafíame instrucciones Hotel Frye Seattle {COMILLAS} valido otros [medios] ya procuro informarme si G. obra o no de buena fe ofreciéndoseme otros informes que luego comunicaréle {RESPETUOSAMENTE}

> G. {told me today by telegram from} Vancouver: {"Until yesterday I did not find} M., back [from] Victoria. {He told me} [he would] give me an order [for] funds [for] my return, {saying that he had not obtained} a ship. However, I think you should inform the President: watching the coast of Jalisco is prudent. {He asked me} whether I had seen you in San Francisco; noticing that he is reserved, I fear they have found [me] out. {Impossible [to get]} data on the sailing of the ship; the authorities are evasive towards the Government. Telegraph me instructions, Hotel Frye, Seattle." Making use of other means, I am now trying to find out whether G. is acting in good faith or not, other reports being offered to me, which I will then communicate to you. {Respectfully, Consul Ferreira.}

Private men named in the telegrams are given by initials here, in the reading and in the clear text; in decryption.txt and words.tsv, the output of the key, only the first letter of their names is kept.

{ } = in clear on the page. [ ] in the Spanish = the key does not give every letter.

## How they were read

1. **No. 18** (399 letters, RUFILA). The letter counts show five alphabets in turn, starting again after each clear word. Annealing on the cipher letters alone (`solver/poly.cpp`, Spanish four-letter statistics) gives broken but plain Spanish: 320 of 399 letters right. A made-up text of the same shape came back in the same way.
2. **No. 393** (410 letters, FOPURA). The same search with the clear words of the telegram as context (`solver/poly2.cpp`) gives 306 of 410 letters right. Words recognised in that output (*anoche recibí otro San Francisco*, *persona encargada*, *embarque semana* and others) were then fixed by hand (`solver/fixed_no393.txt`), and a second run gave 356 of 410.
3. **SP.F.1007** (54 letters, FULIRO) is too short. Our earlier notes said that three of its alphabets are also in FOPURA. Every choice of five of the ten alphabets was tried: its first, fourth and fifth alphabets are the third, fourth and first of FOPURA. One letter clashes: 04.05 begins with R on the first copy, where the alphabet needs B; the second copy allows B.
4. All this was frozen. Then the clear copies were opened, and the alphabets were completed from them (key.tsv). The count below is made with these completed alphabets.

## Count

| Text | cipher words | straight from the key | with the words the clear text of the time shows | holes | first copy, preferred shapes only | no doubtful shape |
|---|---:|---:|---:|---:|---:|---:|
| no. 393 | 67 | 55 (82.1%) | 67 (100.0%) | 0 | 55 | 47 |
| SP.F.1007 | 8 | 8 (100.0%) | 8 (100.0%) | 0 | 8 | 0 |
| no. 18 | 60 | 56 (93.3%) | 59 (98.3%) | 1 | 56 | 54 |
| all | 135 | 119 (88.1%) | 134 (99.3%) | 1 | 119 | 101 |

"Straight from the key" means the completed key. In SP.F.1007 no word is checked outside itself: two of its five alphabets come from its own draft.

## What the cipher has and the clear copy does not

The staff of 1924 smoothed the text as they typed it. In no. 393 the cipher has *persona comisión envío pertrechos*; the copy leaves out *comisión*. It also types "Francisc" where the cipher has the hotel's name, *Francis*. In no. 18 the cipher has no *a*, *de*, *al*, *que me*; it says *orden darme fondos regréseme*, where the copy has *dar órdenes se me proporcionen fondos para que regréseme*; *barco*, not *barcos*; *ya procuro*, not *ya procedo*; *notándolo reservado*; *ofreciéndoseme*; *comunicaréle*; and *Frye Seattle*, the Hotel Frye in Seattle, where the copy has "Fryes Eattle". The reading follows the cipher.

## Weak points

- The sense of *persona comisión envío* is not clear; a word may have been lost.
- The type of p. 4 is broken: 17 of its 54 letters are marked doubtful, and at three the two copies prefer different letters. With the second copy's preferences 5 of 8 words come out.
- Pencil figures stand on two sheets: 8-3-4-7-2 on the draft of the FULIRO telegram (p. 5), 85430 at the head of the second RUFILA sheet (p. 24). They look like the numbers of the alphabets, but the alphabets the telegrams share do not fit them in any simple way. How a code word gives its five alphabets is open.
- The men named were not looked up outside this file.

## What we knew before

On 27 December 2026 another session of this project had opened the whole August 1924 file, the clear copies included (not posted). It had rebuilt twelve alphabets of these three telegrams, in part, from the clear copies. The session that worked on them again, on 1-2 January 2027, had read its notes. So it knew that five mixed alphabets take turns, that a code word chooses them, and that three alphabets of FOPURA come back in FULIRO. It had not opened the rebuilt alphabets or the clear copies when it froze its own; after that it used the clear copies to complete them.

## The source

August 1924: record hq37vq84x of El Colegio de México (https://repositorio.colmex.mx/concern/archival_documents/hq37vq84x), 37 pages. An AI agent opened El Colegio's public repository in Andrew Beling's own Chrome browser, with his permission, on 27 December 2026, one page at a time and without a script, and downloaded the PDF with the site's own button. Nothing more was opened there for this work. All 37 pages were looked at; every cipher in the file is in one of the six folders named below. This repository closed El Colegio to scripts and agents on 23 December 2026 and changed that on 27 December: submissions that use its files are accepted, whatever tool was used to open them (`research/hunt_2026-12-23/mexico/README.md`). The site gives the licence of the scans as CC BY-NC-ND 4.0. No image is in this folder: the record is linked, and the words of the telegrams are transcribed.

- no. 393: El Colegio de México, Biblioteca Daniel Cosío Villegas, Fondo Fernando Torreblanca, 2.10 Telegramas, MX CM_FCE 0009_2_2.10_0795_2_2, PDF pp. 1-2 (clear copy p. 3). 15 August 1924. Typed clear copy of the President's staff, PDF p. 3.
- SP.F.1007: El Colegio de México, Biblioteca Daniel Cosío Villegas, Fondo Fernando Torreblanca, 2.10 Telegramas, MX CM_FCE 0009_2_2.10_0795_2_2, PDF p. 4 (clear draft p. 5). 16 August 1924. Typed clear draft, PDF p. 5.
- no. 18: El Colegio de México, Biblioteca Daniel Cosío Villegas, Fondo Fernando Torreblanca, 2.10 Telegramas, MX CM_FCE 0009_2_2.10_0795_2_2, PDF pp. 23-24 (clear copies pp. 25-27). 30 August 1924. Typed clear copies of the President's staff, PDF pp. 25-27.

The other telegrams of August 1924 are in other keys, each in its own folder: [dillon1924](../dillon1924/NOTES.md) (London), [carrillo1924](../carrillo1924/NOTES.md) (London, second key), [obregon1924-calles](../obregon1924-calles/NOTES.md) (Hamburg), [zuno1924](../zuno1924/NOTES.md) (Guadalajara), [gualgarcia1924](../gualgarcia1924/NOTES.md) (Mérida).

Searched on 1 and 2 January 2027, in this repository (targets, catalogue, leads, pull requests and issues) and in the Zenodo papers on Mexican ciphers: no reading of these telegrams. This repository's hunt of 23 December 2026 came first to the files: its list of telegrams held back because a clear copy lies beside them (`research/hunt_2026-12-23/mexico/held.json`) names the record of August 1924, with "Dillon in London", and its README names p. 5 of the record of November 1925 as flagged but not opened. It gives no reading or key for these telegrams.

## Transcription doubts

28 signs have more than one possible shape. Each is in [doubts.tsv](doubts.tsv) with the shapes that the two copies allow, the one taken and why; none was settled by the sense. Whether these places were looked at again on the image after the key was known is not stated by the contributor. The maintainers compared no scan: El Colegio de México is not fetched, by rule.

## Remaining gaps

- The letters that differ from the key. Blocker: needs-physical-access. They are typed so on the only known copy. The sending form, or the sender's own copy, would show whose slip each one is. Neither was found in the files seen.
- How a code word selects its five alphabets, and the letters not used in these telegrams. Blocker: no-key-material. The key sheet of the consulate or another telegram with one of these code words would settle it.
