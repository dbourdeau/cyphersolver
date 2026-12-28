# Christiaan Constantijn Rumpf to Gaspar Fagel, Stockholm, 4/14 December 1675 (Nationaal Archief 3.01.18 inv. 367, scan 211)

Status: in progress; read in part (the register of the States General and a second copy of the numbers can still be tried).

**Read in part** (28 December 2026): 65 of 76 cipher words sure, 5 probable, 4 restored, 2 open. **The test fixed beforehand was narrowly missed**; see "Test".

The letter runs from scan 210 (right) to scan 212 (left). The cipher, 452 numbers, is all on the right page of scan 211, with no decipherment on these pages. The key is that of [rumpf1675](../rumpf1675/NOTES.md) and [rumpf1676](../rumpf1676/NOTES.md), unchanged. It is not a new key.

## What it says

- The French faction in Sweden, long the stronger, has lost most of its credit, and the Crown seems easy to draw into the party of the allies.
- Letters of great weight that Count Bengt Oxenstern had written to the King were made away with through "the French intrigues". An inquiry is under way, and the French faction puts the blame on one Griepenhelm.

## Which cipher

After the cipher Rumpf explains, in clear, what he uses. Following Fagel's letter of 14 September he makes a beginning here with "het Cyffer van Myn Heer den Griffier" for the letters. For "de generalia, off heele woorden" he takes the numbers of the Province of Holland, handed to him before he left by Pensionary Van den Bosch. He dares not trust everything to the cipher of the Generality, which he believes is known, "hier en elders", to people who should not know it. He trusts far more the "Schuyfplanckie" (sliding board) of the Province of Holland, "met 5. Regels Cyffer en een Alphabeet onder de twee eerste". It may be the source of the other cipher of this volume, with its three runs of 24 numbers (issue #3244); that is our guess. The use of two sources agrees with his note of August 1676 (rumpf1676, scan 42).

## Test

Rules, copy and scripts were hashed before the table was applied by script (`verification/PREREG.md`, `PREREG.sha256`; on our machine only). Score: share of letters covered by Dutch words of the time. Tuned only on the letters of rumpf1676.

| part | score | best of 200 shuffled tables |
|---|---|---|
| **second paragraph, held out (262 letters)** | **0.836** | 0.420 |
| first paragraph (186) | 0.882 | 0.403 |
| both (448) | 0.855 | 0.388 |

- **The bar was 0.85 on the held-out part and 0.30 above the best shuffled table. The first was missed by 0.014, the second was met.** The rule was not changed afterwards.
- The table of `rumpf1675` alone, without the values added in `rumpf1676`, gives 0.378 on the held-out part (best shuffled 0.240): it has no number for l, q, w and x, and lacks many for other letters.

## Key

- No value of the table was changed. `key.tsv` is that of rumpf1676 plus one line: **76 = u**, probable, from two words of this letter (*consequentie*, *verduystert*). In rumpf1676, scan 16, 76 stands at the head of a word glossed *beliefde*, which it does not explain.
- Open code words: 305 (someone the letters were sent to, beside the King) and 987 (someone to be brought to reason).
- The numbers 84-130, empty in 1676, do not occur here.

## Transcription doubts

- 987 (L7) - read: 987; checked: image; middle figure blotted
- 26 (L15, first of two) - read: 26; checked: image; blotted, 26, 28 or 20; no place in the text
- 7 (L20, last) - read: 7; checked: image, decode; at the edge of the leaf; the word needs 70
- 6 (L22, last) - read: 6; checked: image; at the edge of the leaf

One reader, an AI agent (Claude Opus) that knew the table; no second copy was made. No person has checked the numbers or the reading. The clear words were copied quickly.

## Prior art, 28 December 2026

- This repository, its issues and pull requests, open and closed: nothing on this letter.
- Issue #3244 (Gustav Fagerlind) is about other letters in the same volume, in another cipher. It does not list scan 211.
- **Not checked:** a clear copy in the States General's registers (1.01.02 inv. 11673, December 1675), printed editions, DECODE. We do not say that there is no clear copy.

Photographs: Nationaal Archief. No image is copied here.

## Remaining gaps

- 305 and 987: the word list of the Province of Holland, still not found, or another letter with a word over them.
- A second, blind copy of the numbers.
- The register of the States General for December 1675.
