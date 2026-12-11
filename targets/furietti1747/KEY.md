# Key of Furietti's cipher with Gualterio, 1746-1747 (key.tsv)

`key.tsv` is a transcription of the key sheet prefixed to British Library Add MS 20681, as photographed in DECODE
record 8371 ("Add-MS-20681_1", one image, entered in DECODE on 20 Sep 2024; no contributor is named on the record).
DECODE's director, Beáta Megyesi, wrote to Andrew Beling on 10 Dec 2026 that transcriptions of DECODE keys may be
contributed here and that DECODE transcriptions are open access. The photograph itself is not in this folder; it is
on DECODE (reader account needed).

The four punctuation rows carry an English gloss after a slash ("Punto Fermo/period") so that the repository's
key checker treats them as marks; otherwise `key.tsv` is the frozen `verification/test/freeze/key_settled.tsv`.

Columns: `section` (header, alpha, syll, code, right, strip), `code`, `plaintext` (spelling of the sheet, accents
dropped, abbreviations expanded where the sheet abbreviates: "Camera Aplica" = Camera Apostolica), `status`, `note`.

## How it was read
Two transcriptions from the photograph, made independently: reading A by the AI agent that built this folder and
reading B by a second AI agent working blind (both Claude Opus 5.5, 11 Dec 2026; `verification/keyA/key_A.tsv`,
`verification/blind_helper/key_B.tsv`). Every code number visible on the sheet agreed between the two. The
differences were in spellings of abbreviations, in Tuttavia (settled 5056, as written), in the three month numbers
5580, 5581, 5583 (read by B, confirmed on an enlarged crop) and in the numbers whose last digit lies in the binding
fold (below). 455 rows: 407 `sure`, 24 `probable`, 23 `unread`.

## What the sheet holds
- Header: nulls 4, 44, 464, 474, 484; due punti 434; punto fermo 494; principio di capitolo 404; parentesi 4?4 (middle
  sign unclear).
- An enciphering table: letters with one or two two-digit homophones (a 19 87, b 06 80, c 09 63, d 60, e 23 39, f 07 69,
  g 18 62, h 16, i 28 77, k 31, l 97, m 76, n 90, o 11 81, p 20 88, qu 03, r 27 96, s 10, t 82, x 73, y 91, z 86) and a
  row of 29 syllables and short words (al 21, che 01, chi 08, con 12, da 32, ... to 38).
- About 270 code words of four digits, 5010-5343, in rough alphabetical blocks (conjunctions and adverbs, then titles,
  places and persons, then a second alphabet), plus nine time words (Cadente ... Settimana, 541x-549x), the months
  (5580-5600) and the day numbers 1-31 (5510-5579).
- Along the foot, a deciphering strip that lists the two-digit groups in order with their values (01 che ... 99 u),
  continued in a small block at bottom right. u (67, 99) appears only in the strip. No two-digit group contains 4 or 5:
  4 is reserved for nulls and signs, and 5 opens a code word.

## Doubts
- **Binding fold.** The last digit of 25 numbers in the fourth code column (5173-5208) and of the nine time words lies
  in the fold of the volume. Where both readers saw the same trace and it fits the sheet's order, the number is
  `probable` (15 of them, e.g. Nunzio 5206, Occasione 5207); the others are `unread` and are not used in decoding.
- **Duplicates as written.** Qualche 5086 and Bisogno 5086 (Qualche stands where 5056 would fall in order, but 5056 is
  written against Tuttavia); the decoding rule takes the first entry in sheet order (Qualche). No letter read here uses
  5086.
- Dicembre is written 5900 (5600 expected). Agosto (5593) is written after Ottobre and marked with a cross, as is
  Settembre.
- The letters use a group 424 where a comma or bracket would stand. It is probably the header's "Parentesi 4?4",
  whose middle sign is unclear on the photograph (`key.tsv` keeps that row unread).
