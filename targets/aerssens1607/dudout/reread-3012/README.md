# Rereading of the letter of 13 March 1607 (30 December 2026)

BnF fr. 15952, Gallica views 116-118, ark:/12148/btv1b90609143. Images: source gallica.bnf.fr / BnF, read at full
resolution (18 tiles), not reproduced here.

## Result

| count | read | words | share |
|---|---|---|---|
| filed on 20 December | 431 | 473 | 91.1% |
| key alone | 437 | 474 | 92.2% |
| key, plus word codes whose word both readers see in the gloss (~7, ~24, 61: four words) | 441 | 474 | 93.0% |
| key, plus the same three codes at all their places (seven words) | 444 | 474 | 93.7% |
| **key, or the word written over the cipher in 1607** | **463** | **474** | **97.7%** |

The bar is 451 of 474. **The key alone does not reach 95%.** The text passes only with the words that the decipherer of
1607 wrote over the cipher, under the answer given at #4889 on 29 December 2026: such a word counts as read. 26 words are counted that
way (marked ° in the reading). Eleven holes stay open.

The total goes from 473 to 474: *treve*, *ne* and *à* are in the cipher and were missing from the reading; two *à*
(117 rows 20 and 26) stand only in the gloss and are taken out.

## Method

1. A Claude agent reread every row on the full-resolution images. The rule for new values was written and hashed before
   the images were opened (SHA-256 6de3dbe2f811ed26630efe1c5f9e516dd2fb7208e91a29a5a6372c1839d19ec6). This reader knew
   the filed transcription, key and reading, and the gloss stands between the lines: it is not a blind reading.
2. A second Claude agent read the gloss and the signs on 96 narrow strips (30 of them controls) and on 30 wide strips. It
   had no key, no transcription and no reading of ours.
3. Arbitration. A word that rests on the gloss alone is kept only if both readers read it there, matched by the order of
   the words and of the separation strokes. In doubt it is a hole. The rule was hashed before the second reading was
   opened (SHA-256 397451b387d258e683f656f4c0cde23efa1609f58d680a8fd3ec8e819722e8bf); its author had already been told which words were in dispute.

**Controls.** Of 30 words given by the key, the second reader has the same word at 27 (at 7 of them after matching by the
order of the line, because the gloss runs ahead of the signs), one letter more at 1 (*saines* for *sains*) and a part of
the word at 2 (*pour*, blotted; *desespoir*, which goes on in the next row and was not on the strip).

**Lost in the arbitration, 8 words:** *nostre* and *leur* (116 row 5), *leur* (116 row 18), *despescheront*, *huict* (116
row 23), *voudront*, *plus* (117 row 9), *guerre* (117 row 11). For *leur* (row 18), *huict* and *guerre* the place given to the
second reader was wrong, so it never saw the word. We see all three in the gloss, but they stay holes.

**Holes, 11:** those eight, the code 41 (two gloss words, *archiducz, espagnolz*, over one code), *le* at 118 row 7 (the
cipher has ~22 *la*, the gloss is blotted) and the group i + 77 at 118 row 9.

## Errors in our earlier reading

- Read wrongly: *differemment* (it is *different*), *partie* and *part* (*party*), *cest Estat* (*cest esté*, this summer),
  *dès ceste semaine* (*de*), *Ceste-ci s'accorderoit* (*Ceste treve s'accorderoit*), *souverainement* (*seurement*),
  *conjoincture* (*conjointure*), *effects* (*effortz*), *voulons esperer* (*aurons à esperer*), *ne prefereront rien* (*ne
  preparons rien*), and *charges*, which was left unresolved.
- Given as sure, though the key does not give the whole word (20 words): *leur* (three times), *chasque*, *huict* (twice),
  *invasion*, *party* (116 row 19, second), *deux*, *despescheront*, *voudront*, *contraints*, *longue*, *va*, *accorder*,
  *effortz*, *par* (118 row 2), *le* (118 row 7), *l'affection*, *l'extremité*. 14 of them are now read from the gloss, 6 are holes.
- The code 61 had been refused because our transcription of the gloss had "aydes" at 117 row 1. The image has *agentz*.

## Values

`values.tsv` lists the values this rereading supports, each with words read in full elsewhere in the letter, and those
it refuses. **`key.tsv` is not changed.** The proposed values come from one hand (Aerssen's), were found with the gloss in
view, and three contradict a filed value (pbar, ybar, Hbox). They were not tested on the letter of 9 March, which is in
the secretary's hand. The frozen test of 7 December 2026 and its files are untouched and do not cover these values.

## Files

- `words.tsv`: the 474 words, filed and reread, with the basis (key, gloss, hole).
- `arbitration.tsv`: 67 words (every filed hole, every word downgraded or corrected), both readings, the decision.
- `signs_changed.tsv`: the signs of those 67 words as seen on the image. Names as in `../transcription/`, plus: koppa (venus
  without a bar), venusbar, 4bar (4 with a bar below), H1bar, bbar, 6flat (flat-topped), 4vee, 4plain, xcursive, boxlines (box
  with inner lines), `=`; `[…]` doubtful.
- `values.tsv`, `controls.tsv`, `second_reader_narrow.tsv`, `second_reader_wide.tsv` (remarks in French, as written).
- `SHA256SUMS`.

## Limits

- Both readers are Claude agents. No person has checked this rereading.
- The transcription files and `decryption_v4.txt` are left as filed: only the 67 words were transcribed again.
- Places are those of the filed transcription; five are corrected (*leur* 116 row 18, *huict* 116 row 23, *guerre* 117 row
  11, *ceste* 118 row 1, *ces* 118 row 14).
- The letter of 9 March was not reread.
