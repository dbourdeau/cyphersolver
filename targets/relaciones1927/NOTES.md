# relaciones1927: the second table of the "clave Relaciones", four telegrams, March to May 1927

Status: read in part. 49 of 57 words in cipher (86.0%); a word with a supplied letter counts as a hole. The first telegram is complete; the last lacks two words.
Key state: recovered. Three cells of row P were never seen.

Found and solved by Jacob Houtrouw with Claude (issue #3662). The first table of the same system is in [calles1927](../calles1927/NOTES.md).

## The telegrams

Archivo Plutarco Elías Calles, file "Elías, Arturo M. (1926-1927)", scans at El Colegio de México: [CFCE_2144](https://repositorio.colmex.mx/concern/archival_documents/ks65hh073), [CFCE_2147](https://repositorio.colmex.mx/concern/archival_documents/bz60d133q), [CFCE_2148](https://repositorio.colmex.mx/concern/archival_documents/6h440x55c). The file name gives the number of the scan file and the PDF page.

| Telegram | Date | Key word | Letters | Words read | State | Texts |
|---|---|---|---|---|---|---|
| [cfce-2144-p08](transcriptions/cfce-2144-p08.txt) | 25 March 1927 | ILONDE | 55 | 8 of 8 | read | [Spanish](readings/cfce-2144-p08.md), [English](translations/cfce-2144-p08.md) |
| [cfce-2147-p40](transcriptions/cfce-2147-p40.txt) | 23 April 1927 | ALTEDI | 70 | 7 of 10 | read in part | [Spanish](readings/cfce-2147-p40.md), [English](translations/cfce-2147-p40.md) |
| [cfce-2148-p01](transcriptions/cfce-2148-p01.txt) | 3 May 1927 | TEKILA | 125 | 16 of 19 | read in part | [Spanish](readings/cfce-2148-p01.md), [English](translations/cfce-2148-p01.md) |
| [cfce-2148-p02](transcriptions/cfce-2148-p02.txt) | 3 May 1927 | PELOTA | 135 | 18 of 20 | read | [Spanish](readings/cfce-2148-p02.md), [English](translations/cfce-2148-p02.md) |

The first two are from Calles's private secretary, Soledad González, to Elías, consul general in New York. The last two are from Elías, then in Mexico City, to Manuel G. Prieto at the consulate.

## The key

[table.tsv](table.tsv): ten rows of 26 letters. The first letter of the key word names the row of the clear letters, the other five the rows of the five letters of each group, in the same column. The table is not one sequence slid along, as the first one was (contributor's test).

It was built from eleven other telegrams of March to November 1927 with office decipherments (1,359 of 1,372 letters agree). A first version from six of them, sealed before the test, gave 295 of 296 letters of the five others. Two of those five were thin tests (11 and 16 letters).

Six cells of row E were filled from the four telegrams (lower case in the table). J, N, Y, G and H stand in three or four places each. O rests on the word "licenciado" alone, so that word is counted as a hole.

## Checks

- `python decode.py --check` gives the printed lines for all 385 letters.
- Elías wrote in clear on 24 March that he was sending two telegrams in the "nueva clave Relaciones": the first telegram answers them (contributor, found after the reading).
- A pencilled draft of the second stands in the margin of 2147, p. 39.
- A State Department memorandum of 8 January 1927 ([FRUS 1927, vol. III, no. 208](https://history.state.gov/historicaldocuments/frus1927v03/d208)) has four Mexican aeroplanes in a warehouse at Nogales, Arizona, as the fourth telegram says (contributor; not opened in the review).
- The third telegram has nothing outside it to check it against. Who Negrete was is not known.
- The scans were not opened in the review.

## Transcription doubts

- W or N in the group NNAWK (cfce-2148-p02, *conven{i}ente*) - read: as given; checked: image (enlarged scan, by the contributor), decode; doubtful, the word is a hole.
- C or O in the group INCHT (cfce-2148-p02, *{c}ontestación*) - read: as given; checked: image (enlarged scan, by the contributor), decode; doubtful, the word is a hole.
- the five other letters in { } - read: as typed; checked: image (enlarged scan, by the contributor), decode; the table gives another letter than the word needs.

## Remaining gaps

- cfce-2147-p40: Presid{+e}nte, seg{+u}irá, esperan{+d}o - blocker: illegible; letters typed wrongly in the file copy; the table gives another letter and the word supplies the one in { }. The handwritten cipher behind the copy is not known.
- cfce-2148-p01: en{+t}reviste, cues{+t}ión - blocker: illegible; letters typed wrongly in the file copy; the table gives another letter and the word supplies the one in { }. The handwritten cipher behind the copy is not known.
- cfce-2148-p01: licenciado - blocker: no-key-material; the cell of the letter O in row E rests on this word alone
- cfce-2148-p02: conven{+i}ente, {+c}ontestación - blocker: illegible; letters typed wrongly in the file copy; the table gives another letter and the word supplies the one in { }. The handwritten cipher behind the copy is not known.

## Escalation

- [x] siblings: eleven glossed telegrams of the same table used
- [x] clear-pages: the notes and drafts named above
- [x] known-keys: the table of calles1927 does not fit
- [x] print: two web searches on 25 December 2026 (Calles, Elías, "clave Relaciones", 1927): no edition and no reading. Narváez, *Criptografía diplomática, política y militar en México, 1813-1926* (2019), whose title ends before these telegrams, and the printed letters of the Elías Calles family were not seen
- [x] key-rebuild: 257 of 260 cells
- [x] retry: the seven differing letters were looked at again on the enlarged scan; two are doubtful (W or N in NNAWK, C or O in INCHT)

## Provenance and licence

Jacob Houtrouw (writing as Jake Tschakka) with Claude Opus 5.6, issue #3662, CC BY 4.0; the rule was found by Claude Fable 5.2 for issue #3651. `decode.py`, layout and strict count: the maintainers' AI agent. The scans belong to FAPECFT and are not copied.
