# Roberto Núñez to José Y. Limantour, Mexico 26 Aug 1899: word-code telegram (catalogue 1461, part)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Read in part by the strict count (111 of 119 words = 93.3%, 12 Nov 2026), through a contemporary translation filed under
other numbers; the contributor's own figure was 97% of the 114 telegram units, class read. Written up on the site
(nunez1899.html) at the integration of PR #464.

## Document

- CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), **CDLIV.1a.1883.38.9926**, 5 images: address leaf
  ("ministro Limantour, 16 avenue Friedland, Paris") and four sheets of a French telegram form No 701, from Mexico,
  No 78, "Mots 98", Via Anglo, Paris stamp 26 Aout 99. Signed Núñez (under-secretary of Finance).
- The CEHM record (FichaBasica 148376) says "Texto codificado. Sin traducción". That is true of the record itself,
  but **the translation exists**: it is filed as the next two numbers, **CDLIV.1a.1883.38.9927** (pencil draft on
  Elysée-Palace-Hotel telegram paper, 2 images) and **CDLIV.1a.1883.38.9928** (fair copy headed "Traducción", signed
  Núñez, 1 image). Their text follows the code telegram word for word (see the alignment in `key.tsv`), so they are
  the translation of 9926 and not of another telegram.

## System

A word code (a "clave") in Spanish dictionary words. Only some words are coded; the rest of the text is clear
Spanish (*cuando*, *conforme en que*, *pero en todo caso usted indicará la manera más conveniente* ...). Code words
keep Spanish endings: *jirpeo* = indicó, *jirpee* = indique; *impulsarlo* = hacerlo, *impulsese* = hágase,
*impulsa* = hacer; *intitular* = imprimir, *intitularse* = se impriman; *besarsele* = abonársele, *besara* = abonará.
One value takes two code words (*garlopas abocados* = E.U.). Numbers are mostly sent clear (23 13/16, 24), but
"4 millones" and "2 y 1/4" are coded. The same code is used by Núñez and Limantour in August 1899 (9922, 9926,
9929, 9930); it is not the Speyer & Co. code of 1905.

## Key source and held-out test

1. `key_frozen.tsv` (90 entries; 97 lines in the file: 6 comment lines and 1 header row) was built first from three **other** telegrams of the same code, each with its
   plain text on the same sheet (`key_sources.md`): 9922 (Núñez, 10 Aug, code + translation), 9929 (Limantour's
   draft of 28 Aug with plain and code words line by line, his answer to 9926) and 9930 (Núñez, 31 Aug, code +
   "Traducción").
2. Held-out test (`scripts/heldout.py`, `heldout_9926.tsv`): of the 65 code-word tokens of 9926, the frozen key
   covers **28** (23 by the same code word, 5 by the same code root with another ending). All **28/28** give the
   value that the contemporary translation 9927/9928 gives at the same place. The other 37 tokens are code words
   that do not occur in 9922, 9929 or 9930.
3. `key.tsv` then sets those 37 values by aligning 9926 with 9928, token by token (basis `9928`). One code word,
   *ampida*, was left blank by the translator too ("fondos sobrantes se ___ en oro"); it stays a hole.

So the reading rests on the contemporary translation for 36 code words and one hole; the frozen key confirms the
translation wherever it reaches.

## Decryption and reading

- `scripts/decrypt.py`: transcription + `key.tsv` -> `decryption_9926.txt`.
- `reading_9926.md`: marked reading and running Spanish text; `scripts/check_marks.py` rebuilds the decryption
  from the marks and passes (22 lines, 0 mismatches). Marks: `{+de}` x2, `{+aquí}`, `{+empréstito}`, `{+en}`
  (all words the contemporary translator supplied), `{-te se}` (two telegraphed words the translator did not
  render), `{23 13 16/23 13/16}`, `[?depositen]` for *ampida*.
- `translation_9926.md`: English.

Contemporary translation (9928, as written): Presidente acordó préstamo Banco de Londres 4 millones. Pasado año
cuando Gobierno disponga libremente depósitos, Banco abonará 2 y 1/4. Presidente conforme en que cantidad que Ud.
indique de fondos sobrantes se ______ en oro Banco Inglaterra tipo cambio hoy 23 13/16. Creemos que á 24 ó más
podría aquí irse convirtiendo efectivo en oro y remitirlo Camacho para su guarda Banco Inglés, pero en todo caso
Ud. indicará la manera que crea más conveniente hacer esa situación. Camacho pide autorización bonos nuevos
empréstito se impriman en E.U. Presidente llama atención de Ud. si no obstante que Bonos no serían acabados
careciendo de firmas E.U., pudiera ejercitarse proceso semejante á providencia precautoria contra Morgan
ocasionándonos algún estorbo. Sírvase resolver. Núñez

Content: the President (Díaz) has agreed a loan of 4 millions from the Banco de Londres [y México]; surplus funds
are to go in gold to the Bank of England, exchange 23 13/16; Camacho (the financial agent) asks that the bonds of
the new [1899 conversion] loan be printed in the United States; the President fears that unfinished, unsigned bonds
in the U.S. could be the object of an injunction-like proceeding against Morgan. Limantour's answer (9929, 28 Aug)
takes up exactly these points: the Bank of England deposit is not urgent, and he thinks printing the titles in the
U.S. will not cause the difficulties the President fears.

## Word counts (`scripts/count_words.py`)

Telegram text, 114 units (the two-word code *garlopas abocados* counted as one unit each time) plus the signature:

| kind | units |
|---|---|
| clear words, read verbatim from the form | 43 |
| numbers, clear | 4 |
| code words, value from the frozen key (independent) | 28 |
| code words, value from the contemporary translation only | 36 |
| hole (*ampida*, blank in the translation too; guess `[?depositen]`) | 1 |
| telegraphed but not rendered (*te se*) | 2 |

Marked repairs: none to code values; five words added and one number written as a fraction, as listed above.
Sense: 111 of 114 units (97%). Reading checker (`docs/_check_reading.py --file`, run 12 Nov 2026): running Spanish
text 5/10 sentences clean (0.50), whole `reading_9926.md` 0.355, `translation_9926.md` 0.60 (0.571 before "pasado año" was rendered literally). The Spanish is
telegraphic (no articles), and the checker counts bare numbers (4, 2, 1/4, 23 13/16, 24) and abbreviations (Ud.,
E.U.) as holes; the only unread word is *ampida*.

## Independent review (12 Nov 2026)

An AI language-model agent that did not take part in the work read 17 of the 22 lines (L01-L07, L14-L22) from the
scans before opening the transcription, and found no disagreement that affects the reading. It re-ran
`decrypt.py` and `check_marks.py`, and reproduced the held-out result (28/28) with its own decryption from
`key_frozen.tsv` alone. It compared 9928 with the reading word for word. Agreed state: read, grade A
(`reading_review` in `profile.json`). Its two sign doubts and its remark on "pasado año" are listed below.

## Integration check (12 Nov 2026)

Done by the integrating session. Reproduced: check_marks.py (22 lines, 0 mismatches); heldout.py: 28 of 65 code tokens
covered (19 distinct code words), 28/28 agree with 9927/9928. The frozen key was built from 9922, 9929 and 9930, each
with its own plain text on the same sheet, so the test does not use the translation of 9926 itself; that it was frozen
before 9926 was compared with the translation rests on the contributor's record (the file header, one commit). Five of
the 28 matches are by code root with another ending. Image CDLIV.1a.1883.38.9926.0002 was fetched from the CEHM viewer
(no host refused): lines L01-L03 agree with the transcription.
**Class changed from read to read in part.** The README read bar counts supplied words and guesses as not read. Counted
over the 114 telegram units plus the 5 words the translator supplied ({+de} twice, {+aquí}, {+empréstito}, {+en}), the
holes are the guess for ampida, the 2 words not rendered (te se) and the 5 supplied words: 111 of 119 = 93.3%, under 95%.
The contributor's 97% (111 of 114 units) leaves the supplied words out. 36 of the 65 code values rest only on the
contemporary translation of this very telegram, which is why the method is "read from existing decipherment".

## Independent verification by Brice Dudout (PR #565, 14 Nov 2026)

Brice Dudout (PR #565, `VERIFY_dudout_20261114.md`, `verify_dudout_20261114.py`) decoded the telegram from `key.tsv` alone: all 22
lines identical to `decryption_9926.txt`, no key correction; he re-read L04 "curadela" on the CEHM scan. Re-run here: same result. The
CEHM scan p. 2 was compared with L01-L07 here (41 words, all as transcribed). The recorded read share 0.933 (read in part) follows the
README rule and stands. Tooling note: `research/reading_audit/v10_relabel.measure` gives 0.990 on `reading_9926.md`, because
`v2_score.holes` does not treat the `{+x}` and `{-x}` markers as holes; `v10_relabel.py --apply` would wrongly move this telegram to
"read" and must not be run on it until the tool counts those markers.

## 1900 telegrams of Camacho (cat. 10759-10763, issue #2942)

Added in review round 19 (21 Dec 2026) from issue #2942 by Vincent Johansson (OrjanLax345, with AI assistance), an
intake with no pull request. His material is in his own repository at the pinned commit 834a21c (repository licence MIT,
checked by API; MIT grant in the issue text): five telegrams, six translations and two replies transcribed, a code
table of 185 entries (`clave_hacienda_1899_1900.tsv`) and a replay script. **They are in `camacho1900/` since 22 Dec 2026**
(the table with PR #3041, the transcriptions and the replay copied unchanged from 834a21c), kept apart from
`key_frozen.tsv` and `key.tsv`, which stay as they are. The replay was rerun: 119 of 119 coded units, 26 of 26
occurrences of 1899 words; 117 of 120 coded units have a definite value (10759 12/14, 10760 16/16, 10761 16/17, 10762
15/15, 10763 58/58). The five telegrams are not documents of this profile yet and no reading of them is counted here.

The telegrams: Camacho, London, to the Minister of Finance, Oct-Dec 1900, CEHM-Carso CDLIV.2a.1900.8.17324, 17326,
17334, 17337, 17343 (catalogue 10759-10763, vetted open on 13 Dec 2026 by Daniel Bourdeau with Codex, "no aligned
decipher on the inspected images"). Each has a contemporary "TRADUCCIÓN"/"COPIA" leaf one number away: 17323 + 17325,
17327, 17333, 17338, 17342, the same filing pattern as 9926 with 9927/9928 above. Same code as 1899 (the Hacienda word
code, the same correspondent series in CDLIV), so the work is kept in this folder. His claims (on his files the 26
occurrences, the 185 entries and the 119 units are reproduced, 22 Dec 2026): the Aug 1899 key matches 20 of 20 forms (26 occurrences, 0 contradictions); the 1900 series grows the code list from 90
to 185 entries; replay 119/119 coded units; one smudged word open (17334 p. 1 L4-L5). His two flagged non-matches
(coseme against coseo, roncha against ronco) are reported honestly.

Checked in the review (round 19, AI agent):

- 17326 (10760, 14 Oct 1900, Telégrafos Federales No. 113, London via Laredo) against 17327 "TRADUCCION." (Londres
  Octubre 14 de 1900), on the CEHM viewer: word for word, "Alsberg y consul amsterdam ... palmeame que helmeted disputo
  final monterey transitos digirian haber ya filado" against "Me observan que de conformidad con contrato [pencilled
  ^Empréstito] Monterrey, sorteos consideraban haber ya empezado"; so final = Empréstito, disputo = contrato.
- 17343 (10763, 14 Dec 1900, Mexican Telegraph Co. No. 67, 107 words) p. 1 against 17342 "TRADUCCIÓN.": Credential =
  Glyn, Mills, Currie & Co. (de Londres), Impulsar = hacer, Cardo = adelanto, 120000 = £120,000, terceto = seis, necios
  = meses, harvest colonial = 5% anual, enojan = desean, abrego = Ud., acechos = vencimientos, emulsiones = depósitos,
  dosel = crédito (pencilled "crédito" above it), cotorro = Banco, Igual = Gobierno, remocion = préstamo; all as in his
  list.
- The 1899 values he uses are in this folder: `key_frozen.tsv` has abrego Ud., corchado autorizado, coseo costo,
  cotorro Banco, emulsion deposito, final emprestito, igualo Gobierno, indice Hoy, remero Presidente, ronco proyecto,
  vario telegrafio; `key.tsv` adds remocion prestamo, excuse disponga, emulsiones depositos.
- 17334 p. 1 (10761, 29 Oct 1900) and 17333 "TRADUCCION." (review round 22, PR #3041): imprimen = hablan ("Casas Italianas
  hablan dos meses"). The open word runs over two lines, "casso-" and "wary": cassowary, probably "Desde entonces"; before it
  perhaps "centralize" as one word (hasta). Put to the contributor; the transcription is left as submitted.
- Not opened: 17324/17323/17325, 17337/17338 and p. 2 of 17343.

Outcome for the 1900 series: read from existing decipherment (the contemporary translations), with the code table
rebuilt from them; the 1899 key is confirmed out of sample on two of five telegrams by the review. The share of coded units
with a value is above; the word share of a reading is not measured. Prior art: the 1900 translations are the decipherment of the time; the CEHM
synopsis gives none; DECODE, Tomokiyo, Lasry: no match (catalogue vetting). DECODE: new-record proposals for the five
telegrams with their translations, held until the contributor agrees (contributed transcription).

Still to do for the 1900 series (not a gap of this profile's reading, which covers 9926 only; listed here and not under
Remaining gaps because the five telegrams are not yet documents of the profile): add the five telegrams to the profile with
their readings, and open the two pairs not yet seen (17324 with 17323/17325, 17337/17338) and p. 2 of 17343. (Moved here from Remaining gaps on
21 Dec 2026 at the page update: the checker refuses a `workable` blocker outside the open-avenues tier.)

## Telegrams of 1893 and 1895 (cat. 10820, 10823-10825, issue #2976)

Vincent Johansson found words of the 1899 tables in four press copies from Limantour to the financial agent in London. Five words match
exactly (abrego, desvario, consulto, tornaguia, baba). The same code is probable for August 1893; the one match of November 1895 is too
little to show it. Since 26 December 2026 the larger tables (tox5tox5, issues #3927, #4193, #4198) and the word list of Charlie Dalton (PR #4279) give more:
10823 (22 of 24 code words) and 10824 (6 of 7) are read, 10820 (13 of 19) and 10825 (5 of 7) are decoded, not read. The texts and the check are in `copiadores1893/`. They are not documents of this profile.

## Telegrams of 1894 to 1899 (cat. 11423-11440, issues #3915, #3925, #3926, #4128, #4190, #4905)

In `ministro1894_99/`. Seventeen telegrams from Limantour to Camacho and one from Núñez (11440, 2 March 1898). Transcription, values and first
readings by tox5tox5; fuller readings of 11423-11439, spellings and five plain texts of the time by Charlie Dalton (issue #4128); both CC BY 4.0.
233 of 248 code words have a value, other endings included. **Seventeen are read**: 11423 to 11439. Under the floor for short texts 11423, 11426, 11428 and 11431 have one open word each, and 11427 (14 of 16) and 11439 (31 of 33) two each; 11435 has one in 40. 11440 (7 of 13) is decoded, not read.
On 29 December 2026 Charlie Dalton (issue #4905, CC BY 4.0) gave sources for *solido*, *humbleness*, *faldeado* and *proceres*; one pair of scans for each was opened in the review and agrees. That moved 11427 and 11439 from read in part to read. *Dwarf* (30 December) is still inferred and counts as open.
The seventeen are documents of this profile. The 13 words that Charlie Dalton sourced last were checked on both scans in the review of 26 December 2026.

## Nine telegrams of May and June 1899 with translations (issue #4087)

Found by tox5tox5 (CC BY 4.0), in `may_june1899/`: CDLIV.1a.1883.38.9873 to 9909, Núñez to Limantour, read from the translations, clear copies and
glosses of the time. They give 91 values, 86 of them new; the five others agree with the tables. 9873, 9897 and 9909 were compared with the scans
(*coquina*, not *cogulina*, in 9873). They are not documents of this profile and do not change the figures for 9926.

## Telegrams of 1899 to 1909 with translations (issues #4190, #4193, #4198, #4199)

Found by tox5tox5 (CC BY 4.0), in `camacho1902_09/`: records 1a.1883.13.3146, 2a.1902.8, 2a.1904.14, 2a.1906.11, 2a.1908.16 and 2a.1909.15, read from
the translations of the time. They give 1481 code words. The code is now seen from 1893 to 1910. They are not documents of this profile and do not
change the figures for 9926.

## Word list from telegrams of 1896 to 1910, with scans (issue #4128)

By Charlie Dalton, with Claude Opus 5.6 (CC BY 4.0), in `camacho1896_1910/`: 4028 entries, 4005 code words, from 330 records, each with the scan of
the code word and the scan of the plain text. 2033 entries are not in the tables above; 33 have another value there. The words deduced without a
translation were left out. No person has checked it. It does not change the figures for 9926 or for the telegrams of 1894 to 1899.

## Six more telegrams of 1900 with translations (issue #4261)

Found by tox5tox5, with Claude (CC BY 4.0), in `camacho1900_feb_dec/`: 2a.1900.8.17291, 17293-17295, 17298, 17307, 17347 and 17349, Camacho to
Limantour, read from the translations of the time. The five telegrams of catalogue 10759-10763 in the same issue are those of `camacho1900/`.
Most of the code words were already in the tables above; 25 were not. They are not documents of this profile and do not change its figures.

## Remaining gaps

- ampida (L06) - blocker: no-key-material; the contemporary translator left it blank; context and Limantour's answer
  ("asunto Depósito Banco Inglaterra") suggest "depositen" or "inviertan", marked as a guess.
- te se (L16) - blocker: too-short; two telegraphed words with no counterpart in the translation, possibly a
  transmission error; one occurrence, nothing to test them against.
- curadela, pareciendo.., torrejones - blocker: illegible; last letters hidden under the pencil docket (L04), the
  watermark (L20) or at the edge (L05); their values are still those of 9928.
- serian (L17), rolliza (L19) - blocker: illegible; the blind review (12 Nov 2026) saw serian possibly beginning with
  v and rolliza possibly ending in o; left as transcribed, neither changes the reading.
- pasado año (L02) rendered literally, "after a year"; "next year" is also possible - blocker: too-short; two words
  with no other occurrence.
- 36 code values rest on the one contemporary translation, with no second source - blocker: no-key-material; no
  codebook of this clave was found in the file.
- 11423: ladró - blocker: no-key-material; the values proposed in issue #4128 are in `ministro1894_99/readings.md`; they are inferred, no source is known.
- 11426: huespede - blocker: no-key-material; the values proposed in issue #4128 are in `ministro1894_99/readings.md`; they are inferred, no source is known.
- 11427: marcador, picaporte - blocker: no-key-material; the values proposed in issue #4128 are in `ministro1894_99/readings.md`; they are inferred, no source is known.
- 11428: headwork - blocker: no-key-material; the values proposed in issue #4128 are in `ministro1894_99/readings.md`; they are inferred, no source is known.
- 11431: faenas - blocker: no-key-material; the values proposed in issue #4128 are in `ministro1894_99/readings.md`; they are inferred, no source is known.
- 11435: rempujo - blocker: no-key-material; the values proposed in issue #4128 are in `ministro1894_99/readings.md`; they are inferred, no source is known.
- 11439: dwarf, inheritor - blocker: no-key-material; dwarf is inferred as 30 December (issue #4905: its place among the date words, and a cable of J. P. Morgan & Co. of the same day); no translation of either is known.

Not reading gaps: other telegrams of 1899 in file 38 may share the code (9906-9908 Núñez with translations, 9923
Limantour from Karlsbad with a coded second part); images were fetched for 9906-9908 and not used, because they could
only add values to words the translation already values. The five words the translator supplied are counted as not
read in the strict share (above).

## 1910 cables of the London agency (added 23 Dec 2026)

CDLIV.2a.1910.33, Camacho and Zamacona to the Minister of Finance, January to July 1910, in the same code. Nearly all have a
typed clear text of the time in the same file. They give a table of 993 code words, 927 of them new, and show that the code
is in alphabetical order on both sides. Three cables have no clear text and are read or decoded in part. **Data, tests and
limits in [zamacona1910/](zamacona1910/README.md).** None of this is counted in the figures for 9926. The new table was not
applied to 9926 or to the copiadores of 1893.

## Escalation

- [x] siblings: the other telegrams of the code opened: 9922, 9929 and 9930 (the frozen key), and the translation
  9927/9928; 9906-9908 fetched and not used, 9923 not opened.
- [x] clear-pages: the translation filed as 9927 (pencil draft) and 9928 (fair copy) is the decipherment; it was found
  here although the record says "sin traducción".
- [x] known-keys: the code of this series, frozen from 9922, 9929 and 9930, tested on 9926 (28 of 28); the Speyer code
  of 1905 is a different one (not this key).
- [x] print: one web search (12 Nov 2026) found work on the 1899 conversion loan (Weller, EHS working paper 13023; a
  UNAM thesis on Limantour's Hacienda) and no edition of this telegram or its translation.
- [n/a] key-rebuild: the 36 values not in the frozen key are set from the translation, which is the reading source
  itself; no other text of the code is read here to extend it.
- [x] retry: every code word decrypted again with key.tsv; check_marks.py passes (22 lines, 0 mismatches).
- [x] siblings, 1899-1909 (issues #4190, #4193, #4198, #4199): 1481 code words from telegrams with translations, applied to 11423-11440 on
  26 December 2026.
- [x] siblings, 1900 (issue #2942): five Camacho telegrams of Oct-Dec 1900 with their contemporary translations
  (17323-17343); two pairs (17326/17327, 17343 p. 1/17342) aligned on the viewer in review round 19, 17334 p. 1/17333 opened in
  round 22; two not opened. Transcriptions, table and replay in `camacho1900/`.

## Prior art (checked 12 Nov 2026)

- Catalogue entry 1461 (prior_art: "open as far as checked", 28 Oct 2026; vetting 2 Nov 2026) and the CEHM record
  say "sin traducción"; neither names 9927/9928.
- Web search (12 Nov 2026: Limantour 1899 Núñez telegrama Banco de Londres préstamo Morgan bonos impresión) found
  general work on the 1899 conversion loan (Weller, "Stretching the financial boundaries", EHS working paper 13023;
  a UNAM thesis on Limantour's Hacienda 1893-1899) but no edition of this telegram or its translation.
- The translation 9927/9928 is a contemporary decipherment: it is a crib, and the reading here is built on it.

## Images (CEHM viewer files, no login; not copied into git)

- 9926: http://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/1a/1883/38/9926/CDLIV.1a.1883.38.9926.0001.jpg ... .0005.jpg
- 9927: .../38/9927/CDLIV.1a.1883.38.9927.0001.jpg, .0002.jpg; 9928: .../38/9928/CDLIV.1a.1883.38.9928.0001.jpg
- 9922: .../38/9922/CDLIV.1a.1883.38.9922.0001.jpg; 9929: .../38/9929/CDLIV.1a.1883.38.9929.0001.jpg;
  9930: .../38/9930/CDLIV.1a.1883.38.9930.0001.jpg ... .0003.jpg
- Catalogue records: https://www.cehm.org.mx/Buscador/FichaBasica/148376?Tipo=A (9926),
  .../148392?Tipo=A (9929), .../148416?Tipo=A (9930), .../148360?Tipo=A (9922)

Work by WAINUT with AI language-model agents; transcriptions from the CEHM images.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Camacho, London, to Ministro de Hacienda, Mexico City, 13 February 1900](https://www.ww1ciphers.com/m/3074) (his count: partially deciphered (the code words read are given in bold in the running text; the group rows of the record carry no reading)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
