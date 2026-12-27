# The thirteen Kassel letters behind the key

Asked for on issue #3666, after the entry was published as `targets/spaen1808`: the transcriptions of the thirteen
Kassel letters with their decipherments, so that anyone can rebuild the key. This folder holds our transcriptions of
the thirteen coded letters of the Dutch legation at Kassel (1808-1809), our transcriptions of the ministry's
decipherments that we read the key from, and a table that says for every value what it rests on.

## Files

- `letters/CODE_DATE_numbers.txt`: our transcription of the numbers. The header gives the archive reference and our doubts.
- `letters/CODE_DATE_decipherment.txt`: our transcription of the ministry's decipherment.
- `key-provenance.tsv`: every value we used and what it rests on.
- `make_package.py`: the script that builds `key-provenance.tsv` from the files below and the letters
  (`python make_package.py`, run in this folder, writes it again byte for byte).
- `align/manual-values.tsv`: the values as we read them by hand from the decipherments, kept as we worked
  (where a number has more than one row, the last row stands).
- `reading/alphabet-values.tsv`: the values set or corrected with the help of the code book's alphabetical order,
  including the three one-digit slips, which the script leaves out of the key. The comments in these two files name
  working notes of ours that are not included here (`alphabet/NOTE.md`, `alphabet/SLIPS.md`, `fit3.py`).

| code | letter (Nationaal Archief 2.01.08) | groups | numbers, inv./scan | decipherment, inv./scan |
|---|---|---:|---|---|
| K21 | Dedem van de Gelder, 21 Jan 1808 ("No 5 Copie") | 281 | 273 / 165 r - 166 l | 273 / 166-167 |
| No7 | Kassel, No 7, 9 May 1808 | 235 | 273 / 258 r - 259 l | 273 / 259 r |
| M26 | Kassel, "particuliere", 26 May 1808 | 84 | 273 / 274 r | 273 / 275 r |
| O03 | Bangeman Huygens, supplement of 3 Oct 1808 | 145 | 273 / 424 r | 273 / 420 r |
| O04 | Bangeman Huygens, Exh 4 Oct 1808 | 181 | 273 / 413 r | 273 / 415 r |
| O22 | Bangeman Huygens, Exh 22 Oct 1808 | 250 | 273 / 436 r - 437 l | 273 / 437 r |
| O24 | Bangeman Huygens, 24 Oct 1808 | 117 | 273 / 446 r | 273 / 447 r |
| J12 | Bangeman Huygens, 12 Jan 1809 (No 83) | 198 | 274 / 22 r | 274 / 20-21 |
| A06 | Bangeman Huygens, 6 Apr 1809 | 91 | 274 / 116 r | 274 / 117 r |
| J10 | Bangeman Huygens, 10 Jul 1809 | 160 | 274 / 270 r | 274 / 269 |
| J24 | Bangeman Huygens, 24 Jul 1809 | 118 | 274 / 285 r | 274 / 286 r |
| A25 | Bangeman Huygens, 25 Aug 1809 (No 152) | 76 | 274 / 309 r | 274 / 310 |
| N03 | Bangeman Huygens, 3 Nov 1809 | 64 | 274 / 433 r | 274 / 431 |
| | **together** | **2,000** | | |

## What each value rests on

For each of the 613 numbers we used, `key-provenance.tsv` gives the value, one of six classes, the evidence, and how
often the number occurs in these thirteen letters. They are not every number in the letters: 79 groups have no value
at all (see "Numbers with no value" below).

- **D (509):** read from a decipherment of 1808-1809. The table names the letters and words.
- **Dc (40):** the letters are read from a decipherment, but the cut between two groups was set by the alphabetical
  order of the code book. That cut was checked at every place the number occurs.
- **Dg (29):** placed in a decipherment, but the placement is uncertain. Not counted as read.
- **O (22):** from the alphabetical order and the sense, not from any decipherment (the ledger's grade I). Every word
  that needs one is a hole in the count in #3666.
- **S (1):** 621 "laiss", from the sense only. The value of 621 that stands is "le" (below).
- **P (12):** stops, by the order. They carry no word.

In the thirteen letters themselves, every value rests on a decipherment except two. 621 occurs once, in K21, where
the decipherment has "lequel" and 621 stands for its "le" (scan checked). 422 (class P), a stop, also occurs once in
K21, at a sentence break in the decipherment ("besoins. Il a été"), where our first alignment had marked it "(stop?) /
Il" as uncertain. The 22 class-O values and the other 11 stops do not occur in these letters at all, only in the two
Van Spaen texts.

**621 is "le", not "laiss".** "Le" is the only value a decipherment gives for 621 (K21, "lequel"). It is in
`align/manual-values.tsv` and in `../key.tsv`. "Laiss" was our guess from the sense of the Van Spaen letter, where 621
444 could make "laissera" (`../words.tsv` counts that place as a hole). `reading/alphabet-values.tsv` records the
guess, and `make_package.py` lets that file's rows win, which is why `key-provenance.tsv` shows "laiss", class S. No
decipherment supports "laiss". (Added 26 Dec, after the review of the pull request.)

**Numbers with no value.** 79 of the 2,000 groups, 70 distinct numbers, have no value in `key-provenance.tsv`, nor in
`align/manual-values.tsv`, `reading/alphabet-values.tsv` or `../key.tsv`. By letter: K21 22, No7 21, O04 14, O22 12,
M26 3, J12 2, J24 2, O24 2, A25 1. Seven of the 79 are typed with "?". We read no value for them; where they stand,
the text is known from the decipherment, not from the key. (The review of the pull request found these figures; we
counted again on 26 Dec and got the same.)

## The three slips in the letter of 12 January 1808, restated

The "about 1 in 2,400" in #3666 holds only if the three words are right. The third, ecclésiastiques, also rests on a
value taken from the order, not from a decipherment: 1064 = sti, placed between sont (1061) and sus (1067). The slips
are our inference, and the three words are holes in the count.

## Known doubts in these files

- **25 numbers are marked ? (doubtful).** The file's header gives the other reading. In A25, "74?" is a number written
  over: 744 or 747.
- **O04's count, now settled: no groups are missing.** Its header first said 186 numbers, while the file holds 181. On
  25 Dec we re-counted scan 273/413 r row by row: 20 rows and 181 numbers, every row as in the file, and blank paper
  below the last row. The 186 was a slip in the header, now corrected. Read against the decipherment, the 181 numbers
  follow it from its first word to its last, 1106 971 361 1120 845 = réf-roi-dis-se-ment, and leave no stretch of it
  without numbers. That cannot be checked from the key alone: 14 of the 181 have no value in these files (215, 344,
  1221 twice, 648, 601, 915, 1054?, 586, 1182, 89, 433, 259, 897). At those places the text comes from the
  decipherment; 1221, for example, stands both times where it has "trop". (Corrected 26 Dec: this point first said
  "decoded with the key, the 181 numbers run through the whole decipherment in order with no words missing", which
  these files do not support. The check itself was not recorded.)
- **O04, one doubtful group the decipherment points to.** The last group of line 6 is typed "1032?" (1032 or 1092).
  The scan does not settle it, but the decipherment has "réproches" there, and 1174 1092 375 gives ré-proch-es at
  line 14. So 1092 is the likelier reading. The file keeps the "?" because the choice rests on the sense, not the scan.
- **J12:** the header says 197 numbers; the file holds 198.
- **Our alignment notes' counts do not always match.** In these places the count in the table's evidence column
  ("x4" and so on) differs from the transcriptions. We did not redo the alignment to settle them. The transcriptions
  are what we typed from the scans; the counts below are of sure readings.
  - 217 (de): the note says O22 x4; the transcription has it 3 times
  - 269 (ce): the note says K21 x2; the transcription has it 3 times
  - 285 (dans): the note says K21 x2; the transcription has it 3 times
  - 289 (dés / des): the note says No7 x4; the transcription has it 5 times
  - 325 (ant): the note says K21 x2; the transcription has it once, and once more as a doubtful "325?"
  - 516 (été): the note says O22 x5; the transcription has it 4 times
  - 831 (l'): the note says O22 x4; the transcription has it 3 times
  - 833 (le): the note says K21 x3; the transcription has it 4 times
  - 876 (pour): the note says O22 x3; the transcription has it 2 times
  - 974 (s): the note says K21 x8; the transcription has it 7 times
  - 974 (s): the note says O22 x5; the transcription has it 4 times
- **No person has checked these transcriptions.** A few places were re-read on the scans:
  - two groups of No7, first typed 438, are 488;
  - O04 line 5, first typed 805, is 885;
  - O04's number of groups per row, all 20 rows (25 Dec).

## Images and conditions of use

We worked from the Nationaal Archief's public scans of 2.01.08 inv. 273 and 274 (and inv. 281 for the Van Spaen
texts), viewed in a web browser in the archive's online viewer. No reproduction was ordered, and no conditions of use
were accepted by anyone. No image is in this folder; the inventory and scan numbers above find each page.

## Who made it, licence and credit

The transcriptions (23-24 Dec 2026) and this package (25 Dec 2026) were made by Claude Code (Anthropic, model Claude
Opus 5.5) for Team CIARA. No human has checked any part of them.

The transcriptions, the tables and the script in this folder may be used under CC BY 4.0. Credit: Team CIARA.
