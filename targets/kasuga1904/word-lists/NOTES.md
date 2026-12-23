# kasuga1904: where the code words come from, and proposals for the unread ones

23 December 2026. Base: head of pull request #3350 (`e701eead263`). Made by a Claude agent; no person has checked it.
The keys, readings and `test-frozen/` are unchanged. Nothing here counts as read.

## 1. Word lists

**Book 1 (893 entries): the words beginning a to d are mostly in the Berne Official Vocabulary (seen through Lieber). That the makers took the book from it is probable, not proven; not tested from e on.**
Lieber's Standard Telegraphic Code (1896) states that its code words are taken solely from the "Berne Official Vocabulary" and uses only those from "A to F". Of our 321 words beginning a to d, 236 (73.5%, on uncorrected OCR) are in Lieber; the same words with one vowel changed: 0.6%. **Lieber does not cover the rest of the alphabet**, so the figures below are no test either way (`lieber_alpha.txt`, same changed-vowel decoy):

| letters | words | found in Lieber | changed vowel (seed 7; max of 200 draws) |
|---|---|---|---|
| a-d | 321 | 236 (73.5%) | 0.6%; 0.6% |
| e-t | 572 | 24 (4.2%) | 0.0%; 0.0% |
| f-t | 519 | 12 (2.3%) | 0.0%; 0.0% |
| a-z (all) | 893 | 260 (29.1%) | 0.2%; 0.2% |

The preface says "A to F"; in the OCR the last E headwords are around "Enrubanais" and no F section was seen. Up to that point 12 of our 20 e words are found, after it 0 of 33. The 12 words from f on that are found (given, orders, notify...) are ordinary English words, also met in Lieber's phrases: the measure counts every string of the book, not only its code words. The vocabulary itself was not found on Internet Archive with the searches tried, so letters e to s are not tested against it: all lists together give 30.8% there (changed-vowel words 4.0%).

**Book 2 (421 entries): Portuguese dictionary words.** 365 (86.7%) are in Faria (1850, 4 volumes), Vieira (1871, vol. 1), Morais (1813, vol. 2) and Michaelis (Portuguese-German, 1887); changed-vowel words 9.0%. Which dictionary the makers used is not identified.

**Order and spacing.** Alphabetical order is the same in any sorted list, so it does not separate candidates. Spacing: hits lie closer together than random draws of the same size (book 1 in Lieber, median gap 108 entries against 194; book 2 in Michaelis, 242 against 459), but far from consecutive. The makers took scattered words, about one in two hundred for book 1 a-d. Spacing therefore gives no meaning for an unread word. OCR losses affect these figures.

Lists compared without a match of their own: Ager, Commercial Telegraph Code, ABC, Anglo-American, Unicode (1.5% to 12.5% for book 1).

Figures: `results.txt`. Files and SHA-256: `sources.tsv`; downloads are kept outside the repository. Terms read on 23 December 2026: https://archive.org/about/terms (scholarship and research; no AI or text-mining clause seen). Several of the files are Internet Archive copies of Google scans and carry Google's non-commercial usage notice. Google Books and HathiTrust were not queried.

## Prior work on the source of the words (web search, 23 December 2026)

**The Berne vocabulary was already raised as a possibility in this context; we claim no first.** S. Tomokiyo, Cryptiana `code/meiji1904.htm` (posted January 2014, revised July 2014, in Japanese), the page that lists the words of this navy code:

- notes that the Official Vocabulary (1894) was published at Berne and that many commercial codes took their code words from it;
- says the Japanese **diplomatic** code may have been based on it, without having seen the book, then adds that he later came to think that English code was older than 1894;
- says the navy attaché code is of the ordinary commercial form under the international rules, **without naming a source for its words**;
- reports navy telegrams with code words of this kind from January 1894, and takes the 1899 code (our second book) for a stage towards that of 1904.

We saw no statement that a Japanese navy code takes its words from the Berne vocabulary, and no measurement of it. Not read: Inaba 2011 itself (known to us through Tomokiyo), and Inaba's other work. `code/meiji.htm` has a passage on three diplomatic code words in the New Official Vocabulary, but it is commented out in the page source, so we do not cite it as published. A search summary said jmcvey.net describes a Japanese code with Berne words; we did not find it on that page (last 20,000 characters not read).

The 1894 telegrams matter for our reading: if book 1 continues a code of early 1894, part of its words may be older than the vocabulary. Not tested.

## 2. The 82 unread words

`proposed.tsv`, frozen (`proposed.sha256`) before any new telegram was opened. **Proposed, never counted as read.**

| strength | book 1 | book 2 |
|---|---|---|
| strong | 6 | 14 |
| medium | 2 | 16 |
| weak | 8 | 11 |
| none | 8 | 17 |

Basis: mostly the place in the clear text of the time, already transcribed in the folder; a few from a near-identical key entry. The kana check places the proposal between the kana of the two neighbouring key entries: 43 of 48 fit, against a median of 3 (maximum 10) in 2,000 shuffles. **This check is not blind**: the agent saw the neighbours while proposing, so it shows consistency, not proof. The five conflicts are marked weak.

A test on a telegram not yet opened could count these entries, if the rule is hashed first.

## Not checked

- No second, blind reader of the alignments. No image was opened.
- The search for prior work was short: Japanese and English web search and Cryptiana. No library catalogue or journal database.
- Internet Archive's full-text search did not answer; other archives were not searched for the vocabulary.

## Reproduce

`<lists>` is a folder with one sub-folder per identifier of `sources.tsv`; `<target>` is `targets/kasuga1904`.

```
python3 -I -B spacing.py <lists> <target>
python3 -I -B ad.py <lists> <target> spacing.py
python3 -I -B propose.py <target> proposed.tsv
python3 -I -B control.py proposed.tsv
```
`python3 -I -B lieber_alpha.py <lists> <target>` gives the table by letter. `cover.py` was the first pass, list by list.
