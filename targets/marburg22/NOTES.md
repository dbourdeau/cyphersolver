# A coded note on cloth sold by a sister, Whitsun [15]35, in Marburg, Universitätsbibliothek, Ms. 22, f. 106v (contributed)

Status: read (52 of 54 words, 96.3%); key recovered from ciphertext-only.

Marburg, Universitätsbibliothek, Ms. 22, f. 106v. Library scan, https://doi.org/10.17192/eb2022.0007, image 216.

Not two recipes, as the catalogue says: the writer notes what a sister took for cloth she sold with two other women, and doubts the sums.

## The key

Each vowel is replaced by the next letter: a > b, e > f, i > k, o > p, u > x. The other letters stand for themselves, and b, f, k, p and x can also be themselves; some vowels stay plain. The table is `key.tsv`. The rule is a well-known medieval one, and it gives connected German in every line.

## How it was found

All ways of letting five letters stand for the five vowels were scored against early German text; this key came first (contributor's test, not repeated).

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- xnsfr (above the second struck word) - read: unser, with one or two more strokes at the end; checked: image (by the contributor's AI model), decode; the ending stays open, counted as a hole
- tzkknfn (second item) - read: tz..nen, the name or trade of the second woman; checked: image (by the contributor's AI model), decode; not understood, counted as a hole
- the last stroke of xxij - read: a half (21½), because the stroke is crossed; checked: image (by the contributor's AI model), decode; the text does not settle it

## Remaining gaps

Only the words in [ ] in `reading.md`: mended misprints or slips, and doubtful words. They are inside the limit for a read text.

## Escalation

Not needed: read.

## Prior art

No earlier reading found by the contributor in web searches and in this repository, nor in the AI Decipherment Register (HCPortal, our copy). The catalogue (Heyne 2002) calls it "2 Rezepte in Geheimschrift" without a reading; it was seen only as the entry in the Handschriftenportal, not in print.

## Images checked

The slip on image 216 was read next to the transcription on 24 December 2026; two misread letters were missed then and corrected on 26 December (see below). The deleted words are left out of the text.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3457. Filed by the maintainers. No person is recorded as having compared the text with the image.

## Independent verification (26 December 2026)

Jakub Frąckiewicz with Gemini (Antigravity) made a second transcription from the [library scan](https://archiv.ub.uni-marburg.de/eb/2022/0007/jpg/def/Image00216.jpg), by their account before opening the files of this folder, and ran `python decode.py --check` again. An AI model made it, not a person; the second transcription was not posted.

- It confirms the vowel rule in every line, the two struck words (`gpfllkn` in line 2, `gpfglkn` in line 4), the crossed last stroke of `xxij` (21½), and the two open words (`xnsfr..`, `tzkknfn`). The umlaut mark stands over the `x` of `txchlk` (*tüchli*).
- **Two corrections**, looked up on the scan by the maintainers' AI agent and taken into the text:
  1. Line 3: `sprbch`, *sprach* (said), not `sprkch`, *sprich*. The letter is closed at the foot like the b in `gbntz` and `hblb`.
  2. Line 9: `kst`, *ist* (is), not `kfr`, *ier*. The second letter is the st ligature of `schwfstfr` and `pfkngstfn`.
- **Not taken in:** line 3 has a blotted sign with a stroke above it between `gbntz` and `sp`. The contributor reads `x̄`, *u[nd]* (and). It may as well be struck out, so it is left out of the text and the count.
- Line 5: the money sign after `xvj` has two tall strokes. It is kept as ß, shilling; a joined fl, guilder, is possible.

The count stays 52 of 54.
