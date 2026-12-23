# Protocol: two Mantuan keys from cipher and period decipherment

Written 2026-12-23 18:43:40 +0100, before any transcription. Prepared by a Claude agent (claude-opus-5-6) for Brice Dudout.

## Pieces
- M: Guglielmo Malaspina, Prague, 30 May 1571 (Vestigia 6488, b. 452, ff. 117-118 and pasted slip f. 116). Two cipher parts:
  M1 = from "li dissi" to the clear words "il tutto alegramente", plus the short group after "ne parlai anco con"; clear on slip f. 116.
  M2 = from "quanto" to the end of the cipher on f. 117r; clear on slip f. 118.
- I: Annibale Iberti, Madrid, 6 April 1595 (Vestigia 6227, glossed; Vestigia 6228, second copy, no gloss). One passage, two lines.

## What was already seen
The images were opened at reduced size to find the passages. By eye, before this protocol, the writer saw that the last words of M2
("fano niente qui") seem to fit one sign per letter, and that "poi" in M1 seems to be 034. This is why the key of M is learned by a
script from M1 only, with no value typed by hand before the test.

## Copies
1. Two agents, separately, copy the cipher of M and I from crops with no clear text on them (for I, from V6228), signs only.
2. One more agent copies the clear only (slips 116 and 118, gloss of V6227), without the cipher being its subject.
3. The writer makes a first copy of the clear. Disagreements in the cipher are settled on the enlarged image, before any alignment, and listed.
4. All copies are frozen by SHA-256 before the alignment.

## Key of M
Learned by align.py on M1 only (cipher against slip f. 116). Signs that never align to a letter are treated as separators or nulls.
The key is frozen (SHA-256), then applied ONCE to M2.
Score: letters of slip f. 118 recovered, by edit distance: 1 - distance / length of the clear, clear letters only, u = v, i = j,
no doubled letters, abbreviations expanded in a separate file made before the alignment.
Controls: 200 keys with the letter values shuffled among the signs (seed 2312), same score; and M2 with its signs shuffled 200 times.
Pass: score at least 0.80 AND above the best of the 200 shuffled keys. Otherwise: "test failed", key "proposed, not validated".

## Key of I
Only one passage of some forty numbers exists, the same in both copies: nothing can be held out. No test will be claimed.
What will be reported: the alignment, how many numbers recur, and how many recurrences agree with the gloss. The key is "proposed, not validated"
whatever the result, unless an outside table or another letter confirms it.

## Unglossed passages
Any cipher without period clear will be read with the frozen keys and marked as such. After the test, corrections are allowed but listed.
