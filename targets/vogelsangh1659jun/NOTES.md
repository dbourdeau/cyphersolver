# Pieter Vogelsangh, Copenhagen, to Johan de Witt, 18/28 June 1659: a letter left without decipherment, decoded with the key of two later letters

**Status: decoded, not read.** The key gives 38 of 43 cipher words whole (88.4%). Four more have one wrong number each, and the sense supplies the letter; the last is a code for a name, 185, probably Denmark. No person has checked the copy or the reading.

## The letter

Nationaal Archief, The Hague, 3.01.17 (Johan de Witt), inv. 1556, scans 3 and 4: 220 numbers in thirteen stretches between clear words, with nothing written over them or beside them. Copenhagen was under siege by the Swedes; Vogelsangh was one of the Dutch envoys there.

**What it says.** The Dutch envoys at Elsinore had written that the English ambassador Meadowe held the "case of the fourth article" of the treaty of The Hague to have arisen, "against 185". That article withdraws help from the king who refuses the peace. Vogelsangh and his colleague had answered that this needs a declaration, and one from the three states together (France, England and the Dutch Republic). He adds that anyone who wants "to preserve this seat of residence" can neither follow Meadowe nor take time to deliberate: otherwise "this city and consequently the kingdom stand in great danger of being lost". See [reading.md](reading.md) and [translation.md](translation.md).

The subject is the one of the printed letters of the same weeks. The envoys at Elsinore write on the fourth article and on Meadowe's opinion (*Brieven*, vol. VI, 1725, pp. 37-38 and 97), and De Witt on 14 July (pp. 49-51).

## Earlier work

- **De Witt's side, 1659.** Vogelsangh's letters of 2/12 and 13/23 July 1659, in the same volume, are in the same table. Somebody wrote the words beside or over the numbers at the time ([contemporary.txt](contemporary.txt)). That is where the key comes from.
- **Print.** The letter of 18/28 June is not in vol. VI of 1725: a search of the machine text finds no letter of Vogelsangh before that of 9 July, and none of the clear words of this one. The letter of 13/23 July is not printed either, but his letter of 31 July repeats its secret passage in clear (vol. VI pp. 61-62): Naskouw, the islands, no cavalry.
- **`vogelsangh1659`** (pull requests #4649 by agp1p7 and #4732 by dudout, both open on 28 December 2026; key by D. Bourdeau, 23 December 2026). Vogelsangh's other cipher, with a capital letter that sets a sliding alphabet. The rule does not apply here: no capitals, and a fixed table. #4732 named the present passage as not attempted.
- **`beuningen1656`** (Craig Vander Galien, 25 December 2026). Van Beuningen's table for his letters from Copenhagen, 1656-1658, is built in the same way (below). We noticed this after our tests and took no value from it.

## The key

A fixed table. The numbers 7 to 69 are letters in alphabetical order, starting at k. Each vowel (a, e, i, o, u) has five numbers. Each consonant we can check has two. u and v share theirs.

| k | l | m | n | o | p | r | s | t | u, v | w | a | b | c | d | e | f | g | h | i, j |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7-8 | 9-10 | 11-12 | 13-14 | 15-19 | (20-)21 | 24-25 | 26-27 | 28-29 | 30-34 | 35-36 | 43-47 | 48-49 | 50-51 | 52-53 | 54-58 | 59(-60) | 61-62 | 63-64 | 65-69 |

- **From the words of the time:** 47 of the numbers in [key.tsv](key.tsv), and 186 = de Coninck van Denemarcken.
- **From the June passage itself:** 9 = l, 35 = w, 43 = a, 48 = b, 50 = c, 63 = h. Each is the only letter that makes the words, and each stands where the order of the table wants it.
- **Not seen:** 20, 22-23, 37-42, 60. By the order they should be p, q, then x, y, z, and f.
- **Van Beuningen's table of 1656** has the same plan, with k at 4 and a at 39: ours is moved on by three numbers from k to w and by four from a to i.
- **185.** In Van Beuningen's list a country stands just before its king: 172 Denmark, 173 the King of Denmark; 185 Sweden, 186 the King of Sweden. Here 186 is the King of Denmark, by the words of the time, so 185 should be Denmark. The print fits: De Witt writes on 14 July (p. 50) of the same article being used against the King of Denmark, who refused the peace. It is a proposal, not a proof, and we count it as a hole. If Vogelsangh had used Van Beuningen's numbers for names, 185 would be Sweden; the gloss on 186 speaks against that.

## The tests

The [protocol](test/PROTOCOL.md) and both copies were hashed before any script was run. **These are not blind tests:** we had already seen the table by eye while copying, and the protocol says so.

| test | result |
|---|---|
| 1. Table learned by script from 13/23 July only, applied to the words of 2/12 July | 69 of 69 known numbers agree (100%); 11 of the 80 were not in the learned table. Best of 200 shuffled tables 37.7%, mean 10.8% |
| the other way round (for information) | 127 of 130 (97.7%); best shuffled 26.2% |
| 2. June passage with the table of the July letters only, scored by letter triplets of the 1725 print | -2.39; the best of 200 tables with the letters exchanged gives -3.37, the mean is -4.30. 198 of 220 numbers have a value |
| 3. Fresh pages in this table | not run: none found. In inv. 1555 (scans 1-29 and 79-108, small images) the numbers seen are in the cipher with capitals of `vogelsangh1659`; inv. 1557 (June to December 1660, 75 scans) shows no cipher |

The bar for test 1 was 85% and 30 points above the best control; for test 2, above all 200. Output: [test/measure_output.txt](test/measure_output.txt).

## The five words

| numbers | key gives | should be | |
|---|---|---|---|
| 30 45 16 24 26 24 54 31 57 | vaorsreve | voorsreve (*voorschreve*) | 45 = a; an o is 15-19 |
| 52 54 50 9 45 24 48 28 15 66 25 | declarbtoir | declaratoir | 48 = b; an a is 43-47 |
| 66 13 61 34 30 16 9 62 29 | ingvvolgt | ingevolgt | 34 is written over another number; 54 would be e |
| 34 56 25 9 18 19 24 57 12 | verloorem | verlooren | 12 = m; an n is 13-14 |
| 185 | - | Denemarcken? | see above |

## Checks of the copy

- Erratum: test/PROTOCOL.md, written before the check, says 1723; the volume is of 1725. The file is hashed and left as it was.
- **Numbers.** A second model copied all pages from the images, without the key, the first copy or the reading. June: 219 of 220 numbers the same. The one difference is an overwritten number, 57 or 54, and both are e. We now take 57; the frozen copy has 54. July letters: no difference in value in 239 numbers. The page has "525" at a line end where we took 52 and left out the 5 (55 follows).
- **Words of the time.** Another model copied them alone. It has the same words, with doubts on the endings of *Naskouw*, *Ruijterije* and *vijvres*.
- The clear words of the letter were copied once, by one model.

## Transcription doubts

- `57` (word 27, 5th number) - read: 57; checked: image, decode, transcription; written over 54; both are e.
- `61` (word 28, 3rd number) - read: 61; checked: image, decode, transcription; a dotted 1, like the 13 and 16 beside it; the second copy has 61, perhaps 67.
- `34` (word 28, 4th number) - read: 34; checked: image, decode, transcription; written over, 34 or 54. Kept as 34 and the word counted as a hole.
- `16`, `62` (word 28, 6th and 8th numbers) - read: 16 and 62; checked: image, decode, transcription; both written over other numbers, the final form is clear.
- `7`, `46` (words 37 and 41) - read: 7 and 46; checked: image, decode, transcription; a hole in the paper touches both.

## Remaining gaps

- The code 185 - blocker: no-key-material: no words of the time over it in inv. 1556; Denmark is the likely sense.
- Four words with one wrong number - blocker: no-key-material: three slips stand clearly in the letter; in the fourth the number is written over (34 or 54).
- A clear copy or a print of the letter - blocker: workable: the letters of the two envoys together (3.01.17 inv. 1549) and *Brieven aan Johan de Witt* I (Fruin and Japikse, 1919) were not seen; see [PRIOR_ART.md](PRIOR_ART.md).

## Escalation

- [x] siblings: all 51 scans of inv. 1556, and scans 1-29 and 79-108 of inv. 1555 and all 75 of inv. 1557, looked at as small images (scans 30-78 of inv. 1555 belong to the work of #4732, in the other cipher). Inv. 1552 and 1553 not needed for the key and not looked through.
- [x] clear-pages: the two July letters give the key; vol. VI searched for June and July 1659.
- [x] known-keys: `vogelsangh1659`, `beuningen1656`, `beuningen1653`, `nieupoort1655` compared; none is this table.
- [ ] print: Fruin and Japikse not seen.
- [x] key-rebuild: 53 letter numbers, all in alphabetical order.
- [x] retry: every number compared with a second copy and the overwritten ones enlarged.
- [x] physical: scans seen online at full size (about 5,000 pixels for two pages).

## Who

Unknown hand, 1659: the words over the July letters. Brice Dudout with Claude agents: the letters found in the volume, copy, key, tests, draft reading. Craig Vander Galien: the table of 1656, which explains the plan of this one. No image is reproduced; the scans are on the site of the Nationaal Archief.
