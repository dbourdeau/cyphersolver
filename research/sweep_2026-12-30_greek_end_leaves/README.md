# Greek end leaves sweep: Vatican and Paris (30 Dec 2026)

Lane: the first and last written pages of early Greek books, looking for notes in cipher that no catalogue mentions. Third Vatican part (Vat. gr. 1810-1959), then the 10th-century BnF books not seen in
`research/sweep_2026-12-27_bnf_greek_early`. Asked for by Daniel Bourdeau; done with Claude. **No cipher found so far.**

| Part | Books planned | Books seen | Sheets | Result |
|---|---|---|---|---|
| BnF Coislin and Supplément grec, 10th c. | 30 | 30 | 74 | none |
| Vatican, Vat. gr. 1810-1959 | 138 | 55 seen, up to Vat. gr. 1877; download continuing | 55 viewed | none; unfinished |

`books_seen.tsv` lists the books. Vat. gr. 1842 has no manifest.

## Route

- **BnF**: `openapi.bnf.fr` IIIF, 3 s apart, images about 900 px wide. Dates from the BnF catalogue notices.
- **Vatican**: `digi.vatlib.it`, one request every 10 s as its robots.txt asks (`scripts/ends_q.py`, first four and last five written pages).
- The sheets were looked at by AI agents and by the main session, doubtful places enlarged. Nothing came back 403 or 429.

## Looked at and left out

- **BnF.** Coislin 319 f. 170r (misspelt Greek, "ἄξιος εἶ ..."); Coislin 387 front leaf (reversed letters, probably an offset); Coislin 25 board (large letters, not read, likely a pen trial); Coislin 310 ff. 1r-v
  (Italian moon and zodiac text in Greek letters); Suppl. gr. 920 f. 1r (a number riddle on letter values); Coislin 303 f. 364r (a line of Arabic).
- **Vatican.** Vat. gr. 1820 f. IIr and 1815 f. 298v (Romance dialect, 1820 in Greek letters); 1830 f. 90r (one upside-down line, pen trial, not read); 1838 ff. 275v-276r (abbreviated notes, pen trials, one line not read);
  1841 f. 146r-v (grain accounts; the seven sacraments); 1840 f. 90r-v (flourishes); 1845 ff. 2v, 197v (abbreviated notes); 1847 (neumes); 1849 f. 67v, 1852 f. 1v, 1855 f. 101v, 1856 f. 102r, 1858 f. 1r (ordinary Greek, abbreviated); 1854 f. 2r (one line of spaced letters,
  a pen trial, not read); 1858 ff. 243v-245v (weights and measures);
  1863 ff. 126v-127r (abbreviated Greek notes); 1864 view 339 (psalm numbers); 1866 views 209-210 (pen trials); 1870 ff. 191v-193r (numbered oracle answers in plain Greek) and f. 193v (torn last leaf, upside down: worn
  ordinary Greek letters and scribbles, mostly not legible); 1876 f. 8r foot and f. 98v (short note; one word, not read).

## Too poor to judge

- BnF, by view: Coislin 370 (282, 286-287), 371 (2, 3, 6), 345 (14, 557), 27 (2-6, 253-258), 276 (2-3, 301-302), 303 (381-382), 319 (3-5), 44 (3), 252 (3), 8 (3-4), 57 (243); Suppl. gr. 79 (bleached), 1257 (175).
- Vatican: Vat. gr. 1826 (view 486), 1835 (2-3, and 211: about nine faint lines under the end of the text), 1827 and 1832 f. 1r, 1836 f. 145, 1837 (270), 1838 f. 276v, 1844 (2, 173), 1847 f. 72v top, 1849 f. 69v, 1850 (all),
  1853 f. 1r, 1854 f. 2, 1855 f. 100v, 1861 f. 187v, 1863 f. Ir, 1864 (view 341), 1867 (2, 3, 169-171, microfilm), 1870 f. 193v, 1877 (3, 290). Vat. gr. 1876 was seen two pages to a cell: small notes could be missed.
- Faint notes cannot be ruled out on images of this size: "none" means none seen.

## What is left

The rest of the Vatican block (`books_seen.tsv` shows how far it went). Inner leaves were not looked at.
