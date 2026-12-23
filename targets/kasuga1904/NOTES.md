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
| G | written beside the code word in 1904 | 192 |
| A | aligned by us on the clear text of 1904 | 129 |
| G? / A? | the same, doubtful | 7 / 23 |

One of the doubtful ones, `durelista`, has no meaning: the clear text of 1904 has a bracketed remark at that place, which we read, with doubt, as "characters unclear". Particles and endings are sent in plain letters and stuck to the code word (`wo`, `no`, `ni`, `wa`, `made`, `yori`, `chiu`); names and words not in the book are sent plain.

## Checks (`python3 verify.py`)

1. **Word counts.** The number of words written on the form equals the number copied (address and signature included) in all 17 telegrams, 4 to 65 words.
2. **Repeats.** 65 entries occur in two messages or more; seven of them show a small change of wording, none a change of sense. Not a blind check: we knew the earlier meaning when we aligned the later message.
3. **The order test.** The code words in alphabetical order should give the meanings in iroha order.
   - 191 entries glossed in 1904: every pair in order. Best of 200 shuffles: 56%.
   - This figure flatters us. We had seen the order before testing it, and we chose the kana readings. Five words that begin with *ji* (`borlasie`, `bijgewit`, `bijou`, `brannte`, `bruellen`) are filed under *chi* because the book seems to put them there. Under *shi*, the usual place, 98.9% of pairs are in order (best of 200 shuffles: 58%).
   - The 116 entries aligned by us also come out in order, but that is no independent proof: the order helped us to align the London telegram.

## Not settled

- One transcription only, by one Claude agent from the images. **A second independent copy of the code words and of the clear texts has not been made.**
- The London telegram (LO14) has no glosses. It was aligned on the running clear text, and it carries many of the entries of class A.
- `hartjes`: the first letter can also be read *p*. `doloriche` has two letters added above the line. In SG05b the hour is blotted.
- `frealty` ("make do", doubtful) falls out of order.
- The clear texts were read to align the code words but are not transcribed in full here.
- **A second book.** Telegrams signed Matsuo (C09020076100 p. 13-14 and 15; C09020076200 p. 25-28) use other, mostly Portuguese, words. `alcovitar`, which Tomokiyo quotes from 1899, is one of them. Their clear texts are in the same files. No key was made.
- C09020075500 to C09020076000, and the end of C09020076100, were not opened. Our sweep of the archive notes many more coded telegrams and word-by-word sheets there.
