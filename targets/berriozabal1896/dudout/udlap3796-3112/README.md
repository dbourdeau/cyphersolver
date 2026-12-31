# The 1896 key on a telegram of 1910 with a known clear text (UDLAP folio 3796)

Porfirio Díaz to General Lauro Villar, Nuevo Laredo, 4 October 1910. Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones
Especiales, *Archivo Porfirio Díaz, Telegramas 1910*, folio 3796
([record](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=3796&period=1910-10)). No image is copied here.

**The message was already known.** The UDLAP record prints the whole text, and a clerk of 1910 wrote a pencil letter under every group. This folder
adds no reading of the message. It uses the pair to test the key of [berriozabal1896](../../NOTES.md) (Tarruck Wheeler, issue #3564) and to add values to it.

> Recibí su carta del primero. **No sé el resultado que pudiera darme gestión, pero** de todos modos **mándeme la candidatura** á que se refiere.

Bold = in cipher: 61 groups, 12 of the 24 words. Text of the UDLAP record, with *á* as on the sheet.

## Result

The criterion was hashed before the images were opened (`PROTOCOL.md`, in French; `hashes.txt`). The key is `../../key.tsv`, unchanged. The groups are aligned
with the clear, and the same alignment is given to 200 keys with shuffled values. The decisive part is groups 21 to 61, because the first 20 were
known to us before the protocol. S is the share of groups with a value in the key that agree with the clear. Required: at least 0.85, and at least 0.30
above the best shuffled key.

| | S | Best of 200 shuffled | Agreement over all groups |
|---|---|---|---|
| groups 21 to 61 (decisive) | **0.9677** (30 of 31) | 0.3871 | 0.7317 (30 of 41) |
| whole sheet | 0.9787 (46 of 47) | 0.3191 | 0.7541 (46 of 61) |

**Reached.** S leaves out the 14 groups that have no value in the 1896 key; this was fixed before the measurement. Counted over all groups the
agreement stays below 0.85, because the 1896 table has gaps.

`python3 -I -B mesure.py ../../key.tsv groups.txt clear.txt` gives `result.txt` again.

## What it says about the key

- **Confirmed:** 23 of the 34 numbers of `../../key.tsv` occur here, all with their 1896 letter: 3, 10, 11, 12, 29, 30, 31, 35, 36, 37, 38, 39, 44, 45, 46, 47, 51, 52, 53, 54, 55, 56, 59.
- **One exception:** in *darme* (2:15) the number is 10 = i where the text has e. Both copies read 10, and the pencil letter is e. The other three 10s are i. Probably a slip of the cipher clerk.
- **Not in the 1896 table:** 8 numbers, in `values_1910.tsv`: 19 = g, 27 = m, 28 = m, 32 = u, 33 = u, 48 = n, 49 = q, 57 = r.
  Six of them already have the same letter in PR #5656, from the pencil letters of folio 4448. **19 and 28 have no value in either table.** Each is seen once here.
- **19 = g** agrees with a guess of PR #5656, which left 19 out of its key (*viage* on folio 2672).

| Cipher words written out in full | |
|---|---|
| by the 1896 key alone | 5 of 12 (*no, sé, el, pudiera, la*) |
| by the table of PR #5656 | 7 of 12 |
| covered by the pair | 12 of 12; the clear is given, so this is not a reading |

## How it was made

Two AI agents copied the sheet without seeing each other's work, the key, the clear or the record. The strips they had show the pencil letters, so their
copies of the numbers are not fully independent of the text. They agree on 60 of 61 numbers. A third agent read isolated crops without the pencil letters. All was fixed before the measurement.

- 2:14 - 27 or 37; the third reader has 27. 27 has no value in the 1896 key; as 37 the group would count as wrong (decisive part 30 of 32).
- 2:3 - 38, overwritten; 28 is possible, and an earlier look at the sheet had 28. It is outside the decisive part; as 28 it would have no value in the 1896 key (whole sheet 45 of 46).
- Pencil letters at 2:7, 3:4 and 4:7 are unclear by shape; the letter there comes from the clear.
- The copyists read *ud* in the last clear words, the third reader *se*, like the record.

The image used is small (471 × 269 pixels). The larger scan of the archive was not opened. All readings are by Claude models; no person has checked them.

## Files

`groups.txt` numbers as frozen · `clear.txt` the clear of the cipher part · `pairs.tsv` group by group · `values_1910.tsv` · `mesure.py`, `result.txt` ·
`copies/` both copies, the third reader and the decisions · `PROTOCOL.md` and `hashes.txt` as written at the time (local paths and file names of our working folder)

## Prior work

Looked up on 31 December 2026 (main at a89f48747d3) and in the issues and pull requests: no entry for folio 3796. [trevino1910](../../../trevino1910/NOTES.md)
(Andrew Beling, PR #5221) covers Díaz's telegrams to General Treviño in the same collection. It does not list 3796, and its key is a different table. The use of the
1896 key between Díaz and Villar was reported in PR #5656 (25 numbers in common, 25 equal letters). Not checked: DECODE, HCPortal, Cryptiana, Narváez (2019), newspapers.

Credit: the clerk of 1910 for the pencil letters; UDLAP for the scan and the text; Tarruck Wheeler for the key.

*Note of the maintainers, 31 December 2026: the new values are now in `../../key.tsv`. The key of 34 numbers, as it was tested here, is kept as `../../key_1896.tsv`. To run the test again: `python3 -I -B mesure.py ../../key_1896.tsv groups.txt clear.txt`.*
