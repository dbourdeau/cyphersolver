# liesepostcard1905: Postcard from Liese to "Lieses Hans", about 1905 (catalogue 13083)

Status: read · 9 of 10 words · short text, floor of at most two holes used

An undated picture postcard, "Man steigt nach!", addressed "An Lieses Hans, am Platze" (over a struck-out "Müllers"). Three lines of numbers on the address side, 49 in all, run on into plain handwriting signed Liese.

## The key

Each letter is a number: a = 2, b = 3 and so on to z = 26, with one number for i and j. Two strokes over a number make an umlaut. Dashes stand between the words.

## Who read it

The key and the first reading come from this project's hunt of 21 December 2026 (`research/hunt_2026-12-21/hcportal/held.json`, Daniel Bourdeau with Claude); HCPortal listed the card as not solved. Tarruck Wheeler, with Claude (Anthropic), made the full copy of the numbers, corrected *kurzen* to *süszen* and read the plain lines (issue #4925, 29 December 2026, CC BY 4.0). Tobias Schrödel's books on the cards were not checked.

## Checks

`python targets/liesepostcard1905/decode.py --test` (from the repository root) writes decryption.txt and tries the other keys of the same kind: 8 of the 10 words are in the German lexicon with a = 2; no other start of the alphabet gives more than 1.

An AI agent of the review compared every number with the [scan](https://api.hcportal.eu/media/3100/cpc_--_____empty-01_adr.jpg). The word after *solchen* is 19.21.19.26.6.14 with two strokes over the 21, so *süszen* is right. The 4 has a cross stroke in some places and not in others, and the 9 is often open at the top, so 14 and 19 are told apart by the word in a few places. No person has checked the numbers. The card is in a private collection; no image is copied here.

## Transcription doubts

- critz, first number (line 1) - read: 4; checked: image, decode; the sign has the form of the 4 of *solchen*, and Fritz would need 7. The word stays a hole.
- 14 and 19 (several words) - read: as in transcription.txt; checked: image, decode; the 4 often has a cross stroke and the 9 is often open at the top, so in a few places the word decides.
- two strokes over the 21 (*süszen*, *müssen*) - read: umlaut; checked: image, decode, transcription; clear on the scan. The hunt's first reading *kurzen* was wrong.

## Remaining gaps

- *critz* in line 1 - blocker: too-short; the card has 4 where Fritz needs 7. Fritz is the likely word, but the card is addressed to Hans.

## Escalation

- [x] siblings: the other cards of the collection on HCPortal use other keys as far as known here.
- [x] clear-pages: the numbers run on into plain handwriting.
- [x] known-keys: not needed.
- [x] print: no earlier reading found on the HCPortal page or on the web (contributor, 28 December 2026).
- [x] key-rebuild: the whole key follows from its order.
- [x] retry: numbers compared again with the scan, 29 December 2026.
