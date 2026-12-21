# prague1611 letter 3: what counts as agreement (written before the blind reading)

Written 18 Dec 2026 by the finishing agent (Claude Opus 5.5) before the blind reader was started. Hashed in
`PREREG.sha256` before the reader's report was opened. Nothing below is changed after the reading.

## The 17 places
Letter 3 (HHStA Familienakten 2-3, fol. 5r, image 11) has 17 holes in `reading/letter3_words.tsv` (upstream main
23c633451a): 15 words whose decipherment was read only with the decode in view, the word after "etliche" (cipher txl),
and code 15. The blind reader gets each place twice: the decipherer's German (P01-P17) and the cipher word (Q01-Q17),
under neutral labels, with comparison lines of the same decipherer's hand from letters 1 and 2 and their secure text.
The reader is not given the key, the decode, any earlier reading of letter 3, or the words we expect.

| place | German crop | cipher crop | word in the post-decode reading | frozen key output |
|---|---|---|---|---|
| n1 | P01 | Q01 (lam) | Von | ron |
| n9 | P02 | Q02 (yknsrfxꝛkl) | gemütlicher | gemtlicler |
| n10 | P03 | Q03 (qkltängimy) | versöhnung | uersömyfng |
| n20 | P04 | Q04 (elfm) | kein | krin |
| n26 | P05 | Q05 (txl) | Herrn | scr |
| n28 | P06 | Q06 (polwkg) | darbey | darbey (last sign doubtful g/q) |
| n30 | P07 | Q07 (15) | Malart (code 15) | (code) |
| n34 | P08 | Q08 (fm) | in | in (first sign doubtful f/h) |
| n58 | P09 | Q09 (yklnc) | gern | germx |
| n62 | P10 | Q10 (fnct) | ins | imxs |
| n73 | P11 | Q11 (torxzkl) | solcher | salcher |
| n80 | P12 | Q12 (hqpfknikm) | zu dienen | zudiemfen |
| n81 | P13 | Q13 (kl) | es | er |
| n83 | P14 | Q14 (kfmäl) | einer | einör |
| n105 | P15 | Q15 (pfklkm) | diesen | dieren |
| n108 | P16 | Q16 (eq̈mꝛiisq̈ykm) | künftigen | künlfftügen |
| n110 | P17 | Q17 (pfriklfls) | differirt | dilferirt |

## Route (b): the decipherer's German, read blind
Folding before comparison: lower case; ä ö ü to a o u; v to u; j and y to i; ß and long s to s; doubled letters
single; spaces, hyphens and abbreviation marks dropped; "dz" and "ds" stand for "das".
A place agrees when the reader's word, folded, is within this distance of the folded word above:
- words of up to 3 letters (von, in, ins, es): exact; for "ins" the forms "in das", "in dz", "in ds", "ins" all count
  (they are the same word);
- 4 to 6 letters (kein, Herrn, darbey, gern, einer, diesen, Malart): at most 1 edit (for code 15 either Malart or Molart);
- 7 letters or more: at most 2 edits;
and the reader gives its confidence as medium or high and does not say it chose the word from context against the
letter forms. A reading that fails any of these is "not agreed". A reading of another word with medium or high
confidence is "read otherwise" and is reported as a conflict.
A place agreed by route (b) becomes status `corrected` (the key gives another word; the decipherment of the time,
read blind, gives this one), which is the target's existing rule for such words.

## Route (a): the cipher signs, read blind
The reader's sign-by-sign transcription of the cipher word (Q crop) is put through the frozen table
(`verification/test1_frozen/freeze/table_v1.json`, `key/key.tsv`) unchanged. The place closes by route (a) only if the
output spells the word above exactly (folded) and the reader marks no sign of the word as doubtful (low confidence or
two alternatives). Such a word becomes `probable` (the key gives the word from the signs as read on the image).

## Code 15
The decipherer's name word (P07) agrees if it is within one edit of Malart or Molart, medium or high confidence.
The person (Ernst von Mollart) stays an identification from print in any case; the brief's condition is that code 15
stays a hole unless the identification is shown.

## Count
`scripts/words.py` unchanged in its rule (key or the decipherment beside it; `probable_open` and `open` are holes).
Letter 3 reaches the bar at 99 of 104 (0.952). Each place keeps its hole unless it agrees by (a) or (b) as above.
