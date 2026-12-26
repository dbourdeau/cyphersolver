# Henri IV to the baron du Tour, Monglat, 14 April 1603 (BnF, Français 20651, f. 81v)

**Status: read in part (91.7 % of the cipher words; open avenues).** Reading by Joshua Farrow (warrofua) with Claude, issue #3974, CC BY 4.0. No person has checked it.

The King writes to his ambassador with James VI of Scotland, eleven days after the death of Elizabeth I. The baron du Tour is to find out, if the
moment is right, whether James still wants a marriage of his eldest son with Henri's daughter, and to ask the sieur de Beaumont first.

## Document

- BnF, Français 20651, ff. 81r-82v; the cipher read here is f. 81v, lines 7-29: [Gallica view 95](https://gallica.bnf.fr/ark:/12148/btv1b9062224p/f95.item), left page.
- Our sweep of 22 Dec 2026 listed the letters of Henri IV and Villeroy to du Tour in this volume as "known key" (views 12-13, 33-35, 72-74, 82-84, 87-89, 96). View 95 was not named.
- 650 signs, 91 shapes ([transcription](transcription_f81v.tsv); [signs only](signs_f81v.txt), for the count); passages in clear stand between the cipher.

## Key

[key_f81v.tsv](key_f81v.tsv): signs for letters (several for each common letter), for syllables and for words, numbers and Roman numerals for words and names;
one kind of sign cancels the sign before it, another repeats it.

The values come from the words written over the cipher in 1603 on the next pages, ff. 82r-82v (76 shapes, 619 signs), and on f. 81v itself (4 shapes, 10 signs).
Eleven shapes (21 signs) have a value from the sense only: *luy* (six places), *f*, *tant*, *comme*, *occasion*, and *il, quand, nous, rien, i* once each; 46 is open.
Satoshi Tomokiyo had already reconstructed this cipher ("Maupas du Tour 1602-1603", from fr. 15972). The contributor did not use his table, and it was not compared here.

170 of the 650 signs of f. 81v carry a letter of 1603 ([glosses_f81v.tsv](glosses_f81v.tsv)); 154 agree with the key. The other places are explained in that file and in the reading.

## Reading

[reading.md](reading.md), [English](translation.md). `python3 decode.py` puts the key on the transcription and gives [raw_f81v.txt](raw_f81v.txt); the 29 places where the
reading differs are in [corrections_f81v.tsv](corrections_f81v.tsv).

## What was checked

- The review ran `decode.py`: the output is `raw_f81v.txt`. It counted 650 signs and 91 shapes.
- Lines 14-17, 28 and 29 of the transcription were compared with the Gallica image (about 150 signs): no difference in value.
- Words counted by script: 218 cipher words, 18 with a letter the signs do not give (slip, blot, unclear or empty place) or without a value; 200 are whole, 91.7 %.
  The contributor proposed "read"; under the 95 % bar it is "read in part".
- The contributor made two transcriptions in separate runs: 631 of 650 signs agree ([differences.tsv](differences.tsv)).

No person has checked the signs or the reading.

## Prior work

No printing or decipherment of this letter found by the contributor (Berger de Xivrey VI, Guadet VIII-IX, Kermaingant, Teulet IV-V, CSP Venetian X, the BnF catalogue).
The King's letter to Beaumont of the same day gives the same instruction in short (Laffleur de Kermaingant, *Mission de Beaumont*, 1895, pièces justificatives, p. 109).
Not checked: CSP Scotland XIII, BnF fr. 15972-15976, DECODE.

## Remaining gaps

- 46, after *audit* (*royaume* would fit) - blocker: no-key-material
- single letter at line 17, sign 1, and the blots in lines 14 and 15 - blocker: illegible
- 13 words where the clerk's sign gives another letter than the word needs, or none - blocker: workable (a second copy of the letter, if one is in fr. 15972-15976)

## Open avenues

- Tomokiyo's table for the sign 46 and for the eleven values from the sense.
- The other letters of the King and Villeroy in this volume, mostly without words over the cipher (views 34, 72-73, 82-84, 87-89).

## Escalation

- [x] siblings: ff. 82r-82v, with the words of 1603, gave the key
- [ ] siblings: the other letters of the volume in this cipher not read
- [x] clear-pages: ff. 81r-82v, the clear parts of this letter
- [x] known-keys: the cipher is on Tomokiyo's site; table not compared
- [x] print: see Prior work
- [x] key-rebuild: 90 of 91 shapes have a value
- [x] retry: second transcription, 19 differences, none changes a word that is counted as whole

## Provenance and licence

Transcription, key, glosses, script, reading and English: Joshua Farrow (warrofua) with Claude (Anthropic), issue #3974, CC BY 4.0. No image in the repository.
