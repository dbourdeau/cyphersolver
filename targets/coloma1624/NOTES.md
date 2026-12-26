# The Spanish ambassador in London to Olivares, 2 July 1624 (BNE Mss/9373)

Status: attempted, open. Decoded, not read: the key gives connected phrases, but many sentences have holes or do not parse.
Key state: partial. 97 signs well supported, 29 probable, 49 without a value.

Catalogue 11987. Madrid, Biblioteca Nacional de España, Mss/9373, ff. 235-236v ([scan](https://bnedigital.bne.es/bd/card?oid=0000139724&site=bdh), images 238-240): 57 lines of cipher in a letter otherwise in clear. The library's record names the writer as Carlos Coloma; this was not checked further.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [decoded text](reading.md) · [English](translation.md)

## What can be made out

The writer complains of the freedom with which people write, mentions subsidies and the clergy, and seems to weigh whether to wait or to act. Clear phrases: *sin medios para defenderse*, *me confieso por más apto para ser empleado en*, *la ingratitud y atrevimien[t]o*, *que lo [h]an publicado y lo publican*.

## Key

- Syllables stand for other syllables with the same vowel, in rows (*san sen sin son sun* = la le li lo lu).
- Low numbers are letters (6-8 a, 9-11 e, 12-13 d). Most three-figure numbers and marked signs have no value; many are probably words.

## How it was found

Carlos Ortega (coforfe), with Claude Code, from the signs alone, with a search restricted to rows as in [ronquillo1687](../ronquillo1687/NOTES.md). The key of [coloma1622](../coloma1622/NOTES.md) does not fit. Ten lines (f. 235v, 21-30) were set aside; the frozen table beat all 2,000 shuffled tables on them (contributor's record; not repeated here). Twelve values were added afterwards from context.

## What was checked

- The review applied the key to all 57 lines: 863 groups, 175 different, the same output as the contributor's.
- Lines 235r.1-4 agree with a crop of the scan published by the contributor. The rest was not compared: the library's site refused the review's script.
- 264 of 364 words of the decoded text have no mark (72.5%). This is an upper limit, because some unmarked strings are not words.

No person has checked the signs or the text.

## Prior work

No reading found by the contributor in a brief web search. Simancas and printed editions were not checked.

## Remaining gaps

- 49 signs without a value (_xi_, 139 and 140 occur several times; most of the others once) - blocker: workable
- 29 probable values - blocker: workable
- line ends in the inner margin of f. 235v - blocker: illegible

## Escalation

- [ ] siblings: other letters of Coloma of 1623-24 not searched
- [x] clear-pages: the clear part of the letter does not repeat the cipher
- [x] known-keys: coloma1622 does not fit
- [ ] print: not searched
- [ ] key-rebuild: open signs need more text
- [x] retry: the transcription was checked again with the key known

## Provenance and licence

Transcription, key, decoded text and translation: Carlos Ortega (coforfe) with Claude Code, issue #3963, CC BY 4.0 (https://github.com/coforfe/carta-londres-1624).
