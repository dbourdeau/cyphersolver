# Hintze Ribeiro to Queen Amélie, two code telegrams of April and May 1903 (ANTT PT/TT/CAM/M15, catalogue 406)

Status: read. Both telegrams are read, 54 of 54 groups. The May telegram was read from a decode made at the time and
written on the form (WAINUT, 27 Oct 2026). joaocpst-code found the printed code book and its page rule and read the April
telegram (issue #3314, 23 Dec 2026).
Key state: recovered (a printed book and a page rule).

Catalogue 406. Contributed by WAINUT (https://github.com/WAINUTAI). The work was done with AI language-model agents;
the transcriptions were made with a vision-capable language model from the DigitArq images. A reviewing agent checked
all four images (both faces, both backs) against its own crops, re-derived the alignment and the word counts, found
the page model of the code (section 4) and corrected the first pass's account of the April telegram; the corrections
are applied here.

## 1. The unit

- **Source.** Arquivo Nacional Torre do Tombo, *Documentos de D. Carlos, D. Amélia e D. Manuel II*, maço 15,
  PT/TT/CAM/M15, [DigitArq record](https://digitarq.arquivos.pt/documentDetails/70a181c91c944a74bed573252735928b),
  4 images (two telegrams and their backs), downloadable through DigitArq's JSON backend. The images carry the ANTT
  watermark and are not copied here.
- **Dating.** DigitArq dates the file 1913, and the catalogue "before 1907". The telegrams are of 1903: m0001 has the
  stamp NAPOLI 23 APR 03 and "Ricevuto il 23/4 190[3]"; m0003 has the stamp CENTRAL PARIS .. MAI 03 and the header day
  11, on a form printed "Mai 1902". Both belong to Queen Amélie's Mediterranean journey of spring 1903 on the yacht
  *Amélia*, which ended in Paris. Hintze Ribeiro was head of the government.

## 2. The telegrams

| image | route and date | groups | decode of the time | state |
|---|---|---|---|---|
| m0001 (back m0002) | Lisbon -> Naples, "à bord du yacht Amelia", 23 Apr 1903, URGENZA, no. 7325, 75 words | 29 among clear words | none | read (code book) |
| m0003 (back m0004) | Monte Estoril -> Paris (Hotel Bristol), 11 May 1903, Exprès, no. 12, 46 words | 25 among clear words | under the strips, continued on the back | read |

**Word count** (`code.py`, part 1): with five figures to a word, the address counted and punctuation not, m0001 gives
12 + 63 = 75 and m0003 9 + 37 = 46, both the figures of the headers. This confirms both transcriptions, including the
two "S" items of m0003, and shows that m0001's "60134" with a stray stroke is one five-figure group (as a six-figure
group the count would be 76).

## 3. The readings

**m0003, 11 May 1903** (`m0003_*`). The decode is written in four lines under the strips and continues on the back.
Split at the clear words, the groups and the decode's units agree segment by segment (1, 3, 5, 4, 8, 1, 1, 2;
`code.py`, part 2); 43322 stands both times where the decode says "Ministro dos Estrangeiros". The code book later
confirmed all 25 values and the split of the decode over the groups.

> Hoje, na Camara dos Pares, Arroio, divorciado de todos, [veio] interpellar o Ministro dos Estrangeiros acerca da
> viagem [de] V. M., fazendo referencia [á] ausencia [das] auctoridades [em] Livorno e [á] falta [de] visita [do]
> Presidente da Republica Franceza. O Ministro dos Estrangeiros [veio] contestar, [ser] falso boato, referindo os
> factos em termos convenientes. Hintze Ribeiro.

"Today in the House of Peers Arroio, at odds with everyone, interpellated the Foreign Minister about Your Majesty's
journey, pointing to the absence of the authorities at Livorno and to the President of the French Republic not
having paid a visit. The Foreign Minister answered that it was a false rumour, setting out the facts in suitable
terms." Arroio is presumably João Arroio, a peer who had broken with Hintze's party [our identification, not checked].
"Livorno" is smudged and "contestar" could be "contestou" in the decoder's hand; the code book has Livorno (p. 227,
row 98) and Contestar (p. 59, row 48). The marks
". S" around 26541 and the ink number "63276" at the right of line 3 are not explained.

**m0001, 23 Apr 1903** (`m0001_*`):

> Agradeço muito a carta de Vossa Magestade. No actual estado das causa[s] em Hespanha parece-me preferivel [Suas] Altezas, no seu regresso a Lisboa, não tocarem em porto hespanhol. Mas Vossa Magestade decidirá com El-rei o que melhor fôr. Vou tratar sem demora das recommendações que Vossa Magestade me faz, e muito dedicadamente beijo a sua mão. Hintze Ribeiro.

"I thank Your Majesty very much for your letter. In the present state of affairs in Spain it seems to me preferable that [Their] Highnesses, on their return to Lisbon, should not call at a Spanish port. But Your Majesty will decide with the King what is best. I shall attend without delay to the recommendations Your Majesty makes to me, and most devotedly I kiss your hand."

"Suas" is supplied. The code has "causa" where the sense wants "cousas". Endings are added with a syllable or a letter:
Tocar + em = tocarem, Decidir + a = decidirá, Alteza + s, Recommendação + s. The Highnesses are not named.

## 4. The code (`book_values.tsv`, `python book.py`)

The code is a printed book: *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon,
1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC), 100 numbered rows on a page, words on pp. 1-214
and places on pp. 217-238. joaocpst-code found it and the rule for the pages (issue #3314).

- **Rule.** Label = group without its last two figures; row = the last two figures. The labels go up by 3. Labels 1 to 355
  count the pages 119 to 1 backwards; labels 358 to 706 count the pages 120 to the end forwards. Pages 215-216 are skipped.
- **Check against the decode of the time.** The 24 values that WAINUT took from the decode of m0003 were looked up in the
  book. The words agree. Three groups had been divided wrongly: 50554 is Presidente da republica, 3707 is Francez and 49641 is
  the full stop. Brice Dudout had proposed exactly this on 14 Nov 2026.
- **m0001.** All 27 different groups were looked up; every entry agrees with the table of joaocpst-code. The three early
  guesses (seu, regresso, Lisboa) were right.
- **The first model.** WAINUT's page model of October (pages below about 375 in reverse, lines kept in order; `code.py`,
  `code_output.txt`, `code_values.tsv`) had the right shape: the turn is at label 355. Those files are kept as the record of
  the work before the book was found; `book_values.tsv` replaces their values.
- **Other folders.** Sabugosa (`targets/sabugosa1910`) and the civil governors of 1913 (`targets/evora1913`) used the same
  book with other page rules. The book has not been tried on `targets/carlos1903` and `targets/lima1909`.

## 5. Prior work

- The decode of m0003 is on the form, so its reading is not new. One web search (Arroyo, Câmara dos Pares, May 1903,
  the Queen's journey, Livorno, Loubet) found only general literature on the 1903 journey
  (https://repositorioaberto.uab.pt/entities/publication/5aeeede3-d055-4254-bed2-b88d8c1d459c) and no print of these
  telegrams or of the interpellation. The Diário da Câmara dos Pares of about 11 May 1903 should confirm the day and
  the words Livorno, contestar and divorciado; it was not consulted.
- Context pointer, not checked: `targets/sabugosa1910` has a Lisbon -> Naples telegram of 24 April (m0016) dated 1904
  from its decode ("24-4-04"); this unit puts the Queen at Naples on the yacht on 23 April 1903.

## Corrections to catalogue entry 406

- Date "before 1907 (catalogued 1913)", year 1906: the telegrams are of 23 Apr and 11 May 1903.
- Place "unknown": Lisbon -> Naples (the yacht *Amélia*) and Monte Estoril -> Paris (Hotel Bristol).
- "presumably during a regency": they were sent to the Queen during her Mediterranean journey of spring 1903.
- Status: the May telegram carries a decode of the time.

## Independent verification by Brice Dudout (PR #572, 14 Nov 2026)

Brice Dudout (PR #572, `VERIFY_dudout_20261114.md`, `verify_dudout_20261114.py`) re-read all 54 groups of m0001 and
m0003 and the decode of the time on the four DigitArq images: no difference from the transcriptions; *divorciado* and
*contestar* legible, *Livorno* still doubtful. The script re-derives the telegraph word counts (75 and 46), applies
`code_values.tsv` to m0003 (25 of 25 groups as published) and refits the page model: rho 0.957, 21 of 24 in order, 500
shuffles at most 0.697. Re-run here: same figures. The images were not fetched again here.

The proposal of PR #572 for the two groups out of order was 50554 = *Presidente da Republica* as one phrase, 3707 = *franceza*, and
49641 = the full stop the decoder wrote after *franceza*. The code book confirmed all three on 23 Dec 2026. PR #572 also noted that
the three highest groups (67033, 67394, 67398) look like a block of place names at the end of the book. That is right too:
Hespanha, Lisboa and Livorno, pp. 226-227. The script compares `m0003_decryption.txt` with `code_values.tsv` as they stood on
14 Nov 2026; after the correction of the three groups it reports them as different.

Read share: m0003 25 of 25 groups, m0001 29 of 29 (28 of 29 if "causa" for "cousas" is counted as a slip).

## Remaining gaps

- none

## Escalation

- [x] siblings: all four images of M15 examined; the only decode is on m0003-m0004
- [x] clear-pages: m0001's clear words frame its groups; no decode on its back
- [x] known-keys: the printed code book of 1890 reads both telegrams
- [x] print: no edition of these telegrams found (one web search); the Diário da Câmara dos Pares not consulted
- [x] key-rebuild: 24 values and a page model in October; the book and the exact rule in December
- [x] retry: m0001 read with the book, 29 of 29 groups

## Files

- `m0001_transcription.txt`, `m0001_decryption.txt`, `m0001_reading.md`, `m0001_en.md`
- `m0003_transcription.txt`, `m0003_contemporary.txt` (the decode of the time), `m0003_decryption.txt`,
  `m0003_reading.md`, `m0003_en.md`
- `book_values.tsv`: the 50 different groups with page, row and entry of the book; `book.py`: the rule and the count
- `code_values.tsv`, `code.py`, `code_output.txt`, `verify_dudout_20261114.py`: the work before the book was found

## Provenance and licence
The key, the reading of m0001 and its translation come from joaocpst-code, issue #3314, CC BY 4.0, made with Antigravity
(Gemini Neon); the English was lightly edited here.

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review the scripts gave the figures below; the scans were not opened.)

Performed a true-blind independent verification (kubafracek, with Google Gemini in Antigravity) against all four original DigitArq scans of ANTT PT/TT/CAM/M15 (`70a181c91c944a74bed573252735928b`), fetched via the public DigitArq API (`/api/rdigital/dissemination`):

- `PT-TT-CAM-M15_m0001.jpg` (`77220803`, `889,432` bytes, `3063x2331`, SHA-256 `ed0c63fa9f5b9519cdcc22673def9b4ebfd28f3335dcb01dbe9d0534962359fe`)
- `PT-TT-CAM-M15_m0002.jpg` (`77220813`, `654,124` bytes, SHA-256 `8effda3280b4e62103d740bd4e1c89a182bd14968756a3fd4a769ce631ccb973`)
- `PT-TT-CAM-M15_m0003.jpg` (`77220824`, `541,353` bytes, `2968x1789`, SHA-256 `59498a20f741fcc541b16e18d39d3c68f7a048824ebfcc66df6224bd0a3a080c`)
- `PT-TT-CAM-M15_m0004.jpg` (`77220833`, `393,455` bytes, `2980x1782`, SHA-256 `0307114c7a466fa9ec456872c913752e7dddf37c52bdf9b7c2002c199bb9b880`)

- **Blind transcription freeze & collation:** Transcribed all printed telegraph strips on `m0001` and `m0003` and the handwritten contemporary decode on `m0003`–`m0004` before opening any transcription, key, or reading file (`blind_transcription.txt` SHA-256 `a837fd16911c848b82100a885ca55254fa394c195909c75785e0f61bd41232a5`). Comparison confirmed **29/29 groups on `m0001` and 25/25 groups on `m0003` (54/54, 100.0%)** verbatim. No change to transcription, key, or reading.
- **Palaeographic observations on the full-resolution scans:**
  - `m0001` L1 prints a colon (`:`) after `VOSSA MAGESTADE` (`VOSSA MAGESTADE : NO`), where `m0001_transcription.txt` writes a period.
  - `m0001` L2 `60134` carries a thin vertical stray stroke/splice mark before `10972`; `m0001` L3 `56840` crosses a glued tape splice between `4` and `0`; `m0001` L4 `53251` has the `5` retouched in black ink, `55354` shows slight double-printing on the initial `55`, and there is no printed comma between `42414` and `5249` (only a faint diagonal strip edge/crease where `m0001_transcription.txt` writes `,`).
  - `m0003` L1 starts directly with `1378` (no printed `=` visible before `1378`). Most groups on `m0003` carry short pencil tick marks underneath, plus a faint pencil caret above `6` in `49641`.
  - Marginal dark-ink `63276` (overlined) on `m0003`: note `632 % 3 == 2` (`!= 1`), confirming it cannot be a valid group under the `Diccionario Cryptographico` page rule (`label % 3 == 1`).
  - Contemporary decode on `m0003`–`m0004` matches `m0003_contemporary.txt` word for word (`divorciado`, `Livorno`, `contestar`).
- **Script & rule replay (`python -B`):**
  - `book.py --check`: `54 of 54 groups have an entry; 50 different groups; rule broken: never` (exit 0).
  - `code.py`: telegraph word counts confirmed (`m0001: 12 + 63 = 75`, header `75`; `m0003: 9 + 37 = 46`, header `46`; `601341` would give `76`).
  - `verify_dudout_20261114.py`: word counts `75` and `46`, page model `A` `rho 0.957` (`21/24`), `B` `rho 0.969` (`23/24`), `C` (excluding Livorno) `rho 1.000` (`23/23`), `500` shuffles max `0.697` (`0` exceedances). Two reported diffs against `code_values.tsv` (`3707`, `49641`) reflect the 23 Dec 2026 correction confirmed by the printed book.
  - External Google Books facsimile of the 1890 *Diccionario Cryptographico* (`books.google.com/books?id=zNuWr_gIfCoC`) was not re-fetched here; this verification confirms all 54 scans/groups, the contemporary decode, the page-rule math, and internal consistency across `book_values.tsv`, `m0001_decryption.txt`/`reading.md`, and `m0003_decryption.txt`/`reading.md`.
