# psrslip1907: six-line slip in fraction cipher, Socialist Revolutionary Party, c. 1907

Status: attempted, open (transcription done; key not found; text not read).
Method: not solved. What was learned is recorded below.
Catalogue: 11852.

## What the document is

A single slip, six lines of fractions, with two colons and one stop: a short note or address from the clandestine papers of the Socialist Revolutionary Party. IISG Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743). The catalogue's "image 116" is the fourth canvas from the end of the group I looked at (0-based IIIF manifest `items[115]`, image DCA0CFE0-21A5-49BE-BC03-98E245041775); the slip that opens 9/1 19/4 34/2. Not dated; c. 1907 by the dated papers of the folder.

The same hand writes catalogue 11850 (target [psrfinland1907](../psrfinland1907/NOTES.md), images 111-113, 15/XII 07) and 11851 (images 114-115, the long sheet headed "34/46" and "XIII" with a second, faint fraction copy in its margin). So images 114-116 are one series, and the writer of 11850 used a keyword fraction cipher, not a book cipher.

## The transcription

`transcription.txt`: 38 groups, 36 different fractions. Only two fractions repeat: 9/1 (groups 1 and 29) and 29/2 (groups 10 and 17). No illegible figure; 25/18 is read with slight hesitation (18, not 78).
Group 36 is 16/5 here; the vetting note of catalogue 11852 (21 Dec 2026) has 16/3 at this place. Not settled: the maintainers could not open the scan
(certificate error on the image host, 2 Jan 2027).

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
   - Also tested: reversed line order, letters counted from the end of the line, cyclic wrap of line numbers, and the typed key pages of 11846/11847 (Znanie pages 8, 9, 18, 19, 24, 25, 39, 43, 94, 140, 166, 186, 272, 318, both the contributor's and João Costa's) against the slip at offsets -1...+2: negative.
2. **The keyword fraction cipher of 11850** (keyword ЕЛИЗАВЕТА, 28-letter alphabet, numerator = letter of the keyword, denominator = count forward from it): row count 9, but our numerators reach 35. Direct tests with this keyword, with the numerator taken mod 9, and with the two numbers as alphabet offsets (sum/difference, alphabets of 33-37 letters, linear and cyclic) are negative.
3. **Free-keyword test**: treating each numerator (2-35) as a row of an unknown keyword and annealing 24 row letters against a Russian trigram model of the psr readings gives texts that score like prose (-2.3) but no words. A control (a real 37-letter sentence enciphered with random keyword letters in this design) is **not** recovered by the same solver (it gives another text of the same score), so the design is not identifiable at 38 groups. The annealing result is therefore not a reading.

## A numeric obstacle

Under the numbering used for 11847, key line 1 is the 7th printed line: a 36-line page gives 30 key lines, but the slip has numerators 31, 32, 33, 34, 35 (five groups). Under the numbering of 11848 (2nd-ed Morozov page 166: key line 1 is the 4th printed line) page 10 gives 33 lines: 34/2 and 35/6 still overflow. So either the page is not 10 of these books, or this writer numbered lines from earlier in the page (both extremes were tested), or the key text is another one.

## Open, and why

- The whole reading: blocker **no-key-material**. Neither of the two books used in the same folder reads the slip; the key of the same-hand 11850 does not fit; the slip is too short for a ciphertext-only attack under the keyword design.
- Next candidates: (a) the faint second ciphertext on 11851 and the longer 11851 text may allow recovering that sheet's key and settling whether 11851/11852 share the 11850 keyword family; (b) more pages of Znanie and Morozov with the *printed* line breaks (only p.10 was read for the sum 10); (c) a page with 41+ printed lines would be needed for a Znanie-type key with 35 rows.

## Files

- `transcription.txt` - the 38 groups.
- `znanie_p10.txt`, `morozov_2ed_p10.txt`, `morozov_1ed_p10.txt` - candidate key pages typed from the scans.
- `test_keys.py`, `tests_output.txt` - look-up of the slip on those pages, every line start, both orders (the output file came with damaged Cyrillic; made again in UTF-8 by the maintainers on 2 Jan 2027).
  It covers only the three pages above. The tests on the 14 pages of 11846/11847, the keyword tests and the annealing have no script here.

## Credit

obtim (GitHub handle), with OpenCode (DeepSeek V4.1 Flash), 1-2 January 2027, CC BY 4.0. Claim: issue #6032. The scans are linked, not copied.
