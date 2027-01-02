# WORKLOG - catalogue 11852 (psrslip1907)

2027-01-01 claim: opened issue #6032 "Working on: catalogue 11852"; maintainers answered that the entry was free and marked it for obtim for 14 days.
2027-01-01 images: pulled the IIIF manifest of ARCH01038.743 (187 canvases). Catalogue "image 116" = items[115] (0-based); the slip with 38 groups, opening 9/1 19/4 34/2. Items[113], [114] = 11851 (headed 34/46, XIII); items[110]-[112] are 11850 (psrfinland1907); items[116], [117] = a two-digit homophone key and its "Дешифрант" (not this cipher).
2027-01-01 transcription: 38 fractions in six lines, typed from the full-size scan; punctuation : : and . kept; 36 different fractions, 9/1 and 29/2 repeated twice. No illegible group.
2027-01-01 siblings: read targets/psrofficers1907, psrnotebook1907, psrarmylist1907, psrfinland1907, srslips1907. Sum-of-halves page markers (11848: 99+67=166; 11847: 98+174=272; 11851 heading: 34+46=80). 11848 = Morozov, 2nd ed., p.166, line 1 = 4th printed text line. 11847 = Znanie, book XIII, line 1 = 7th printed line. 11850 (same hand) = keyword fraction cipher, ЕЛИЗАВЕТА, 28-letter alphabet.
2027-01-01 hypothesis: 9/1 = page 10, book cipher. Znanie XIII, Gorky "Мои интервью" p.10 typed from the scan (n20, 36 text lines); decoded at every line start (both orders, with and without the marker): no Russian. Negative.
2027-01-01 hypothesis: Morozov 1st ed. (archive.org otkrovenievgrozeibure67) p.10, 35 lines, typed from page n25: negative at every line start.
2027-01-01 hypothesis: Morozov 2nd ed. p.10. Found the 2nd-edition scan (archive.org ii-....-.-.-1-1907, jp2 leaf 0031). Verified against the 11848 key that on p.166 key line 1 = 4th printed text line (rebuilt the 2nd-ed p.166 text; psr_key agrees letter for letter). Typed 2nd-ed p.10 (36 lines); all line starts, both orders: negative. Numeric obstacle noted: p.10 gives 33 key lines from line 4, the slip needs 35.
2027-01-01 tests on 11847/11846 typed key pages (14 pages, both orders, offsets -1..+2): negative. Same for reversed lines, letters from line end, cyclic wrap.
2027-01-01 hypothesis: keyword cipher of 11850 applied to 11852 (row = keyword letter, offset = denominator): numerators reach 35, keyword of 11850 has 9 rows. Tested ЕЛИЗАВЕТА directly, numerator mod 9, sums/differences on alphabets of 33-37 letters, linear and cyclic: negative.
2027-01-01 annealing under a free-keyword (35 rows): best scores -2.3 like prose, no words. Control (real sentence, random keyword rows, same pattern) not recovered: design not identifiable at 38 groups. Not a reading.
2027-01-02 test_keys.py written and run on the three typed candidate pages; tests_output.txt saved.
2027-01-02 issued: posted transcription and negative results (PR with targets/psrslip1907).
