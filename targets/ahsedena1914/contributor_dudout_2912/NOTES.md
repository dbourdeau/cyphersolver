# Key 316_1-p081 against the pencil letters on Barranco's telegram, January 1916

Support for an existing key, not a new reading. Contributor: Brice Dudout (with Claude). Nothing else in `ahsedena1914` is changed.

AHSEDENA, Fondo Operaciones Militares, exp. XI/481.5/317, vol. 1:
- PDF pp. 129-130: Col. A. Barranco, Tuxpan, to Gen. A. Millán, no. 15, 21 January 1916. A pencil letter stands with nearly every number, so the text was read before. The date of the letters is not established: the sweep of 27 December 2026 notes that several sheets of this series carry a decipherment of 1954 by General Cravioto.
- PDF p. 143: a telegram of the same correspondence, 15 numbers, no letters.

The scans are not copied here.

## Earlier work and credit
- **Bernardo Montalvo** (issue #3265) recovered `keys/316_1-p081.tsv` from another telegram, Túxpam to Veracruz, 15 February 1916. The key is his.
- The sweep of 23 December 2026 (`research/hunt_2026-12-23/mexico/held.json`) notes that pp. 129-130 carry their letters. The sweep of 27 December (`research/sweep_2026-12-27_ahsedena_4815/README.md`) lists p. 143 as too short to enter.
- Bernardo Montalvo listed p. 143 on 22 December 2026 as unread ("15 grupos; no cae", `Lecturas-317.md`, Zenodo 10.5281/zenodo.25595075).
- Until 29 December 2026 the notes of this folder said that the key "reads no other telegram found so far". We found no earlier mention that it fits these sheets.

## Declared test: failed
Key from the letters of p. 129 only (40 numbers), measured on p. 130. The bar, hashed before the calculation, was 0.85 and 0.30 above the best of 200 shuffled keys.

| | Result |
|---|---|
| Agreement | 81 of 101 = 0.802 |
| Best shuffled key | 0.178 |
| Outcome | **fail** (under 0.85) |
| On numbers present in the key | 81 of 81 |

All 20 misses are numbers that have no letter on p. 129.

## After the test: the published key
We then compared the pencil letters with `keys/316_1-p081.tsv`, which was made without these sheets.

| Row | Glossed positions that agree | Numbers |
|---|---|---|
| 01-26 | 60 of 61 | 16 |
| 27-52 | 73 of 74 | 18 |
| 53-78 | 46 of 46 | 13 |
| 79-99 | 14 of 14 | 80, 81, 82, 88, 92, 99 |
| All | 193 of 195 | 51 of 53 agree |

The two that differ occur once each: 13 (pencil a, key h) and 41 (pencil t, key k). The words need the pencil letters (*alcanzade*, *Papantla*), so the numbers are probably slips of the sender. **The fourth row rested on one number, 88. These sheets support it with six.** The third row rested on 56, 60 and 68 and now has 13 numbers.

## p. 143: conjecture
The unedited output of the published key is `enemigocmntiduh`. The first seven letters are *enemigo*. The other eight give *continúa* only if three numbers are changed to suit the sense: 43 to 45, 34 to 44 and 38 to 31. That is three of eight, on a text of 15 numbers. It is too short to test and does not count as evidence for the key.

**Added 1 January 2027.** The reply stands on PDF p. 144, of 25 January 1916: *Su telegrama de ayer. Enterado posiciones que ocupa enemigo.* ("Your telegram of yesterday. Informed of the positions that the enemy occupies.") It supports *enemigo* and the sense of the conjecture. The state does not change. Found by tox5tox5 ([issue #5922](https://github.com/dbourdeau/cyphersolver/issues/5922), CC BY 4.0); we did not open the sheet.

## Files
- `gloss_table.tsv`: the 53 numbers with a legible letter, with the counts.
- `replay.py`: recomputes every figure above.
- `frozen/`: criterion, transcription and results as they were made, in French. `TRANSCRIPTIONS-v2.sha256` also names two files on other documents, not included.

## Limits
- One reader, an AI model, copied numbers and letters while seeing both, so the test is not blind. No person has checked the copy.
- The criterion was written after the pages had been seen and before any calculation. The hashes were made locally on 29 December 2026, with no outside time stamp.
- The comparison with the published key was made after the declared test and has no bar of its own.
