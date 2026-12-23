# kasuga1904: where the code words come from, and proposals for the unread ones

23 December 2026. Base: head of pull request #3350 (`e701eead263`). Made by a Claude agent; no person has checked it.
The keys, readings and `test-frozen/` are unchanged. Nothing here counts as read.

## 1. Word lists

**Book 1 (893 entries): very probably the Berne Official Vocabulary, shown on letters a to d only.**
Lieber's Standard Telegraphic Code (1896) states that its code words are taken solely from the "Berne Official Vocabulary" and uses only those from "A to F". Of our 321 words beginning a to d, 236 (73.5%, on uncorrected OCR) are in Lieber; the same words with one vowel changed: 0.6%. From f on the share is near zero, as the preface implies (in the OCR the words stop around "En-"). The vocabulary itself was not found on Internet Archive with the searches tried, so letters e to s are not tested against it: all lists together give 30.8% there (changed-vowel words 4.0%).

**Book 2 (421 entries): Portuguese dictionary words.** 365 (86.7%) are in Faria (1850, 4 volumes), Vieira (1871, vol. 1), Morais (1813, vol. 2) and Michaelis (Portuguese-German, 1887); changed-vowel words 9.0%. Which dictionary the makers used is not identified.

**Order and spacing.** Alphabetical order is the same in any sorted list, so it does not separate candidates. Spacing: hits lie closer together than random draws of the same size (book 1 in Lieber, median gap 108 entries against 194; book 2 in Michaelis, 242 against 459), but far from consecutive. The makers took scattered words, about one in two hundred for book 1 a-d. Spacing therefore gives no meaning for an unread word. OCR losses affect these figures.

Lists compared without a match of their own: Ager, Commercial Telegraph Code, ABC, Anglo-American, Unicode (1.5% to 12.5% for book 1).

Figures: `results.txt`. Files and SHA-256: `sources.tsv`; downloads are kept outside the repository. Terms read on 23 December 2026: https://archive.org/about/terms (scholarship and research; no AI or text-mining clause seen). Several of the files are Internet Archive copies of Google scans and carry Google's non-commercial usage notice. Google Books and HathiTrust were not queried.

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
- Whether anyone has already named the Berne vocabulary as the source of this navy book (Cryptiana, Inaba 2011) was not searched.
- Internet Archive's full-text search did not answer; other archives were not searched for the vocabulary.

## Reproduce

`<lists>` is a folder with one sub-folder per identifier of `sources.tsv`; `<target>` is `targets/kasuga1904`.

```
python3 -I -B spacing.py <lists> <target>
python3 -I -B ad.py <lists> <target> spacing.py
python3 -I -B propose.py <target> proposed.tsv
python3 -I -B control.py proposed.tsv
```
`cover.py` was the first pass, list by list.
