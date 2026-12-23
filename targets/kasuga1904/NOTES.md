# kasuga1904: a Japanese navy code of 1904, telegrams about the cruisers Kasuga and Nisshin

Twenty-one messages in code, 7 January to 5 February 1904, about bringing the cruisers Kasuga and Nisshin from Genoa to Japan on the eve of the Russo-Japanese War. They pass between the Navy Ministry in Tokyo (address "Hagoromo" or "Kantan"), Captain Takenouchi on the Nisshin, Captain Suzuki on the Kasuga and the naval attache Tamari in London.

**The text was never lost.** The clear texts stand in the same files, on the leaves next to the telegrams, and on seven documents the meaning is written beside each code word. This folder adds the key and the transcription, not a first reading.

## Sources

JACAR (Japan Center for Asian Historical Records), files of the Ministry of Defense: C09020076100, C09020076200, C09020076300, C09020245700. Pages, dates and word counts are in `messages.txt`. Page numbers are those of the online viewer. No image is copied here.

## Prior work

Part of this code was already in print. Chiharu Inaba (2011, "Nichiro senso-chu no Nihon no ango", Toshi joho-gaku kenkyu 16, pp. 17-24) published a glossed telegram from the naval attache at Chefoo to the Vice-Minister, 1 April 1904. Satoshi Tomokiyo put its code words in alphabetical order on Cryptiana (`code/meiji1904.htm`, 2014, about 38 entries) and saw that the meanings follow the iroha order, with numbers, dates and places at the end. We read Tomokiyo's page, not Inaba's article.

Five entries are in both sets, with the same meaning each time: `abubus` now, `andjali` reaching, `anglify` two, `ankyra` entering port, `halosel` also. This is the same book, and the structure is Tomokiyo's finding.

Nothing on these files was found on 23 December 2026 in this repository, its issues and pull requests, or DECODE's public search. HCPortal was not searched. It is not a commercial code: the entries are Japanese verb endings and particles in iroha order. No printed code book was opened to look for the source of the word list.

## The key

`key.tsv`, made by `verify.py` from `messages.txt`: 351 entries, 346 of them not in Tomokiyo's table.

| class | meaning | entries |
|---|---|---|
| G | written beside the code word in 1904 | 195 |
| A | aligned by us on the clear text of 1904 | 130 |
| G? / A? | the same, doubtful | 4 / 22 |

One of the doubtful ones, `durelista`, has no meaning: the clear text of 1904 has a bracketed remark at that place, which both copies read, with doubt, as "characters unclear". Particles and endings are sent in plain letters and stuck to the code word (`wo`, `no`, `ni`, `wa`, `made`, `yori`, `chiu`); names and words not in the book are sent plain.

## Checks (`python3 verify.py`)

1. **Word counts.** The number of words written on the form equals the number copied (address and signature included) in all 17 telegrams, 4 to 65 words.
2. **Repeats.** 65 entries occur in two messages or more; seven of them show a small change of wording and one a change of sense: `aquulis` is glossed "this evening" in SZ15, but the clear text of PS14b has a small insertion there, marked "?" at the time, that looks like "early this morning". Not a blind check: we knew the earlier meaning when we aligned the later message.
3. **The order test.** The code words in alphabetical order should give the meanings in iroha order.
   - 194 entries glossed in 1904: every pair in order. Best of 200 shuffles: 57%.
   - This figure flatters us. We had seen the order before testing it, and we chose the kana readings. Five words that begin with *ji* (`borlasie`, `bijgewit`, `bijou`, `brannte`, `bruellen`) are filed under *chi* because the book seems to put them there. Under *shi*, the usual place, 98.9% of pairs are in order (best of 200 shuffles: 58%).
   - The 117 entries aligned by us also come out in order, but that is no independent proof: the order helped us to align the London telegram.

## Second copy

A second Claude agent copied the code words, glosses and clear texts from the same screenshots of the pages, without seeing the first copy (`verification/copy2_words.tsv`, `copy2_clear_texts.txt`, both unchanged; notes in French). It was given the page list only. The two copies were then compared (`compare_copies.py`) and each difference was ruled on from the image (`settled.tsv`) by the agent that made the first copy, not by a third reader.

- **Word counts.** 525 words in the first copy, 506 in the second: the first counts 20 signatures, and the second keeps one word struck out on the sheet (`plocchi`, glossed "prudent"), which is not in the key.
- **Code words.** 505 words compared, 482 the same, 23 different. Four of the 23 are the same reading, before and after a correction on the form. The second copy is right in 9, the first in 4, and 6 stay open (`teagle`/`teazle` twice, `hautaffe`/`hantaffe`, `nivette`/`mvette`, `durelista`/`durebista`, `hartjes`/`partjes`).
- **Effect on the key.** No entry added or removed. Six are spelled differently (`doliche`, `chanfro`, `sectism`, `salillis`, `augulo`, `grizeta`). Twelve meanings were corrected, among them `planxty` "inquiry" (we had "reported"), `dissalo` and `aquulis`; most are changes of ending or wording. `augulo` "men" had been out of place as `angulo`; as `augulo` it falls in order.
- **Labels.** The second copy exchanged the labels TK00/TK29 and PS14a/PS14b. The folio numbers and the texts show that the pages in `messages.txt` are right.
- **Addressee.** The second copy saw that sheet TK14 is headed "to Takenouchi". We had put Suzuki, who got a version in plain letters. Corrected.

## Not settled

- Both copies were made by Claude agents. No person has checked them.
- The London telegram (LO14) has no glosses. It was aligned on the running clear text, and it carries many of the entries of class A.
- The six open spellings listed above. In SG05b the hour is blotted.
- `frealty` ("make do", doubtful) falls out of order.
- The clear texts are transcribed in full in the second copy only.
- **A second book.** Telegrams signed Matsuo (C09020076100 p. 13-14 and 15; C09020076200 p. 25-28) use other, mostly Portuguese, words. `alcovitar`, which Tomokiyo quotes from 1899, is one of them. Their clear texts are in the same files. No key was made.
- C09020075500 to C09020076000, and the end of C09020076100, were not opened. Our sweep of the archive notes many more coded telegrams and word-by-word sheets there.
