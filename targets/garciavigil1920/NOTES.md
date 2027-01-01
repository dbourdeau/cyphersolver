# Manuel García Vigil to Álvaro Obregón, 9 October 1920

Status: read in part. 30 of 36 cipher words (83.3%) with every letter from the key as written; the other six need a telegraph slip corrected or a lost digit supplied.
Key state: recovered. Four shifted alphabets, F-G-U-P.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 5520. Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca, [UNM 2768](https://econtent.unm.edu/digital/collection/fapecft/id/2768), pp. 28-29 of 35. The receiving office wrote *Indescifrable* on it. The scan is linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](texts/t1_decryption.txt) · [Spanish](texts/t1_reading.md) · [English](texts/t1_translation.md)

## What it says

García Vigil reminds Obregón of a promise about General Elizondo, and says that he holds documents proving Elizondo's official intervention in the elections of deputies in favour of "our enemies".

## Key

Two figures stand for one letter. Each row runs through the 26-letter alphabet from its first letter.

| Numbers | First letter |
|---|---|
| 01-26 | F |
| 27-52 | G |
| 53-78 | U |
| 79-99 | P |

Rows 2 and 3 are the same as in the T-G-U-Z table of [huerta1920](../huerta1920/NOTES.md); rows 1 and 4 are not, so it is a key of its own.

## How it was found

Lance Skarada tried all 456,976 sets of four first letters on the 173 pairs and scored the output with Spanish four-letter groups. The contributor states that no clear text was used, and reports that half of the pairs give the same key as the other half. The review did not repeat the search.

The first row was already attested in the same file: the telegram of 6 July 1920 on p. 4 (Mexico City to Obregón, also about Elizondo) has a decipherment of the time between the lines, and "su intervencion" there uses the row from F. Row 4 comes from this telegram alone (six groups).

## What was checked

The key applied to the transcription gives the text letter for letter. In the review of 21 December lines 1-5 of the second block on p. 28 were compared with the scan and agree. On 25 December an AI model compared the figures of both blocks on pp. 28 and 29 with enlarged images of the scan: all agree with the transcription, the four wrong numbers included. No person has checked the figures.

## Prior work

No reading found in the catalogue checks, on GitHub, or by the contributor. DECODE and Cryptiana had no entry in the vetting of 8 December 2026. Mexican printed editions were not checked.

## Transcription doubts

- word 2 *recuerd*: a single 1 stands where 10 (o) is needed - read: 1; checked: image, decode; the single 1 stands at the start of the next line on the form (25 December).
- word 4 *que*: a surplus 1 before 41 - read: 12 [1] 41 26; checked: image, decode; the extra 1 is on the form.
- word 11 *Elizondo*: the first four digits are faint, [5?]1 3[2?] - read: 51 32 proposed; checked: image, decode; enlarged, the four figures can be taken as 5132, which gives *El*, but they are faint; the word stays counted as a hole.

## Remaining gaps

- intervencion (24 for 42), oficial (34 for 35), las (01 for 07), diputados (14 for 11) - blocker: no-key-material (errors in the only copy)
- recuerdo, Elizondo - blocker: illegible (a digit missing or faint in the only copy)

## Escalation

- [x] siblings: the July telegrams of the same file share at least row 1
- [x] clear-pages: p. 4 has a decipherment of the time for another telegram; none for this one
- [x] known-keys: T-G-U-Z of huerta1920 does not open it; two of its rows are shared
- [x] print: none found, Mexican editions not checked
- [x] key-rebuild: complete for the letters used
- [x] retry: the six words were tried with every letter of the key

## Provenance and licence

Transcription, key and reading: Lance Skarada with Antigravity (Gemini), issue #2951, CC BY 4.0 (github.com/lskarada/code-breaking, commit ad6b0f1). Texts laid out and words counted again in the review.
