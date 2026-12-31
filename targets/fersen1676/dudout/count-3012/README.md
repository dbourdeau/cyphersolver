# Count with the words of the time, 30 December 2026

A cipher word counts as read when it is written over the cipher or stands in a clear copy of the same message (Daniel Bourdeau, PR #4889, 29 December 2026).
The count by the key alone stays beside it. The reading, the transcriptions and the decipherment of 13 July are Gustav Fagerlind's (issue #3202), the key is
Viktor Kvant's (issue #1566), and the clear copy of 11 July and the postscript are Andrew Beling's (PR #3984). None of their files is changed.

| text | cipher words | key alone | key or words of the time | share | 95 percent |
|---|---|---|---|---|---|
| 10 July | 241 | 216 | 216 | 0.896 | 229 |
| 11 July, 116R | 143 | 123 | 143 | 1.000 | 136 |
| 11 July, duplicate, 117R | 143 | 131 | 143 | 1.000 | 136 |
| 13 July | 348 | 317 | **328** | 0.943 | 331 |
| 17 July | 378 | 343 | 345 | 0.913 | 360 |
| 19 July | 130 | 111 | 111 | 0.854 | 124 |
| postscript | 19 | 19 | 19 | 1.000 | 19 |
| all | 1,402 | 1,260 | 1,305 | 0.931 | |

`python3 -I recount.py` checks the list against the readings, the numbers and the key, and prints this table.

## How it was done

- **Rule.** [RULE.txt](RULE.txt) has the holes and the criterion. It was hashed before `contemporary_decipherment_0713.txt` was opened (SHA-256
  `45ecbefd6a0bdaeb3486dbc51aa4fc9c04e1aac4778a3c739cd8095d63fca014`; the hash was kept locally). The count is not blind: NOTES.md quotes parts of that
  decipherment, and the readings of 11 July already carry the words of their clear copy.
- **13 July.** [holes.tsv](holes.tsv) has the 31 holes: 14 are closed, 17 stay open.
- **17 July.** Only the first eleven cipher words have a decipherment. It closes *gestern* and *einem*. We had it only as quoted in NOTES.md.
- **11 July.** Andrew Beling closed these holes on 25 December. We compared both copies with the clear copy again and also find 143 of 143. The clear copy follows
  the duplicate. Where 116R has other words (*verbrand*, *troppen*, *alle*), its own numbers give them. Without those three, 116R would be at 140 of 143.
- **Control.** Twenty words of 13 July read by the key, drawn with `random.Random(3012)`: the clear has the same word at the same place in all twenty. This tests the
  alignment, not the key, since many code values come from the same decipherment.

## Words of 13 July where the clear disagrees with the key

Our rule takes them out of the new count, so it is 14 more and 3 less than the 317.

- *e*, before "sack" (118R L14): a stray sign that the published count takes as a word. The clear has "mit Sack und pack".
- *undt*, between "mensch[l]ich" and "muglich" (118R L04): the clear has "menschmöglich".
- *verbitterung* (118R L26): the clear has "Verbitterte gemüthe".

The key spells *undt* and *verbitterung* in full. If these two stay counted, the letter is at 330 of 348; if the stray *e* does too, at 331, which is exactly the bar.
So the letter is at the edge, and we do not say that it passes.

The key also gives two slips that the published count takes as read: *uberganangen* (13 July) and *gruesser* (duplicate of 11 July). The clear has *übergangen* and *größer*,
so both count here, but by the key alone they are doubtful. *Moscau* stands against "Muscovis" in the clear; we take it as the same name. For *sein* (118R L07), *so*, *der*, *sie*
and *seyn* no clear is legible.

## Closest open words

- *hertzen* (118R L30): the clear is whole, but the cipher has only *her* before the torn edge. Our rule allows two missing signs, and here four are missing.
- *mein* (118R L13): the clear is faint. *wird* (119L L04): 117 has no sure value.
- *ehrlichen* (118R L27): the clear copies the missing *n*.

To settle *mein*, *wird* and the torn edge, a person can look at images 118 (right) and 119 (left): https://sok.riksarkivet.se/bildvisning/R0003389_00118 and
https://sok.riksarkivet.se/bildvisning/R0003389_00119. We opened no image. No person has checked this count.
