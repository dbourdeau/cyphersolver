# psrslip1907: six-line slip in fraction cipher, Socialist Revolutionary Party, c. 1907

Status: attempted, open (transcription done; key not found; text not read).
Method: not solved. What was learned is recorded below.
Catalogue: 11852.

## What the document is

A single slip, six lines of fractions, with two colons and one stop: a short note or address from the clandestine papers of the Socialist Revolutionary Party. IISG Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743). The catalogue's "image 116" is image 116 of 187 in the IIIF manifest (canvas 116, 0-based `items[115]`), IIIF image `8708944B-7137-4DA2-8932-B0D3ED1B44BB`; the image `DCA0CFE0-21A5-49BE-BC03-98E245041775` is image 117, the next canvas. The slip opens 9/1 19/4 34/2. Not dated; c. 1907 by the dated papers of the folder.

The same hand writes catalogue 11850 (target [psrfinland1907](../psrfinland1907/NOTES.md), images 111-113, 15/XII 07) and 11851 (images 114-115, the long sheet headed "34/46" and "XIII" with a second, faint fraction copy in its margin). So images 114-116 are one series, and the writer of 11850 used a keyword fraction cipher, not a book cipher.

## The transcription

`transcription.txt`: 38 groups, 36 different fractions. Only two fractions repeat: 9/1 (groups 1 and 29) and 29/2 (groups 10 and 17). No illegible figure; 25/18 is read with slight hesitation (18, not 78).
All 38 groups were read again from enlarged views of the scan on 2 January 2027; no figure changed.
Group 36 is **16/5**. The vetting note of catalogue 11852 (21 Dec 2026) has 16/3 at this place; on the scan the denominator has the flat top stroke of 5 (as 13/5, 30/5 and 23/5 on this slip), not the two rounded bowls of 3 (as 33/3, 17/3 and 10/3). 16/5 is kept.

```
9/1 19/4 34/2 32/1 33/6 25/18 23/9
20/1 23/2 29/2 :
35/6 33/3 23/5 29/5 . 25/6 29/3 29/2 21/13 :
30/5 17/3 29/4 2/7 12/1 22/4 19/8 20/7
10/3 12/3 9/1 21/2 15/1 22/1 24/1
24/9 21/4 16/5 13/5 26/2
```

Numerators run 2-35, denominators 1-18 (mean 4.4, as in 11848).

## The system: what was tried

1. **First fraction as page marker (sum), then book cipher line/letter**, as in 11847 (Znanie, book XIII: 98/174 = 272) and 11848 (Morozov: 99/67 = 166) and in 11851 (heading 34/46 = 80): 9 + 1 = 10, so page 10.
   - *Znanie, book XIII (1906), Gorky, "Мои интервью", printed page 10* (typed from the scan, `znanie_p10.txt`, 36 lines): every start of line numbering k = 1...36, line/letter and letter/line, with and without the marker: no Russian text (`tests_output.txt`).
   - *N. A. Morozov, "Откровеніе въ грозѣ и бурѣ", 2nd edition, page 10* (the edition of the 11848 key; archive.org item ii-....-.-.-1-1907, 2nd-ed jp2 leaf 0031, typed from the scan, `morozov_2ed_p10.txt`, 36 lines): every line start, both orders: negative.
   - *The same book, 1st edition, page 10* (`morozov_1ed_p10.txt`, 35 lines): negative.
   - Also tested: reversed line order, letters counted from the end of the line, cyclic wrap of line numbers, and the typed key pages of 11846/11847 (Znanie pages 8, 9, 18, 19, 24, 25, 39, 43, 94, 140, 166, 186, 272, 318, both the contributor's and João Costa's) against the slip at offsets -1...+2: negative (`legacy/sweep_keys.py`, `legacy/sweep_output.txt`).
2. **The keyword fraction cipher of 11850** (keyword ЕЛИЗАВЕТА, 28-letter alphabet, numerator = letter of the keyword, denominator = count forward from it): row count 9, but our numerators reach 35. Direct tests with this keyword, with the numerator taken mod 9, and with the two numbers as alphabet offsets (sum/difference, alphabets of 33-37 letters, linear and cyclic) are negative (`legacy/try_keyword_eliz.py`, `legacy/try_mod9.py`, `legacy/try_sum.py`, `legacy/keyword_output.txt`).
3. **Free-keyword test**: treating each numerator (2-35) as a row of an unknown keyword and annealing 24 row letters against a Russian trigram model of the psr readings gives texts that score like prose (-2.3) but no words. A control (a real 37-letter sentence enciphered with random keyword letters in this design) is **not** recovered by the same solver (it gives another text of the same score), so the design is not identifiable at 38 groups. The annealing result is therefore not a reading (`legacy/anneal.py`, `legacy/anneal_control.py`, `legacy/anneal_output.txt`, `legacy/anneal_control_output.txt`).
4. **Page-giver rule of 11847 on every split of line 1 (2 Jan 2027).** In the notebook 11847 the first row of a page is a filler of opening groups and the last group of that row gives the page: its two halves add up to the page (98/174 = 272, 162/110 = 272, 100/172 = 272), and the text begins with the next group (decoded: "радомъ масленикову", "хорнскій", "сл. Владивосток"). Line 1 of this slip has seven groups, each of which can sum to a page, so each possible end of the filler was tried:

   | filler ends at | group | page | key text | text of slip | result |
   |---|---|---|---|---|---|
   | 1 | 9/1 | 10 (Gorky, "Мои интервью") | `znanie_p10_v3.txt` | 37 groups | no reading |
   | 2 | 19/4 | 23 (Gorky, "Прекрасная Франция", end) | `znanie_p23.txt` | 36 groups | no reading |
   | 3 | 34/2 | 36 (Gorky, "Одинъ изъ королей республики") | `znanie_p36.txt` | 35 groups | no reading |
   | 4 | 32/1 | 33 (the same) | `znanie_p33.txt` | 34 groups | no reading |
   | 5 | 33/6 | 39 (the same) | `znanie_p39.txt` | 33 groups | no reading |
   | 6 | 25/18 | 43 (the same) | `znanie_p43.txt` | 32 groups | no reading |
   | 7 | 23/9 | 32 (the same; the reading of the rule in 11847) | `znanie_p32.txt` | 31 groups | no reading |

   For each page: every start of line numbering 1..len(page), line/letter and letter/line, direct and reversed line order, letters counted from the end of the line (`test_candidates.py`, `candidates_output.txt`). Two further pages were tried on the same principle: page 21 after 20/1 (first group of line 2, sum 21) and page 216, the sum of all seven groups of line 1 (10+23+36+33+39+43+32) — negative too.
5. **The heading of 11851, "34/46, XIII".** By the same rule 34 + 46 = 80, so page 80 of Znanie XIII. Tested with the corrected page 80 (`znanie_p80_v2.txt`) against the 63 groups of 11851: no reading. The printed page 46 of the book is blank; the Whitman section's page 4 is printed page 49 (leaf 59), and pages 34 and 49 were tested as alternatives: negative. "XIII" is book XIII, confirmed by the footer of printed page 49 ("Сборникъ. Книга XIII").

## Corrections to the typed pages (2 Jan 2027)

The pages were re-read against a clean scan without OCR (user's copy: «Сборник товарищества „Знание“ за 1903-1913 гг. Кн. 13», files `page_NNNN.jpg`; the numbering of the files is not constant — file 14 = p. 10, 36 = 32, 37 = 33, 40 = 36, 43 = 39, 47 = 43, 81 = 80 — pages identified by their running heads).

- p. 10: the hard sign in "самъ" (line 13) was missing and all later letters of the line were shifted; corrected in `znanie_p10_v3.txt` (the first copy `znanie_p10.txt` stands and is the one used by `test_keys.py`).
- p. 80: a stray "и" after "мен" (line 4) and a missing final "въ" (line 20); corrected in `znanie_p80_v2.txt`.
- p. 36: line 2 "заблестѣли" (was "заблистѣли").
- p. 39: lines 31-32 "него—анархизмъ" and "ми безумія" (were "его" and "и"; the left edge is cut on the archive.org scan).
- p. 21, 23, 32, 33, 43, 216 were typed from the archive.org scans and p. 21, 23, 32, 33, 43 checked against the clean scan; p. 216 is only in the archive.org scan (the clean scan ends at p. 212).

The Google OCR of archive.org (`sborniktovarish08znagoog_djvu.txt`) is the same OCR as before and was not used as a check of the typed lines.

## Open, and why

- The whole reading: blocker **no-key-material**. None of the pages named by the sums of line 1 reads the slip; the key of the same-hand 11850 does not fit; the slip is too short for a ciphertext-only attack under the keyword design.
- Next candidates: (a) the key leaves of the folder itself (images 2-5, 117-118, 128, 140-142) are not read yet; on 2 Jan 2027 the IISG image server answered with errors, so this was not tried; (b) the faint second ciphertext on 11851 may allow recovering that sheet's key; (c) other pages of Znanie and Morozov with the printed line breaks.

## Files

- `transcription.txt` - the 38 groups.
- `znanie_p10.txt`, `morozov_2ed_p10.txt`, `morozov_1ed_p10.txt` - first key pages typed from the scans (p. 10).
- `test_keys.py`, `tests_output.txt` - look-up of the slip on those three pages, every line start, both orders (the output file came with damaged Cyrillic; made again in UTF-8 by the maintainers on 2 Jan 2027).
- `znanie_p10_v3.txt`, `znanie_p80_v2.txt`, `znanie_p21.txt`, `znanie_p23.txt`, `znanie_p32.txt`, `znanie_p33.txt`, `znanie_p36.txt`, `znanie_p39.txt`, `znanie_p43.txt`, `znanie_p216.txt` - corrected and new pages typed for the tests above.
- `test_candidates.py`, `candidates_output.txt` - the seven page splits of line 1 and the trial pages 21 and 216, every line start and order.
- `legacy/` - scripts and outputs of the tests beyond `test_keys.py`: `sweep_keys.py` (notebook key pages), `try_keyword_eliz.py`, `try_mod9.py`, `try_sum.py` (keyword cipher of 11850), `anneal.py`, `anneal_control.py` (free-keyword annealing and its control); see `legacy/README.md`.

## Credit

obtim (GitHub handle), with OpenCode (DeepSeek V4.1 Flash), 1-2 January 2027, CC BY 4.0. Claim: issue #6032. The scans are linked, not copied.
