# Frozen plan: Camerarius's number-spelled words in the Uppsala copies E 379 G (14 Dec 2026)

Material. Uppsala UB E 379 G, DECODE R5041-R5136: nineteenth-century copies (one hand) of Ludwig Camerarius's letters to Axel
Oxenstierna, The Hague, 1625-1627. Clear Latin with cover names (Cyprus, Ptolomaeus, Menelaus ...) and words spelled in
numbers 1-120. In 53 records DECODE flags inline plaintext: a later pencil or ink hand writes the meaning over runs and
cover names. 19 records have no such gloss: R5048, R5050, R5052, R5053, R5055-R5063, R5068, R5069, R5085, R5088, R5123, R5124.

Key. `key_R5037.tsv`: the table headed "Chiffer för Camerarii brefvexling m. A. Oxenstj. 1623 o.ff." on R5037 f. 1r,
transcribed by us from the image as written (18 consonants in four rows 1-18, 60-43, 61-78, 120-103; six vowels in eight
boustrophedon rows 19-24, 30-25, 31-36, 42-37, 79-84, 90-85, 91-96, 102-97). It is a nineteenth-century reconstruction,
not ours. Nothing in it is fitted to the runs below.

Test (consistency, not held out: the gloss hand and the key are probably the same nineteenth-century worker).
- Runs from glossed copies (R5043, R5049, R5054, whatever pages are held), numbers transcribed from the image and the gloss
  written over them, in `runs_glossed.tsv`.
- `python3 decode_runs.py test runs_glossed.tsv`. Pass mark: pooled letter agreement >= 0.85 AND above the maximum of
  1000 shuffled keys (letter column permuted, seed 20261214). A miss is reported as a miss and the bare runs are then
  decoded only as a record, not read.

Then. Transcribe every number run on the held pages of the 19 bare records into `runs_bare.tsv` (numbers and the clear
words around them), decode once with the same key, and read each run in its Latin context. Strict read share = runs
whose decode, with at most one wrong or unread number, is a Latin word or name that fits the sentence, over all runs.
Exposure before the freeze: the three runs on R5048 f. 1r (seen while identifying the volume).
