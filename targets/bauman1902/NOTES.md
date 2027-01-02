# bauman1902: three cipher words in a letter of the Iskra correspondence, Munich to Moscow, February 1902 (catalogue 11928)

Status: **read** (complete; existing decipherment printed in 1969; transcription and check made 2 January 2027).
Method: **read from existing decipherment** (the Department of Police's reading printed in the 1969 edition of the Iskra correspondence; checked here with N. E. Bauman's poem-square key as printed by Sinelnikov).
Catalogue: 11928.

## What the document is

A letter written in invisible ink, received in Moscow on 5 February 1902 (new style) by M. M. Meerson and signed "Катя" (Katya); it was sent from Munich. The police attributed it to N. E. Bauman on the handwriting and printed it as a quotation in a survey (the 1937 collection *Nikolai Ernestovich Bauman*, pp. 55-56, each cipher group followed by "(шифр не разобран)"). The 1969 edition of the Iskra correspondence prints the same letter as **N. K. Krupskaya to N. E. Bauman in Moscow, 5 February (23 January) 1902**, doc. 318, pp. 418-419, from TsGAOR (now GARF), f. DP, OO, 1901, d. 825, ch. 3, ll. 150-150v (perliustratsiya). The catalogue's title and date follow the 1937 police survey; the cipher key is Bauman's (below). The letter is mostly clear Russian: it reports the arrest of Bogdan, the failure of a meeting with Starichok (Krokhmal), money for the "horses" (carriers of illegal literature), a gift from Egorov, and the May leaflet to be discussed with the committee.

## The ciphertext

The three groups as printed in 1937 (pp. 55-56), all figures run together with dots:

```
9.5.5.5.2.53.1.15.5
4.17.45.41.48.1
15.4.6.3.16.6.4.18.15.1.4.13.14.6
```

The 1969 edition prints the same figures with the fractions separated (footnotes on pp. 418-419), which settles where the boundaries are (`2.53.1` there is `2.5 3.1`):

```
9.5 5.5 2.5 3.1 15.5
4.1 7.4 5.4 2.4 8.1
15.4 6.3 16.6 4.18 15.1 4.13 14.6
```

17 fractions in all (the catalogue's 29 figures are the dot-separated numbers of the 1937 printing, not the true signs). `transcription.txt` holds the 17 fractions; `transcription_1937.txt` the raw 1937 groups.

## The system and the key

A **homophonic coordinate cipher on a poem square** (Bauman's Iskra cipher). A letter is replaced by a fraction `row.column` in a 10-row square filled with a poem (line by line); a tens figure could be added to either coordinate, so the same letter has several equivalent fractions: 15.5 = 5.5, 4.18 = 4.8, 4.13 = 4.3, 14.6 = 4.6.

The square is printed by A. V. Sinelnikov, *Shifry i revoliutsionery Rossii*, chapter 3 (http://hrono.ru/libris/lib_s/shifr18.html), reconstructed from nine Bauman letters with parallel decipherments. Some cells of the square remained unknown (`. ` in `key.tsv`); every cell used by this document is present. Copy in `key.tsv`; the decode is `verify.py` -> `verification/verify_output.txt`.

## Reading (in the sentences of the 1969 edition)

1. «…как Вы это уже знаете, вероятно, от **Димки**.» — "...as you already know, probably from **Dimka**."
   `9.5 5.5 2.5 3.1 15.5` -> д и м к и.
2. «Познакомились ли с **Бакун[иным]**?» — "Have you made the acquaintance of **Bakunin**?"
   `4.1 7.4 5.4 2.4 8.1` -> б а к у н.
3. «Обсудите его тотчас же с **комитет[ом]**.» — "Discuss it at once with the **committee**."
   `15.4 6.3 16.6 4.18 15.1 4.13 14.6` -> к о м и т е т.

The bracketed endings *-иным* and *-ом* are supplied by the 1969 editors (the cipher gives the stems *бакун*, *комитет*). **Димка** is the Iskra nickname of I. G. Leman-Smidovich (see the project target `iskra1901_1903`, doc. 277). The Bakunin of group 2 is not identified in the edition. Texts: `texts/reading.md`, `texts/reading_en.md`, `texts/decipherment.txt`.

## Existing decipherment and check

- *Perepiska V. I. Lenina i redaktsii gazety "Iskra" s sotsial-demokraticheskimi organizatsiiami v Rossii, 1900-1903 gg.*, vol. 1 (Moscow: Mysl, 1969), doc. 318, pp. 418-419: the three words are printed in italics; p. 418 note *** says "Слова, выделенные курсивом, написаны шифром и расшифрованы департаментом полиции: Димки — из 9.5 5.5 2.5 3.1 15.5; бакун[иным] — из 4.1 7.4 5.4 2.4 8.1"; p. 419 note * says "Расшифровано из: 15.4 6.3 16.6 4.18 15.1 4.13 14.6" (`texts/edition_1969.txt`).
- The police reading was therefore in print more than fifty years before the catalogue's 2026 vetting, which checked only the 1937 collection; this is not a first break.
- Independent check: applying Bauman's square (Sinelnikov) to the 17 fractions gives *димки, бакун, комитет* letter for letter (`verify.py`; 17/17 fractions, 3/3 words).
- Sinelnikov (chapter 3) quotes the police report and this letter, attributes the letter to Krupskaya and notes that the 1969 edition says the cipher was read in the Department of Police; he does not reprint the three-word reading in that chapter, only the square.

## Remaining gaps

- None in the cipher words: 17 of 17 fractions read, 3 of 3 cipher words give sense.
- The identity of the Bakunin in group 2 is not established in the edition (not needed for the reading).
- The manuscript itself was not seen; the reading is from the printed editions (the 1937 police survey and the 1969 edition of the police file).

## Files

- `transcription.txt` - the 17 fractions (segmentation of the 1969 edition).
- `transcription_1937.txt` - the three groups as printed in 1937.
- `key.tsv` - Bauman's poem square (Sinelnikov).
- `verify.py`, `verification/verify_output.txt` - decode of the 17 fractions with the square.
- `texts/reading.md`, `texts/reading_en.md`, `texts/decipherment.txt`, `texts/edition_1969.txt`.
- `sources.tsv` - links and what was checked.

## Credit

obtim (GitHub handle), with OpenCode (DeepSeek V4.1 Flash), 2 January 2027, CC BY 4.0. Claim: issue #6237. Key: N. E. Bauman's square as printed by A. V. Sinelnikov. Decipherment: Department of Police, printed in *Perepiska* (1969).
