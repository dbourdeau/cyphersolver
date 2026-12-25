# alvarez1920: Colonel Gerónimo G. Álvarez, Iguala, to Lic. Trinidad Mastache, 22 April 1920

Status: read in part. 14 of 20 words (70%) are spelled by the key; one word is open and five have a number that is wrong, missing or cut off (*Presidente* has two). The sense is complete except for the open word.
Method: read after matching with key from external sources (the table of [martinez1920](../martinez1920/NOTES.md)).
Catalogue: 11827.

FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 66 (2), fol. 129, [UNM item 5842, PDF p. 49](https://econtent.unm.edu/digital/api/collection/fapecft/id/5842/download#page=49). Telegram no. 4, handed in at 10.00, received at Ciudad Bravos at 11.44, passed by General R. Figueroa. The scans are linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [values](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [check](verify.py)

## What it says
On the day before the Plan de Agua Prieta, Álvarez writes that in Mexico City he put the matter in the hands of Martín Román, president of the Obregonist Club at Teloloapan, and that five hundred armed men are at Mastache's orders. The answer on the next leaf, in clear: "Puede Ud. esperarme esa Ciudad."

## The cipher
The table is the one of martinez1920, in the copy addressed to Mastache on the same day: three rows of letters, A D G J N P S V Z / B E H K M Q T X / C F I L O R U Y. The second figure is the column. The first is the row, and each row has two numbers: 1 or 3 for the first row, 2 or 1 for the second, 3 or 2 for the third. The writer changes between them freely. So each number can be two letters and the word must decide. 25 also stands for i, in *Martín*, *Obregonista*, *Presidente* and twice in *quinientos*; *México* has the regular 33.

## Test
`python verify.py lang/lexicons/es.json.gz`. A key with two values for each number is loose, so the test is on whole groups: of the 16 complete groups of four or more letters, 9 can be a word of the Spanish list with this key. With the letters of the key permuted, 300 trials give 0.1 on average and 2 at most.

## Transcription doubts
- `3311163115` - read: 33 11 16 31 15; checked: image, decode; the third 1 is faint. Issue #3464 has 3314163115
- last figure of lines 2 and 3 - read: ?; checked: image, decode (12 or 22 wanted in *Presidente*, 31 or 11 in *Obregonista*); cut off by the edge of the scan
- `31253515` - read: 31 25 35 15; checked: image, decode; clear on the form

## Limits
- All readers are AI models. No person has compared the numbers with the scan.
- Whether V and X stand at 18 and 28 and Y at 38 (as in martinez1920), or 28 is W and 38 X, is not settled by this text: only X in *México* and V in *Vd.* occur.

## Remaining gaps
- `31253515` above line 1 - blocker: no-key-material; the values give no Spanish word
- last figure of *Presidente* and *Obregonista* - blocker: illegible; cut off by the edge of the scan
- *Presidente*, *Román*, *Teloloapan*, *órdenes* - blocker: no-key-material; one number each is wrong or missing on the form

## Escalation
- [x] siblings - martinez1920 gives the table
- [x] clear-pages - only the answer on p. 50
- [x] known-keys - the table of the same day fits
- [x] print - nothing found in a web search and in the HCPortal register
- [x] key-rebuild - every number has its values
- [x] retry - every misfit looked at again on the scan

## Credit
Vincent Johansson (OrjanLax345), issue #3464, 24 December 2026, 00:01 UTC, MIT licence: transcription, the link with martinez1920, the two row numbers, and eleven words. tonyhdigital-hub, issue #3476, 01:30 UTC: the complete reading. That issue has no licence and its text is cut off, so nothing is copied from it; the reading here was made again from the numbers in the review. The table: William L. L. Williams V, martinez1920. Lead: catalogue 11827.
