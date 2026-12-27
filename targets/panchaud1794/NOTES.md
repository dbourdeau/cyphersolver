# Panchaud and Braggiotti to the griffier Fagel, Constantinople, 26 March and 10 May 1794: two coded passages

Status: read with known key (Kroll's codebook, NA 1.02.20 inv. 785); contributed by Team CIARA, issue #3501. A: 37 of 37 words. B: 56 of 58 words (96.6%).

Nationaal Archief, The Hague, 1.02.20 (Legatie in Turkije) inv. 833, "Register van uitgaande brieven aan de griffier Fagel":

- A: scan 0010, left page, letter of 26 March 1794 (101 groups).
- B: scan 0011, right page, letter of 10 May 1794, heading on the left page (116 groups).

J. P. Panchaud and R. Braggiotti ran the Dutch legation at Constantinople in 1793-1796. The inventory files the register under their names; the copies are not signed. The letters are in French, the coded passages in Dutch.

## What they say

A: the rebels in Bulgaria are said to be led by descendants of the khans of the Crimea, a house said here to have a claim to the Ottoman throne. The rebels are not identified here.

B: the Ottoman ministry seems to trust France and Sweden most. Sweden plays a strange part: it condemns the events in Europe at times and then approves of them. That the subject of the sentence is the ministry comes from the French sentence before it; the group itself is a hole.

## The key

The legation's own codebook, inv. 785, scans 0002-0005; the same book as in `../dedem1788` (`key/kroll785_values.tsv`). Codes run from 1 to about 3945; blank entries are nulls. 2504 is "begin des Briefs", 901 "einde des briefs", 301 "fin de la lettre"; the groups before and after these marks are padding. The Nota on scan 0005 gives a rule: an infinitive followed by a character for g is a noun, and its last e becomes i (its example is faciliteering). So 2752 2391 (volgen + g) is "volging".

`key.tsv` holds the 190 groups used here. 36 of them are also in `kroll785_values.tsv` and agree.

## Files

`transcription.txt`, `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- B, line 1, group 9 - read: `39202`; clearly written so; the book ends near 3945. Taken as 3902 it is "dit Ministerie", which fits; it stays a hole; checked: image, decode
- B, line 4, group 10 - read: `652?`; written after a struck-out 56; 652 is "eu" (keurende); checked: image, decode
- B, line 6, group 7 - read: `1408?`; the third digit is blotted, of the height of a 0; 1408 is "goed". Without it B is 55 of 58 words (94.8%); checked: image, decode

"wonderlijk rol" and "der de Krim" are as the key gives them.

## Remaining gaps

- **39202 (B)** (blocker: no-key-material). The codebook has no such group. 3902, "dit Ministerie", is the likely intention, but the group occurs once.

## Escalation

- [x] siblings - `dedem1788` has the same codebook; other coded passages of inv. 833 were not looked for by the maintainers
- [x] clear-pages - none beside the passages; the letters as received (papers of the griffier or the States General) were not looked for
- [x] known-keys - inv. 785, every group looked up; the second copy, inv. 164, agrees for 30 entries drawn at random (the contributor's check)
- [x] print - see Prior art
- [x] key-rebuild - not needed: the codebook survives
- [x] retry - 39202 compared with the scan again

## Prior art

No reading found by the contributor or in the maintainers' web searches and our copy of the HCPortal register. DECODE has no record of these letters according to the contributor. Not seen: Nanninga, *Bronnen tot de geschiedenis van den Levantschen handel*, the volumes for 1765-1826. So this is not claimed as a first reading.

## Images checked

The maintainers' AI review compared all 217 groups with scans 0010 and 0011 (no difference) and looked up all 190 codes on the scans of inv. 785: 189 agreed, and 1009 was corrected from "goeds" to "goede". The contributor confirmed that and the g rule on the scans.

A second copy by an AI model for issue #3777 (24 Dec 2026) has the same 217 groups; of the 189 codes that the book has, 188 have the value given here, and 1062 has no word in the book: the heading K stands there and the writer used it for the letter.

## Provenance and licence

Finding, transcription, key look-up, reading and translation by Team CIARA, with Claude Code (Claude Opus 5.6 and 5.5), CC BY 4.0, stated in issue #3501 on 24 December 2026. Filed by the maintainers. No person is recorded as having compared the text with the images.
