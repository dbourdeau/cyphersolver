# Count in words, by the key alone and with the slip (30 December 2026)

The folder counts the six-line block of view 41 in signs: 172 of 189 align. This adds a count in words, under
the maintainers' answer in #4889: a word that stands in a clear copy of the same message counts as read. The
slip on view 40 is such a copy. The alignment and the sign comparisons are minimumnz's, on the November
alignment by Brice Dudout and Satoshi Tomokiyo's table. This is a recount, not a new reading.

| Count | Key alone | Key or slip |
|---|---|---|
| Words, each of the three final signs taken as one word | 39 of 58 (67.2 %) | **54 of 58 (93.1 %)** |
| Words, the final three signs taken as one word | 39 of 56 (69.6 %) | 54 of 56 (96.4 %) |
| Words of the slip only, final signs left out | 39 of 55 (70.9 %) | 54 of 55 (98.2 %) |
| Signs | 172 of 189 (91.0 %) | 185 of 189 (97.9 %) |

In words the block reaches 95 percent only if the three final signs count as one word or are left out. The count in
signs does with the slip, but the bar is set in words.

**"Key alone" is not independent of the slip.** Tomokiyo's table comes from this dispatch, and later values were
found by setting the signs against the slip. The words *entrera encores* and *en soit* on line 2 are the
exception: the November values already spelled them when that line could not yet be matched to the slip.

**Read with the slip (15):** *je, bien, poinct, et, jamais, n'y, Royne, d'Angleterre, l'on, dict, qu'ilz, pour,
maintenir, du, Roy*.
Each stands on the slip at the place of the hole. In *jamais* and *maintenir* only the m is missing.

**Still open (4):**
- *fort* (2.29-32). The slip shows *for* and a detached stroke at the end of the line. We do not see a plain t.
- The three signs after *Roy* (6.28-30). The slip has nothing for them.

**Two signs compared again, without the text.** Four of the fifteen words (*poinct, et, l'on, dict*) depend on two
signs, 1.28 and 4.29, which the folder files as an ordinary r and an ordinary l. A first count left them open, at 50
of 58. We cut 1.28 with ten signs filed as r, and 4.29 with eleven filed as l, shuffled them and gave them to a second
AI reader who had no text, no values and no places. The rule, written and hashed before, was that a form counts as
distinct only if the reader sets that image alone apart, sure or probable, and no other in the same way.
- 1.28 was set apart alone, **sure**: a curved stroke, a bar with hooks at both ends, a nearly closed loop at the right,
  and no separate small hook. The reader also put 3.5 and F1.8 in a group of their own, probable, because they lack the
  thin bar of the r; that is another difference.
- 4.29 was set apart alone, **probable**: a very thick lower curve, tied to the foot of the head by a slanting stroke.
  There is one example only.

The comparison shows that the drawings differ. It does not give the values: those come from the slip. If a maintainer
keeps 1.28 as r and 4.29 as l, the count goes back to 50 of 58.

**Control.** Of 20 words read by the key and drawn at random (seed in `count.py`), all 20 stand on the slip at
the same place. Three differ in spelling: *asseuree*, *ceulx* and *edict* in the cipher. The last letters of
*asseuré* on the slip may themselves be *ee*. Since the key rests on the slip, this tests the word division and
the transcription of the slip, not the key.

**Limits.** The rule (`RULE.txt`, SHA-256 `7ac823a136116c8ee08226b1e5bb280737068662794d18f1b1da1a0fa42c9573`)
was hashed before the images were opened, but after the notes had been read, so the holes and their words were
known. An AI agent did the count and compared views 40 and 41. No person has checked it, and no
person has compared the two forms.

Files: `RULE.txt`, `decisions.tsv` (one row per hole), `count.py`, and `words.tsv`, which `python count.py` writes.
