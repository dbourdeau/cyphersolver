# How the key was obtained and tested

## From the cipher signs alone

The transcription was fixed before any decoding. It has 55 kinds of letter sign and 19 codes. A program then assigned a letter, or nothing, to each kind of sign, using only page A (image 12) and a statistical model of 17th-century German built from texts by Grimmelshausen and Guericke. It did not use codes, clear words or spaces. Signs with two dots were treated as the plain sign.

| Key | Words spelled on pages B and C, not used in the fit | Agreement with the glossed letters of 1643 |
|---|---:|---:|
| The key as first fixed, page A only | 66 of 130 | 207 of 243 |
| A later run of the same program, page A only | 106 of 130 | 225 of 243 |
| Extension over the whole text, no value set by hand | 116 of 130 | 227 of 243 |
| Final key | 127 of 130 | 227 of 243 |

The later run found a better solution than the first. The first had missed one linked pair, b = h and n = c. On pages B and C the first key's letters fit German far better (−2.46 per letter) than the same values dealt at random (−5.99 on average, −4.55 at best in 2,000 deals).

Reading for sense then changed seven values: lambda = tt, qlong = ae, venus1 = x, and four rare signs taken as nulls (merc1, qbar, loopbar, 5bar). It also settled spelling: ll and ff for single letters, v, y, j and the umlauts.

Some phrases from the earlier partial reading were known before this work began. They were not used in the fit, but the final reading was not made in ignorance of them.

**Grades in [key.tsv](key.tsv).** A: given by the fit or its extension, and found in three or more different exact words (38 signs). B: two words, or a value the fit did not give (5). C: proposed only (12, of which ten are nulls).

## The glossed letters in D 4 Nr. 113/9

Fol. 2 and fol. 5 ([image 2](https://digitalisate-he.arcinsys.de/hstad/d_4/113--9/hstad_d_4_nr_113--9_002.jpg), [image 3](https://digitalisate-he.arcinsys.de/hstad/d_4/113--9/hstad_d_4_nr_113--9_003.jpg)) are letters of November 1643 with ciphered words. Someone wrote the clear text above them at the time. A note on fol. 5 calls the alphabet, as we read it, "obristl. Willichs Alphabeth".

We matched 250 signs to the glosses ([gloss_113_9.tsv](gloss_113_9.tsv)). Seven have an uncertain shape and are not scored.

| Key | Same letters exactly | Period spelling allowed |
|---|---:|---:|
| As first fixed, page A only | 194 of 243 | 207 of 243 |
| Final key | 216 of 243 | 227 of 243 |
| Final key, with F = v added | 221 of 243 | 232 of 243 |

"Period spelling" treats u/v, i/j/y, umlauts and double letters as equal. F is a sign on fol. 5 only. Its value comes from the gloss, so the third row is not an independent result. The same values dealt at random reach about 13 on average and 91 at most in 20,000 deals.

What does not agree: the r sign is glossed e three times (the cipher has "Canzlar"), p stands for ff twice on fol. 5, qlong is a on fol. 2 where we read ae, and four single cases. So this is the same letter alphabet, but not proof of an identical key.

Limits of the test. The signs were read with the gloss in view. Our own records show that the final key was fixed before these images were opened, but nobody outside has certified this. A second reader aligned the same lines separately; scored by whole groups, with every difference counted as a miss, the final key matched 10 of 24 groups on fol. 5 and none of 12 on fol. 2. Ten of those misses are one letter off, such as "bestelt" for bestellt. In three others that reader had misread the gloss, and the cipher gives the word: vbermorgen, Homberg, Kelsterbach.

<a id="nulls"></a>
## Nulls

Version 1.0 interpreted 19 sign types as nulls, covering 399 of 1,715 occurrences. The two original thresholds below still use the evidence then available. The fair-copy check gives the later evidence for each type. [Null collation](witnesses/nulls.tsv)

- **Shown by the glosses (5 signs):** hash, tri, o, venus2, +. Each stands in a glossed word where the gloss has no letter for it.
- **Not shown there, but needed by 47 words (4 signs):**

| Sign | Words that need it | Evidence in the text itself |
|---|---:|---|
| dblbar | 31, and one more with g | The first fit on page A already gave it no letter. On pages B and C it stands inside 22 words; 21 are spelled exactly. |
| g | 8, and one more with dblbar | Also a null in the first fit. |
| i | 4 | Also a null in the first fit. |
| merc2 | 3 | The first fit gave n; only the extension makes it a null. Weak. |

- **Conflicting:** p. On fol. 2 a similar sign has no letter, on fol. 5 it stands for ff. In this text ff has its own sign, a p with a bar. One word here depends on p (bruder).
- **The rest** occur almost only between words. They are kept visible in [decryption.txt](decryption.txt): 154 signs between words are marked as unverified.

If no null at all were allowed inside a word, 132 words would remain.

<a id="todenwarth"></a>
## Todenwarth's letters of 15 and 22 November 1643

Cyphersolver publishes the ciphered words of both letters as sign labels ([15 November](https://cyphersolver.com/todenwarth1643.html), [22 November](https://cyphersolver.com/todenwarth1643b.html), catalogue 2031). We applied our final key to the labels. Two labels seem to cover two shapes each: r (our r and hook) and z (our 2 and W).

- **22 November: probably the same letter alphabet.** Among 5,000 random keys given the same freedom, none fits German as well. A later check (10 December 2026) fixed the map from the label descriptions before decoding: five consecutive signs of D17 give "koste" where the gloss has *kosten*, and five of D6 give "istia" in *amnistiam*. None of 20,000 random keys or 20,000 shuffled label maps did as well. No group is read from its first sign to its last. Proposed words: D2 "halben" and D7 "nicht" are the stronger, D3 "ain" and D12 "es" the weaker. D2 does have a damaged gloss, read *‹s›elbs*.
- 3 = k fits here, not o as in the published partial table. Whether the triangle is a null in this letter is open: these labels cannot tell it apart from the other special signs.
- **15 November: a different table.** Our key does no better there than random keys.

We have not seen either image. Someone with access to the scans should check the labels. Every value is in [comparison_22nov1643_decoded.tsv](comparison_22nov1643_decoded.tsv). The signs i and l stand next to proposed words here, not inside glossed words, so this letter does not show them as nulls. The pre-collation conservative count stays at 176. If they were accepted as nulls it would be 180 with i alone, 177 with l alone, and 181 with both (an earlier version of this page said 180 for both).

## Sheets that are not the key

- D 4 Nr. 206/6, images 61-62: an alphabet for Landgrave Georg dated 1658. Of twelve signs it shares with this text, three have the same value.
- D 4 Nr. 127/2, image 10: a number table sent with a letter of 1636. It has none of these signs.
- D 4 Nr. 239/1 was looked at only in part (images 1-8).

## Version 1.1.0 and the clear witnesses

The fit, the word division, and the two original inclusion thresholds predate identification of HStAD E 8 A Nr. 212/2. A separate transcription of the fair copy and draft was fixed before they were compared with the published word list. The fair copy supports 217/223 internal and 172/176 conservative word forms. These figures allow period spelling, digit notation and joined words. All weak readings, grammatical differences, and later corrections to the witness transcription are traceable to individual slots. [Witness comparison](WITNESSES.md) · [Accuracy counts](witnesses/accuracy.json)

The glossed page dated Gießen, 8 April 1644 supplies an additional check on the letter alphabet. The November 1643 figures above keep their original denominator. The four April samples are published separately. [April samples](witnesses/gloss_033.tsv)
