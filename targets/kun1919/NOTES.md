# Rudnyánszky to Béla Kun, wireless telegram of 6 July 1919 (catalogue 7070)

Status: read in part.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

A wireless telegram from Endre Rudnyánszky, the Hungarian Soviet Republic's envoy in Moscow, to Béla Kun in Budapest,
intercepted and typed by Polish Field Radio Station No. 6, reads as Hungarian under a single columnar transposition of
26 columns and 22 rows. The key was recovered from the cipher groups alone. The sentences read throughout; by the
strict count 30 of 80 cipher words are exactly what the key gives, and the other 50 contain a letter the typist got
wrong or a cell the operator did not receive. The typed log is the only known witness.

| Catalogue | Date | Indicator · letters | Correspondents | Cipher words read |
|---|---|---|---|---:|
| [7070](https://web.archive.org/web/20200703154206id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_628_1.pdf#page=35) | 6 July 1919 | 20204 · 572 | Endre Rudnyánszky (Moscow) → Béla Kun (Budapest) | 30 of 80 |

## Catalogue correction

The catalogue title "Béla Kun wireless to Moscow" has the direction reversed. The sheet reads
`Budapeszt de Moskwa: ss nr.663 w 125 le 6./7. = hb bela kun = 20204 = 572 =` before the cipher and
`= 572 20204 = rudnyanszky 55 = x x x` after it: Budapest (call sign HB) receiving from Moscow, for Béla Kun, signed
Rudnyánszky, dated 6 July. The text agrees (it asks for material "for Moscow"). The language is Hungarian. Please
correct the catalogue entry: Rudnyánszky (Moscow) → Béla Kun (Budapest), 6 July 1919, Hungarian.

## Document

- **7070** · [reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) ·
  [decryption](decryption.txt). Rudnyánszky writes that atmospheric disturbances have stopped neither the
  bureaucratic prisoner-of-war questions of the People's Commissariat for Foreign Affairs nor private greetings for a
  manufacturer(?) named Johansen who lives in Reval "among the White Estonians". He asks again for the material on the
  congress and on the counter-revolution to be sent separately, for Moscow, against a receipt, at the agreed time. In
  Kiev conscription is going on and the material is poor: last week 306 of 2,000 were fit. So far six and a half
  thousand fighters(?). The First Regiment has lost about(?) a thousand men and stands on the hardest sector of the
  Proskurov front, facing prisoners forcibly conscripted on Petliura's side(?).

Context: Bak (1971) names "E. Rudnyanszky" as the Hungarian envoy in Moscow; his edition of the Moscow–Budapest
telegrams goes from 25 June to 8 July 1919 and does not print this one. His no. 30 also asks for congress material to
be sent again. The next message on the same sheet, no. 682 (clear Hungarian, also for Kun), speaks of Petliura and the
Ukrainian front. Johansen and the "First Regiment" are not identified here. Proskurov is today Khmelnytskyi (Ukraine).

## System and key

Single columnar transposition over a complete rectangle, 26 × 22 = 572, the count given in clear before and after the
text. The cells are written into the columns in the order sent, each column top to bottom, and the plaintext is read
row by row. [key.json](key.json) gives the order of the columns: the number over each plaintext column, left to right,
is 22 12 17 4 10 5 19 20 15 13 3 11 26 14 6 1 16 7 21 23 24 8 18 25 2 9 (the column numbered 1 is sent first). The
plaintext is Hungarian without word division in a wire spelling: no accents, oe and ue for ö/ő and ü/ű, x before and
after names and at the end, "stop" between sentences.

No second message with indicator 20204 is known, so the key has been applied to this text only.

## How the key was found

1. **Five cells per group.** The typed copy has 103 groups of five letters, seven of six, three of four, and one group
   the operator did not receive (typed "52 —"). Taken as one stream, the letters lose the columns of a transposition.
   Treating every typed group as five cells, with an empty cell where a letter is missing and one letter left out of
   each six-letter group, keeps the columns aligned. [fit.tsv](fit.tsv) lists each such group, the cells it fills, and
   the other fits that are as good; no word counted as read uses a cell where they differ.
2. **Width.** Annealing over column orders at every width with a Hungarian four-letter model (empty cells unscored)
   gave a peak at 26 columns, which divides 572 into 22 rows, with readable fragments.
3. **Order.** The annealer gave a partial order; the remaining columns were placed by joining rows into Hungarian words.
4. **Reading.** About one typed letter in seven is wrong, in fixed directions (u for n, c for e, o for a): slips made
   in copying the intercept. A reading aid proposed words for the damaged stretches using these confusions; each
   proposal was checked against the cell count and the sentence.

Method note on the Polish typed intercepts (CAW-WBH I.301.8.628 and similar logs): groups of four and six letters
among the fives are copying slips, not part of the system; force every group to five cells before any statistics.
About 15% of the letters are wrong in fixed directions, so raw letter counts look wrong for the language and are not
evidence of substitution. A short telegram may need the reading to settle the order (see rakovsky1919, which uses the
same procedure).

## Key evidence and controls

- [controls.py](controls.py) (the repository's `hu-modern` model, order 4, no spaces, on the uncorrected decryption):
  the key scores −3.934 per letter; 2,000 random column orders score −5.518 on average (sd 0.139, best −5.051; z 11.4);
  none of the 3,225 orders one step from the key (two columns swapped, a column or block moved, a rotation) scores as
  high. Saved in [controls.json](controls.json).
- Planted controls of the same size (known Hungarian texts, random 26-column keys, 15% of the letters replaced, four
  groups masked): the same annealer recovered 16 to 22 of the 25 column joins, as on the real telegram.
- A second model (GPT-6.3 Astra) reviewed the work. Its own beam search over column orders, scored with a public
  Hungarian word list and no word from the reading, ranked the same 26-column order first, both on the unfitted first
  stream and on the fitted one. This review is inside the project and is not an independent verification.

## Reading and counts

[reading.md](reading.md) gives the reading with the clear text in place and the cipher reading in white square
brackets, in the wire spelling of the decryption; [translation.md](translation.md) gives the English. Every letter the
reading puts where the key gives another letter or no letter is in square brackets.

- 83 of the 562 letters on the copy are corrected (u typed for n 15 times, c for e 12, o for a 6, e for t 4, others
  fewer), and 10 empty cells are supplied.
- A word counts as read only when every letter is the key's letter for its cell. The separator x is not counted;
  "stop" counts as a word. 30 of 80 cipher words are read; 50 are holes: 40 with a corrected letter only, 10 with a
  supplied letter. Four of the holes are also marked doubtful: gyárosnak(?) (OYORESU?K), harcos(?) (HARCOT; harcol is
  possible), körül(?) (KOEROUR) and Petljuránál(?) (?EETJURAUEL).
- `python3 targets/kun1919/replay.py` checks the cells, the key and every letter of the reading, and measures these
  counts against profile.json; `python3 docs/_replay.py kun1919 --check` reports every difference as marked.

## Transcription doubts

- eatxl (line 3, group 2), first letter - read: e; checked: image, decode, transcription; a filled oval like the e of this typewriter elsewhere on the sheet; one model witness read a; the cell gives the e of "kerjuek".
- iarkb (line 3, group 8), first letter - read: i; checked: image, decode, transcription; the mark above it is a red pencil stroke, not an accent; the cell gives the i of "proskurovi".
- aaiva (line 9, group 7), first letter - read: a; checked: image, decode, transcription; the same shape as the second letter; one model witness read s; the reading needs o (m[o]skv[an]ak), a correction with either reading.
- ttebw (line 15, group 6), fourth letter - read: b; checked: image, decode, transcription; the ascender is faint; one model witness read o; the cell gives the b of "burzsoa".
- ovuco (line 16, group 5), fourth and fifth letters - read: c, o; checked: image, decode, transcription; one model witness wrote Cyrillic look-alikes for the same letters.
- dtusz (line 7, group 8), mark above the u - read: u; checked: image, decode; a speck in the paper; the cell gives the u of "kueldoett".
- kutno (line 5, group 8), mark above the k - read: k; checked: image, decode; a stain; the cell gives the k of "kerjuek".
- 52 — (line 10, group 2) - read: a group not received (five empty cells); checked: image, decode; the operator typed the figures 52 and a dash in the group's place; the reading needs u u e a l there.
- toxjun, sebnis, oheniz, mstrue, eeeulb, jednik, tiellr (lines 3-13) - read: six letters each, as typed; checked: image, decode, transcription; each is clearly six letters; one letter of each is left out to fit five cells (fit.tsv); no word counted as read depends on which.
- ldek, etud, xtde (lines 8, 13, 15) - read: four letters each, as typed; checked: image, decode, transcription; no fifth letter or space on the sheet; the empty cell is placed as fit.tsv says.
- madoz (line 16, last group) - read: madoz, the last group on the sheet; checked: image, decode; the groups give 570 cells for the 572 stated; the last two cells are empty and the reading needs p and r there.
- 6./7. in the clear heading (line 2) - read: 7; checked: image, decode; the month figure is struck over; the next telegram on the sheet, no. 682, has 6./7.

## Remaining gaps

- Letters the typist got wrong: 83 letters, in 40 words with no other hole (for example [h]ogy, s[e], kerdesei[n]ek) and in some of the words below - blocker: needs-physical-access; slip with no parallel: every typed letter was checked on the scan and is as transcribed; only another witness (the file copy in Budapest or Moscow, or another intercept) could give the letters as sent.
- Ten cells with no letter on the copy, in 10 words: the group not received ("52 —"), one letter in each four-letter group (ldek, etud, xtde) and the last two cells - blocker: needs-physical-access; lost in reception; the typed log is the only known witness.
- Four doubtful words, gyarosnak(?), harcos(?), koeruel(?), petljuranal(?) - blocker: needs-physical-access; each rests on corrected or supplied letters; the sense of the sentence is clear but the word is not certain without another witness.

## Escalation

- [x] siblings — The other cipher telegrams of 6–7 July on the same log were compared: 7069 (Budapest to Chicherin, indicator 20221) gives no text under this key; 7064 (Budapest to Rakovsky, indicator 10003) has its own 19-column key (rakovsky1919); 7063 is a two-figure system. All 100 pages of the log I.301.8.628/1 were read by OCR and searched for 20204, 10003, Rudnyánszky, Kun, Rakowski and Budapest headings: 20204 occurs only in the heading and close of this telegram (p. 35); p. 34 is a clear Hungarian telegram signed by Rudnyánszky, with no cipher. OCR can miss a figure, and the other parts of I.301.8.628 were not searched.
- [x] clear-pages — Read the clear heading and close of this telegram (route, addressee, signature, indicator, count) and the clear telegram no. 682 that follows it on the sheet.
- [x] known-keys — Compared the two keys of George Lasry's soviet1919 courier letters (27001, 19 columns; 27003, 25 columns): neither has this width or order.
- [x] print — Searched Bak 1971 (Moscow–Budapest telegrams), Nowik 2023, the contents of the Hungarian (1960) and Russian document collections, Google Books, Zenodo, DECODE and Cryptiana (PRIOR_ART.md). Not reached: the 1961 Gábor Sándorné selection (no accessible text), Nowik's book *Zanim złamano Enigmę* (print only), the Soviet foreign ministry files.
- [x] key-rebuild — The full order was rebuilt from the annealer's partial order; a second model's independent beam search found the same order.
- [x] retry — Every corrected and supplied letter was re-checked against the scan and against the typist's confusion pattern; the second model's review led to four words being marked doubtful.

## Prior readings

None found ([searches](PRIOR_ART.md)). `prior_solution.exists` stays "unknown" because the 1961 Hungarian selection,
Nowik's book and the Soviet files are unchecked.

## Files

`transcription.txt` (the whole cipher body as typed, clear text in place), `fit.tsv` (the groups that are not five
letters), `key.json`, `cells.tsv` (every cell: plaintext position, typed group, letter), `decryption.txt` (the key's
output, one row per line, nothing corrected), `reading.md`, `translation.md`, `replay.py`, `controls.py`,
`controls.json`, `sources.tsv`, `SHA256SUMS`. Run from the repository root: `python3 targets/kun1919/replay.py`
(standard library only) and `python3 targets/kun1919/controls.py` (NumPy; `lang/` fetches its Hungarian corpus on
first use).

## Sources and credit

The intercept is held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, record
I.301.8.628/1, PDF p. 35; the link leads to the public WBH PDF (archived copy), and no reproduction is included here
([sources.tsv](sources.tsv)). The telegram was intercepted and typed by Polish Field Radio Station No. 6. Daniel
Bourdeau and the Cyphersolver project catalogued it as 7070. George Lasry's soviet1919 target first described this
family of columnar transposition with indicator and letter count.

## AI disclosure

AI tools were used under Craig Vander Galien's direction. Google Gemini 4 Neon and OpenAI GPT-6.2 Sol made two
independent transcriptions of the sheet. Anthropic Claude Fable 5.2 checked the transcription on the scan, recovered
the key, read the Hungarian and translated it. OpenAI GPT-6.3 Astra reviewed the key, the reading and the prior-art
searches and made a blind transcription check. Anthropic Claude Opus 5.5 checked the doubtful signs on the scan again
and prepared this submission. The Hungarian reading is a model's, not a native reader's. Responsibility for this
submission rests with Craig Vander Galien. Please credit him for this reading.
