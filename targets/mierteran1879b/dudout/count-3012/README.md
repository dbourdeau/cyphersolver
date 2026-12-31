# Count in words with the clear copies of 1879 (30 December 2026)

The folder counted numbers, not words, and listed no text. Here the three telegrams are divided into words and counted twice: by the key alone, and with the rule of issue #4889 (a word that stands in a clear copy of the same message, at the same place, counts as read).

| Telegram | Cipher words | Key alone | Key or clear copy | 95 percent needs |
|---|---|---|---|---|
| T1 Mier y Terán, 19 July 1879 | 99 | 84 (84.8 %) | 98 (99.0 %) | 95 |
| T2 Treviño, 20 June 1879 | 67 | 49 (73.1 %) | 64 (95.5 %) | 64 |
| T3 Pacheco, 2 September 1879 | 10 | 7 | 10 | two holes at most |
| Together | 176 | 140 (79.5 %) | 172 (97.7 %) | |

**T2 has no margin.** It stands exactly on the bar. Its numbers were first copied by a reader who knew the clear copy, so a second reader copied them again (see below).

**The key of T1 was built from its own clear copy.** Its count by the key alone shows how well the table holds together. It is not an independent reading. The tables of T2 and T3 come from other telegrams (trevino1879 with the three numbers 62, 63, 68 of issue #4553, and pacheco1879) and were not changed.

## Rule

[RULE.txt](RULE.txt) was written and hashed before the words were divided and counted (SHA-256 `32e44de9abe3daa88ec36b02c68639cd4bf379ec384a2ab8819bfc52ba52f837`, kept locally, no outside time stamp). It is not a blind count: the clear copies had been read before.

By the key alone, a word counts only if every number is read without doubt, gives the right letter, and has that value supported outside the word. A number seen in one word only makes the word a hole. Two doubtful numbers of T1 (28 in *vapores*, 17 in *tripulación*) are settled by the blind second copy, which reads the same figures without doubt.

With the clear copy, the words on both sides must stand in the same order and at most one sure number may go against the word. In doubt the hole stays.

[words.tsv](words.tsv) has every word with its place, numbers, letters, decision and reason. [count.py](count.py) makes it again; [count_output.txt](count_output.txt) is its output.

## Holes that stay open

- T1 *quien*: the first number is 11 in one copy and 41 in the other, and the clear copy has *que*.
- T2 *que* before *me hallo*: the numbers give *rue*. The cipher has *en* before it, which the clear copy leaves out, so the place is not fixed on that side.
- T2 *se vienen*: the numbers give *je svcenen*, too far from the words of the copy.

If the letters that trevino1879 marks "from the table" were accepted without other support, T2 would have 55 of 67 by the key alone.

## Control

20 words read by the key were drawn at random (seed 3012). 18 are the same in the clear copy; the other two (*tan*, *en*) are not in it. A first draw gave 19 of 20 (*mal* is not in it). It was drawn again because a line number in the script was corrected, which added *tripulación* to the pool.

Of all 140 words read by the key, 131 are the same in the clear copy, three have another ending, and six are not in it.

## Where the cipher and the clear copy differ (added to the list in NOTES.md)

- T1: the numbers give *persona segura*; the copy has *personas seguras*.
- T2: the cipher has *en el estado en que me hallo*; the copy has *en el estado que me hallo*.

Five of the six words not in the copy are *línea Bravo* and *en tan mal*, where the copy shortens the sentence. We take it as a copy of the same message, because the rest runs word for word.

## Second copy of T2

A second AI reader copied the numbers of T2 from the images on 30 December 2026. It was given only the seven image strips, not the transcription, the key or the clear copy; the telegram's own clear words are on the page. It has 301 numbers, as the first copy, and 300 are the same. The one that differs is the first number of line 17, already marked as doubtful: 28 in the first copy, 78 (or 28) in the second. Both stand for *l* elsewhere in the telegram, and the word (*las*) was already counted from the clear copy, so the counts do not change. Like the first copy, it marks the first 33 of *conspiraciones* as doubtful. The second copy is in [second_copy_t2.txt](second_copy_t2.txt).

## Limits

The images were opened for the second copy of T2 only, and no person has checked this count. `profile.json` gives 302 numbers for T2; the transcription file has 301.

Prepared with Claude agents, for Brice Dudout.
