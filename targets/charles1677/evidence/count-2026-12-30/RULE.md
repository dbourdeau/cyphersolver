# Rule of the count of 30 Dec 2026

English version of a rule written in French and hashed before the count
(SHA-256 f4f977ff85ebb19265f1b227c45084a5a3d700e295b1f96ab685b225464812a5, 30 Dec 2026, 11:37 UTC, no outside timestamp).
The 87 of 93, its six holes and the image of the sheet were known when it was written.

- **Total:** every cipher word of the reading (P1 to P8), and P8a as one word. The ampersand of P7 is clear and stays out.
- **Sheet:** only its transcription from the image counts (`scripts/slip.txt`, with *speciali*). `scripts/slip_full.txt` is no evidence.
- **Key alone:** the values of `key.tsv`, joined, spell the word letter for letter (u = v, i = j). A second figure asks that
  every group of the word has a value seen at least twice.
- **Strict:** the count of the profile, 87 of 93, taken as it is.
- **With the sheet:** a word is read when the sheet has that word at that place, between the same neighbours. Abbreviations
  and spellings of the same word are accepted. Another word at the same place does not count. A word the sheet lacks follows
  the strict count.
- **Bar:** 95 %, so 89 of 93. One count; no word regained afterwards.

Run from this folder: `python3 -B count_with_sheet.py ../.. > words.tsv`
