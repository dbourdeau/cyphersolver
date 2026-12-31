# thokoly1682kapos: Imre Thököly to Du Vernay-Boucault, Kapos, 26 April 1682

Status: read in part, 19 of 26 cipher words (73.1%). Blocked: seven numbers occur once, and no second letter in this cipher is known.
Contributed by Dragynrain (issue #5559, December 2026). Catalogue 13148.
Method: key recovered based on adjacent plaintext.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/thokoly1682kapos.html)

Not the cipher of `thokoly1682` (Thököly to his envoys, 12 October 1682, in Hungarian): that one has two rows of numbers for letters.

## The letter

Printed in *Történelmi Tár*, "Thököly Imre és a franczia diplomatia", no. LXXXVIII, pp. 754-755, with the note that the key is missing:
[p. 754](https://archive.org/details/magyartrtnelmit02trgoog/page/n773/mode/1up), [p. 755](https://archive.org/details/magyartrtnelmit02trgoog/page/n774/mode/1up).
Latin, partly in clear. 130 numbers, 56 different. The original is in the French foreign ministry archive; the print does not give the volume.

## The key

- 2 to 56: letters. 75 to 222: syllables. Both in alphabetical order, i and j as one letter.
- 246, 283, 286 and 292 stand where the sense wants names.
- 27 of the 49 values rest on one word only (contributor's count).

## Evidence

- The 34 syllables run from *al* (75) to *ve* (222) without one out of place, and *ra re ri ru* are 193, 194, 195, 197; *ta te ti tu* 215, 216, 217, 219. The contributor chose some values by this order, so it is not fully independent.
- *renuntiatio armistitii* comes twice, in two cases, and both times the sense wants it.
- Faigel's letter of the same day (no. LXXXVII) says that the envoy of the vizier of Buda invites Thököly to Buda.

## What was checked

- All 130 numbers against the page scans n773 and n774 (review, 31 December 2026): no difference.
- The key over all numbers by script (decode.py --check), and the alphabetical order by script.
- The statistical test (docs/_validate.py) is underdetermined: 123 numbers, 49 different, are too few for a key of syllables.
- Not checked: the manuscript; Angyal's biography; Vámos and Vadai 2013 and Láng 2015, which nobody here has seen. So it is not claimed as the first decipherment.
- No person has checked the reading.

## Transcription doubts

- 95 (p. 755, in a-95-mistitii) - read: 95; checked: image (the print), decode; 49 (r) is expected.

## Remaining gaps

- 246, 283, 286, 292 (names) - blocker: no-key-material
- 203, 144, 95 - blocker: no-key-material

## Escalation

- [x] siblings: catalogue 13149 (Faigel to Akakia, 3 February 1682) is in another code (Brice Dudout and the contributor, issue #5559). Faigel's letter of 26 April is printed deciphered, without its numbers.
- [x] clear-pages: the clear Latin of the letter gave the words.
- [x] known-keys: the key printed in the pamphlet on Du Vernay (TCP A49695) is another code (contributor).
- [x] print: contributor's searches; two works not seen.
- [x] key-rebuild: done.
- [x] retry: 144 stands where the list would have *ja*, which does not fit the word.

## Credit

Dragynrain, with Claude Opus 5.6 (issue #5559). Brice Dudout tested both keys on catalogue 13149.
