# Key: Slater's Telegraphic Code with the private number 1021 (1000 + the day)

**Codebook.** Robert Slater, *Telegraphic Code, to ensure secrecy in the transmission of telegrams*; the London
printing of 1888, University of Toronto copy, archive.org `telegraphiccodet00slatuoft`. 25,000 numbered words:
00001-24000 the vocabulary, 24001-25000 names and places. `targets/hill1893` uses the New York printing of 1890 of the
same book.

**Private number.** Code number = plain number + 1021 (mod 25000); to read, subtract 1021. The whole key of this
telegram is `key.tsv`:

| code word | number | minus 1021 | plain word |
|---|---|---|---|
| Zion | 24999 | 23978 | you |
| cobalt | 04451 | 03430 | can |
| sluttish (doubtful) | 21031 | 20010 | [?say] |
| fallacious | 08770 | 07749 | election |
| petal | 16460 | 15439 | of |
| pieced (doubtful) | 16560 | 15539 | [?opponent] |
| Winchester | 24795 | 23774 | will |
| penetrated | 16225 | 15204 | not |
| jargon | 12424 | 11403 | improve |
| concludes | 04928 | 03907 | chance |
| unbrotherly | 22865 | 21844 | success |

Each row was read on the page images of the 1888 printing (leaves in `key.tsv`), with Pierced 16563 and
Opportunity 15542, the neighbouring reading of the sixth word.

**Where 1021 comes from.**

1. *The code words.* On the seven code words read before any key, 1021 ranks first among 18,303 scorable offsets in a search of 25,000 numbers
   (`sweep.py`: 21.51 against 16.14; 300 random draws of seven numbers never reach it).
2. *The rule.* 1021 = 1000 + 21, and the faint date is consistent with 21 July. The same rule reads Macdonald's telegrams to
   Caron of 2 January 1891 (1002) and 13 February 1891 (1013) in Matthew Brown's list of 2021, and his telegrams to
   Captain Colville, Lord Stanley's secretary, of 5 July 1889 (1005) and 10 July 1889 (1010), whose plain texts
   Joseph Pope wrote down in the same letterbook (LAC images e008465405-6 and e008465428; read on Undeciphered.ca).
   The number was found by the sweep; the rule was recognised afterwards.

**The telegram of 1 March 1891** (Victor Chateauvert to Macdonald) has the same rule with the day 1, so 1001:

| code word | number | minus 1001 | plain word |
|---|---|---|---|
| Coemption | 04481 | 03480 | cant |
| Cologne | 24866 | 23865 | work |
| belgrade | 24830 | 23829 | without |
| lessom (nearest word Lissom) | 13386 | 12385 | [?it] |

The day before, the same sender used 1028; that telegram has a clear copy of the time (NOTES.md).

**Files.** `key.tsv`; `sweep.py` and `sweep_out.txt`; `replay.py` (self-check). `sweep.py` uses the Slater index of
`targets/hill1893` with the rows of `key.tsv` laid over it; the 1888 OCR error *Argon* at 12424 is resolved by the printed *Jargon*.
