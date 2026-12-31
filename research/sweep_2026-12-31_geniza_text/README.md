# Geniza letters and Firkovich books by machine transcription sweep (31 Dec 2026)

Run by Claude Code for Daniel Bourdeau. Aim: ciphers inside Geniza **letters**, which the 26 Nov image screen
(`sweep_2026-11-26_geniza_image_screen`) left out, and short ciphers no cataloguer noted. New route: the full machine transcription of the
National Library of Israel's Geniza images (MiDRASH, Zenodo 10.5281/zenodo.17734473, CC BY 4.0): 205,733 records, 840,528 pages with text,
27.8 million lines. It also covers many Firkovich books in St Petersburg.

**Result: atbash in 8 manuscripts that nothing in this repository knew. Four are rows in `candidates.json`. All were read from the machine text
only; no image has been seen, because the Library's site and image server refuse automated access. No unknown cipher was found.**

## Finds (`results/atbash_lines.tsv`)

| NLI system no. | What | State |
|---|---|---|
| 990000854790205171, images 47-48 | End of Shelomo ha-Nasi on forbidden marriages, Cairo, Muharram 647 AH if the year words are read rightly. Atbash colophon of Yosef b. ha-Nasi Shelomo, and a title line in atbash repeated in clear below | row |
| 990051205960205171 | Colophon, Friday in Av, 1455 Seleucid (1144), signed «Halfon b. Yosef» in atbash | row |
| 990001525320205171, image 50 | Three atbash lines, first «Shemuel b. Shelomo» | row, two lines unclear |
| 990001603480205171, image 5 | «the young Avraham ...», Cairo | row, second line torn |
| 990001504550205171 = 990053840340205171 | **Genesis with an atbash line under every line**: the same book photographed twice, about 30 pages, about 19,900 atbash letters | not a lead: the plain text stands above. Checked line by line (`genesis_check.py`): no line carries anything but the verse, apart from badly transcribed ones |
| 990001535580205171, image 247 | «Avraham the physician», Kislev, Seleucid year; atbash with the name in clear beside it | glossed |
| 990001563080205171, image 4 | Closing blessing «... and peace upon Israel» in atbash | formula |
| 990051210620205171 | The thirteen attributes in atbash inside a kabbalistic text | known devotional use |
| 990000571860205171, image 5 | Nissi b. Aharon b. Bakhtawayh, 1016 | already read by Moshe Yagur (PGP 38543, 38549); the scan found it unprompted, so it is the control |

## Method (`scripts/`)

- `hebcipher.py`: the 10,892 human transcriptions of the Princeton Geniza Project (10.7 million letters), every window of four words, 15 systems (atbash, albam,
  atbah, aiq bekar both ways, ahas-beta both ways, six alphabet shifts, reversed words, atbash reversed). Control: about 96% of planted ciphers found. Finds: only
  the 1016 colophon and one letter (PGP 714) whose edition file has lines stored backwards.
- `fastscan.cpp`, `rank.py`: the same systems on the machine text. Control on 12-26 letters: 92% found with clean text, 51% with one letter in ten wrong, 24% with two in ten.
  So a short signature in a badly read hand can still be missed. The six shift systems give the chance level (120-500 hits each); only atbash stands above it.
- Three more alphabets (neighbour pairs, az-bu, ar-bak) from the key table in Paris, BnF, Hébreu 1456 f. 136r were added later and run on both text sets: control 92-93%, finds at chance level.
- `names.py`: names and colophon words in every system, two to a line. This found three of the signatures.
- `mono.py`: every run of at least two badly fitting lines with 80 or more letters (122,363 blocks), attacked as a simple substitution with an unknown key.
  Control: at 200 letters 73% solved clean and 38% with one letter in ten wrong; at 80 letters 32% and 8%. 8,361 blocks passed a loose score; the 40 best were read: verb tables, alphabets, Aramaic, German in Hebrew letters. Nothing.
- `mnemonic.py`: the 27-letter key sentence of CUL Or.1080 J277, both directions. Nothing above chance.
- `restricted.py`: lines using only the first nine letters, as in the dotted number cipher T-S AS 205.186. No page of text.
- `fastscan` in `pages` mode: 1,020 pages that read well apart from one bad block; about 200 of these blocks were looked at in transcription (library stamps, number tables, divine names, Ladino, German). Nothing that looks like cipher.

## What this does not settle

- **Signs.** A cipher in invented signs is turned into random Hebrew letters by the transcription. The known sign ciphers could not be found in the file (it gives no shelfmarks), so
  there is no control for that case. The page test is only a rough substitute for looking.
- T-S 13J18.19 (Coptic numerals in a letter of 1139) was located by its text; the page test does **not** flag it. Short number passages are missed.


## Letters looked at (`results/letter_screen.md`)

471 letters with no transcription, chosen from the Princeton descriptions by word (India trade, Coptic numerals, secrecy, Ibn Ezra and the like; `scripts/letters.py`), were
fetched from Cambridge. 458 letters (953 images at 760 px, at most two sides each) were viewed. **One is in cipher, T-S NS 70.1, and it is the known one** (solved by Gideon Bohak in
2025, publication forthcoming); the viewer found it unprompted. 32 other flags were enlarged and turned: all ordinary Arabic, Hebrew, Coptic or numerals.

## What is left

1. **Images of the four rows**, by a person at the Library's site (Ktiv): 990000854790205171 images 47-48; 990051205960205171, the page of the colophon; 990001525320205171 image 50;
   990001603480205171 image 5. They settle the names, the dates and the shelfmarks, and may show that a cataloguer has already read them.
2. Letters outside the word list, and outside Cambridge, by eye. The machine text covers them for letter ciphers, not for signs.
3. 13 selected letters with no image (listed in `results/letter_screen.md`).
