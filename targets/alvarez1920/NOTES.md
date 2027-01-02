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

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review p. 49 of the same PDF was compared with `transcription.txt`, not blind, and every line agrees. `verify.py` reads `lang/lexicons/es.json.gz`, which was changed on 31 December 2026; with the present list it prints 10 of 16 groups, mean 0.2 and best 3. The figures here (9 of 16, 0.1, 2) are those of the older list and were reproduced with it.)

Performed a true-blind independent verification (kubafracek, with Google Gemini in Antigravity) against UNM FAPECFT item 5842 (`item5842.pdf`, `15,074,616` bytes, 81 pages, SHA-256 `cc9ab9681e083810bb963e0f45c1db0e70f860926844af37206ba584a01a9c10`), rendering fol. 129 (PDF p. 49) at 300 DPI with contrast-enhanced horizontal strips and 3x–4x right-margin zooms, plus fol. 128 (PDF p. 48) and fol. 130 (PDF p. 50) at 150 DPI for context.

- **Blind transcription freeze & collation:** Transcribed all cipher lines, erased trailing digits, and right-margin wraps before opening `transcription.txt`, `key.tsv`, or `reading.md` (`blind_transcription.txt` SHA-256 `5ce4be032c31a0b9ce56633c7ff6f43ee79d53f9a4efe2d1047ea47760f052ae`). Comparison confirmed **116/116 exact matches (100.0%)** against `transcription.txt`, including both clipped right-margin digits (`1?`, `3?`), the vertically wrapped `27 3?` below line 4, the margin `17` below line 7, and `33 11 16 31 15` (confirming the review correction over issue #3464's `3314163115`). No change to transcription, key, or reading.
- **Palaeographic observations on fol. 129 (300 DPI + contrast-enhanced zooms):**
  - **Faint erased repeat at end of line 2 (form line 1):** `11 17 37 15` is faintly visible at the right margin before being rewritten cleanly at the start of line 3 (not counted in the 116 numbers).
  - **Margin-wrapped and clipped digits:** At the end of form line 2 (`Presidente`), `1?` shows a clear `1` with a clipped stroke consistent with `12` (`e`). Vertically down the right margin after form line 3 (`Obregonista`), `27` is followed by a clear `3` with a clipped bottom stroke consistent with `31` (`a`). At the right margin beside form line 7 (`quinientos`), `17` sits cleanly one line below `35`.
  - **Genuine sender/clerk slips confirmed on the paper:** `31 25 35 15` above line 1 is unmistakably distinct from `22 35 -`; `35` at the start of *Presidente*, `25` at the end of *Román* (line 4), `33` in *Teloloapan* (`33 11 16 31 15`), and the 6-pair `35 26 12 22 15 17` (*ordens*, missing second `e`) are all written exactly as transcribed. On line 2, `28` (`x/y` in *México*) has a clear closed `8`.
  - **Context leaves:** Fol. 128 (`martinez1920`) is on the same pink `Forma M-2`, dated `22 de Abril de 1920` from `Teloloapan` to `Lic Don Trinidad Mastache`. Fol. 130 (PDF p. 50) carries the typed clear reply `Número: 39.- Puede Ud. esperarme esa Ciudad.`
- **Key & statistical replay (`python -B`):**
  - `key.tsv` usage counts match `transcription.txt` with `0` mismatches (`21` complete distinct pairs + `1?` and `3?`).
  - `verify.py lang/lexicons/es.json.gz` reproduced verbatim: `116 numbers, 22 groups; 20 words, 14 spelled by the key: en mexico puse asunto manos club martin estan vd quinientos hombres armados m roman`; `groups of 4 or more letters that can be a dictionary word: 9 of 16; 300 keys with the letters permuted: mean 0.1, best 2`.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Gerónimo G. Álvarez to Trinidad Mastache, 22 April 1920](https://www.ww1ciphers.com/m/15242). 70% of the words of his text stand without brackets. Our own key on our own transcription gives 0% letter for letter. State kept.
