# migliore1529: Piero del Migliore to Pier Francesco Portinari, May and June 1529

Status: read. 13 of 13 cipher words exact.
Contributed by Tarruck Wheeler (issue #5414, December 2026), on a key found by this project's hunt of 23 December 2026.
Method: key recovered based on adjacent plaintext. Not in the catalogue: the hunt had filed the letters as read.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/migliore1529.html)

## The letters

University of Pennsylvania, Kislak Center, Ms. Codex 466, letters to Pier Francesco Portinari, Florentine ambassador at Siena, 1529.
Public domain, on OPenn. Most of the text is in clear.

| place | date | signs | cipher words | from the key | class |
|---|---|---|---|---|---|
| [f44r](https://openn.library.upenn.edu/Data/0002/mscodex466/data/web/1674_0118_web.jpg) | 14 May 1529 | 30 | 8 | 8 | read |
| [f97r](https://openn.library.upenn.edu/Data/0002/mscodex466/data/web/1674_0256_web.jpg) | 8 June 1529 | 15 | 3 | 3 | read |
| [f98r](https://openn.library.upenn.edu/Data/0002/mscodex466/data/web/1674_0258_web.jpg) | 2 June 1529 | 8 | 2 | 2 | read |

Ff. 97r and 98r have a decipherment between the lines of the letter, but not over the signature.

## The key

Twenty signs, one for each letter: a β · b γ · c ε · d ο · e ρ · f ξ · g τ · h δ · i μ · l ω · m ϙ · n λ · o α · p ς · q ζ · r η · s θ · t κ · u ι · z φ.
The Greek letters stand for the look of the signs. In the other letters some persons have a sign of their own (a trident is the pope); none stands in these passages.

## Evidence

- The key was taken from the words written between the lines at the time.
- 35 words and phrases of f. 12v (460 signs) agree with the key in every sign ([keytest_f12v.tsv](keytest_f12v.tsv)); the h of *timotheo* stands in the cipher and not in the old decipherment. The words were in view when the signs were copied, so this is not a blind test.
- The letter q is not in that list; it stands on ff. 97r and 98r.

## Remarks

The library's record already names Piero del Migliore among the writers. The two cipher signatures agree with it, and they tie the letter of 14 May, signed only P. M., to him. The other cipher of the volume, of the Dieci di Libertà, is a different system and is not treated here.

## What was checked

- The key was run over all the signs by script (decode.py --check).
- The images were not compared in the review: on 30 December 2026 the server broke off before the pages were complete.
- A short web search by the contributor found no print. DECODE was not searched.
- No person has checked the images or the texts.

## Transcription doubts

- none: the contributor names none; the images were not compared in the review.

## Remaining gaps

None. The surname is cut short by the writer.

## Escalation

- [x] siblings: ff. 12v, 36v, 79r, 87r and 107r have the decipherment of the time.
- [x] clear-pages: used for the key.
- [x] known-keys: not needed.
- [x] print: a short web search only.
- [x] key-rebuild: done from the old decipherments.
- [x] retry: not needed.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5414): the full letter, the signature of f. 98r, the test and the translation. Key, and f. 44r and f. 97r before him: the hunt of 23 December 2026 in this project.
