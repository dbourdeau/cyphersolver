# Pieter Vogelsangh, Copenhagen, to Johan de Witt, 13 September 1659 and 29 March 1660 (catalogue 13092): bare in the print, deciphered at the time on the originals

**Status: decoded, not read.** The key gives 17 of 24 cipher words whole (70.8%; 112 of 117 letters of the reading). The other seven each have one wrong or missing number, and in all seven the slip is in the original letter. The decipherments of the time, found on the letters, supply all 24 words (they write Terlon and selfs where the numbers have terlong and a longer selffs). No person has checked the copy or the reading.

## Earlier work

- **De Witt's side, 1659-1660.** Both letters carry a short decipherment, on the blank page or at the foot (we have not identified the hand) ([contemporary.txt](contemporary.txt)). Vogelsangh had written beside the numbers that De Witt should decipher them himself ("te ontcijfferen bij U Wel Ed. selffs"). So the passages were deciphered at the time; the print of 1725 left the numbers bare.
- **This project (D. Bourdeau), 23 December 2026.** The hunt of that day (`research/hunt_2026-12-23/print_runs2/held.json`) recovered the key from the print alone: the 24-letter alphabet, the settings A, M and T, the setting letter S behind the printed G, and a draft of all the passages. The key is that result. Our copy was made with the draft known, so this is not a blind reading.
- **Pull request #4649 (opened earlier on the same catalogue entry 13092, 28 December 2026, 16:43 UTC; ours 17:19 UTC).** Its description announces 119 cipher numbers; our transcription has 117 (80 for 1659, 37 for 1660). It uses the same sliding 24-letter rule, and its state is `read` with 17 of 23 words exact and 6 marked; ours is 17 of 24 words, decoded, not read. What we add: the originals, the contemporary decipherments, and a test on three more letters (374 of 389 letters). The key goes back to the hunt of D. Bourdeau (credited above).
- **What we add.** The originals, the decipherments of the time, the cause of the odd letters, a test of the key on other letters, and one short rule for all settings.

## What the letters say

Vogelsangh was a Dutch envoy at Copenhagen while the Swedes besieged it.

- **13 September 1659.** Montagu, who commanded the English fleet, is "no better than a Swede himself". If the grain he has written about can suffice, it will "not be ample". And some persons had tried to have a complaint made to the Dutch government "about your conduct", that is, De Witt's.
- **29 March 1660.** Sidney, the English envoy, is complained of by the principals, and most of the cause of it is "a corrupted Terlon", the French ambassador.

De Witt answered the first letter on 22 September in clear. He speaks of those "over welckers beleydt tegenwoordigh geklaeght wordt" (whose conduct is now complained of; vol. VI p. 177). That is the third passage, almost word for word.

## The key

Alphabet a b c d e f g h i k l m n o p q r s t v w x y z. A capital letter sets it and holds until the next capital. The setting letter is 90, the next letter 89, then 88, and so on round; numbers 24 apart are the same letter. [key.tsv](key.tsv) lists the 74 pairs of setting and number used here; `replay.py` has the rule.

De Witt describes the same thing on 17 October 1659 (vol. VI p. 203). In a note about Terlon many numbers were wrongly set, though the right letters could be guessed from the sense; and in one place a new capital had been forgotten, so that he had to suppose an A although "the index" still stood on O. The note on inv. 1555 scan 46 fits: it is about Terlon, its last setting before the gap is O, and an A is added in its margin.

## The seven words

| word | numbers | key gives | decipherment of the time |
|---|---|---|---|
| beter, een, Sweed | 23 three times (setting T) | o | e; 32 would be e |
| selffs, ruijm | 76 twice (settings T and A) | i, p | f, m; 79 would give both |
| gecorrumpeerde | no number after 71 | - | e |
| Sidneij | no number after 87 | - | n |

We first took 23 and 76 for misprints of 32 and 79. The original has 23 and 76 too, so the writer made the slips. That he turned the figures round is our guess. The only fault of the print in the numbers and settings is G for S.

## Test of the key on other letters

The three passages are too short to test a key by themselves: 117 numbers under four setting letters (S, T, A, M), in sentences that suggest the words. So we used other letters. The rule was written down and hashed ([test/PROTOCOL.md](test/PROTOCOL.md)) after seeing thumbnails of the scans but before copying any number from them. Words written over the numbers at the time were then copied from three letters (inv. 1555, scans 31, 46 and 50) into [test/glossed.tsv](test/glossed.tsv), frozen, and measured once.

- **Result:** 374 of 389 letters agree (96.1%), in 79 words and eight settings (A B H K M N O S). The best of 200 shuffled alphabets gives 34.5%, the mean 16.4%. The bar was 85% and 30 points above the best control.
- Four words were left out before the run because a number or the first letter of the gloss was in doubt.
- **Limits.** One model copied these numbers, and it knew the rule and saw the words above them. No second copy was made of them. The setting T is not in the test.
- The 1725 print gives two of the three notes in clear (vol. VI pp. 201 and following), without their names: "den Heer T....", "den Heer M....". The numbers give Terlon, De Thou and Meadows (written Meadouw).

## Checks of the copy

- Erratum: test/PROTOCOL.md, written before the check, says 1723; the volume is of 1725. The file is hashed and left as it was.
- All 117 numbers were copied from the print and from the originals; the two agree throughout.
- A second model copied both without the key, the reading or our copy: no difference in any of the 117 numbers. It read the first setting letter in the original as S, perhaps G.

## Other keys and other passages

- **`beuningen1666`** (Van Beuningen, 1664-1666): same 24-letter alphabet and setting letter, but it counts up from 1. Not interchangeable with this one. **`beuningen1653`** is a different table with fixed values. **`dewitt1833`** is an American code book and has nothing to do with this.
- **Amsterdam key sheet** (`research/leads.json` 2714, Stadsarchief Amsterdam 292, inv. 156), "Cyffer tot de correspondentie te houden met de Heer Pensionaris Vogelsangh": by the copy recorded there it can be seen online and is a plain substitution (a = 7, b = 6 ...). It is not this cipher. We did not open it again.
- **In the print.** A search of the machine text of vol. VI for runs of numbers found no other passage of Vogelsangh. The one other run, p. 545, is Ysbrandts, 1666.
- **In the archive.** More of his numbers in this cipher, with words over them, are in inv. 1555, scans 48, 49, 54, 61 and 67. Inv. 1556, scans 3, 4, 20 and 21 (June and July 1659) have numbers without setting letters; scans 3 and 4 have no words over them. These were not worked on. Inv. 1552, 1553 and 1557 were not looked through.

## Transcription doubts

- sept1659.p1g1 `S` - read: S; checked: image; the print has G, the letter in the original has a flourish; S gives "den heer", which the decipherment of the time has.
- sept1659.p3g1 - read: a struck-out sign before 77, perhaps A; checked: image; no new setting, A holds.

## Remaining gaps

- The seven words above - blocker: no-key-material: the original has the slips; only the sense and the decipherments of the time supply the letters.
- Inv. 1556, scans 3 and 4, June 1659, numbers without setting letters - blocker: not-attempted: seen as thumbnails only.
- *Brieven aan Johan de Witt* I (Fruin and Japikse, 1919) - blocker: not-attempted: no copy we may open by machine was found; see PRIOR_ART.md.

## Escalation

- [x] siblings: three letters with words over the numbers, used for the test.
- [x] clear-pages: De Witt's answers of 22 September and 17 October 1659.
- [x] known-keys: see above.
- [ ] print: Fruin and Japikse not seen.
- [x] key-rebuild: the rule, tested on other letters.
- [x] retry: original against print, and a second copy.
- [x] physical: scans of the originals seen online.

## Who

Feng-Yi (Hamilton) Wang (agp1p7), PR #4649: the first pull request on these letters (28 December 2026, 16:43 UTC), from the print alone. It has the same 117 numbers, the same rule and the same words; its description says 119, but its file has 117. Its control (10,000 random alphabets, none better) also passes. D. Bourdeau with Claude: the find in the print, the key, the first draft. Brice Dudout with Claude agents: the originals and the decipherments of the time located, the copy, the test. No image is reproduced; the scans are on the site of the Nationaal Archief.
