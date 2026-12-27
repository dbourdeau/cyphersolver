# Japanese legation, Peking 1900: the code words come from the Berne Official Vocabulary of 1894

27 December 2026. Made by Claude agents for Brice Dudout; no person has checked it. Nothing here counts as read, and no new value is proposed.

The code of the Japanese legation in Peking (George Lasry's reconstruction, one part, English values in reversed order) uses code words from the *Vocabulaire officiel pour la rédaction des télégrammes en langage convenu* (Bern, International Telegraph Bureau, 1894). Of George Lasry's 316 ordered code words, 304 (96.2%) are in the vocabulary, spelled exactly the same. A code word's rank in the vocabulary also follows the place of its English value. It does this much more closely than the alphabet alone. But in a held-out test it did not place new values well enough to pass our threshold.

## Credit and sources

- **George Lasry**, The WWI Cipher Repository: transcriptions, the reconstruction of the code and its values ([the code](https://www.ww1ciphers.com/code/japanese-legation-1900)). We used his table as we had it. **None of his code words are copied here**: the scripts take his table as an input file.
- Vocabulary: the Google Books PDF of the Basel copy (id `sY7lA5tuyKMC`, 885 pages, SHA-256 `3286f8e20caa7d42beefa1fcc951218a100a53fae719f4b4aac870c9c7172f4b`; the protocol abbreviates it with a typo, `…7c4f2b`). We used a private copy. **The PDF and the word list are not in this repository.**
- Values tested in test 3: `../japan1900_nishi_values/key_values.tsv` (No. 44 matched with its clear copy at JACAR).

## Word list

`extract.py` reads the PDF's own text layer (`pdftotext -bbox`). It places each word by its column and line. Each page has 5 columns of 60 words, 50 of them numbered. The rank is the position in the book, unnumbered words included.

| | |
|---|---|
| words placed | 256,627 of 256,740 places (99.96%) |
| words in alphabetical order with their neighbours | 99.80% |
| one page re-read by eye (about 125 words) | no error |
| the 6 absent code words checked on the page images | truly absent at their place (not an OCR loss) |

## Tests

The rule was written and hashed before any code word was looked up in the list: `PROTOCOL-fr.md`, SHA-256 `25200d35e4d06ee4ea81fb1be6e67dfd0e3b062d601513f1e7587e3417119957`. Figures: `results.txt`.

**1. Are the code words in the vocabulary? Yes.**

| | in the vocabulary, exact |
|---|---|
| George Lasry's 316 ordered code words | **304 (96.2%)** |
| the same words with one vowel changed (200 draws) | at most 3 |
| real English, French and Latin words of the same lengths (200 draws) | at most 65 (mean 45.6) |

Base rates for real words of 5-10 letters: English 16.8%, French 16.1%, Latin 4.7%. Of the 12 absent code words, 11 are one letter away from a word of the vocabulary. That points to telegraph mutilation or misreading. We have not seen the originals.

Descriptive only, with no threshold set:
- the other code words of images 597 and 611: 50 of 53 (94%);
- the 8 telegrams to the consul in Tientsin (a separate code): 27 of 95 (28%);
- code C of the Russo-Chinese Bank: 5 of 15 (33%).
The last two codes are not drawn from the 1894 vocabulary as such.

**2. Does the rank in the vocabulary follow the English value? Yes.** We took 188 triples of neighbouring code words. For each, we compared where the middle word falls between its two neighbours in two places: in the vocabulary, and in an English word list (web2) for its value. Spearman ρ = **0.78**. The best of 200 permutations gave 0.21. The same measure using the code words' alphabetical position gives 0.51. The compilers seem to have moved through the vocabulary at a fairly even pace as they moved down the English list. The rank gap between neighbouring code words has a median of 283 (quartiles 83-714): the words are not consecutive.

**3. Does the rank place an unknown value? Not proven.** We took the 22 values of `key_values.tsv` that are in the vocabulary and inside their gap. For each, we predicted its English place from its rank and compared this with the middle of the gap. The rank was closer in 15 of 22 cases. Median error: 120 web2 entries, against 441 for the middle of the gap. The sign test gives p = 0.067, above our threshold of 0.05. **Test failed**: we claim no placement of values.

## What this changes

- S. Tomokiyo (Cryptiana, `code/meiji1904.htm`) suggested the Japanese diplomatic code might be based on this vocabulary. He later thought the English code was older than 1894 (see `targets/kasuga1904/word-lists/NOTES.md`). **For the code used in Peking in 1900, the words are in the 1894 vocabulary.** The vocabulary's preface says it took its words from dictionaries only, not from existing codes. A list compiled before it would therefore match only at the base rate of real words (about 16%), not 96%. So the code, at least as used in 1900, was compiled or re-worded in 1894 or later.
- `ditative` (*support*, out of alphabetical order in `key_values.tsv`) is not in the vocabulary. `dilative` is, and fits the gap between *suggests* and *suspended*. This was checked after the test and is not counted.
- The rank narrows the gap for an unread word. It is a guide when lining up clear copies, not a reading.

## Not done

- The New Official Vocabulary (1899-1901) was not tested. It could be the source for the Tientsin code or the bank code.
- No new telegram was opened. No image from ww1ciphers.com was looked at for this work.

## Files and reproduction

- `PROTOCOL-fr.md`: the hashed rule, in French, unchanged.
- `extract.py`, `measure.py`: the same logic as the frozen run, with file paths as arguments. They give the same list (byte for byte) and the same figures. The base rates in the frozen run differed in the first decimal (16.6 / 15.4 / 4.7%) because a set was sampled in arbitrary order. The script now sorts it first.
- `results.txt`: output of `measure.py`.

```
pdftotext -bbox <vocabulary.pdf> bbox.html
python3 -I -B extract.py bbox.html list.tsv
python3 -I -B measure.py list.tsv <Lasry table> <597/611 words> <Tientsin words> <bank words> ../japan1900_nishi_values/key_values.tsv /usr/share/dict/web2 targets/sartine1775/verification/heldout_1758/frozen/dict_fr.txt <Latin list>
```
Word lists, SHA-256: web2 `be41ad97…2bbab9` (macOS); French `55c91c19…e195c6f`; Latin (a lexicon kept outside this repository) `5c4198f3…5157c9`.
