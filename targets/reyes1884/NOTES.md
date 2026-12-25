# Bernardo Reyes to President Manuel González, 6 July 1884

Status: read. A pencil draft, mostly in clear, with seven words in cipher. Five come from the key; "Antonio" needs one slip corrected and "elecciones" rests on the sentence. This is "read" by the rule for short texts (at most two holes).
Key state: partial. The syllable list is that of [diaz1886](../diaz1886/NOTES.md) with other numbers; of the code words only those met are known.

CEHM-Carso, Fondo DLI, [DLI.1.84.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/1/84/1/DLI.1.84.1.0001.jpg), catalogue 10741. The archive's card says "Sin traducción" and gives sender, addressee and year in brackets.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [decode.py](decode.py)

## What it says

The governor of Zacatecas told Reyes in confidence what the President had said to him in the capital: if Antonio Sánchez Castellanos was not chosen as the candidate of the local government, the President would write to authorise the candidacy of a friend of Aréchiga's. "Optaba" has no subject; "if you did not choose" and "if he did not choose" are both possible.

## Key

- Numbers are syllables in alphabetical order. Three translated letters of 1884 in the same file (DLI.1.69.1, 1.87.1, 1.89.1) give twenty of them. Each is the number of the 1886 table less 149. The review compared all 28 values of this kind named in the issue with `targets/diaz1886/KEY_FROZEN.tsv`: no exception.
- 151 (lla) is not in the 1886 table. The 1885 table has it: 250 in "Villarreal" (`targets/reyes1885/key_1885.tsv`), and 250 less 99 is 151.
- A code word begins with the letter of the word it hides: capullo, candidato; capuchon, candidatura; Garduña, Gobierno; quintales marks a plural.

## Checks

- The review compared the copy with the scan: the fifteen numbers and the code words are the same. The catalogue counted fourteen; the first is "13." at the end of the line above.
- 161 is clearly written. It is mu; 171 is o.
- On 21 July 1884 González answered in clear (DLI.1.90.1) that what the governor had said about the talk was exact (contributor; not opened in the review). The answer names no candidate.
- Antonio Sánchez Castellanos has not been identified.

## Transcription doubts

- 161 (*Antonio*) - read: 161; checked: image, decode; clear on the page, gives mu; 171 (o) is meant.

## Remaining gaps

- 161 in "Antonio" - blocker: illegible; a slip of the writer, 171 (o) is meant
- eliocopo - blocker: no-key-material; "elección" from the sentence

## Escalation

- [x] siblings: diaz1886 and reyes1885
- [x] clear-pages: DLI.1.69.1, 1.80.1, 1.83.1, 1.87.1, 1.89.1, 1.90.1
- [x] known-keys: the same list with other numbers
- [x] print: *Zacatecas. Historia breve* (2010) does not name the person (contributor)
- [x] key-rebuild: not needed
- [ ] retry: the coded items of 1882-83 in the same box (DLI.1.20.1 to 1.48.1) were not opened; one may have "eliocopo"

## Provenance and licence

Jacob Houtrouw (writing as Jake Tschakka) with Claude Opus 5.6, issue #3648, CC BY 4.0. The 1886 table is by Craig Vander Galien, the 1885 table by Feng-Yi (Hamilton) Wang. Comparison with the scan and `decode.py`: the maintainers' AI agent.
