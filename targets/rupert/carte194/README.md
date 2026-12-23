# The "King's Cipher" of MS. Carte 194 (Bodleian Libraries)

23 December 2026. This is a key with checks. It does not read any new letter in full.

**Credit.** Michael Webb, Bodleian Libraries, transcribed the table from Oxford, Bodleian Libraries, MS. Carte 194, ff. 12v-13r
(headed "King's Cipher"), and noticed the letters in the Carte papers that go with it. Neither is our work. He told us that he has
not looked for decipherments of the time. `key_carte194.tsv` gives his values as he wrote them, queries included (one stray space
removed, at 360). We have not seen
the leaf. No image is reproduced here.

## Is it already public? In part

It is the same cipher as this folder's key 118, "Cypher for Ormond & Prince Rupert", BL Add MS 72438 ff. 59-60 (DECODE R8655,
images restricted). `compare.py` writes the comparison to `comparison.tsv`.

| Part of the table | Against what was public |
|---|---|
| Letters 1-80 | 80 of 80 the same as `../keys.py` |
| Nulls 81-90 | 10 of 10 the same |
| Words | 206 in Carte 194. For 48 the group already had a value in Tomokiyo, Newby, Carte 1739 or HMC 1870. For 158 we found none in those four |
| Numbered words | all 137 fall in the initial-letter bands noted in `../keys.py` for R8655 (Ulster under V/U, Chester under W, presumably as West Chester) |

Tomokiyo already gives the leaves of the BL copy and the letters of 1644-45 in this cipher. Lois Newby rebuilt part of the table from
Folger X.c.125 without a key. Not consulted: J. Macadam and I. Roy, "'Wilmot's blots' and Cavalier plots, June 1644",
*The Seventeenth Century* 36/4 (2021), 579-596, <https://doi.org/10.1080/0268117X.2020.1792337>. Its abstract, seen in a library
catalogue, says that it describes the key of two letters to Rupert of June 1644. That may be this cipher, so the 158 words are "not
found in four sources", not "unpublished".

Where the sources differ from Carte 194:

- **c4**: blank in Carte 194. The gloss of the time printed by Carte (1739, p. 95) has *for*, and so has Tomokiyo.
- **421**: Carte 194 has *Wilmot, Lord*. HMC 1870 and Tomokiyo have *will*. See below.
- **k2**: *on*, with Newby. HMC prints the gloss "in l:".
- **m3, p3**: *till*, *were*. Newby has *she*, *with*. She also has 224 *know* (Carte 194: 244), 223 *Marquess of Hertford* (not in Carte 194)
  and 71 = T (X in both key sheets).
- **100**: listed without a word. HMC glosses it *Army*, which is 106. Probably a slip in the letter or the print.

## What the word list changes

**Charles I to Rupert, Buckingham, 25 June 1644** (HMC, *First Report*, 1870, Appendix, pp. 5-6, printed with its decipherment). Near the end
the print has `241 e2` resolued `n1 c2 354 32 76 59 79 32 12 4 k2 421`, glossed "King hath resolued to doe P. R. justice in l: will",
followed by "wch cannot be done with safty to this Army untill P. R. send to Kinge general goring". With Carte 194, `k2 421` is **on Wilmot**:

> King hath resolved to do Prince Rupert justice **on Wilmot**, which cannot be done with safety to this army until Prince Rupert send to
> the King General Goring.

The gloss "will" may be a short form of the name, as "Rp" and "pr" are for Rupert in the same letter. This corrects two words of a letter
already deciphered. We searched the web and Gardiner's *Great Civil War* I (OCR) for the corrected sentence and did not find it. Google
Books refused our queries, and the article named above, the likeliest place, was not read.

**Charles I to Rupert, 11 July 1644** (`../charles1644_reading.txt`, "concerning [422] and Generall Goring"). Carte 194 has no 422. Its
nearest entries are 421 *Wilmot, Lord* and 425 *your*. The same two men stand together in the letter of 25 June, so 422 is
probably Wilmot, by a slip of one or a different number in another copy. This is a **conjecture**. The reading file is unchanged and
the group still counts as a hole.

**Digby to Rupert, 27 October 1644** (catalogue 8841). `k4` = *or* is now in a key of the time, where it rested on Newby's reconstruction. The
run becomes `e . . . OR SIX . . DAYES .` The word before *or* is still broken, and the files are unchanged.

## Test on the unread texts of 1643-1645

`PROTOCOL.md`, the key, the texts and `test_key.py` were hashed in `FREEZE.sha256` before the single run (`results.json`).

**The registered test is void.** It required both long controls to come out FITS. Digby 1645 did. The letter of 25 June 1644, certainly in this
cipher, fell just under the English floor (-2.608 against -2.467), because the floor was drawn from clean print and the letter has slips.
We have not changed the threshold and run it again. The figures below are description only.

| Text | Letter groups | Score | Highest of 1,000 shuffled keys | Shuffled keys at or above |
|---|---|---|---|---|
| control: Digby to Ormonde, 26 Sept 1645 | 133 | -2.366 | -3.638 | 0 |
| control: Charles I to Rupert, 25 June 1644 | 155 | -2.608 | -3.850 | 0 |
| control: Charles I to Rupert, 11 July 1644 | 14 | -2.324 | -3.018 | 0 |
| control: Digby to Rupert, 27 Oct 1644 | 9 | -2.608 | -2.558 | 1 |
| Trevor to Rupert, April 1645 (R8433) | 55 | -4.537 | -3.615 | 728 |
| Maurice to Rupert, 7 July 1645 | 22 | -3.558 | -2.861 | 228 |
| Digby to Goring, 4 July 1645 (4703) | 51 | -3.835 | -3.244 | 213 |
| Digby to Culpeper, 12 Aug 1645 (4704) | 57 | -3.940 | -2.986 | 460 |
| SP 106/10 f. 251, Sept 1645 (R931), the clear "1645" counted among the groups | 64 | -3.480 | -3.260 | 37 |
| outside the dates: Add MS 72438 f. 9, 1646 | 107 | -4.244 | -3.696 | 288 |
| outside the dates: f. 10, 1646 | 249 | -3.958 | -3.538 | 108 |
| outside the dates: f. 104, 1646 | 93 | -3.928 | -3.724 | 31 |

None of the unread texts beats its shuffled keys, and none gives English in `results.json`. Nothing here suggests that any of them is in this
cipher. For Trevor, Maurice, f. 9, 4703 and 4704 this repeats what the project had already recorded with the letters alone. What is
new there is only that the words do not help either.

## Letters to look at in Oxford

No images and no transcriptions are held here. Folios as Michael Webb gives them.

| MS. | Letter | Cipher |
|---|---|---|
| Carte 7/3, ff. 409-410 | Digby to Ormond, 10 November 1643 | this one, he reports that the key works |
| Carte 9/3, ff. 513-514 | Ormond to Digby, 13 March 1644 | this one, he reports that the key works |
| Carte 9/3, ff. 402-403 | O'Neill, with a deciphered copy | named by him with these |
| Carte 9/3, ff. 445-447 | Digby, 8 March 1644 | named by him with these |
| Carte 9/3, f. 476 | Trevor | another cipher, unknown |
| Carte 9/3, f. 487 | to Radcliffe | another cipher, unknown |
| Carte 9/3, f. 554 | Clanricarde | another cipher, unknown |

If the letter of November 1643 is in this cipher, the cipher is older than 1644, the date usually given.

**Hypothesis.** Catalogue 905, Charles I to Ormond, 15 December 1644 (Clarendon State Papers, calendar no. 1815, "In cypher, not
decyphered"), has the right writer, recipient and date for this key. Nobody has compared the two, and Digby's coach also held a key with Colonel
Barry, who carried that letter.

## Files

`key_carte194.tsv` the table. `compare.py`, `comparison.tsv` the comparison. `PROTOCOL.md`, `FREEZE.sha256`, `test_key.py`, `texts/`,
`results.json` the test. The two OCR files it needs are on archive.org (`memoirsofprincer02warbuoft`, `memoirsofprincer03warbuoft`), with
hashes in the protocol. The two long controls were checked on the page images of Carte 1739 (pp. 91, 94-95) and HMC 1870 (pp. 5-6).
