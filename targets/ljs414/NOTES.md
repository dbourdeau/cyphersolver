# ljs414: words written in digits in the recipes of a Persian miscellany (Penn LJS 414, Iran, 1670)

Status: in progress. Probable key, decoded in part, not read (24 December 2026).

- **The held-out test failed.** Only the test on the glosses passed.
- **No Persian reader has checked anything here.** All copies and readings were made by AI agents. A Persian reader's opinion is requested.
- **The glosses are uncertain.** Two blind readers agreed fully on none of them.

Images: <https://archive.org/details/ljs414>, views n283 to n292 (pencilled folios 141-145 stand on n284 to n292); also OPenn, LJS 414. Public Domain Mark 1.0. None included here.

## The system
Each letter is replaced by a digit: its ordinary letter value with the zeros dropped (kha 600 gives 6, lam 30 gives 3). The digits run right to left, like the letters. One digit stands for two to four letters, so a gloss or the context has to choose.

**This is not a new system.** It has the same letter values as `targets/ljs441` (Penn LJS 441, 1562), whose key was worked out by Daniel Bourdeau. There, loops give the power of ten. Here no loops were seen.
The protocol was written without looking at that folder: an oversight in our search, found only when this folder was prepared.

## The eight groups (31 digits)
| View, line | Digits | Word | Grade | Why |
|---|---|---|---|---|
| 292, 3 | 563142 | nushadur, sal ammoniac | sure | 6 of 6; fits "half its weight of ... add"; the tiny word below was not read blind |
| 292, 2 | 63 | khall, vinegar | probable | 2 of 2; margin read *khall ya'ni sirka* by one reader, who said that sense helped him; the other did not read it so |
| 284, 7 | 13612 | ishkhar, potash or soda ash | probable | 5 of 5; the margin word read so only by the reader who knew the key (blind readers: *athar*, *athr*) |
| 283, 11 | 13112 | qalyab, an alkali | probable | 5 of 5 and fits "that has not seen water"; found after the tests; the word was not found in the dictionary pages searched |
| 285, 16 | 544 | namad, felt? | doubtful | one copy has 522; the context would suit namak, salt (542) |
| 285, margin | 62 | khar, donkey? | doubtful | perhaps a variant for line 9, "blood of ... and blood of a horse" |
| 285, 9 | 696 | - | not read | middle sign unclear |
| 288, 2 | 83215 | - | not read | the margin has *khall* or *fall* and *kurrath* (leek); *khall kurrath* would be 632215, two differences |

"Sure" is the model's grade. One sure and three probable out of eight: not a reading.

The "12" at the end of view 283 line 15 looks like an end mark. No group was seen on views 286, 287, 289, 290 and 291.

## Tests (protocol, key and word list hashed before views 284-287 and 289-291 were opened)
The idea came from views 283, 288 and 292, which had been seen. 10,000 keys with the 28 values shuffled; bar p < 0.01 for each test.
- **T1, glosses: passed.** Likeness between the digits and the encoded gloss: p = 0.0005 with the first blind reader's words, 0.005 with the second's. With the glosses as settled by the reader who knew the key, p = 0.0001, not independent.
- **T2, held-out groups (284 and 285, three groups of three digits or more): failed.** One exact match with the word list, p = 0.16, and that one (*al-sayr*) is not the word proposed above. The word *ishkhar* was missing from the list and was not added.
- Side figure, all six groups of three or more digits, views already seen included: three matches, p = 0.0002. Two of the three words are not the ones proposed. Not evidence.
- The protocol had said what T1 alone would mean: probable key, partial.

## Later observation, not a test: the stems
In *nushadur* and *ishkhar* the stems that cross the underline are exactly those of the hundreds (shin, kha, ra). On view 283 only the first 1 crosses, which gives 100, 30, 10, 1, 2: *qalyab*.
A blind agent measured the stems (`verification/stems`). They agree with the rule in these three words. The kha of *khall* is borderline, against the rule. The two of view 285 margin both cross, as *khar* wants. On view 288 none crosses, against *kurrath*.
The rule was seen on some of the same groups, so it proves nothing yet. If it holds, the stems do the work of the loops in LJS 441.

## Second search, whole volume (24 December 2026): no new group, so no new test
A second protocol (key, stem rule, longer word list with *ishkhar*, thresholds) was hashed before any further view was opened. Blind AI readers then went through the 335 other views, two to an image, about 1,000 px a page.
- Views 284, 285, 288 and 292 were hidden among them as a check: all four were found, with the same digits (285 line 16 read 544).
- A second blind reader sorted the 19 doubtful places at full size. **No other underlined group of digits stands for a word.** They are dates, degrees, sums, talisman inscriptions and scribbles.
- Nothing was measured. The key and the stem rule remain hypotheses, and this volume seems to hold no material to test them.
- Limits: crowded margins could hide a small group; no person checked.

## View 312: two words in invented signs, not the digit system
Two recipes for growing melons in a buried skull hide whose skull it is. The signs stand in plain sentences, and a violet hand has put small letters above them.

| Place | Signs, right to left | Violet marks, read blind (first choices) | Proposal |
|---|---|---|---|
| first recipe | I, dot, H, V with loops, H, H with two bars | k?, a or r, h?, r, d | ? + *mard*, man: doubtful |
| second recipe | cross, H with two bars, V with loops | d?, d, m | *adam*, human being: doubtful |

- Values if both hold: H = r, V with loops = m, H with two bars = d, cross = a. Three of the signs come back, and the values stay the same.
- The blind reader gave d twice and r (once tied with a) for the H signs, but m for the V only once. The first sign (perhaps *pir*, old, or *sar*, head) is open, and so is the small oval after the first word.
- Noticed after the sweep, by a model that knew the sentence: a lead, not a test. The sweep asked for digits, so other words in signs may have been missed.

## Transcription doubts
- 285 line 16, digits 2 and 3 - read: 4 4; checked: image; copy B has 2 2
- 285 line 9, middle sign - read: 9; checked: image; could be 6, 2 or 7
- 283 line 11, first 1 - read: 1; checked: image, decode; copy B notes that it may be a closing bar

## Prior work searched
- 24 December 2026: this repository, its issues and pull requests: nothing on LJS 414. `ljs441` has the same letter values.
- Penn's record on archive.org speaks of astronomy and astrology, not of recipes or cipher. A few web searches found nothing on code in this volume.
- DECODE searched for Persian, LJS, Kislak: no record
- **Not consulted**: the OPenn page (connection dropped), Persian catalogues, and studies of code in Persian alchemy.

## Remaining gaps
- 285 line 9, middle sign - blocker: illegible
- 288 line 2, digits clear but no word that fits - blocker: too-short
- the glosses of views 284, 285, 288 and 292, for a reader of Persian - blocker: workable
- view 312, first sign of the first word, and the violet marks, for a reader of Persian - blocker: workable

## Escalation

- [x] siblings - the whole volume was searched on 24 December 2026, no other digit group stands for a word; `ljs441` has the same letter values.
- [ ] clear-pages - the notes beside views 284, 285, 288 and 292 need a reader of Persian.
- [x] known-keys - the letter values of `ljs441` applied; the key is probable, one of two tests failed.
- [ ] print - Persian catalogues and studies of code in Persian alchemy not consulted.
- [ ] key-rebuild - not possible from eight groups; needs more groups.
- [ ] retry - after new groups or a specialist's reading of the notes.

## Files
`transcription.tsv`, `key.tsv`, `decryption.tsv`, `reading.md`, `translation.md`. In `verification/`, as they were made and partly in French: protocol, word list, script and result, the two copies of the digits, the two readings of the glosses, the stems. The script expects its own folder as working directory.
`verification/second_search/`: second protocol, word list, unused script, the four sweeps, the sorting, the blind reading of view 312.
The hashes are local, with no outside time stamp:
- `PROTOCOLE.md` f63d6b91baea122c1da632a284f5447c7a7fdc0272790c1e98e98b2962e37a19
- `lexique.txt` f9d4093ce115c0aa950db254ee0705a5580645fc7e35b9d666b459e3e2b10d91
- `digits_a/groupes.json` 504296852a3b192bec7cac8e6fdd48fd7dd68f9f329c73664cf6a462686461b8
- `digits_b/groupes.json` b368e7da2e84a382f1d32eb0f399100fcfcebc67813af5a52dea307236c1d106
- `glosses_a/lecture.json` 07f2642c872426ac758d9c5bf4abf8205019e4f97eb4f1d2300737ee99f5a82e
- `glosses_b/lecture.json` fa88b3d18210abd099e94f766d9209264cebbbfb00739a0978a8093e875bd7d6
- `essai.py` 63ebf3ec5d17a2d03bb0784b36823fd427331c567cb1555b739145eb231811c5
- `resultat.json` 573755a3d0ed4b3e1daf4f4b5a0afe4e621af06e255a858ebd134f94e7c99a7e
- `PROTOCOLE-2-hampes.md` 381d6bc7af3e75413cd7f806906848c3e5c33871e1ede44d703b9492b135fb90
- `stems/hampes.json` e7dbd5acaee838f136a66683943c4654a74a4d51629672236c255f761a79f5d2
- `second_search/PROTOCOLE-3.md` ca90bbc82fa2b326dd34cbab363e8bdd682167781d748e8ea996dbf754ce0cc1
- `second_search/lexique-2.txt` 2c92563ab4977abab29149f506c14152d94fc773626c41b9e26df8c940c4181d
- `second_search/mesure.py` e6f75f0a48c21562e150dd7f43f721f601262055e743324918d913ea4938e3d1
