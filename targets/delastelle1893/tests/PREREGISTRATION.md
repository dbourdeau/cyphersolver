# Pre-registration (summary in English; the frozen original, in French, is `frozen/PREREG.md`)

Frozen on 29 Nov 2026, before any attempt on sentence 2. `frozen/` holds the transcription (`transcription.txt`),
the p. 28 alphabet, our description of the method (`METHODE.md`) and the pre-registration (`PREREG.md`).
`frozen/MANIFEST.sha256` gives the SHA-256 of each file; `scripts/delastelle.py` refuses to run if one changed
(`python targets/delastelle1893/scripts/delastelle.py freeze`).

- SHA-256 of `frozen/PREREG.md`: `2b2cabea472fe74d1d756131bbb40ba1763d73e2b77f818230bb978d07c147dd`
- SHA-256 of `frozen/MANIFEST.sha256`: `8841333efc739237870e508c887245fa98ee0e4dd8c7ec9d58ba0df596ec59a5`

Before the freeze, only the book's worked example (p. 32) and exercise 2 were decoded, to check the method.

## Hypothesis
Sentences 1 and 2 are enciphered separately, each from its start, with one 3-digit alphabet and two rounds
(groupings G1 then G2), the same for both sentences ("le chiffrage est exactement le même").

## Key recovery (uses the sentence-1 crib, stated in advance)
1. Decimated alphabets of the book (letters and numbers, every base and start) and the p. 28 alphabet, with uniform,
   alternating and 3-cycle groupings: meet in the middle on sentence 1.
2. Fall-back: any alphabet, rebuilt by constraints, kept only if it re-enciphers sentence 1 exactly.
3. Declared variant: S1 and S2 enciphered as one stream (215 signs).

## Decoding and pass criterion
One decoding of sentence 2. Pass: (1) the key gives sentence 1 exactly, 111 of 111 signs; (2) sentence 2 reads as
French, at least 95% of its words read by sense. The text is under 300 characters; this was stated in advance.

## What happened (after the freeze)
- Step 1 found no key: the challenge alphabet is not one of the book's decimated alphabets. The one-stream variant
  found none either.
- Step 2 found one. The PREREG wrote this fall-back "with uniform groupings"; we extended it to alternating
  groupings. This deviation concerns sentence 1 only, before sentence 2 was touched. Exactly one pair has no code
  collision: round 1 blocks 5, 4 alternating, round 2 blocks 7. The 81 unknown digits fall into 3 classes, so the
  alphabet is fixed up to renaming the digits. It re-enciphers sentence 1 exactly.
- Sentence 2 was decoded once: 18 of 18 words read. **Pass.**
