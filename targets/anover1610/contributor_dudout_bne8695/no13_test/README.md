# BNE Mss/8695, nos. 11, 13, 14 and V1-V3: a held-out test of the key, then values for its open signs

Brice Dudout, with Claude Opus 5.6, 23 December 2026. Six more letters to the Count of Fuentes in this cipher, **all already known in clear**: each has its decipherment of the time bound beside it.

| no. | letter | cipher (page of the library's PDF) | clear leaf (PDF) | groups |
|---|---|---|---|---|
| 13 | Philip III, El Pardo, 1 December 1609 | 871-872 | 873-874 | 443 |
| 14 | Philip III, Madrid, 1609 | 874-875 | 875-876 | 485 |
| 11 | Philip III, Ventosilla, 26 June 1610 | 865-866 | 866-867 | 317 |
| V1 | Don Juan Vivas, Turin, 20 March 1610 | 603-604 | 599-603 | 2371 |
| V2 | Vivas, sheet headed *Avisos*, March 1610 | 607-608 | 606-607 | 639 |
| V3 | Vivas, Turin, 1 April 1610 | 660-661 | 661-663 | 1326 |

## The test (no. 13): pass

`PROTOCOL.md`, `key.tsv` (the 172 rows of 23 December, unchanged) and `score.py` were hashed before the clear leaf was opened, the cipher copy before the clear one, and the clear one before the score (`test13.sha256`). One measure (`MEASURE-N13.txt`):

| | result | bar | best of 200 shuffled keys |
|---|---|---|---|
| in place | 365 of 390 = 0.936 | 0.90 | 0.309 |
| coverage | 0.889 | 0.85 | |
| similarity | 0.784 | 0.70 | 0.316 |

- The two copies of the cipher differed in 3 of 456 signs. The two copies of the clear differed in the day of a date and in one word cut by the gutter.
- **Deviation:** the protocol wanted a third reader to settle the clear copies. The author settled them, before any score.
- The author had seen the first eight cipher lines before writing the protocol; it says so.

## New values (after the test; fits, not tests)

`learn.py` aligns the six letters with their clear leaves, `grade.py` applies the closing rule written in the protocol. Result in `values.tsv`: every sign without a grade C row, with the places seen, and `probable` where the rule is not met. **80 signs new to `../../key.tsv` meet it** and are added there; 24 of them rest on one place.

With them, 87 to 96% of the groups that have a value fall in place in each letter (`LEARN.txt`).

- **Loop above a number = null.** The 17 looped signs of nos. 11, 13 and 14 answer nothing in the clear. In Vivas's letters a loop can also mean thousands (3000~).
- **A small loop joined to the end of a group** makes another form of the word: 101 *aviso*, 101ꞩ *avisa*; hol *otro*, holꞩ *otra*; zim *dicho*, zimꞩ *dicha*. We write it as a final `s`. It is easily read as a digit: 101ꞩ was first copied as 104 five times.
- **A double mark over n (28+) is ñ.** Over other signs it doubles them, as noted before.

What this changes in I 242,29, 35, 59 and 60 is in `../corrections.tsv`.

## Limits

- AI agents made all of it; no person has checked a sign.
- The ciphers of 11, 14 and V1-V3 were copied once, by an agent with no key. 21 signs of V1 and V3 were settled afterwards on the image with the clear leaf known (`settle.py` lists them).
- The clear leaves were copied twice, but for all except no. 13 the differences were not settled; copy B is used.
- Ends of lines are lost in the gutter in V1 and V3.
- `grade.py` was written after the test. It takes a neighbour closed in an earlier round as grade C, which the protocol does not spell out.
- The start of V1 and the end of V3 were first thought to have no clear leaf. They do, on the neighbouring pages.

The PDF was downloaded by hand from bnedigital.bne.es on 23 December 2026 and states no licence: no image is included.
