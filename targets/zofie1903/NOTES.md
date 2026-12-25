# Žofie's cipher postcard to Jaroslav Heřmaníček, 4 March 1903

Status: read. 12 of 13 cipher words; the d of *Werde* looks like an a. The text has fewer than 40 words, so the floor for short texts is used (one hole).
Key state: the part of each of the 55 places is known; the rule behind it is not.

Picture postcard from Veselí, private album, shown by Vladimír Groš on [Veselí historické](https://www.veselihistoricke.cz/zlaty-vek-pohlednice), card no. 753, [cipher side](https://www.veselihistoricke.cz/cardfiles/card-veselihistoricke/card-21593/img/7b0648efd691f24030b2e63fc38c3b38.jpg), catalogue 5505.

[Transcription](transcription.txt) · [place map](key.txt) · [key output](decryption.txt) · [Czech and German](reading.md) · [English](translation.md) · [decode.py](decode.py)

## What it says

A greeting for a special day in Czech, then a toast in German: hearty congratulations, and Žofie will drink a little glass to the health of Jaroslav. The card does not say which day it is.

## The cipher

No letter is replaced. The message is cut into four parts, and the parts are mixed on six rows. Each part keeps its order, from left to right and from top to bottom. A place holds one to four letters. "Pa Ž." at the end is the signature.

| part | text |
|---|---|
| 1 | Srdečněblahopř |
| 2 | ejeknešnimudn |
| 3 | u.werdeaucheinGlä |
| 4 | sschenaufIhrwohltringenPaŽ. |

## Evidence

- All 55 places are used once. `decode.py` gives the text above.
- The parts are cut inside words (blahopř-eje, dn-u, Glä-sschen), so one part is joined to the next by the words.
- Both sentences are common formulas for a greeting card.
- The ink of the German places is darker on the scan. We see it too on many of them (ss, w, ch, au, trin). The contributor measured it, but saw it while solving, so it is not a blind test.

Limits: the place map is free, place by place, and no rule for it is known. With such a map the letters alone do not prove a text. The evidence is the sense, the joins and the ink. 12 maps give the same four parts; they only exchange equal letters.

## Transcription

We compared the 55 places with the scan: they agree with the contributor's, except row 2, place 8. The contributor has d and calls it close to an a; we see an a. The word needs d. Small marks beside row 4, place 2 and row 6, place 2 are taken as stray.

## Transcription doubts

- a (row 2, place 8) - read: d, seen as a; checked: image, decode, transcription (the contributor has d and calls it close to an a); *Werde* needs d, so the word is a hole.
- marks beside row 4, place 2 and row 6, place 2 - read: stray marks; checked: image, decode; the text needs no letter there.

## Prior work

The gallery calls the card an encrypted message and gives no reading. The contributor found none.

## Remaining gaps

- the d of *Werde* - blocker: illegible; seen as a
- the rule of the place map - blocker: no-key-material; one card only

## Escalation

- [x] siblings: no other cipher card of this pair is known to us; the album was not searched
- [x] clear-pages: the address side has no key
- [x] known-keys: none
- [x] print: none found by the contributor
- [x] key-rebuild: the place map is complete
- [x] retry: replayed in the review

## Provenance

M2gabyte with Claude Opus 5.5, issue #2827, 19 December 2026: transcription, place map and reading. The issue gives no licence, so its text is not copied; the files have its values. The notes, English and `decode.py` are by the maintainers' AI agent. No person who knows Czech or German has checked the text. The image belongs to the gallery and is linked, not copied.
