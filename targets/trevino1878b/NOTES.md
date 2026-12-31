# trevino1878b: General Treviño, Monterrey, to the Minister of War, 31 May and 3 June 1878: three part-code telegrams, already known in clear, code partly rebuilt

Status: already known in clear. The Ministry deciphered these telegrams in 1878, with gaps, and its clear texts are in the file. New here: 149 values of the
code, tested on a held-out telegram (43 of 46; **the test was not fully blind**, see "Test"), and an explanation of a word that the clerk could not read. No person has checked the images or the readings.

30 December 2026: `9922-54` set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 102 of 104 cipher words, 96 by the key alone.

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9922, on Memórica México
([PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9922.pdf), SHA-256
`e340def93774edf385e491735f72aaa214ac1a8f2b3694426670712d7de2b908`). Licence on the record: « Uso educativo no comercial ». The scans are linked, not copied.

| Text | Cipher | Decipherment of the time | Numbers |
|---|---|---|---|
| 31 May 1878 | p. 51-52 | p. 50 (f. 35), two gaps, five words underlined as nonsense | 202 |
| 3 June 1878, the same text sent again | p. 54 | p. 53 (f. 37), one gap | 201 |
| 3 June 1878 | p. 61 | p. 60 (f. 44), one word in pencil, not understood | 82 |

This is not the key of [trevino1878](../trevino1878/NOTES.md), a substitution with numbers 1 to 89 in the same file.

## What they say

- **31 May, repeated on 3 June.** Escobedo has crossed the border with seventy or more men (*seten* in the cipher); Colonel Nuncio follows him and will act with Naranjo. Treviño has no horses and no
  money. He asks the Government to unmask Charles, who does nothing against the rebels.
- **3 June.** Charles is ready to help after all. The report from Brownsville is exaggerated. The towns will not help because nobody pays them; Treviño asks for funds.
  The Minister answered on 5 June (p. 59) that he would be served first with funds.

## The code

| Numbers | Content | Examples |
|---|---|---|
| about 1-300 | letters and syllables, in **reverse** alphabetical order | 6 za, 12 ya, 66 te, 80 s, 136 n, 218 fo, 253 de, 298 a |
| about 500-6400 | words, in alphabetical order | 570 amigo, 1365 con, 4106 movimiento, 5035 que, 6146 todo, 6368 unido |
| 6800s and 7800-7900s | places and persons | 6805 Coahuila, 7826 Charles, 7856 Escobedo, 7954 Naranjo |

A small number with *cs* after a verb gives its ending (15 past, 27 future, 86 *-ndo*). `80` (*s*) marks the plural. [key.tsv](key.tsv) says for each value whether it was in the tested key or was
added afterwards. No code book was seen.

**The word not read in 1878.** On 3 June the clerk left *oprsahayala* in pencil after "movimiento de Escobedo, y". It is the literal decode of 113 88 6 298 12 155 (*sa* for our *za*, *ha* for our *a*).
113 is *op*, between 110 *os* and 114 *on*. With 213, which should be *ga* (212 is *ge*, 214 *g*), the name is **Garza Ayala**. Treviño made the same slip in *haga* in both
sendings (203 113). The Ministry's own cipher order to him of 25 May (p. 56) speaks of Garza Ayala raising men at Laredo, Texas. 213 itself does not occur, so *Garza* stays in brackets.

**Same word list as Patiño's code?** Eight words occur in both this key and [patino1878](../patino1878/NOTES.md). The difference between the two numbers depends only on the first letter:
*con*, *contar* +100; *gente* +105; *hacer*, *hombre* +95; *que*, *quien* +115; *rumbo* +115. (Confirmed 26 Dec 2026, issue #4237: seven correspondents used one list; whole table in [ogazon1877](../ogazon1877/NOTES.md).) The three pairs with the same first letter agree exactly. The verb endings 15, 27 and
85 are also the same; the gerund is not (86 here, 81 there). This points to one word list, numbered twice. It was noticed after the key was made and is not a preregistered test. The syllables differ (alphabetical there,
reversed here). No value of `patino1878` is changed: for the five first letters with a known difference, none of its open numbers
falls on a word known here.

## Test

The key was taken from the telegram of 31 May / 3 June only (p. 50-51, 53-54), hashed, and applied to p. 61. The decode was hashed before the clear text of p. 60 was opened for the measurement.
A second agent had copied that page from the image alone.

| | Result |
|---|---|
| Values in place on p. 61 | 43 of 46 (0.935) |
| Best of 200 shuffled keys, three seeds | 0.348, 0.348, 0.348 |
| Bar, fixed before | 0.75 and above every shuffled key |

The three failures: 113 (*ga* of *Garza*) and 6 (*za*, which the clerk wrote *sa*), both in the word he did not understand, and the final *os* of *auxilios*, where he has *auxilio*.

- **Limit.** Before the protocol was written, a sheet of small pictures of pages 44 to 79 had been opened, and a few words of p. 60 could be read on it. The agent that copied p. 60 also
  named three of its words in its report before the measurement. The key takes no value from them; 216 and 231 were left out for that reason. The test is therefore not fully blind.
- The hashes were kept locally, not posted beforehand.
- **Order, descriptive only.** In the tested key the 78 syllables are in reverse alphabetical order in 99.1 % of the pairs (best of 5,000 random orders 64 %); the 38 words in perfect order (best 75 %).
  The order of the code did not choose the values of the tested key.
- **Changes after the test.** 28 values added; 113 changed from *ga* to *op* and 143 from *n* to *m*, both by the order of the code, which also gave the cut of 216 / 231. `key.tsv` as it stands has no score of its own.

Files: [verification](verification/PROTOCOLE-1.md) (protocol and hashes, in French). `cle_gelee.tsv` is the tested key.

## Transcription

A second Claude agent copied the three cipher telegrams from the images alone. It agrees on 202 of 202 numbers (p. 54, with the date), 82 of 82 (p. 61) and 198 of 202 (p. 51). On p. 51 the four differences are
one number in an ink blot, one 87 that we had read 57 (the image and the second sending give 87), and the last two numbers, on the back, which our first copy left out. The two sendings differ from each other in 18 places;
these are slips of the sender or the telegraph and are kept.

## Count

| Text | Key alone | Key or clear of the time |
|---|---|---|
| 31 May, sent again 3 June (one text) | 96 of 104 (92.3 %) | 102 of 104 (98.1 %) |
| 3 June (p. 61) | 42 of 49 (85.7 %) | 46 of 49 (93.9 %) |
| both | 138 of 153 (90.2 %) | 148 of 153 (96.7 %) |

**Key or clear of the time** (30 December 2026). A word that stands in a clear copy of the same message counts as read (Daniel Bourdeau, issue #4889). Ten of the 15 open words stand in the Ministry's decipherment
at the same place: *hombres*, *salió*, *haga*, *esfuerzo*, *decirlo*, *porque*; *Charles*, *proporcione*, *fondos*, *se*. Five stay open: *Guerrero* (the first decipherment has *guía*), *setenta* (the clerk wrote
*seten*), *Garza* (not understood), *algunos* (left out) and *auxilios* (the clerk wrote *auxilio*). Rule, table and control: [dudout/count-3012](dudout/count-3012/README.md).

**Key alone** (23 December 2026). 138 of 153 cipher words (0.902) are given by the numbers without a slip: 96 of 104 in the text sent twice, 42 of 49 in the other. *hombres*, *fondos* and *proporcione* are not
counted: the cipher has only the stem. The values come from the decipherments of the time, so this says how complete the key is; it is not a new reading. On 23 December `docs/_check_reading.py` rated the readings below its line,
because the open words are spread over many sentences.

## Transcription doubts

- `128` after 261 (9922-51) - read: 128 under an ink blot; the second sending has 129; *o* of *Nuncio*
- `5066` (9922-51, 9922-54) - read: 5066 in both sendings; the clear says *salió*, whose place would be near 5566, after 5557 *rumbo*
- `231` or `241` (9922-51 / 9922-54) - read: 231 and 241; 231 *er* fits *esfuerzo*, whose last syllable is missing
- `1694` (9922-51, 9922-54) - read: 1694; one decipherment gives *decímetro*, the other *decir*

## Other telegrams in this code (issue #3559, Vincent Johansson with Google Gemini, MIT licence)

Three telegrams of exp. XI/481.4/9920 (catalogue 11484), compared with the scan in the review of the issue (24 Dec 2026, an AI agent). Decoded in part, not read.

- **PDF p. 42**, Doroteo López, 11 June 1878: *Con anterioridad 369. 15cs 7870. 999. 99. 4545. 5803. 13. 2508. 99 = Sírvase U. 4852. 154. 75. 155. 982. para que 5151. 43cs. 89. 101. 155. 261. 110. en concepto que 2549. 203. 75. 251. 5281. 85cs. en Tepic*. The syllables of [key.tsv](key.tsv) fit without a change: 203 75 251 *ha sido*, 101 155 261 110 *Palacios*. They give 12 of 25 numbers; every word number is open. By its place 5281, with the participle ending 85cs, should be a verb in *re-*.
- **PDF p. 36**, Luis Mier y Terán, 26 May 1878: *Recibido su telégrama en cifras 5870. 27cs. 1586. 93. 257. 124. 251. 147 (or 177). 182. 252*. Correction of 26 Dec 2026 (issue #4237): the syllables of Treviño's numbering do not apply; in Mier y Terán's own numbering 93 257 124 251 177 182 252 is *extrictamente* ([ogazon1877](../ogazon1877/NOTES.md)).
- **PDF p. 39**, J. Alonso Flores, 29 May 1878. Its decipherment of the time is on p. 38: *He redoblado la vigilancia y tomado providencias para evitar cualquiera trastorno aunque no temo pronunciamiento arriba. No hay novedad.* It gives 5172 redoblar, 6563 vigilancia, 6160 tomar, 4930 providencia, 4410 para, 2508 evitar, 1551 cualquiera, 6271 trastorno, 6038 temer. Five of these stand a few places too low for the word list here (4410 *para* before 4422 *pagar*, 4930 *providencia* before 4934 *proporcionar*, 5172 before 5200 *recurso*, 2508 before 2513 *esta*, 1551 before 1554 *coronel*), so Flores may have used another setting of the list. The values are not in key.tsv.

## Remaining gaps

These are gaps of the key. Where the clear of the time gives the word, it counts as read (see "Count").

- 413 after *proporcione* (9922-61) - blocker: no-key-material; the clerk of 1878 left it out, *algunos* is a guess
- 78 before *presten*, 17 and 193 in *auxilios*, 4705 where the clerk put *porque*, 5066 - blocker: no-key-material; each needs another telegram in this code
- 7626 (9922-61) - blocker: no-key-material; the clerk put *Charles*, which is 7826

## Prior work

Searched on 23 December 2026: this repository (main 661ece0a109, open pull requests, issues): nothing on these three telegrams. `trevino1878` (#3213, #3327) and issues #3246 and #3264 by 0xmontalvo concern other
keys. DECODE public search of the same day: Treviño 0 records; 481.4, 29 records, none Mexican. **Not searched:** Cryptiana live, HCPortal, the printed Archivo del General Porfirio Díaz for these
telegrams, biographies of Treviño, Escobedo and Garza Ayala. No claim of priority.

## Credit

The Ministry's clerks of 1878 deciphered the telegrams. dudout (Brice Dudout, with Claude agents): transcription, code values and test.

## 8 more telegrams (issues #5240 and #5249, tox5tox5)

The word code in Treviño’s numbering, eight telegrams. The clear copies give 101 new numbers (issue #5240) and 52 more (issue #5249), and confirm 36 that Joshua Farrow had computed in [ogazon1877](../ogazon1877/NOTES.md) (issues #4237 and #4252). By the contributor three telegrams were decoded with the table before their copies were opened: 36 of 37 computed numbers were exact, and one (734) gave *auxilio* for *auxiliar*. That the table was fixed first is the contributor’s word. All values are in key_additions_11891-92.tsv; key.tsv is unchanged. The endings (Ncs, qsqs) are not all explained: the reading has the form that the clear copy gives.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11891 p. 155](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11891.pdf#page=155) | Gerónimo Treviño | Monterrey, 1878-06-24 | none found | 8 | 4 | 4 | 0 | 0 |
| [11891 p. 162](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11891.pdf#page=162) | Gerónimo Treviño | Monterrey, 1878-06-25 | p. 163 | 95 | 66 | 57 | 3 | 6 |
| [11891 pp. 186-187](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11891.pdf#page=186) | Gerónimo Treviño | Saltillo, 1878-07-10 | pp. 188-189 | 143 | 78 | 61 | 17 | 0 |
| [11891 pp. 195-196](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11891.pdf#page=195) | Gerónimo Treviño | Saltillo, 1878-07-15 | p. 194 | 131 | 80 | 74 | 6 | 0 |
| [11891 p. 209](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11891.pdf#page=209) | Carlos Díez Gutiérrez, for Treviño, Naranjo and Canales | San Luis Potosí, 1878-07-31 | p. 210 | 35 | 24 | 20 | 4 | 0 |
| [11892 pp. 47-48](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11892.pdf#page=47) | Gerónimo Treviño | Matehuala, 1878-09-02 | pp. 49-50 | 155 | 96 | 87 | 9 | 0 |
| [11892 p. 69](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11892.pdf#page=69) | Gerónimo Treviño | Monterrey, 1878-09-11 | p. 71 | 126 | 101 | 92 | 7 | 2 |
| [11892 p. 81](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11892.pdf#page=81) | Gerónimo Treviño | Monterrey, 1878-09-21 | p. 83 | 79 | 36 | 29 | 2 | 5 |

Together: 772 numbers, 485 cipher words, 424 from the key, 48 more from the clear copies, 13 not settled.

Files: [reading](reading_11891-92.md) · [English](translation_11891-92.md) · [word by word](words_11891-92.tsv) · [check](decode_11891-92.py)

Words with a slip (the word, and in brackets what the key gives):

- 11891 p. 162: *abusos* (? bu so s), *esa* (? sa), *que* (?). Not settled: a word (3096 47cs = hostilizar +47cs), a word (4296 47cs = observar +47cs), a word (288 = al), a word (130 56 48 = ? ? ?), a word (535 = alguno), a word (298 140 26 88 136 253 136 = a mi ? r n de n)
- 11891 pp. 186-187: *recibir* (?), *al* (?), *con* (?), *objeto* (?), *llevarse* (lle va r ?), *Texas* (?), *mano* (?), *la soberania* (+15cs ?), *ruina* (?), *instrucciones* (instruccion), *infinito* (in b ni to), *lerdistas* (de r di s ta s), *litoral* (li ? l), *dichas* (di ? as), *tropas* (?), *chalanes* (ch a la ne ? s), *los* (lo ?)
- 11891 pp. 195-196: *al* (?), *espero* (? +1cs), *hasta* (?), *invasion* (va ta), *revolucionar* (re vo ? ci on ar), *litoral* (li to ? l)
- 11891 p. 209: *brown* (b ro ? n), *moverse* (mover), *á primera* (Gobernador del Estado de ?), *proximamente* (proximo ?)
- 11892 pp. 47-48: *toda* (todo), *puede* (pu e li), *indios* (? +qsqs), *hay* (ha y ?), *gravisima* (gr a vi si ?), *nada* (?), *vestuario* (?), *apuros* (? pu ro s), *Mexico* (?)
- 11892 p. 69: *exasperada* (ex es pe ra da), *varias* (varios +qsqs), *cumplimiento* (cu m pli i mi en to), *angustiosa* (? gu us ti o sa), *en* (?), *que* (?), *tengo* (? +1cs). Not settled: a word (026 = ?), a word (5032 qsqs = ? +qsqs)
- 11892 p. 81: *distribuidos* (? ? s tr i bu i do s), *responsabilidad* (re s po n st ? li da d). Not settled: a word (193 = ?), a word (38 88 63 80 = ? r ? s), a word (4883 = ?), a word (5990 = ?), a word (3280 qs = ? +qs)

Checks:

- The key was run over all the signs by script (decode_11891-92.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: 11891 p. 209 (the sheet and the clear copy (p. 210)); 11892 p. 69 (the sheet and the clear copy (p. 71)). They agree.
- Clear copies seen in the review: 11891 p. 162 (the clear copy (p. 163)).
- The other sheets were not compared with the scans in the review.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

Gaps of these telegrams:

- 11891 p. 162: 6 of 66 words not settled - blocker: no-key-material; the clear copy of the time has a blank here or does not settle them.
- 11892 p. 69: 2 of 101 words not settled - blocker: no-key-material; the clear copy of the time has a blank here or does not settle them.
- 11892 p. 81: 5 of 36 words not settled - blocker: no-key-material; the clear copy of the time has a blank here or does not settle them.

Credit: tox5tox5, with Claude (Anthropic) (issue #5240 and #5249): the find, the copies and the readings.

## Three more telegrams, 1878 and 1880 (issues #5660 and #5671)

Added on 31 December 2026 from issues #5660 and #5671 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_12358-12749.md) · [English](translation_12358-12749.md) · [numbers](transcription_12358-12749.txt) · [word by word](words_12358-12749.tsv) · [check](decode_12358-12749.py) · [new values](key_additions_12358-12749.tsv)

Treviño still used this code in April 1880. The ministry's solution of that telegram gives new values and confirms numbers that had only been computed in the word table of [ogazon1877](../ogazon1877/NOTES.md) (issue #4252). They are in [key_additions_12358-12749.tsv](key_additions_12358-12749.tsv).

On 10 April 1880 the ministry asked in which key the telegram of 5 April was written. Treviño answered: "Mensage del dia 5 de este ha sido en clave del Sr. Presidente", it was in the President's key (12749 p. 126, seen in the review). So this is the code that he used with President Díaz.

**A state of siege?** In the telegram of 5 April 1880 the clerk wrote *y Estado si á valimiento portador Gobernador dispone* and underlined it: it gives no sense. The numbers are 2530 75 {á} 64 28 4708. tox5tox5 proposes *Estado [de] sitio, porque*: "will ask for a state of siege, because the Governor alone disposes of the funds". 75 *si* and 64 *ti* are in the key. It needs 128 for 28 and 4707 for 4708. The sense is good, but no other copy confirms it, so *sitio* and *porque* are counted as not settled.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [12358 pp. 107-108](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12358.pdf#page=107) | Gerónimo Treviño | Monterrey, 1878-08-14 | p. 109, two words underlined as doubtful | 25 | 22 | 19 | 1 | 2 |
| [12749 p. 58](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12749.pdf#page=58) | Gerónimo Treviño | Monterrey, 1878-07-06 | none | 6 | 6 | 5 | 0 | 1 |
| [12749 p. 123](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12749.pdf#page=123) | Gerónimo Treviño | Monterrey, 1880-04-05 | p. 127, the solution of the time, one passage underlined | 40 | 29 | 27 | 0 | 2 |

Together: 71 numbers, 57 cipher words, 51 from the key, 1 more from the clear copies, 5 not settled.

Words that the key does not give exactly (in brackets the signs):

- 12358 pp. 107-108: *inexorable* (3303) - not settled, *fallo* (2691) - not settled, *por* (470?)
- 12749 p. 58: *(no word)* (5042 7cs) - not settled
- 12749 p. 123: *sitio* (75 64 28) - not settled, *porque* (4708) - not settled

Checks:

- The key was run over all the signs by script (decode_12358-12749.py --check): the counts are in the table.
- 12358 pp. 107-108: compared with the scan in the review by an AI agent: both pages and the clear copy. Clear copy: p. 109, two words underlined as doubtful.
- 12749 p. 58: compared with the scan in the review by an AI agent: all the numbers. Clear copy: none.
- 12749 p. 123: compared with the scan in the review by an AI agent: all the numbers and the solution of the time. Clear copy: p. 127, the solution of the time, one passage underlined.
- No person has checked the images or the texts. The printed literature and DECODE were not searched.

Credit: tox5tox5, with Claude (Anthropic) (issues #5660 and #5671): the find, the copies and the readings. Images: AHSEDENA, Memórica México (linked, not copied).
