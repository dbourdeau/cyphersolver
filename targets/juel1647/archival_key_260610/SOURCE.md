# Hannibal Sehested's cipher key in the Danish chancery's key register (Rigsarkivet, unit 260610)

Added 22 Dec 2026 by Brice Dudout with AI agents (Claude Opus 5.6, Claude Sonnet). This is a key of the period found in the archive and
applied to the p. 6 entry. It is not cryptanalysis. Nothing in the 8-64 table or on p. 5 changes.

## Where

Copenhagen, Rigsarkivet, TKUA, Almindelig del 3 nr. 112 "Chiffer", Arkivalieronline unit 260610: the bound register of keys that starts
at image 153, whose index has "Hanniball Sehested. p. 41". Image 181 right (id 48691656, p. 41) is headed "H: Stadtholder Hannibal
Sehesteds Ziffer" (the title word is read with some doubt); images 182 ff. continue its list. No image is committed; the archive's conditions of
reuse were not confirmed. The leaves carry no date.

## System

23 letters (A-Z without J, V, W) in three rows of the numbers 1-23. Row 1 (indices 24, 29, 27) runs A 1, B 13, C 2, D 14 ...; row 2 (30, 25, 31) runs
A 23 down to Z 1; row 3 (28, 32, 26) runs A 19 ... E 23, F 1 ... Z 18. An index number names the row for the letters after it. From 33 on
the numbers are sentences, places, offices and names.

## Order of work

1. The table and part of the list (65-96, 179-215) were transcribed by a fresh AI agent that had only neutral crops and was told to
   open nothing else. The table crops show part of the heading ("...l Sehesteds Ziffer").
2. The numbers of p. 6 are the repository's own transcription (`../transcription_hsehested.txt`, two passes), unchanged; 86 and the clear words come from its pass 1.
3. Rule, measure, controls and pass mark were written and hashed (`t1-sehested/FROZEN.sha256`) before the key was applied. The hashes were
   not posted publicly. (The manifest also lists `v171_table_blind.tsv`, a sheet for another target, not included here.
   Re-run: `python measure.py <repository root>` in that folder.) The author of the protocol had by then seen both sheet and numbers, and that the index numbers of the
   sheet occur in the passage; no letter had been decoded.
4. One measurement (`t1-sehested/RESULT.txt`), then a blind reader (`t1-sehested/BLIND-READER.md`).

## Result

`general uranrel torstenson`: 24 letters. Score -2.316 per letter; 5000 tables with shuffled rows: mean -4.372, best -3.125, none as
good. Of the 12,167 tables with rotated rows one scores higher ("ecleraluranreltorstensol", which shares two of the three rows). The
passage is too short for a held-out part. The blind reader chose the decode and split it into the same three words.

- 86 in the sheet: "de Swendsche hafuer onde tidninger" (the Swedes have bad tidings). The clear text goes on "fra": from General Wrangel.
- 208 in the sheet: "Rigens march" (Marshal of the Realm; the blind copy has "Rigens March ?"). The clear text before it: "kunde hand bliffue"
  (could he become).
- The two p. 5 passages of the same day speak of a man they "would gladly have as general" and who could become "Rigens Feltherre"; that is
  the same matter, in another cipher. It suggests who 124 is there, but nothing is claimed.

## After the measurement: image 6 at full size

The measurement was made on the earlier transcription and was not repeated. A copy of image 6 (unit 261585) was found afterwards. The
main agent, who knew the result, looked at it, and a fresh AI agent copied the lines without knowing why (`sheets/register_p6_blind.txt`).

- The second 12 of `32 12 19 8 12 23 6` is a **2** with an entry stroke; the blind copy has "2?|r|n". 2 is G in that row, so the word is
  "urangel" (Wrangel) with no repair. The key was not changed.
- "bb" and "bo" can be 66 and 60. In the key 66 is "de Suendsche söger en deel af Delmenhorst til Stifft Brehmen" and 60 "Oxenstierns faction er
  derimoed" (is against it). 60 was copied blind in `sheets/v181_list55-64_blind.tsv`.
- The clear Danish is now complete (`../transcription_hsehested_v2.txt`), and the entry reads as sentences.

## Doubts

- 66 and 60 have the shape of the letters bb and bo; the first transcription and the blind copy leave this open. The key register writes its 66 and
  60 in the same way, and the two entries fit the sense. They count as probable, not certain.
- The clear words were copied by one AI agent; "Res:" is the main agent's reading (the blind copy has "Rch|Kch").
- No human has checked the sheet or the reading.
