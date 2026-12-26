# Henri IV to the baron du Tour, Monglat, 14 April 1603 (BnF, Français 20651, f. 81v)

**Status: read in part, open avenues.** 200 of 218 cipher words (91.7 %). Reading by Joshua Farrow (warrofua) with Claude, issue #3974, CC BY 4.0. No person has checked it.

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
Ten shapes (20 signs) have a value from the sense only: *luy* (six places), *f*, *tant*, *comme*, *occasion*, and *il, quand, nous, rien, i* once each; 46 (one sign) is open.
Satoshi Tomokiyo had already reconstructed this cipher ("Maupas du Tour 1602-1603", from fr. 15972). The contributor did not use his table.
**Compared on 26 Dec 2026** (his picture henryiv_Tour.png on [henryiv.htm](https://cryptiana.web.fc2.com/code/henryiv.htm#Tour), by an AI agent): it is the same cipher.

- 46 is not in his table, so it stays open.
- Four of the ten values taken from the sense are in it: *luy*, *comme* (60), *il* (W) and, with his question mark, *tant*. They cover 11 of the 20 signs.
- Not in it: *rien, nous, occasion, i*, and the figure 5 for *f*. For the inverted T he has "grand?", here it is *quand*.
- Small differences: the double cross is *faire* in his table and *faict* here; the sign like a pi is *se* there and *si* here; the figure 9 is *c* there and *d* here;
  he takes the 8 with an open top for a null, here it is *y* (one place). The words of 1603 over this letter support the values used here for the first three signs. No count changes.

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

## Transcription doubts

- s29 or s20 (line 9, sign 5) - read: s29 "s"; checked: image, decode, transcription; the top is like s29, the tail is a blotted loop; second reader s20 "r"; "soit" needs s; counted as a hole.
- s77 or s39 (line 9, sign 32) - read: s77 "de"; checked: image, decode, transcription; half lost in the gutter; second reader s39 "l"; "desire" needs de; counted as a hole.
- blot (line 14, sign 27) - read: s13 "o"; checked: image, decode, transcription; second reader nothing; "filz" follows; counted as a hole.
- s88 (line 15, sign 2) - read: a blotted sign taken for "is"; checked: image, decode, transcription; second reader nothing; "filz aisné" stands in the King's letter to Beaumont of the same day; counted as a hole.
- s21 or s40 (line 15, sign 10) - read: s21 "re"; checked: image, decode, transcription; second reader s40 "l", which "fille" needs; counted as a hole.
- s28 (line 17, sign 1) - read: s28 "t"; checked: image, decode, transcription; a single letter, no word found; counted as a hole.
- s04 (line 23, sign 20) - read: s04 "n"; checked: image, decode, transcription; in the gutter, second reader nothing; "personnes"; counted as a hole.
- s35 or s33 (line 25, sign 9) - read: s35 "f"; checked: image, decode, transcription; second reader s33 "c", which "indiscretion" needs; counted as a hole.

All other places where the two transcriptions differ give the same value (`differences.tsv`).

## Remaining gaps

- 46, after *audit* (*royaume* would fit) - blocker: no-key-material
- single letter at line 17, sign 1, and the blots in lines 14 and 15 - blocker: illegible
- 14 words where the clerk's sign gives another letter than the word needs, or none - blocker: workable (a second copy of the letter, if one is in fr. 15972-15976)

## Open avenues

- A second copy of this letter, for the fourteen words with a wrong or missing sign and for 46.
- The other letters of the King and Villeroy in this volume, mostly without words over the cipher (views 34, 72-73, 82-84, 87-89).

## Escalation

- [x] siblings: ff. 82r-82v, with the words of 1603, gave the key; the other letters of the volume in this cipher are not read (open avenue)
- [x] clear-pages: ff. 81r-82v, the clear parts of this letter
- [x] known-keys: Tomokiyo's table compared on 26 Dec 2026: same cipher, 46 not in it, four of the ten values from the sense confirmed
- [x] print: see Prior work
- [x] key-rebuild: 90 of 91 shapes have a value
- [x] retry: second transcription, 19 differences, none changes a word that is counted as whole

## Provenance and licence

Transcription, key, glosses, script, reading and English: Joshua Farrow (warrofua) with Claude (Anthropic), issue #3974, CC BY 4.0. No image in the repository.
