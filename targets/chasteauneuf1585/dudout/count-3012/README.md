# Count in words, by the key alone and with the slip (30 December 2026)

The folder counts the six-line block of view 41 in signs: 172 of 189 align. This adds a count in words, under
the maintainers' answer in #4889: a word that stands in a clear copy of the same message counts as read. The
slip on view 40 is such a copy. The alignment and the sign comparisons are minimumnz's, on the November
alignment by Brice Dudout and Satoshi Tomokiyo's table. This is a recount, not a new reading.

| Count | Key alone | Key or slip |
|---|---|---|
| Words, each of the three final signs taken as one word | 39 of 58 (67.2 %) | **50 of 58 (86.2 %)** |
| Words, the final three signs taken as one word | 39 of 56 (69.6 %) | 50 of 56 (89.3 %) |
| Words of the slip only, final signs left out | 39 of 55 (70.9 %) | 50 of 55 (90.9 %) |
| Signs | 172 of 189 (91.0 %) | 182 of 189 (96.3 %) |

No count in words reaches 95 percent. The count in signs does with the slip, but the bar is set in words.

**"Key alone" is not independent of the slip.** Tomokiyo's table comes from this dispatch, and later values were
found by setting the signs against the slip. The words *entrera encores* and *en soit* on line 2 are the
exception: the November values already spelled them when that line could not yet be matched to the slip.

**Read with the slip (11):** *je, bien, jamais, n'y, Royne, d'Angleterre, qu'ilz, pour, maintenir, du, Roy*.
Each stands on the slip at the place of the hole. In *jamais* and *maintenir* only the m is missing.

**Still open (8):**
- *poinct, et* (1.27-28). The second sign is filed as an ordinary r, which contradicts *et*.
- *l'on, dict* (4.27-29). The sign at 4.29 is filed as an ordinary l, which contradicts *dict*.
- *fort* (2.29-32). The slip shows *for* and a detached stroke at the end of the line. We do not see a plain t.
- The three signs after *Roy* (6.28-30). The slip has nothing for them.

**Two signs to look at again.** On the enlarged image 1.28 does not look like the r of 1.25: it ends in a loop
and lacks the small separate hook below. The sign at 4.29 has a thick lower curve, thinner in the eleven other l signs we compared.
If both are word signs, four more words count: 54 of 58, or 54 of 56 (96.4 %) with the final run as one word.
We knew the text when we looked, so the holes stay until someone without the text has compared the forms.

**Control.** Of 20 words read by the key and drawn at random (seed in `count.py`), all 20 stand on the slip at
the same place. Three differ in spelling: *asseuree*, *ceulx* and *edict* in the cipher. The last letters of
*asseuré* on the slip may themselves be *ee*. Since the key rests on the slip, this tests the word division and
the transcription of the slip, not the key.

**Limits.** The rule (`RULE.txt`, SHA-256 `7ac823a136116c8ee08226b1e5bb280737068662794d18f1b1da1a0fa42c9573`)
was hashed before the images were opened, but after the notes had been read, so the holes and their words were
known. An AI agent did the count and compared views 40 and 41. No person has checked it.

Files: `RULE.txt`, `decisions.tsv` (one row per hole), `count.py`, and `words.tsv`, which `python count.py` writes.
