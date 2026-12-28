# James Semple to John Forsyth, Bogotá, 1840: three coded passages on New Granada, Páez, Flores and the British

Status: read (101 of 103 cipher words from the State Department code sheet, 0.981). Not a first reading: the State
Department deciphered the passages in 1840 and wrote the words on the despatches, and W. R. Manning printed No. 29's passage
decoded in 1935 (found on 27 Dec 2026, after this reading; see "Who read it before").

**Result.** James Semple, American chargé d'affaires to New Granada, put one passage into code in each of three despatches.
They are 155 groups of the State Department code in which 1385 = the (Weber's WE028). The sheet transcribed in
`../morris1813/beling/key/` is used unchanged:

> No. 25, June 1840: Generals Páez and Flores are both very determined in their purposes, and it is thought they will join
> their counsels and arms in order to enlarge the two small states by each taking a rich slice from New Granada.
>
> No. 26, 1 July 1840: I have no hesitation to say that this determination has been [produced] by British influence, and a
> promise of protection in case force is applied to compel a settlement.
>
> No. 29, 21 November 1840: The British chargé des affairs is taking an open and active part in [favor] of the present
> government; and, I have reason to believe, has offered ships and soldiers to reduce the coast to subjection.

The `*_reading.md` files keep the spelling of the code and mark what it does not give.

## Background
- New Granada (now Colombia and Panama) was in the civil war of 1839-1842, the War of the Supremes. José Antonio Páez led
  Venezuela and Juan José Flores led Ecuador, the two smaller states that had come out of old Colombia with it.
- In clear, No. 25 describes the risings at Pasto, Vélez and Popayán. Ecuador claimed the province of Pasto, and Venezuela
  had not ratified the treaty of limits because it claimed the coast of the Guajira (frames 0244-0246, read in rough machine text only).
- "This determination" in No. 26 is New Granada's refusal, in the clear words just before, to negotiate on the American
  claims against old Colombia.
- "The coast" in No. 29 is the Caribbean coast, which had risen against the government of President Márquez.

## How the code works
The sheet has 1,600 numbers for words, syllables and letters, and Semple spaces the groups evenly, without word division.
A raised lozenge makes a plural, a raised caret a past tense, and a small cross under a number doubles the last letter.
Line 4 of No. 26 (frame 0249), step by step:

| written | sheet | word |
|---|---|---|
| 792 | by | by |
| 777 | British | British |
| 1426 974 546 | in - flu - ence | influence |
| 1261 | , | (a comma) |

The next line goes on: 668 *and*, 1501 *A*, 17 *promise*, 1576 *of*, 219 1372 with 1001 565 of line 6 *pro-te-C-tion*.

## Source
NARA, RG 59, Despatches from U.S. Ministers to Colombia, microfilm T33 roll 9, catalogue item
[189276800](https://catalog.archives.gov/id/189276800). The frame number is two higher than the page number of the viewer.

| despatch | date | frame | cipher words | holes | share |
|---|---|---|---|---|---|
| No. 25 | June 1840 (day not read) | 0247 | 39 | 0 | 1.000 |
| No. 26 | 1 July 1840 | 0249 | 29 | 1 | 0.966 |
| No. 29 | 21 November 1840 | 0270 | 35 | 1 | 0.971 |

## Who read it before
- **The State Department, 1840.** A clerk, not named, wrote the words over the lines of Nos. 25 and 29 and in the margin of
  No. 26 (`period_decipherment.txt`).
- **In print: W. R. Manning, 1935.** *Diplomatic Correspondence of the United States: Inter-American Affairs, 1831-1860*,
  vol. V, *Chile and Colombia* (Washington, 1935), doc. 1981, p. 570, prints an extract of No. 29 with the coded passage
  decoded between "[In code.]" and "[End of code.]". Nos. 25 and 26 are not printed (for 1840 the list of documents has Semple's
  despatches of 25 April, 17 July, 2 October and 21 November only). Read on 27 Dec 2026 on HathiTrust
  ([uc1.b3612688](https://babel.hathitrust.org/cgi/pt?id=uc1.b3612688&seq=618), full view), after this reading was finished
  and merged (PR 3764); it was not used for it.
  - Manning prints "in favor", the word this reading put in the hole [favor], and agrees with the rest of the passage.
    Where the code differs from the clerk, he has the clerk's *Chargé d'Affaires* (the code: *charge des affairs*), so he
    printed the Department's decipherment.
- The clerk's words were seen while the groups were transcribed. The count takes only what the code sheet gives.

## What the code corrects in the clerk's words
| place | clerk | code |
|---|---|---|
| No. 25, line 5 | armies | 686 *arm*, plural: *arms* |
| No. 25, line 8 | a slice | 1501 1468 245 1405: *a rich slice* |
| No. 29, line 1 | chargé d'affaires | 1027 829 1517 plural: *charge des affairs* |

Páez is spelt `1102 1401 665`, *pa-i-z*.

## What was checked
- An AI agent made the transcription. A second one, without opening it, transcribed 9 of the 25 coded lines, drawn at random
  from all three despatches: 54 numbers, no difference. It then looked at every word that is not a plain hit on the enlarged
  image. No person has checked the groups yet.
- 25 December 2026: the AI agent that wrote the page compared all 25 lines with the film (frames 0247, 0249 and 0270), with the
  transcription in view: no difference.
- *Determination* counts under the one-digit slip rule (README Conventions): 839 is *dig*, 831 is *det*, and the rest of the
  word is there. Without that rule the count is 100 of 103, 0.971. The eight groups that stand for stops are not counted.
- With the values of the sheet shuffled 500 times, no shuffle gave more than 6 of the words as written (mean 0.05).
- `python targets/semple1840/decode.py --check` reproduces the decryptions; `python docs/_replay.py semple1840` compares them
  with the readings: 100 of 103 words exact, 3 marked, none unmarked.

## Remaining gaps
- `222` with the plural mark (No. 26, line 3), *produces* where the sense wants *produced* - blocker: illegible; the figures and the mark are clear and the fault is the writer's, so the leaf cannot settle it (the checker has no blocker type for a writer's error); the clerk has *produced*
- `1318` (No. 29, line 3), *before* where the sense wants *favor* (318) - blocker: illegible; a whole word, so the slip rule does not cover it. The first stroke is thin and may not be a figure, which the volume at the National Archives would show; the clerk has *favor*, and so has Manning's print (vol. V, p. 570)

## Escalation
- [x] siblings: machine text of the roll searched for number groups; the pages found are these. That text is rough, so a short group elsewhere could be missed
- [x] clear-pages: the clerk's words are on the same pages
- [x] known-keys: the WE028 sheet (morris1813/beling/key) gives every group
- [x] print: web searches; Manning vol. V (1935) read on 27 Dec 2026 after the reading: it prints No. 29 decoded, from the clerk's decipherment, with *favor*
- [n/a] key-rebuild: the period sheet is used unchanged
- [x] retry: the three words read again on the enlarged image

## Transcription doubts
- 1318 (0270 line 3) - read: 1318; checked: image, decode, transcription (thin first stroke; 318 possible)
- 839 (0249 line 2) - read: 839; checked: image, decode, transcription (clear; kept against the sense)
- 222 with the plural mark (0249 line 3) - read: 222; checked: image, decode, transcription (clear; kept against the sense)

## Related
`../vail1841`: Vail in Madrid, 1841, in the same code.
