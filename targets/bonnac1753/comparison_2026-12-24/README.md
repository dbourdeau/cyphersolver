# The partial readings of N° 43, 45 and 65 against their clear letters, word for word

Made on 24 December 2026 by one AI agent (Claude Opus 5.6); not checked by a person. The readings are those of 8 December, made before the clear letters were found, and are left as they were.

| grade | words | wrong, strict | 95 % interval | wrong, lenient |
|---|---|---|---|---|
| unmarked (« sure ») | 416 | **20 = 4.8 %** | 3.1-7.3 | 14 = 3.4 % |
| marked `[?]` (« probable ») | 39 | **6 = 15.4 %** | 7.2-29.7 | 5 = 12.8 % |
| unread `[...]` | 47 | no rate | | |

Strict counts a wrong ending (un / une, parlé / parler) as wrong; lenient does not. By letter, unmarked words: N° 43 1 of 36, N° 45 7 of 221, N° 65 12 of 159 (2.8, 3.2, 7.5 %). Marked words: 0 of 6, 6 of 21, 0 of 12.
Of the 501 words of the clear, the readings give 396 rightly and unmarked (79.0 %), 429 with the marked ones (85.6 %). The 47 holes stand for 47 clear words and three are left out without a sign (« vous », « Partisans », « qu' »).

## Causes (main cause of each of the 26 deviations; list in `verdicts.tsv`)

| cause | unmarked | marked |
|---|---|---|
| value of the key: false, too narrow, or one of several endings | 13 | 1 |
| the cipher itself says something other than the clear | 4 | 0 |
| copy of the number (suspected) | 2 | 1 |
| word forced by the context | 0 | 4 |
| the reader's tidying | 1 | 0 |

- **Key.** Values resting on one place failed: 500 « quatre » is « deux » here, 968 « posé » is « po » (Pol), 475 « imaginés ». A piece of a word next to an unread group was taken for a word: « d' » (vend), « mais » (Maisons).
- **Context.** Four of the six wrong marked words are smooth French that the cipher does not carry: « même » twice, « Messieurs », « ostensible ».
- **Copy.** « avis » for « zèle »: 83 copied at a line end in the fold, where 837 (ze) is wanted. The first copy had noted the doubt (« 837? ») and its reader had « zèle »; the later copy, from larger images, dropped the doubt.
- **Clear.** « toute la vivacité » (clear: sa), « la laisser » (le), « envoyée » (presenté), « et mais » (mais). Our reading follows the cipher there; the rule still counts it wrong.
- Of the 20 wrong unmarked words, 7 are named in the reader's own notes as odd or given « as decoded » (et; d', quatre; y, à; Cruningens twice), but carry no mark in the text.

## Limits

- Three letters of one correspondent, one code, one folder, and one reader model: this is not an error rate for our partial readings in general. N° 45 and 65 make 91 % of the unmarked words.
- The clear was copied by AI agents of the same family as the reader. The two copies agree word for word. The agent of this comparison saw the images of views 15 and 23 (N° 43 and 65: same words), not view 16 (most of N° 45).
- One agent wrote the rule, paired the words, gave the verdicts and named the causes; nobody repeated it. The rule was hashed (local hash, no third-party timestamp) before the clear texts were opened, but after the readings had been read.
- The clear is itself a decipherment of 1753, not the original letter; some of its words are underlined and one is completed in brackets, perhaps guesses.
- The intervals assume independent words; errors come in groups (five in the first lines of N° 65), so the true ones are wider.
- The cipher images were not at hand: the three copy errors are suspected from the two transcriptions and the key, not seen.
- Accents are ignored by the rule, in our favour: « à souffert » (N° 43) for « a souffert » is counted right.

## Departures from the rule

1. After the first run, equal pairings were settled by giving the words to the hole (« n'est [...] [...] qu'il »). No verdict changed; with point 2, the words left out without a sign fell from 8 to 3.
2. « vertus de [...] »: « de » was paired by hand with « du », against us (reason in `align.py`).
3. Words cut in the fold of the clear (po, vend, aur, i, quelqu, Cornab) were completed; « Cornabé » stands in full in the next letter. « main / tenant » and « Par(tisans) » were joined.
4. Seven holes face nothing in the table, but three of them are parts of words counted elsewhere (Pol, vend, Maisons) and one is « osent ».

## The 21 values of `key_additions_2026-12-23.tsv`

No other ciphered dispatch of Bonnac with a clear text is among our copies, apart from those the table was built on, so **they stay untested**. Three of the codes also occur in the two passages without a clear letter, and the words fit: N° 42 « ne rendissent pas une [374, justice] complète », « toute la vivacité imagin[375, able] »; 1 December « seule la [564, disposition] des sceaux ». That is agreement in sense, seen after the values were known, not a test. In N° 59 code 374 faces « juste », so « juste / justice » holds as one root. Codes 594, 375, 374 and 583 also occur in the dispatches the table was built on. The other sixteen occur nowhere else in our transcriptions.

## Files

`RULE.md` (SHA-256 d8e6c4bda7069ca85a8b6e5ea5ce7eb9d368fc74ac0e8bea6b7891905b49f95d, 23 December 2026 23:56:26 UTC), `align.py`, `alignment.tsv` (every word), `verdicts.tsv`, `count.py`, `RESULT.txt`.
To replay, from this folder: `python3 -I -B align.py .. ..` and `python3 -I -B count.py .. .. verdicts.tsv`.
