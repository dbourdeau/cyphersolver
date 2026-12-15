# v_e9: independent check of e9 (cost of C7 against period key sizes)

14 Dec 2026. Own implementation from `e9_PREREG.md`: `v_e9.py` (run with `PYTHONUTF8=1 python v_e9.py`, prints
JSON). `e9_cost.py` was read but not reused. Nothing else was edited.

## Verdict

- The numbers in `results/e9.json` reproduce exactly.
- The script follows the pre-registration; no deviation changes a number.
- **The period side is not sound as a measure of key size, and the registered reading does not survive it.**
  The pre-1500 maximum of 144 is a count of signs seen in one letter. The repository itself holds two pre-1500
  targets (puebla1495, puebla1496) that use a one-part code numbered to at least 1,885, dropped because their
  `distinct_symbols` is the string "unknown". With that key in the band the registered rule gives **between**
  (T is 5.7 times the largest pre-1500 key, not 75), not "outside recorded practice".
- The C7 side: 10,800 is a slot count, not a count of distinct forms (8,601), 23% of the slots sit on forms
  shared by two or more units, and 58.5% of the "6,768 forms used" occur only as nulls. Under the registered
  period numbers none of this changes the reading; under the corrected period numbers the smaller tables read
  "between" or "within period practice".

## 1. Reproduction

| figure | e9.json | v_e9.py |
|---|---|---|
| profiles parsed / with a numeric year | - / 1,118 | 1,186 / 1,118 |
| units, forms per unit, T | 300, 36, 10,800 | 300, 36, 10,800 (all five seeds) |
| T2 (distinct forms, A or B), mean of seeds 1-5 | 16,309.8 | 16,309.8 (16,275 16,324 16,202 16,362 16,386) |
| U, mean | 6,768 | 6,768 (6,795 6,682 6,786 6,770 6,807) |
| tokens | 34,774 | 34,774 |
| to 1500: n, median, p95, max | 56, 44.5, 88, 144 | same |
| to 1500 top 3 | ferdinand1477 144, visconti1446 136, ferdinand1478 133 | same |
| to 1700: n, median, p95, max | 457, 52, 186, 1,456 | same |
| nomenclator entries to 1500: n, max | 21, 683 (esp318) | same |
| ratios | 75.0, 7.42 | same |

U equals the number of word types in every seed, because every word the generator writes is a table form.

## 2. Script against the pre-registration

No deviation that moves a number. Points to record:

- T is `units x round(homo)` by construction; it is a parameter product, not a measurement, and it counts list
  slots, repeats included (section 4).
- Profiles with no numeric `documents[].year` (68) and with a non-numeric `distinct_symbols` are dropped without
  being counted or listed in the output. The pre-registration says "is a number", so this is as registered, but
  the output gives no way to see what was left out.
- The 95th percentile is the order statistic at index `int(0.95 (n-1))`, not interpolated. Harmless.
- The pre-registration promises that the three largest records are opened and checked by hand. NOTES.md records
  that check, but it did not notice that the first and the third are the same letter, nor that the two largest
  measured sign counts in the band are in profiles the script dropped (section 3).

## 3. Period side

### Years

Every `year` is an int or the string "unknown" (204 documents). 68 profiles have no numeric year at all. None of
them is a large early key: the largest are r8870 (463 signs, undated), r9586 (344, undated), debosnys (333,
19th c.), villeroy258 (127), bertelot (121), clair460num (104, 1650s). The undated 15th-century ones (sforza1597,
sforza1598, sarzana1477, siena7, siena19, siena21) have 35 to 60 signs. No profile's documents straddle 1500 or
1700. Five profiles carry years before 1000 (solarosirian -1325, oxyrhynchus90 179, rok800, vindob11016 850);
they are in the band and are not ciphers of the period in question.

### What the band to 1500 contains

94 profiles have a year to 1500; 56 have a numeric `distinct_symbols`; **38 are dropped**. Of the 56:

- 11 are typed "not a cipher", "unknown" or "undetermined" (two sword inscriptions, an Oxyrhynchus receipt,
  Egyptian enigmatic writing, a Paschal table, costabili1493 with 0 signs ...). Removing the three typed "not a
  cipher" and the zero moves the median from 44.5 to 45 and nothing else.
- **ferdinand1477 (144) and ferdinand1478 (133) are the same letter**, Zurita C_CRAR/000001/0024, cat. 2854, 9 June
  1478, transcribed twice. So "top three" is two keys.
- 144, 136 and 133 are each the `length.distinct` of one transcribed letter: signs seen, not key size.

### The 38 dropped pre-1500 profiles

| target | year | why it matters |
|---|---|---|
| **puebla1495, puebla1496** | 1495, 1496 | Puebla's Great Roman Numeral code, an alphabetical one-part code of words and names, key AGS PTR leg. 52 doc. 33 (200 images). `targets/puebla1495/key_excerpt.tsv` holds entries read on the key up to **1,885 ("que", key image 116)**; the list is alphabetical, so it runs on past Q. `nomenclator.entries` is "unknown" and `distinct_symbols` is "unknown", so both e9 bands miss it. |
| **esp318** | 1500 | Cifra general of the Catholic Monarchs: 683 code groups + 21 personal signs + a homophonic alphabet (up to five forms a vowel), so 704 plus the alphabet. e9 reports it in the entries band and NOTES mentions it, but the registered reading uses only the 144. |
| **trezzo1464** | 1464 | 221 distinct signs measured in one letter (`c_full_aligned.txt`, 3,030 tokens). Larger than the reported maximum. |
| **tranchedini1446** | 1446 | 172 distinct signs measured in one letter (f. 139). Larger than the reported maximum. |
| toledo1479 | 1479 | 20 letter signs and "about 60 code numbers and nomenclator symbols". |
| federico1497, claver1497 | 1497 | Escrivà cipher (Parisi 2004 app. II): sign alphabet plus a nomenclator of three-letter groups on seven initials; size not recorded here. Same design as the Cifra general. |
| barbavara1447, milan1494, buda1489, florence1429, juanmanuel1496, r1854, mutiliana1428, cattanei1430, capponi1486 | | small or medium keys (31 to 63 signs seen, nomenclators of 3 to 30). |
| the rest | | not seen, not ciphers, or unread scraps. |

So within the repository's own records the pre-1500 ladder is: 144 (registered measure) < 172 < 221 (signs seen,
dropped) < 704+ (esp318, key) < **1,885 or more (Puebla code, key)**.

Not checked here: the full size of the Puebla code. A figure of about 2,400 entries is my recollection of
Bergenroth's account; one web search did not confirm it, so only the 1,885 read in this repository is used below,
and 2,400 is shown as a what-if.

### The band to 1700

683 profiles in the band, 457 with a number, **226 dropped**. Dropped ones with a large recorded size:
battier1686 (1,417 nomenclator entries; in e9's entries band), memoire1560 (908 distinct groups in one
document), falkenberg1631 (letters 10-99, nomenclator numbered 100-3999), estrada1503 (683, the Cifra general
again, so esp318 and estrada1503 are one key counted twice in the entries band). 14 dropped profiles are typed
"code". Nothing dropped reaches 10,800; the largest stated range is falkenberg1631's 3,999 numbers.

### Signs seen against key size

`distinct_symbols` is a seen count in nearly every profile (yard1699 is the exception: 1,456 slots transcribed
from the key, numbered 3-2342). Where a profile also states the key's number range, the key is several times to
tens of times larger:

| target | signs seen | key range stated in the profile | ratio |
|---|---|---|---|
| casimir1631 | 27 | groups 100-2000 | 74 |
| rakoczi1644 | 137 | nomenclator 115-1995 | 15 |
| lillieroot1694 | 242 | word codes to 2016 | 8 |
| rusdorff1625 | 86 | codes 187-760 | 9 |
| colbert | 55 | groups 52-489 | 9 |
| sp106r722 | 117 | groups 200-599 | 5 |
| charles1677 | 169 | syllabary 9-445 | 2.6 |
| falkenberg1631 | unknown | 100-3999 | - |

(A number range is an upper bound on slots, not a count of filled entries.) `nomenclator.entries` does not help:
of 134 profiles to 1700 with both numbers, entries exceed signs seen in 7 (ottobon 527 against 196 the largest),
because entries is mostly "entries identified in the text" too.

The pre-registration states the lower-bound bias. What it does not anticipate is its size: a factor of 5 to 70
in the profiles that record both, against a registered threshold of a factor of 10.

## 4. C7 side

Measured on `b7_generators.SlotCipher7` with `b7_params_C.json`, seeds 1 to 5 (means). The logged run (own
`token()` with a log, same random calls) equals the plain run word for word in all five seeds.

| | |
|---|---|
| units | 300 = 24 letters + 68 two-letter units + 208 words. The 227 list words include 19 of one or two letters (a, ac, ad, at, de, e, et ...); 11 of them coincide with a letter or pair, 8 add a two-letter unit. |
| forms per unit | 36 list slots for every unit (`homo` 35.8 rounded) |
| T, slots in table A | 10,800 |
| **distinct forms in table A** | **8,601** |
| forms in A owned by two or more units | 288, carrying **2,487 slots (23%)**; one form is shared by up to 67-72 units |
| letters and pairs: slots / distinct forms | 3,312 / **1,114** |
| slots over A and B's own rows | 20,657; distinct forms 16,310 (T2) |
| B units reusing A's row | 26 of 300 |

Why: `fresh()` returns its last sample when 500 draws find no unused valid form. The short-form space
(prefix x core x suffix, valid ones only) is used up part-way through the letters and pairs, since A and B rows
are drawn in turn; later rows (and the 19 short list words, which are rebuilt after the word rows) fill with
forms that already belong to other units. So C7 as built is **not a table that can be read back** for a
quarter of its entries, before nulls are considered. Nulls are 21.7% of tokens and are drawn from the same
table, so a reader cannot tell them from text. "Key size" for C7 is the size of a table that does not decipher.

Reachability: every unit occurs in the Pliny streams, and a null draw can land on any row of the page's
table, so all slots are reachable.

What the run actually needs (means):

| | |
|---|---|
| tokens: null / real | 7,554 / 27,220 |
| real tokens by unit: letters / pairs / words | 20,277 / 5,040 / 1,903 (words carry 7% of the real tokens and take 69% of the table) |
| word types written (U) | 6,768 |
| **of which seen only as nulls** | **3,960 (58.5%)** |
| distinct forms written for a real unit | 2,808 |
| (language, unit, form) entries used for real units | 4,977: **2,071 in A** (11,741 tokens), 2,906 in B (23,033 tokens) |
| of those, letters and pairs / words | 3,517 / 1,460 |
| units never used in a run | 2 to 7 of 300 |

So the minimal table for the text that carries plaintext is about 2,070 entries for language A and 2,910 for B
(4,980 together), 19% of T for A. The other 3,960 "used" forms are nulls, which need no key entry: any
valid-looking word would do.

### Does the reading change with a smaller T?

Ratio to the pre-1500 maximum, ratio to the 1700 maximum, registered rule:

| table | registered (144; 1,456) | signs seen incl. dropped (221; 1,456) | esp318 key (704; 1,456) | Puebla code (1,885; 1,885) | what-if 2,400 pre-1500, 3,999 to 1700 |
|---|---|---|---|---|---|
| T = 10,800 | 75; 7.4 outside | 49; 7.4 outside | 15; 7.4 outside | **5.7; 5.7 between** | 4.5; 2.7 between |
| distinct forms A 8,601 | 60; 5.9 outside | 39 outside | 12 outside | 4.6 between | 3.6; 2.2 between |
| T2 16,310 | 113; 11 outside | 74 outside | 23 outside | 8.7 between | 6.8; 4.1 between |
| U 6,768 | 47; 4.6 outside | 31 outside | 9.6 between | 3.6 between | 2.8; 1.7 between |
| letters and pairs 3,312 | 23; 2.3 outside | 15 outside | 4.7 between | 1.8 within | 1.4; 0.8 within |
| entries used, A 2,071 | 14; 1.4 outside | 9.4 between | 2.9 between | 1.1 within | 0.9; 0.5 within |
| one form a unit, 300 | 2.1; 0.2 later practice | 1.4 within | 0.4 within | 0.2 within | within |

On the registered period numbers, replacing T by 6,768 or by the letters-and-pairs table leaves "outside
recorded practice" standing. On the period numbers the repository actually supports, no version of T reads
"outside", and the tables for letters and pairs, or for the entries a manuscript-length text uses, read "within
period practice".

## 5. What the reading overstates

1. **"75 times the largest pre-1500 record."** It is 75 times the number of signs seen in one letter. Against
   the largest pre-1500 key recorded in this repository it is at most 5.7 times (Puebla code, 1,885 or more
   entries read on the key), or 15 times if only the Cifra general (esp318) is admitted.
2. **"A key far larger than any recorded for two and a half centuries after the vellum."** Larger, yes: nothing
   to 1700 here reaches 10,800 (largest stated: falkenberg1631, numbers to 3,999; yard1699, 1,456 filled of
   2,342). "Far larger" rests on the 7.4, which compares C7's slots with the single profile whose number is a
   key; against stated ranges it is 2.7 to 5.7 times.
3. **The two sides count different things.** T counts 36 homophones for every unit, words included. Period
   codes of 1,500 to 4,000 entries give one group a word; period homophony is 2 to 6 signs on letters only. C7's
   cost is the product, and the product is driven by the fitted `homo`, not by the unit list: its 300 units are
   an ordinary nomenclator size for the 15th century (esp318 has 704). The honest statement is "36 forms a unit
   is outside recorded practice (largest recorded: 5 or 6)", which NOTES already says in the hand check, and
   which does not need the table-size ratio.
4. **10,800 entries / 16,310 forms / 6,768 used.** 10,800 is slots; 8,601 are distinct. The 6,768 are mostly
   nulls; 2,808 forms (4,977 entries over two tables) carry the text.
5. **"The one cipher shape that survives ... needs a key."** The object priced is not a working key: 23% of
   table A's slots are on forms shared between units and a fifth of the words are nulls indistinguishable from
   text. The pre-registration's caveat (a rule instead of a table) applies with more force than stated: C7's
   forms are in fact made by a rule from 45 slot fillers, and the short forms run out.
6. **Sample.** The pre-1500 band is 56 records, 11 of them not ciphers or unidentified, two of them one letter;
   the comparison population for "recorded practice" before 1500 is about 40 keys, nearly all Italian and
   Iberian diplomatic letters seen through one or two documents each.

What stands: no key to 1700 in this repository has 10,800 entries, and none gives more than about six forms to
a unit. What does not stand: the factor 75, and the registered label "outside recorded practice", which under
the registered rule becomes "between" once the Puebla code already in `targets/` is counted.
