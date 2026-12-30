# Count with the period decipherment, 30 December 2026

The counted text is the bare duplicate of the letter, ff. 116v-117r. The original of the same letter, ff. 126v-127r of the same volume, has a decipherment of the time between its cipher lines
(Gallica f208-f209). A word written over the cipher, or standing in a clear copy of the same message, counts as read (Daniel Bourdeau, answer to #4889, 29 December 2026).
The transcription, the key (taken from that decipherment) and the reading are the work of William L. L. Williams V. We only read the decipherment again and recounted.

| `python count.py` | Words of 167 | Share |
|---|---|---|
| key alone (`docs/_replay.py`) | 149 | 89.2 % |
| key or decipherment, slips only (A) | 157 | 94.0 % |
| A and the three *-ez* endings (B) | 160 | 95.8 % |
| A and the five words with `dr` = *o* (C) | 162 | 97.0 % |
| **key or decipherment, A, B and C** | **165** | **98.8 %** |
| bar (95 %) | 159 | |

- **Rule.** [RULE.txt](RULE.txt): the 18 open words and the criterion, written before we opened f208-f209. SHA-256 `b000c5bfef60ebe8e073d510f1b5c22994bba263500c82b22105367a71fc333b`, kept locally.
  The count is not blind: the expected words were known from the reading.
- **Copy.** [gloss.txt](gloss.txt): the 29 lines of the decipherment, letter by letter, from the 1843 x 2650 px images, first reader. In this copy the clerk writes the correct word at all 18 places and copies none of the slips.
- **Decisions.** [words.tsv](words.tsv), all 167 words. Counted: (A) *monsieur, l'ombre, ministre, il, auroit, considerable, efets, estimer*; (B) *l'avez, consideriez, afectionnez*;
  (C) *avoit, roiaume, conquestes, ont, pouvoient*.
- **Open (2).** *gré*: the second reader does not settle its first letter (below). *louer*: the decipherment has "louer le Roy". The cipher of the duplicate has no sign for "le", so the words do not follow each other as in the cipher, and by the rule the word stays open.
- **The bar needs B or C.** With the slips alone the count is 157, two short.
- **The *-ez* sign.** The count takes the word that the clerk wrote. It does not settle whether the sign is a *t* or a separate sign for *z*; that gap stays in NOTES.md.

**Control.** Twenty words read by the key, drawn at random (seed in RULE.txt): all 20 have the same word in the decipherment. Over all 149 words, 140 are the same, seven differ in spelling
(*affaires, escris, tous, vtil, cette, Villars, scauoir*) and two are not in it (*en* before *ecris*, *encore*), where the signs give them. The key was taken from this decipherment, so this tests the alignment and the copy, not the key.

**Second reader.** A fresh AI agent copied the 29 lines from strips in random order, without the reading, the key or the line numbers, and was told to keep the writer's mistakes. Its rule was fixed before it
started: [RULE_BLIND.txt](RULE_BLIND.txt), SHA-256 `bba96daf02d626c13f27f3b25b0e136fe1d5ceb71cb1371d65648d3db150a7a1`. Its answer is [blind_copy.txt](blind_copy.txt), unchanged, SHA-256
`202faeaea8ce400b83f3defbc8fd9abc995ac8e3675b78fbbabc287857c1a103`; line by line in [second_reader.tsv](second_reader.tsv).

- Witnesses, the words that were not open: 143 of 150 the same (95.3 %; the rule asks for 90 %). A bracketed doubt was taken as a difference. They are *de* (twice), *Je, tous, cette, faite, et*.
- Of the 17 words counted after the first copy, 16 are confirmed at the letter that decides.
- *gré* goes back to the open words: the reader gives "[g/q]ré", and that letter decides.
- *efets* stays: the reader gives one plain f and doubts only the letter before the s, "efe[t/i]s". On the scan it is the same t without a bar as at the end of *fort* in that line.

**Limits.** Both readers are AI agents. The strips came from the first reader, and French is easy to complete, so the second copy is not proof against expectation. No person has checked this.
