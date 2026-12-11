# A3 — Pieter van Bleiswijk to the Dutch legation at Constantinople, The Hague, 8 March 1774 (NA 1.02.20 inv. 690) (working notes)

**We could not get further; we share everything so anyone can finish it. Not read by the 95 % rule.**

Transcriptions, keys and readings were made by AI agents (Claude) run by Brice Dudout; no person has checked them.

## Source
- Nationaal Archief, Legatie in Turkije, NL-HaNA 1.02.20 inv. 690. The volume is a register of minutes in clear, January 1768 - August 1774.
- Target: a loose sheet inserted in the register (our scans 0110 recto and 0111 verso): original letter of Grand Pensionary P. van Bleiswijk, "Hage den 8e Maart 1774", "ontf. Pera 8 april 1774", note at the foot "aan den heer de Weiler".
- No image is included. Our images were about 1,000 px wide for a double page: digits and marks are at the limit of legibility.

## What is in cipher
- 15 lines, **200 groups** (120 + 80) of 1 to 3 digits, all <= 999, separated by dots.
- Each group carries a superscript mark: + ° " ~ < or none. Seven groups have a short stroke "—" at the right. Some runs of groups are under a continuous stroke with no gloss (probably nulls).
- **A contemporary decipherment in Dutch is written above the lines** (existing), but along the line, not word under group: it slips by one or two groups.
- Subject: the offer the Porte wished to make to England and the Republic (mediation); concert with England and with the English minister Murray.
- The rest of inv. 690 has no cipher. Margin notes "Cyffer" / "in Cyffer" mark minutes whose dispatch went out in cipher; the register keeps their clear text.

## The question and what we did
The letter is readable from the gloss. What is unknown is **the code**. Our question: which code book is it?
1. We transcribed the 200 groups with the gloss word we attached to each (`C690-v0110.txt`, `C690-v0111.txt`) and the running clear text (`LECTURE-COURANTE.md`).
2. Pre-registration (`PREREG-690.md`), hash time-stamped (RFC 3161, DigiCert) on 8 Dec 2026 11:24:49 GMT; transcription frozen and time-stamped 11:32:01 GMT, before the test.
3. One test against the code book of envoy De Weiler, 1775 (inv. 686, which we transcribed in full: 5,603 cells).

## The test and its result
- 26 (group, gloss) pairs held as legible; 21 comparable (cell not empty in inv. 686).
- **0 of 21 identical** to the 686 book. Control (table shifted by 1 to 50 codes): q99 = 0.00, max = 0.00. Rank correlation code/word: -0.03 (n = 26).
- Verdict by the fixed bar: **another code** (not the 1775 De Weiler book).
- Independent structural argument: the 686 book has no chevron (<) between 109 and 499; the letter has many (399<, 476<, 151<, 393<, 385<, 371<, 389<, 316<, 306<, 390<…).
- Weakness: at least two of the 26 pairs were attached to the wrong group ("welke" is 763~, not 473~; "alhier" is 119°, not 560). So "0 of 21" overstates the proof; the verdict rests on the two checks without alignment (chevrons; line-by-line decode below).

## Strong lead, found after the test (not pre-registered)
**The code is probably the book of envoy Dedel, 1764 (inv. 628)**, the "previous" cipher that the 1775 instructions refer to.
- Check without alignment: decode each clearly read group with a table; success if the word is in the clear of the same line.

| table | groups found in table | exact word in the line | piece of word | control (shift 1-50) |
|---|---|---|---|---|
| inv. 686, De Weiler 1775 (whole) | 166 | 2 | 5 | exact: mean 1.9, best 6 (chance level) |
| inv. 628, Dedel 1764 (only 509 entries of about 5,400 transcribed) | 14 | **6** | **3** | exact: mean 0.08, best 1 |

- Matches with inv. 628: 923< = januarij; 763~ = welke; 119° = alhier; 13° = en; 294° = antwoord; 193° = al; 235° = bew (bewuste); 141° = at and 269° = aar (delicaat, aart). Also, outside the count: 35° = ac and 216° = atie (acceptatie), 30° = aan Zijn Ed:, 948+ = ontrent.
- The form fits too: six series 1-999 with marks ° < + (none) ~ ", a stroke ("Schrap") for plural or past participle (681— under "geschreven", 962— under "opzigten"), empty cells used as nulls.

## Share
- About 26 of 200 groups have a code-word pair we trust (13 %), and several of those are misattached.
- Only 14 groups fall in the part of the Dedel book we transcribed; 6 give an exact word of the line, 3 a piece of a word.
- No unglossed cipher passage exists in inv. 690. Nothing new to "read" in the letter itself; the gain would be the code, which would then open the other cipher dispatches of this legation, 1765-1775.

## What we did not try / what could unlock it
- **Transcribe the whole Dedel 1764 book** (inv. 628, scans 0003 right to 0010 left, about 5,400 cells; 509 entries done, almost all in the ° series). Then decode scans 0110-0111 without looking at the gloss, with a shift and a permutation control. The book is one register used both to encode (alphabet along the line) and to decode (numbers down the column): see `inv628-dedel-1764/IDENTIFICATION.md`.
- Get high-resolution images of inv. 690 scans 0110 and 0111 (and 0097, a loose note of 2 April 1774 that may say "Cyffer").
- Then correct the group-to-gloss attachments (the frozen transcription keeps them as they were).
- The minutes marked "Cyffer" in inv. 690 give the clear of dispatches that went out in cipher: known plaintext for the legation's cipher letters, if those are found (e.g. in the States General or Grand Pensionary series).
- Prior work not checked: we do not know if this letter or register has been studied.

## Files
French text; codes and Dutch words as in the original.

| File | What it is |
|---|---|
| `BILAN.md` | Full report (French): what the sheet is, the test, declared weaknesses, the post-hoc exploration, next steps. Its file list names scripts and hash files that are not copied here. |
| `PAGES-CHIFFREES.tsv` | Scan-by-scan inventory of inv. 690 (only 0110-0111 carry cipher). |
| `C690-v0110.txt`, `C690-v0111.txt` | The 200 groups, one per line: code + mark, then the gloss word we attached ("?" = doubtful, "-" = under a stroke, no gloss). |
| `LECTURE-COURANTE.md` | The running clear text of the contemporary decipherment, as we read it. |
| `PREREG-690.md` | Pre-registration of the test against inv. 686. |
| `RESULTAT-690.txt` | Output of the single run, with the pair-by-pair detail. |
| `EXPLORATION-POSTHOC.txt` | Output of the post-hoc line-by-line check against inv. 686 and inv. 628. |
| `inv628-dedel-1764/ENTREES.tsv` | The 509 entries of the Dedel 1764 book transcribed so far (scan, page, column, word, number, mark, doubt). |
| `inv628-dedel-1764/IDENTIFICATION.md` | Description of the Dedel 1764 book: cover, page plan, diplomatic transcription of its instructions ("Berigt") with a French summary, layout of the table. |

Left out: the full transcription of the De Weiler 1775 book (inv. 686, 5,603 cells; it is not this letter's code; ask if you want it), scripts, hash and time-stamp files.
