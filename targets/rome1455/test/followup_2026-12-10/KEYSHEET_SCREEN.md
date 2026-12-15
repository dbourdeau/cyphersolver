# Tests A and B of PROTOCOL_v2 (run 10 Dec 2026): both missed

Plan: `PROTOCOL_v2.md` (stamped 10 Dec 2026 04:07:33 GMT) and `PROTOCOL_v2_amend1.md`. The amendment adds the
shuffled-key null for a sheet's agreement and names the four further letters. It was written before any key sheet or
letter was opened and stamped at 04:43:54 GMT (`MANIFEST_v2a.sha256`, `.tsq`, `.tsr`); `python verify_v2.py` checks
both stamps and their signatures. The images were fetched from DECODE from 04:44:37 GMT, 43 seconds after the second
stamp (a first attempt at 04:07:56 GMT had returned no images); that order rests on the file times of the downloads.
The work was done by an AI agent (Claude Opus 5.5). No image is included (DECODE material, licensed).

## Test A: the Sforza key sheets. Miss: no sheet carries family E's alphabet
- Screened: all 208 key records of ASMi Carteggio Sforzesco cart. 1591 (64), 1597 (115) and 1598 (29) on DECODE,
  every record with at least one image (`keysheet_screen.tsv`, one row per record).
- Cart. 1591 and the numeric sheets of cart. 1598 are key books of the 16th to 18th century (syllabic tables and
  numeric codes); they were set aside on sight. Every other sheet (cart. 1597 and the early sheets of cart. 1598) had
  its alphabet row read at full size for family E's marks: a = o or T, e = the bar with a dot above, i = the infinity
  sign, o = the looped e, n = the reversed c, s = beta.
- None carries that alphabet. Antonio da Trezzo's key (1458-60, R5330) and Bartolomeo da Recanati's (1458, R5332)
  share the family's style (T, inverted T and pi among their signs) and have T among their a-signs, as family E does,
  but pi and the inverted T carry other letters than in family E, and neither has its e- and i-signs; the key "cum oratoribus Romae" (R5409), Nicodemo's (R5318) and Jacopo Calcaterra's (June 1453, R5356) have
  a-signs other than family E's.
- The closest sheet, R5379 (cart. 1597), was compared shape by shape with the 29 frozen shapes; five of them occur
  on it. Two carry the letter family E gives them (T and the o-sign, both among its a-signs; its o-signs have a short
  stroke, which family E's sign list would label s, so this count is generous) and three carry another letter (the
  infinity sign, the barred b and pi). Over 10,000 shuffles of its letters among those five shapes (seed 20261210)
  the mean is 0.81 and the maximum 2; 10% reach 2. That is below the RELATIVE mark (8) and the MATCH mark (15): no
  match. `python match_null.py <table>` reproduces this from a table of the sheet made from the image and kept
  locally: the sheet's values are DECODE material and are not copied here.
- Not screened: R5380 (cart. 1597 no. 80), filed on DECODE as a cipher record, not a key, but described in
  `../../../sforza1597/split1310.py` as possibly a key-sample sheet (repeated sign groups with numerals).
- So no key sheet confirms or contradicts any value under test. The same holds for the values added after the freeze
  and graded sure (8 = e, 1 = g, r = g, x = o, p+ = m, f = q, dia = q, k = g): they all still rest on the four letters
  only.

## Test B: further letters. Miss: none of the four is in this key
The four unsorted letters next to these in cart. 1598 (nos. 62, 64, 65 and 66; family Z of catalogue 1311) were looked
at whole and enlarged:
- no. 62: Italian in clear with cipher passages, dated 1452 in its last line; the signs include numerals, # and other
  shapes in another hand. Not family E.
- no. 64: a Latin letter whose cipher is built of p-like signs with marks. Not family E.
- no. 65: a short slip in a different alphabet (H, A, a flat-topped n and other shapes). Not family E.
- no. 66: a letter wholly in cipher, dominated by b with superscripts, bars and plus signs. Not family E.
No held-out letter was found, so nothing was transcribed or decoded. The other unsorted records of cart. 1598 were not
screened in this test.

## Seen and inferred
Seen on the images: the alphabet rows and holders' names quoted above, and the alphabets of the four letters.
Inferred: the dating of cart. 1591 and of the numeric sheets of cart. 1598 by their form and hand.
Credit: the key sheets and letters are DECODE records of the Archivio di Stato di Milano (owner Mark Knowles; DECODE,
the database of the DECRYPT project, Héder and Megyesi 2022).
