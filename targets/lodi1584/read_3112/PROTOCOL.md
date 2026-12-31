# Protocol, written and hashed before any sign was transcribed (31 Dec 2026)

Document: DECODE R119, ASV Segr. di Stato, Spagna 31, ff. 210r-212 (Englefield to the Cardinal of Como, 15 Nov 1584).

1. **Key.** `key_sheet.tsv` is copied from the period key sheet, f. 211r. No value is fitted to the letter.
2. **Signs.** Two copyists (Claude models, separate runs) copy the signs of every cipher line from straightened strips
   cut below the gloss. They use a shuffled plate of sign shapes with neutral names. They get no letter values, no key
   sheet, no gloss and no reading, and neither sees the other's copy.
3. **Arbiter.** Where the copies differ, a third reader (Claude model, also without key or gloss) decides from the same
   strips. Agreed signs stand. A sign it cannot decide is written `??`.
4. **Gloss.** A fourth reader (Claude model) copies the period interlinear gloss letter by letter from strips that show
   gloss and cipher, without the key and without the sign copies.
5. **Freeze.** `transcription.tsv`, `gloss.tsv`, `key_sheet.tsv` and `measure.py` are hashed (SHA-256) before the measure.
6. **Held out.** Pages 3 and 4 (lines 03-01 to 04-08). Pages 1 and 2 are the development part. The decoded text of
   pages 3 and 4 is not computed before the freeze.
7. **Measure, once.** Character agreement between the decoded signs and the gloss, both normalised (y/j = i, v = u,
   accents, spaces and points dropped; S.S.d and Ingh.ra expanded). Pass if agreement >= 0.85 and >= best of 200
   shuffled keys + 0.30 (values shuffled inside the classes letter, word and name; seed 15841115).
   Left out because the page has no gloss there: line 04-08 after its tenth sign, number 69 in 03-06, the signature 70.
8. **Reading.** Each cipher word is then listed as sure, probable, restored or unresolved. Two counts are given side by
   side: with the period gloss accepted, and strict (key and signs alone).

Known limits, stated in advance: the person who wrote this protocol (a Claude model) had already looked at the page
images, gloss included, to draw the strips; tails of gloss letters show at the top of some strips; the freeze is local
(no network), so the hash has no outside timestamp; no human has read the signs.
