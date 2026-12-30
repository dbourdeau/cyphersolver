# trevino1878b: General Treviño, Monterrey, to the Minister of War, 31 May and 3 June 1878: three part-code telegrams, already known in clear, code partly rebuilt

Status: already known in clear. The Ministry deciphered these telegrams in 1878, with gaps, and its clear texts are in the file. New here: 149 values of the
code, tested on a held-out telegram (43 of 46; **the test was not fully blind**, see "Test"), and an explanation of a word that the clerk could not read. No person has checked the images or the readings.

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
