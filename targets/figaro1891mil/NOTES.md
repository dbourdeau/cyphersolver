# Le Figaro, Portuguese number notice, 2 December 1891 (catalogue 6099)

Status: read (29 Dec 2026), by the floor for short texts: 17 of 19 cipher words as printed, 2 holes. Key state: recovered for the 18 signs that occur. Reading by Tarruck Wheeler (issue #4997). No earlier reading was found.

## The cipher

Each number is one letter (`key.tsv`); d, j and p are printed as themselves. The points and commas do not mark the words. Didier Müller's index files the notice under the heading 21, but there is no heading: the large 2 and the small 1 beside it are the number 21, the m of *muito*.

> Muito mal com a tua carta. Desejo melhoras. Fico peio[r] se não par[t]o. Sempre, toda a vida, teu Mil.

"Your letter made me feel very bad. I hope you get better. I shall be worse if I do not leave. Always, all my life, your Mil."

## Two places divided against the print

- End of line 2: `48` without a point, read 4 8 (*peior*, the old spelling of *pior*). 48 stands nowhere else.
- Line 3: `1. 4. 4.`, read 14 4 (*parto*). As printed it gives *pario*, which does not fit.

Both words count as holes.

## What is not sure

- The last word: a short name, or *mil*, a thousand ("yours a thousand times").
- The sentence breaks: *Fico peior. Se não parto, sempre ...* is possible too.
- Five signs stand once (2, 3, 19, 30 and j), each in a word the sense fixes.

## Checks

- Tarruck Wheeler's search in 12 languages: Portuguese 143.6 below zero, Spanish 169.8, French 180.8; the best of 40 shuffled texts 184.2. The program is not in the folder and these figures were not run again.
- Statistical validation (docs/_validate.py): 74 tokens, 18 types, pt-modern order 4: reading -2.115 per letter. Verdict: too short.
- `decode.py --check`: the words use every printed sign in order, and the key gives every word.

## Transcription doubts

- `48` (line 2) and `1. 4.` (line 3) - read: 4 8 and 14; checked: image, decode, transcription. The print is clear in both places.

## Remaining gaps

- `peio[r]`, `par[t]o`: 2 words - blocker: `no-key-material`; only the advertiser's slip could show how the numbers were divided.

## Escalation

- [x] siblings: the two Portuguese number notices of 1900 (figaro1900carta) have another key. There too the large first number is a letter, not a heading.
- [x] known-keys: the 1900 key does not read this notice.
- [x] print: Daniel Navarro Leiva lists the notice as unsolved; nothing in Reinhard's collection. Müller's index had no text (looked at by Tarruck Wheeler, 29 December 2026; the list did not answer the review's own query).
- [n/a] clear-pages: a newspaper notice.

## Credit

Tarruck Wheeler, with Claude (Anthropic): language, key, reading and translation, CC BY 4.0. Daniel Navarro Leiva: first typed copy. Didier Müller: crop and index. The image is linked, not copied: [18911202-21.jpg](https://www.apprendre-en-ligne.net/crypto/Figaro/1891/18911202-21.jpg). An AI model compared all four lines with it. No person has checked the numbers.
