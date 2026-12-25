# Protocol 2: the 93 proposed values against the marginal decipherment of AGS EST,LEG,1430,174 (Binasco to Philip III, 20 March 1600)

Written 23 December 2026, before any group of no. 174 was transcribed and before its margin was read.
Seen before: the PARES record; one browser screenshot of page 1 at 0.7 scale (margin written, not read); thumbnails 170 pixels wide of the four images. The record's summary (Finale, Corsicans recruited by the Venetians against the Uskoks of Fiume and Trieste, nobility given to the cardinal of San Marcello) is known.

1. Frozen: key.tsv (295 values) and key_proposed.tsv (93 values), as in commit 5b843ae0baf.
2. Cipher: transcribed from crops with the left margin cut off, by the agent who made the key, then a second time by a new agent given the crops and the notation only. Differences are settled on the crop. cipher174.txt is then frozen.
3. Only after that is the margin opened. It is transcribed (gloss174.txt) from the image; what cannot be read is written [...]. Then frozen.
4. Alignment (align2.py): the frozen key alone places each group on the letters of the gloss. A proposed code counts as a gap there, so the proposed value has no part in the placing.
5. A proposed code is tested where it stands between two groups that both have a frozen value and are both placed (similarity >= 0.6). The gloss letters between the two are its true value at that place. Right: similarity to the proposed value >= 0.7 after spelling is levelled (u/v/b, i/j/y, c/z/s with cedilla, h dropped, double letters single). Everything else is wrong, never "nearly".
6. A code is confirmed if more than half of its tested places are right, refuted if not, and untested if it has no such place.
7. Pass for the list: at least 8 codes tested, at least 70% of them confirmed, and more confirmed than in the best of 200 shuffles of the 93 values inside their classes (signs, dotted, undotted; seed 20261224).
8. Pass: confirmed values are listed as tested, apart from the rest; the untested ones stay proposed. Refuted values are marked refuted. Fail, or fewer than 8 codes tested: no value changes status, except that refuted ones are marked.
9. key.tsv is not changed in any case. No. 168 (3 February 1600) is read only if the list passes; it is then measured with measure.py, bars of PROTOCOL.md.

Weakness known beforehand: the agent who proposed the values also makes the first transcription and the gloss. Hashes stay on this machine.
Added before freezing: abbreviations in the gloss are written out in gloss174.txt (V.M. = vuestra magestad). align2.py was tried first on vivas1603 pages 3-4 with 44 known values played as "proposed": 24 tested, 22 confirmed, best shuffle 5.
