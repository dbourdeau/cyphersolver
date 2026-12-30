# Count with the period decipherment, 30 December 2026

The counted text is the bare duplicate of the letter, ff. 116v-117r. The original of the same letter, ff. 126v-127r of the same volume, has a decipherment of the time between its cipher lines
(Gallica f208-f209). A word written over the cipher, or standing in a clear copy of the same message, counts as read (Daniel Bourdeau, answer to #4889, 29 December 2026).
The transcription, the key (taken from that decipherment) and the reading are the work of William L. L. Williams V. We only read the decipherment again and recounted.

| `python count.py` | Words of 167 | Share |
|---|---|---|
| key alone (`docs/_replay.py`) | 149 | 89.2 % |
| key or decipherment, slips only (A) | 158 | 94.6 % |
| A and the three *-ez* endings (B) | 161 | 96.4 % |
| A and the five words with `dr` = *o* (C) | 163 | 97.6 % |
| **key or decipherment, A, B and C** | **166** | **99.4 %** |
| bar (95 %) | 159 | |

- **Rule.** [RULE.txt](RULE.txt): the 18 open words and the criterion, written before we opened f208-f209. SHA-256 `b000c5bfef60ebe8e073d510f1b5c22994bba263500c82b22105367a71fc333b`, kept locally.
  The count is not blind: the expected words were known from the reading.
- **Copy.** [gloss.txt](gloss.txt): the 29 lines of the decipherment, letter by letter, from the 1843 x 2650 px images. The clerk writes the correct word at all 18 places and copies none of the slips.
- **Decisions.** [words.tsv](words.tsv), all 167 words. Counted: (A) *monsieur, l'ombre, ministre, il, auroit, considerable, efets, estimer, gré*; (B) *l'avez, consideriez, afectionnez*;
  (C) *avoit, roiaume, conquestes, ont, pouvoient*.
- **Open (1).** *louer*. The decipherment has "louer le Roy". The cipher of the duplicate has no sign for "le", so the words do not follow each other as in the cipher, and by the rule the word stays open.
- **The bar needs B or C.** With the slips alone the count is 158, one short.
- **The *-ez* sign.** The count takes the word that the clerk wrote. It does not settle whether the sign is a *t* or a separate sign for *z*; that gap stays in NOTES.md.

**Control.** Twenty words read by the key, drawn at random (seed in RULE.txt): all 20 have the same word in the decipherment. Over all 149 words, 140 are the same, seven differ in spelling
(*affaires, escris, tous, vtil, cette, Villars, scauoir*) and two are not in it (*en* before *ecris*, *encore*), where the signs give them. The key was taken from this decipherment, so this tests the alignment and the copy, not the key.

**Still to be done.** The copy has one reader, who knew the expected words. A second, blind reading of the 29 lines has not been made. No person has checked this.
