# Blind shape test of 8, $, q, g and 9 in the report of 1768 (27 Dec 2026)

The transcription, the key table, the reading and the count are Andrew Beling's, with AI agents. This folder looks again at single signs his word table had already
marked: holes of 1768 that one sign, read as a neighbour in shape, would mend. His notes say of six of them that they "need a closer look at the scan".

**Result: 4,383 of 4,608 words over the five documents, 0.9512** (4,373 before); the report of 1768 has 3,449 of 3,581 (3,439 before). Twelve words are gained, two are lost.

## How

- 23 test signs, taken by script from the notes of `1768_words.tsv`, were mixed with 70 held-back signs (14 each of 8, $, q, g, 9) from words that already read.
- Two Claude Opus agents sorted all 93 by shape. They saw a crop of the line, the codes around the sign and 15 reference images; no value, no Dutch, no hint which were tests. A sign is decided only if both agree.
- `PROTOCOL.md` was hashed before any sign was cut. Its author knew the key and had already looked at lines 1-14 of scan 143 right; he did not sort.
- **Held-back signs:** 68 of 70 decided, 67 as transcribed; the pass mark (95 % per pair, 85 % per class) is met for all four pairs. 8 against $: 28 of 28.
- Two small lots followed, each with its own rule and two new sorters: one because an image had been cut wrongly and because one held-back sign was read against the transcription; one for the word *aps* (below). Held-back signs there: 20 of 20 and 9 of 9.

## What changed

| place | was | now | word |
|---|---|---|---|
| 0143R L05 | 8 | $ | *geheel* |
| 0143R L12, L16 | 8 | $ | *driehondert*, twice |
| 0143R L26 | 8 | $ | *onderhovd* |
| 0144L L10 | 8 | $ | *hier*, *geschieden* |
| 0144L L14 | 8 | $ | *approcheeren* |
| 0139L L07 | 9 | q | *scheepen* |
| 0139L L17 | 9 | q | *onderloopen* |
| 0143R L11 | g | 9 | *belangt* |
| 0140L L03 | q | g | *lengte* |
| 0144R L06 | q | g | *naamlyk* |
| 0142L L03, 0140R L08 | q | g | *als*, twice; counted as *aps* before |

**Lost:** *aps* at 0142L L16 and 0144L L13. It was counted as read four times, but is no Dutch word (*als*, "as", is meant). At these two places the sorters did not settle the sign, so the words are now holes.

**Tested, still holes:**
- 0139L L08 and 0143R L04: the sign is 9, so the key gives *nagt* or *magt*; both are words, and the y/Y sign is not settled.
- 0144L L15: the sign is 9; *maga* is only half of *magasyn*.
- *platboomde* and *vollen*: both sorters see the q that was transcribed. The writer's slip, then.
- *maalen*, *middelen*, *svllen*, *terwyl*, *pylaar*, *pvlver*: no agreement between q and g.

## What to keep in mind

- **q against g is the weak pair.** Its margin is thin: 25 of 26 decided. *lengte* and *naamlyk* rest on it, and the sorters called some of these answers "less sure". So do the two *als*. Without all four the count is 4,379, 0.9503.
- The test signs were chosen because another sign would give a word. A shape decided blind is evidence, but the choice of places is not neutral.
- Several crops overlap, so the answers are not all independent. All sorters are the same model. No person has looked at the signs.
- 8 against $ is visible to anyone: compare signs 3 and 1 of *hier* in 0144L line 10.

`results.tsv` has every item and answer; `python3 score.py` replays the tally; `python3 ../count.py --check` replays the count. Scans: Nationaal Archief 1.05.03 inv. 337, 137-144; none is included.
