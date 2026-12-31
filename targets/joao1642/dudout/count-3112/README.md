# Letter 9 counted with its clear copy (31 December 2026)

Letter 9 (28 December 1642, m0020) has a clear copy of the same letter on the next page of the letter-book (m0021). By the answer to #4889 a word that stands in a clear copy of the same message counts as read. The signs, the key and the reading are unchanged.

| Letter 9 | Cipher groups of 158 | Share |
|---|---:|---:|
| Key alone (count of 20 December) | 135 | 85.4 % |
| Key or clear copy | **153** | **96.8 %** |
| Bar (95 %) | 151 | |

- **Same letter.** The copy has the salutation, the same paragraphs in the same order, the clear passages too, and closes with "Seguese a de cima". It is not marked as a draft. All 158 groups have their word in it at their place (`words_l09.tsv`). It has other words at a few small places: *mandarem* (cipher *mandaram*), *o Inf.e* (*ao Infante*), *ou da fugida* (*ou fugida*), *q os da* (*por os de*), *q os q* (*que*), *ElRei de Fr.a* (the code `ft`), and 16 for 6 October in the clear text.
- **Counted from the copy (18).** muito, encontrar, tropas, Milão, prizioneiros, pessoas, conta (twice), pretendestes, arriscados, querer, podia, segredo, ponto, essencial, apertos, meio, e. Each group is the copy's word but for at most two signs (`count_l09.txt`).
- **Still open (5).** *zox*, where the key gives another word (*mau*, the copy *meu*); *gut* and *urfe*, where the copy has other wording; *troco*, whose second half was not read; the duke's name, a blot in the cipher and doubtful in the copy.
- **Margin: two words.** The older copy of m0021 has *pertendeis* where we read *pertendestes*. Without that word the count is 152.

The rule (`RULE.md`, SHA-256 `a9a05465277c73348c87b243da80c4a60e42880dc56b434ba494143b376beb51`) was written before the scan was opened, but the words of the older copy were known. One AI reader made the new copy (`clear_copy_m0021.txt`). No person has checked it. Rerun: `python3 count_l09.py`.

## Letter 13 is not recounted

The "Carta inclusa" (m0025-m0026) is a full copy of letter 13 too, with the salutation, the date "31 de Dez.ro de 642" and "Rey". But the transcription of the cipher does not agree with the scan in several places, so a count on it would not be sound. Examples on m0024:

| Line | Transcription | Scan |
|---|---|---|
| last line | `goto zc ofxctnatfcr fcppc` (para me advertirdes delle) | `goto pbc axctcz fc fabEatct` (the copy: "p.a lhe haveres de de..."), then the clear "E q procurando" |
| l. 26-27 | `cs iu eolu fc` in cipher | "e q no caso de" in clear |
| l. 29 | the phrase `rugtc or zoar euxlor sxc ncifcr o eotdu` twice | once |
| l. 30 | `sxc gtuextcar` in cipher | "q procureis" in clear |

The older copy in `../../clearcopy_l13.txt` also departs from the scan (*dissensoens*, where the scan has *discordias*). Letter 13 needs a new transcription by a reader who does not know the text; its 260 of 328 may go up or down.

Scans: DigitArq file ids 21319575, 21319576, 21319580, 21319569, 21319577 (m0020, m0021, m0024-m0026), fetched on 31 December 2026; not included.
