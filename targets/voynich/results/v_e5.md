# v_e5: independent check of e5 (can the sub-word cipher write a plant name in one word?)

13 Dec 2026. Script `v_e5.py`, re-implemented from `e5_PREREG.md` with no import from the e-series; numbers in
`results/v_e5.json`.

## Verdict

Every number in `results/e5.json` is reproduced. Two things qualify the N = 2,000 column and one qualifies the
Pseudo-Apuleius count; none changes the registered reading (neither D nor F cleanly; F for Pseudo-Apuleius by word).

## Confirmed

| | e5 | here |
|---|---|---|
| Macer: chapters, name words, tokens, types | 77, 79, 13,967, 3,892 | same |
| Macer one unit, N = 227 | 0 of 79 | 0 |
| Macer one unit, N = 2,000 | 28 of 79 | 28 |
| Pseudo-Apuleius: chapters, name words, tokens, types | 131, 163, 12,237, 3,819 | same |
| Pseudo-Apuleius one unit, N = 227 | 14 of 163 | 14 |
| Pseudo-Apuleius one unit, N = 2,000 | 115 of 163 | 115 |
| Written words per name word, N = 227, median (range) | 5 (3-9); 5 (1-10) | same (exact minimum by dynamic programme) |
| Voynich label loci with a word; one word; at most two | 994; 862; 965 | 994; 862; 965 |

- No name word is a single letter or a listed pair, so "one unit" always means "in the nomenclator".
- Labels: 1,029 `L*` loci in ZL3b-n, 35 with no clean word. Counting unclear words as words gives 859 and 963.

## Checks asked for

**Are name words part of the text that builds the frequency list?** No: the list is built from the `text` column
only, as it should be. The text opens with its own heading in 9 Macer and 1 Pseudo-Apuleius chapters, which is the
author's running text. Adding the headings to the text would raise the counts (Pseudo-Apuleius 14 to 22 at N = 227
and 115 to 150 at N = 2,000; Macer 28 to 57 at N = 2,000), so the registered choice is the stricter one.

**Multiword and garbled headings in Pseudo-Apuleius.**

- 32 of 131 headings have two or three words after `herba` is dropped. The second words are mostly qualifiers
  (`siluatica` 5, `maior` 2, `minor` 2, `siluaticus` 2, `montana`, `nigra`, `album` ...).
- At N = 227, 6 of the 14 one-unit words are not plant names on their own: `canis` 2, `lingua` 2, `maior` 2. The
  other 8 are `argimonia`, `centauria` 2, `plantago`, `puleium`, `quinquefolium`, `ruta` 2.
- **The count by word overstates what a one-word label can hold.** Whole names that fit in one written word:
  Pseudo-Apuleius 4 of 131 (3%) at N = 227 and 67 of 131 (51%) at N = 2,000, against 71% by word. Macer 0 of 77
  and 27 of 77 (35%). e5.json has the N = 227 whole-name figure but the write-up's table uses words. By whole name
  Pseudo-Apuleius is only just over the 50% bound for F.
- No heading contains a non-letter. 14 Pseudo-Apuleius first words never occur in the chapter text in that form
  (`hieribulum`, `astula`, `oenante`, `narcissus`, `solata`, `filix`, `sparagus`, `lilium`, `cardus`, `latirida`,
  `cucumis`, `origanus`, `feniculum`, `basilisca`). Most are plain inflection or spelling differences; whether any is
  an OCR error was not checked against the edition. They can only lower the count.
- Macer: 27 of 79 heading words never occur in the text in the heading's form (the headings are the edition's
  nominatives, `abrotanum` against the text's `abrotano`). The Macer counts are therefore low for a reason that has
  nothing to do with the cipher. At N = 227 it changes nothing: the most frequent name word occurs 9 times and the
  cut is 10.
- Half of the Pseudo-Apuleius name-word occurrences (49%) come straight after `herba`, `herbae` or `herbam`: the
  recipe formula repeats the name, which is why this herbal scores high.

**An unregistered artefact at N = 2,000: ties.** Both herbals have fewer than 2,000 words occurring twice or more, so
the nomenclator's last places are filled with words that occur once, taken in order of first appearance (early
chapters first).

| | certain (frequency 2+) | at frequency 1 | places left | e5's count | range | expected with random ties |
|---|---|---|---|---|---|---|
| Macer, N = 2,000 | 25 | 27 | 307 of 2,199 | 28 | 25 to 52 | 28.8 |
| Pseudo-Apuleius, N = 2,000 | 110 | 34 | 744 of 2,563 | 115 | 110 to 144 | 119.9 |

The registered bounds are met the same way at either end (Macer 32% or more, above D's 25%; Pseudo-Apuleius 67%
or more, above F's 50%). N = 227 has one tied name word in Pseudo-Apuleius (13 or 14).

## The variant flagged but not run: N as the same share of vocabulary types

227 and 2,000 are 3.25% and 28.6% of the 6,986 types of the 34,774-token text. Applied to each herbal's own types:

| | N low | one unit | N high | one unit (tie range; random ties) | whole names in one word |
|---|---|---|---|---|---|
| Macer (3,892 types) | 126 | 0 of 79 (0%) | 1,114 | 9 of 79 (11%) (9 to 25; 10.2) | 9 of 77 |
| Pseudo-Apuleius (3,819 types) | 124 | 3 of 163 (1.8%) | 1,093 | 93 of 163 (57%) (69 to 110; 97.6) | 54 of 131 (41%) |

- Macer now meets both bounds of D (0% and 11%).
- Pseudo-Apuleius meets D's lower bound (1.8%; the three are `canis` twice and `puleium`) but still passes F's 50% by
  word at the high N (42% at the tie-proof minimum, 60% with random ties); by whole name it is 41%.
- So the rescaling does not turn the result into D. The author's caveat is right in direction (the counts fall) but
  the conclusion "a large nomenclator holds most Pseudo-Apuleius names" survives by word and becomes borderline by
  whole name.

## Not checked

Headings were not compared with the printed editions. Same share of types is one way to rescale; same token
coverage would need the plaintext behind the 34,774-token text and was not run.
