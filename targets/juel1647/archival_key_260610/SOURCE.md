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

## Doubts

- `32 12 19 8 12 23 6` gives W-r-a-n-**r**-e-l. G is 2 in that row, so the second 12 stands for 2. Whether the figure 12 is in the register
  or is a misreading was **not** checked: api.rigsarkivet.dk did not answer on 22 Dec 2026. The word is marked as a repair and not counted.
- The clear Danish between the runs is only partly transcribed ("..." in the transcription), for the same reason.
- "60|bo": the repository reads the clear word "bo". Left as it is.
- No human has checked the sheet or the reading.
