# kasuga1904: a Japanese navy code of 1904, telegrams about the cruisers Kasuga and Nisshin

Status: solved at the time (glosses and clear texts of 1903-1904 in the same files); two key books rebuilt here from them.

Eighty-five messages in code, 9 December 1903 to 5 February 1904, about bringing the cruisers Kasuga and Nisshin from Genoa to Japan on the eve of the Russo-Japanese War. Sixty-four are in a first code book, twenty-one in a second. The first book was rebuilt from 21 messages; the key was then frozen and tested on telegrams not opened before (`test-frozen/`), and only after that extended. They pass between the Navy Ministry in Tokyo (address "Hagoromo" or "Kantan"), Captain Takenouchi on the Nisshin, the constructors Matsuo and Iwamoto at Genoa, Captain Suzuki on the Kasuga and the naval attache Tamari in London.

**The text was never lost.** The clear texts stand in the same files, on the leaves next to the telegrams, and on many of the Tokyo sheets the meaning is written beside each code word. This folder adds the key and the transcription, not a first reading.

## Sources

JACAR (Japan Center for Asian Historical Records), files of the Ministry of Defense: C09020075600, C09020075700, C09020075800, C09020075900, C09020076000, C09020076100, C09020076200, C09020076300, C09020245700. C09020075500 (an index) and C09020076100 p. 42-51 hold no code words. Pages, dates and word counts are in `messages.txt` and `messages2.txt`. Page numbers are those of the online viewer. No image is copied here.

## Prior work

Part of this code was already in print. Chiharu Inaba (2011, "Nichiro senso-chu no Nihon no ango", Toshi joho-gaku kenkyu 16, pp. 17-24) published a glossed telegram from the naval attache at Chefoo to the Vice-Minister, 1 April 1904. Satoshi Tomokiyo put its code words in alphabetical order on Cryptiana (`code/meiji1904.htm`, 2014, about 38 entries) and saw that the meanings follow the iroha order, with numbers, dates and places at the end. We read Tomokiyo's page, not Inaba's article.

Five entries are in both sets, with the same meaning each time: `abubus` now, `andjali` reaching, `anglify` two, `ankyra` entering port, `halosel` also. This is the same book, and the structure is Tomokiyo's finding.

Nothing on these files was found on 23 December 2026 in this repository, its issues and pull requests, or DECODE's public search. The HCPortal AI register has no record of it (searched in the review of #3350). It is not a commercial code: the entries are Japanese verb endings and particles in iroha order. To look for the source of the code words, both word lists were later compared with the machine-read text (OCR, Internet Archive) of six printed commercial codes, among them Lieber (1896), and of four Portuguese dictionaries (one volume only for two of them); the Berne Official Vocabulary itself was not found (`word-lists/NOTES.md`).

## The key

`key.tsv`, made by `verify.py` from `messages.txt`: 893 entries. The column `added` separates the 542 that came after the test; the other 351 are the frozen key.

| class | meaning | entries | frozen | after the test |
|---|---|---|---|---|
| G | written beside the code word in 1903-1904 | 525 | 213 | 312 |
| A | aligned by us on the clear text of the time | 328 | 116 | 212 |
| G? / A? | the same, doubtful | 3 / 37 | 2 / 20 | 1 / 17 |

Of the frozen entries, 18 had been aligned by us, or were doubtful, and now have a gloss of 1903-1904.

One of the doubtful ones, `durelista`, has no meaning: the clear text of 1904 has a bracketed remark at that place, which both copies read, with doubt, as "characters unclear". Particles and endings are sent in plain letters and stuck to the code word (`wo`, `no`, `ni`, `wa`, `made`, `yori`, `chiu`); names and words not in the book are sent plain.

## Test of the frozen key

The 351 entries, the rule and the program were hashed on 23 December 2026 at 12:40 CET, before any image of C09020075500 to C09020076000 or C09020076100 p. 42-51 was opened. The copied words and clear texts were hashed at 13:00:46, then the program ran once (`test-frozen/result.txt`).

- **77 of 83 entries (92.8%) have the frozen meaning** in telegrams that had no part in the key. The rule asked for 75% and at least 30 entries. By occurrence: 163 of 177.
- **Controls.** Best of 200 keys with shuffled meanings: 3 of 83. Best of 200 keys shifted by one to three lines: 5 of 83.
- **The six misses.** `chaalit` "and", `dotard` "at once" and `sbaiaffo` "all" are the same sense, spelled out more fully or shorter by the clerk. `diffusif` is glossed "need" against our "it is necessary to". `atrilera` and `panjiles` have no gloss, and the freely worded clear text lacks them. The score stays as it was.
- **What it does not show.** **The copy used for the test was not blind:** the same agent had made the rule, read the key and copied the words and clear texts. The rule kept 23 telegrams; it left out all of the second book (no word in common) and also shorter or less covered telegrams of the first. The rows for G alone and A alone are separate runs and do not add up to the main row.
- **For information only:** on the settled copy (see "Second copy of the added messages") the same program and the same frozen key give 77 of 83 again, 162 of 176 occurrences (`verification/added/score_settled.txt`). It was run after the score was known, and the glosses are still paired with the words by the first copyist. The declared figure stays the one above.
- In `test-frozen/`, GE07b and GE07c are the telegrams called GE07c and GE07d here, and second-book ids start with `B2-`.

## The second book

`key2.tsv`, from `messages2.txt`: 421 entries (G 128, A 272, G? 1, A? 20) from 21 telegrams between Tokyo and Matsuo and Iwamoto at Genoa, 28 December 1903 to 18 January 1904. The words are mostly Portuguese. It shares no code word with the first book.

- **Already known of it.** Tomokiyo (same page, note of June 2014) gives four words from 1899 (JACAR C11081493800): `equissimo` patient, `proscrever` already, `alcovitar` at/by, `acarreto` details by post; he takes that code for a stage between the older books and the one of 1904. We found no published key.
- **Very probably the same book, still in use.** `alcovitar` and `proscrever` occur here with the same meanings, aligned on the clear texts. So the constructors at Genoa seem to have kept the book of 1899. The other two words do not occur, but their meanings fit the places the alphabet gives them.
- **The telegram of 1899 itself, opened on 23 December 2026 as a test: inconclusive.** The file (44 pages) holds a single telegram in code words: p. 43, from Greenhithe to Tokyo, 1 September 1899, with its decoding on p. 41. It has five code words, `equissimo proscrever sanukimaru alcovitar lanfrteaos acarreto` with the ship's name sent plain. Four are those Tomokiyo gives. The rule, written before the pages were opened, left these four out because the makers of the key knew them, and asked for 12 entries; none is left to count. For the record, the two that are in the key have the meaning of 1899 (2 of 2).
- **The fifth word stays unread.** The clerk of 1899 wrote "one word unclear" and a guess in brackets, probably "set out on the way home" (帰朝途ニ就ク, 朝 doubtful). The form underlines the word, and a slip from the telegraph office (p. 42) says the telegram had an error in its text. The nearest key words are five letters away, so the key gives no meaning. The order of the book does say something: between `lagoa` (汽罐) and `lemures` (急ギ), as in the whole run from `kysto` to `licito`, every meaning begins with *ki*, and so does the clerk's guess. Eight of the 352 sure entries outside the numbers begin with *ki*. This supports the guess on one word, after the fact; it does not prove it, and it depends on the first letters `la`. Nothing is added to the key.
- **How it was copied.** A Claude agent that had seen neither the key nor this folder copied the form and the decoding from the images; the page title was visible to it. Files: `test-1899/`.
- **Its order** is iroha as well: 97.3% of pairs, best of 200 shuffles 55%.
- **The 52-word telegram from Genoa, 9 January 1904** (C09020076100 p. 13-14) is in this book, and its clear text is on p. 11-12. In 1904 the decoding clerk already failed on one word, `desgrlar` ("one word unclear"), and put a question mark at another passage. We leave `desgrlar` unread, and `trapacear` (near "for Port Said") unsettled.

## Checks (`python3 verify.py`)

1. **Word counts.** The number of words written on the form equals the number copied (address and signature included) in all 49 telegrams, 4 to 121 words. For GE25 this supposes that the figure 10/25 was charged as two words, as the second copyist proposed.
2. **Repeats.** 303 entries of the first book occur in two messages or more. 27 of them vary, 26 only in wording and one in sense: `aquulis` is glossed "this evening" in SZ15, but the clear text of PS14b has a small insertion there, marked "?" at the time, that looks like "early this morning". In the second book 102 entries repeat, four with a change of wording. Not a blind check: we knew the earlier meaning when we aligned the later message.
3. **The order test.** The code words in alphabetical order should give the meanings in iroha order.
   - Entries added after the test: 94.2% of pairs in order (486 entries), best of 200 shuffles 54%. Their first kana were given by meaning from one table and not touched up afterwards, so some may be the wrong reading.
   - In the frozen key (figures of the first version of this folder), 194 entries glossed in 1904: every pair in order. Best of 200 shuffles: 57%.
   - This figure flatters us. We had seen the order before testing it, and we chose the kana readings. Five words that begin with *ji* (`borlasie`, `bijgewit`, `bijou`, `brannte`, `bruellen`) are filed under *chi* because the book seems to put them there. Under *shi*, the usual place, 98.9% of pairs are in order (best of 200 shuffles: 58%).
   - The 117 entries aligned by us also come out in order, but that is no independent proof: the order helped us to align the London telegram.

## Second copy (the first 21 messages only)

A second Claude agent copied the code words, glosses and clear texts from the same screenshots of the pages, without seeing the first copy (`verification/copy2_words.tsv`, `copy2_clear_texts.txt`, both unchanged; notes in French). It was given the page list only. The two copies were then compared (`compare_copies.py`) and each difference was ruled on from the image (`settled.tsv`) by the agent that made the first copy, not by a third reader.

- **Word counts.** 525 words in the first copy, 506 in the second: the first counts 20 signatures, and the second keeps one word struck out on the sheet (`plocchi`, glossed "prudent"), which is not in the key.
- **Code words.** 505 words compared, 482 the same, 23 different. Four of the 23 are the same reading, before and after a correction on the form. The second copy is right in 9, the first in 4, and 6 stay open (`teagle`/`teazle` twice, `hautaffe`/`hantaffe`, `nivette`/`mvette`, `durelista`/`durebista`, `hartjes`/`partjes`).
- **Effect on the key.** No entry added or removed. Six are spelled differently (`doliche`, `chanfro`, `sectism`, `salillis`, `augulo`, `grizeta`). Twelve meanings were corrected, among them `planxty` "inquiry" (we had "reported"), `dissalo` and `aquulis`; most are changes of ending or wording. `augulo` "men" had been out of place as `angulo`; as `augulo` it falls in order.
- **Labels.** The second copy exchanged the labels TK00/TK29 and PS14a/PS14b. The folio numbers and the texts show that the pages in `messages.txt` are right.
- **Addressee.** The second copy saw that sheet TK14 is headed "to Takenouchi". We had put Suzuki, who got a version in plain letters. Corrected.

## Second copy of the added messages

A second Claude agent copied the 64 added messages from the page list alone, without the first copy (`verification/added/copy2_words.tsv`, `copy2_clear_texts.txt`, unchanged; notes in French). The differences went to a third reader: three Claude agents, one for each group of files, who got the two readings as X and Y in random order, with the page images, and were not told which copy was which, nor any meaning of the disputed words. No key, no first or second copy was open to them. Rulings with reasons: `verification/added/settled.tsv`; comparison: `compare_added.py`.

- **Words.** 2,046 the same, 88 different. The third reader took the second copy 50 times, the first 33 times, and gave a reading of its own 5 times. The first copy had often tidied the spelling of the telegraph clerks (`fuiltrog` for `builtrog`, `ishuni` for `ishuini`).
- **Clear texts and glosses.** 51 passages where the two copies differed, picked out by eye by the first copyist: second copy 32, first 13, own reading 5, open 1. Glosses that the copies cut differently were not put to the third reader; one was changed by us: `preitez` is now スベシ and `aproximar`, missing in the first copy, ベシ.
- **How sure.** 94 of the 139 rulings are marked sure, 45 doubtful, mostly in the cursive Japanese.
- **Effect on the keys.** Eighteen entries are spelled differently, three turned out to be misspellings of another entry, three are new, and 22 have a changed wording or meaning. Two of the new spellings, `given` "company" (was `gwien`) and `ceeltjes` (was `cultjes`), and the meaning of `peilstift` "go at once" (was "special mission") also fall better into the order of the book, which the reader did not know. Among the frozen entries only `exscind` changed: it loses the second wording that the first copy had added.
- "Mr Perrone" in TK09 was removed from the code text: it stands only in the clear text above it. We checked this on the image ourselves.

## Second test, on telegrams of 1898-1904 (23 December 2026): inconclusive

The rule, the two keys, the 57 proposals and the program were hashed at 15:10 CET, before any image was opened. Then three series, each run once:

- **Destroyers** (C11081493000), key 2: 8 of 9 entries (88.9 %), but only 3 of 50 telegrams carry enough key words.
- **Shikishima** (C11081497200), key 2: 23 of 33 (69.7 %).
- **Chefoo and Shanghai 1904** (C09050512500), key 1:
  - 11 of 19 for the entries never tested;
  - 21 of 37 for all entries.

All figures are far above the 400 controls (best 2 to 8). None meets the bar (30 entries and 75 %). No proposal occurs in a telegram that the rule keeps; `trapacear` occurs in two that it leaves out, and both agree with its proposal ("for Port Said"). Nothing is added to the key.

After the score, we found that the frozen `score.py` does not fold the old forms 收, 彈 and 轉, which touch four of the ten misses of the second series. Nothing is changed and no figure is re-declared. Details and limits are in `test-2/README.md`; the masking of the Japanese notes for the word copyist was partial.

**Pages of the Kasuga volume that no file here cites.** These pages are marked in a survey of the volume as holding code words or work sheets:

- C09020076100 p. 5 and 32-33 (code words) and p. 27-28 (work sheets);
- C09020075600 p. 9 and 18-19, which are in a commercial code, not in these books.

They were not opened for this check.

## Third test, on longer telegrams of 1900 (23 December 2026): the second key is confirmed

The second key was tried once more, on telegrams of the battleships Asahi and Shikishima chosen because they are longer (C11081497300, C11081503900, C11081504000, C11081504100). The rule was hashed before the images were opened, and the program ran once.

- **41 of 45 entries (91.1 %) have the frozen meaning.** The bar was 30 entries and 75 %. Best of 200 shuffled keys: 6; best of 200 shifted keys: 4. Each of the two clear copies alone gives 41 of 45 as well.
- **It is the third try for this key.** The first had nothing to count, and the second was inconclusive; those verdicts stand.
- **Scope.** 45 of the 421 entries are tested here, 31 for the first time. Only 26 % of the words in these telegrams are in the key, so it does not read them. The first key was not tested again.
- **Proposals.** Four were met: `apara` "almost" and `infortuna` サル stand at their place, `trapacear` differs by one particle, `desvao` does not fit. None is added to the key.

This time the Japanese was covered and the covering checked before anyone copied the words, and the words were copied twice, blind. Details and limits: `test-3/README.md`.

## Not settled

- All copies and rulings were made by Claude agents. No person has checked them.
- For the first 21 messages the differences were ruled on by the first copyist, not by a third reader.
- The London telegram (LO14) has no glosses. It was aligned on the running clear text, and it carries many of the entries of class A.
- The six open spellings listed above. In SG05b the hour is blotted.
- `frealty` ("make do", doubtful) falls out of order.
- For the first 21 messages the clear texts are transcribed in full in the second copy only; those of the test telegrams are in `test-frozen/clears.txt`.
- Seven words are one letter off a frozen entry with the same meaning, or an ending apart (`ancalat`, `doriche`, `hantaffe`, `menura`, `pelador`, `rytme`, `sanaal`). They are filed under the frozen spelling (`VAR` in `verify.py`); `doriche` and `menura` may well be the true forms.
- In GE01 the clear text seems to write 連射砲, not 速射砲, for the quick-firing guns; the third reader was in doubt.
- 82 code words (24 in `messages.txt`, 58 in `messages2.txt`) have no settled meaning. They carry class U and are not in the keys. On LO04 p. 45 the glosses are too faint to copy.
