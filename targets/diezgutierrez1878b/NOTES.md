# diezgutierrez1878b: Carlos Díez Gutiérrez, San Luis Potosí, to the Secretary of War, 25 July 1878: telegram in a key the ministry had lost (catalogue 11480) [decoded, not read; held-out test met]

31 December 2026: 4 more telegrams (issues #5676 and #5679; 4 read), in the section "Four more telegrams, 1879 to 1882: the key confirmed".

**State: decoded, not read; held-out test met.** There is no reading_review. 29 of 36 cipher words come from the key without a slip (81%); 7 have one wrong number. Counting those as sure, as the table does, gives 35 of 36, one word still open. The held-out test **met** its criterion (0.949; best of 200 shuffled keys 0.407). No person has checked the images or the reading.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, on Memórica México.

| id | PDF pages | date | route | numbers | sure | probable | open | words |
|---|---|---|---|---|---|---|---|---|
| 9920-66 | [exp. 9920, p. 66-67](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9920.pdf#page=66) | 25 Jul 1878 | Carlos Díez Gutiérrez (San Luis Potosí) -> Secretary of War (Mexico City) | 206 | 35 | 0 | 1 | 36 |

PDF of exp. XI/481.4/9920: SHA-256 `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc`, downloaded 22 Dec 2026.
Memórica serves the PDF without an account. We did not find the reuse licence of the item, so no image or crop is here, only links.

## The system and the key

 Two-digit numbers 10-99, one letter each, in a table of three rows by ten columns: the units digit gives the column (units 0-9 = columns 6 2 4 3 5 7 0 1 9 8), the tens digit one of three rows (tens 1-9 = rows 2 0 2 0 1 2 1 0 1), each row read in the alphabet a b c d e f g h i j / k l ll m n ñ o p q r / s t u v x y z. Three numbers for each letter.

Values and their source are in `key.tsv`; `?` marks a number without a value.

## How it was solved

1. Before the protocol: free homophonic annealing on the whole text gave nothing, and four keys of the same archive (Mier y Terán
   1879, Canales 1878, Ballesteros 1908, Treviño 1878) scored no better than shuffled keys. These failures are declared in the protocol.
2. The table model: units digit to a column, tens digit to one of three alphabetical rows (`verification/scripts/tab.c`; the idea and
   first program come from another Claude agent of the same project, working on other AHSEDENA telegrams). Trained on lines 1-10
   only, it gave the same solution from three seeds.
3. The key was frozen, then lines 11-14 were decoded and measured, once.

## Held-out test (`verification/`)

Trained on lines 1-10 (training score 0.858); held out: lines 11-14 of the telegram (58 numbers). Protocol `11480/PREREG.md` and transcriptions hashed in
`GEL-1.sha256`; key hashed in `GEL-2.sha256` before the held-out part was decoded. The key list `GEL-2.sha256` has an RFC 3161 timestamp by DigiCert (17:23:54 GMT, 22 Dec 2026).

Result, measured once: lexical coverage 0.949; 200 keys with shuffled values: best 0.407, mean 0.196, none at or above. Criterion (at least 0.80 and at least the best shuffled key + 0.30): MET.

## A telegram of 9 June 1879 in the same key, with a clear copy

Added on 28 December 2026 from issue #4505 (tox5tox5, with Claude Opus 5.6, CC BY 4.0). [Reading](reading_1879.md) · [English](translation_1879.md) · [numbers](transcription_1879.txt) · [word by word](words_1879.tsv) · [check](decode_1879.py)

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11686 p. 136](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=136) | C. Díez Gutiérrez | San Luis Potosí, 1879-06-09 | 11686 p. 137 | 118 | 24 | 21 | 3 | 0 |

The key, made in 2026 from the telegram of 1878 alone and not changed, gives 115 of the 118 numbers of this telegram; 2 are wrong and 1 is not in it. The clear copy of the time has the same words. This confirms the key from outside. By the contributor the copy has *puede ser* where the cipher has *puede*.

The first telegram is not read again here, and its state is not changed.

Words with a slip (in brackets what the numbers give):

- 11686 p. 136: *de* (fe), *pretesto* (prebesto), *puede* (?uede)

The numbers and the clear copies were not compared with the scans in the review. No person has checked them.

## Other keys of the same archive

The ministry could not read this telegram: the file says the key used "se ha extraviado" and asks for it again in the President's key.
Precatio's target `diezgutierrez1878` (PR #3105, catalogue 11479) has the same sender's telegrams of 12 and 13 July 1878. That is
**another key**: 26 numbers occur in both, and none has the same value (one agreement expected by chance).
`verification/key_comparison.txt` has the counts.

## Prior art

- Repository, 22 Dec 2026 (main c2583d09dda, open pull requests with their files, issues, contributor branches): nothing on this telegram.
- Catalogue vetting of 21 Dec 2026 (entry 11480): no decipherment filed, no record in the DECODE dump, nothing in local copies of
  Cryptiana's unsolved.htm and GL.htm; Narváez 2015 reads other telegrams.
- **Not searched:** live DECODE, HCPortal, Cryptiana's thematic pages, the UNAM edition of the Archivo del General Porfirio Díaz
  (vol. 29 since searched by the author of issue #4059: letters on the same rising, not this telegram).
  We therefore make no claim of priority.

## The event in print, and a second copy (issue #4059, 25 Dec 2026)

warrofua found the event that the telegram reports. Rafael Montejano y Aguiñaga, *El Real de Minas de la Purísima Concepción de los Catorce* ([PDF](https://ninive.uaslp.mx/xmlui/bitstream/handle/i/8400/Libro2018.Real%20de%20Catorce.Montejano%20y%20Agui%C3%B1aga.pdf), p. 237): in July 1878 the generals Pedro Martínez and Miguel Palacios rose against the government with some 300 men; on 24 July they entered Catorce, and the defenders shut themselves in the spiral stair of the tower; the rebels took money and left. The telegram is of the 25th and says "ayer". Place, day and two leaders agree. The review read the page of the book. It was not used to make the key or the text, so it is evidence from outside.

- *Los Palacios*: by the issue, Treviño wrote to Díaz on 28 August 1878 that the Palacios brothers had joined Martínez (*Archivo del General Porfirio Díaz*, vol. 29, p. 250; not checked by us).
- *Amador*: not settled. The book does not name him.
- By the issue, on 8 August the minister asked Díez Gutiérrez to repeat a cipher telegram of 7 August (exp. 9920, PDF p. 70). It has not been found.
- A second Claude agent of the issue's author copied the telegram without having seen a transcription: all 206 numbers as in `transcription.txt`.

The strict count stays 29 of 36, and the state stays "decoded, not read".

## Deviations

- The freeze was not posted on #1023 before the measurement; the order of the steps rests on the RFC 3161 token only.
- The word list used by `measure.py` (29,691 Spanish words, SHA-256 a404de88...) is local and not committed; the freeze lists name it as `lex/`.
- The second transcription and the second reading are by Claude agents, blind to the first ones but of the same model family.
- The protocols are in French.

## Transcription doubts

- "comunica" is spelled *cgmunica*, "Matehuala" *matchuala*, "Pedro" *pevro*, "Martínez" *martineo* and later *martines*, "de" *dd*, "necesitarse" *necesitarce*, "en" *xn*: one wrong number each (z/s and s/c may be spelling)
- line 9, second number (`43 50`, in *ignorándose*) - read: `50` (o); the blind second transcription gives 51 first and 50 as the alternative
- `39` before *gnorándose* (line 8) - this cell of the table is empty (row 3 ends at z); 29 is i, so the tens digit is probably a slip

## Four more telegrams, 1879 to 1882: the key confirmed (issues #5676 and #5679)

Added on 31 December 2026 from issues #5676 and #5679 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5676-5679.md) · [English](translation_5676-5679.md) · [transcription](transcription_5676-5679.txt) · [word by word](words_5676-5679.tsv) · [check](decode_5676-5679.py)

One of General Altamirano, two of the governor and one of Colonel Sóstenes Vega. All have clear copies, and no cell had to be added: a strong confirmation of the key of the first telegram, which stays decoded, not read.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11652 p. 21](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11652.pdf#page=21) | Gen. J. Altamirano to the Minister of War | San Luis Potosí, 1 April 1879 | p. 25 | 132 | 27 | 21 | 6 | 0 | read |
| [11654 pp. 68-69](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11654.pdf#page=68) | Gov. Carlos Díez Gutiérrez to the Minister of War | San Luis Potosí, 16 May 1880 | p. 70 | 184 | 32 | 26 | 6 | 0 | read |
| [11654 p. 80](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11654.pdf#page=80) | Gov. Carlos Díez Gutiérrez to the Minister of War | San Luis Potosí, 3 July 1880 | p. 81 | 178 | 32 | 31 | 1 | 0 | read |
| [11656 p. 133](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11656.pdf#page=133) | Col. Sóstenes Vega to the Minister of War | Ciudad del Maíz, 25 September 1882 | p. 134 | 90 | 15 | 11 | 4 | 0 | read |

Together: 584 signs, 106 cipher words, 89 from the key, 17 more from a clear text of the time, 0 holes (106 of 106, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11652 p. 21: *instrucciones* (instruruccions), *plan* (rlan), *lo* (l), *que* (ape), *bandoleros* (bandoleroleros), *de* (je)
- 11654 pp. 68-69: *he* (be), *personalmente* (persknalmente), *Ministerio* (minitterio), *poca* (pzca), *importancia* (importancga), *pasiones* (pacionea)
- 11654 p. 80: *lo* (ro); signs left over: 43 (d)
- 11656 p. 133: *trajeron* (trajnron), *Cura* (bura), *Matamoros* (matamorou), *acompañaba* (abompañaba)

Checks:

- The key was run over all the signs by script (decode_5676-5679.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5676 and #5679): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- 39 (one number, before gnorándose) - blocker: too-short; An empty cell of the table; probably a slip for 29 = i.

## Credit

Catalogue entry by Daniel Bourdeau's vetting pass. dudout (Brice Dudout, with Claude agents): transcription, key, test and reading. The three-row table idea and the
first `tab.c` come from another Claude agent working for dudout.

Independent reading: Bernardo Montalvo (0xmontalvo, issue #3263, 22 Dec 2026) found the same table from the numbers alone and reads the same text. The two
transcriptions agree on 204 of 206 groups. They differ in line 9 (51 for our 50) and line 13 (87 for our 89); the scan has 89, which gives the i of *caballería*.
Montalvo gives the priority to pull request #3212.
