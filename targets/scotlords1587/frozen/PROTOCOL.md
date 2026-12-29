# Protocol, BnF fr. 15972 ff. 40r-41r (catalogue 13079), written 28 Dec 2026 before any computation

Observation made by eye before this protocol: the interlinear decipherment written in the period
runs ahead of the cipher rows (the clear is written in a smaller hand and fills fewer lines),
so the cipher rows at the foot of f. 40r, f. 40v and f. 41r that carry no interlinear text
seem to be covered by the gloss written above earlier rows. This protocol tests that.

Key: S. Tomokiyo's published table (Cryptiana, henryiii.htm, image henryiii_Scotland.png),
carried over to our shape labels in key_tomokiyo.tsv. Nothing added from the measured rows.
Codes not in his table decode to '?'.

Measured portion (cipher rows with no interlinear text):
- f. 40r, cipher rows 11-16
- f. 41r, cipher rows 18-21
Reference: the period gloss for the same text, copied from the image (ref_gloss.txt):
f. 40r from "tout le monde" to "payez"; f. 41r from "d'avec les Espagnols" to "regaigner".

Metric: letters a-z only, accents and apostrophes dropped, i/j and u/v merged.
Character agreement = sum of matching blocks (difflib.SequenceMatcher, autojunk off) / length of reference.
Controls: 200 keys made by shuffling the values of the letter labels among themselves and the values
of the code numbers among themselves (seed 2812).
Criterion fixed now: agreement >= 0.85 AND >= best control + 0.30. Word agreement reported, not decisive.
One measurement only. Deviations will be stated.
Caveat stated now: the measured rows were looked at while sorting sign shapes; the test is not blind.
The reference (gloss) is independent of the key.
