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

The slip on image 216 was read next to the transcription: the coded words agree. The deleted words are left out of the text.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3457. Filed by the maintainers. No person is recorded as having compared the text with the image.

## Independent verification (26 December 2026)

Jakub Frąckiewicz with Gemini (Antigravity) performed an independent blind transcription and verification from the full-resolution library scan (`https://archiv.ub.uni-marburg.de/eb/2022/0007/jpg/def/Image00216.jpg`, Universitätsbibliothek Marburg Ms. 22, f. 106v glued slip) before opening the repository transcription or reading files, and re-ran `python decode.py --check`.

- **Key and overall reading confirmed:** The vowel-shift rule (`a > b`, `e > f`, `i > k`, `o > p`, `u > x`, with plain `o` in `gofglkn`, plain `u` in `mupmfn`, plain `a` in `abfr`, and an umlaut mark over `x` in `tẍchlk` = *tüchli*) is confirmed across every line, as are the two struck-out words (`gpfllkn` on line 2; `gpfglkn` on line 4), the halving stroke through the final `j` of `xxij` (`21½`) on line 7, and the two open readings (`xnsfr..` cramped above struck `gpfglkn` on line 4; `tzkknfn` on line 6). `decode.py --check` reproduces `decryption.txt` (54 words, 2 holes, 0.963).
- **Proposed palaeographic refinements (existing files left intact for maintainer review):**
  1. **Line 3 (`gbntz sp sprkch`):** On the high-resolution crop, `gbnz` (*ganz*) is followed by a separate letter with an abbreviation macron above it (`x̄` = *u[nd]*), then `sp` (*so*) and **`sprbch`** (*sprach*, preterite matching *hat ... verkoft* — compare `b` in `hbt`, `gbnz`, `hblb`, `bbfr`) rather than `sprkch` (*sprich*), giving *ganz u[nd] so sprach s' es sig halb ...* ("entirely, and so she said it was half ...").
  2. **Line 9 (`xnd kfr pxch nxkt`):** Word 2 shows a clear `st` ligature identical to `schwfstfr` (line 1) and `pfkngstfn` (line 9), reading **`kst`** (*ist*) rather than `kfr` (*ier*), giving *und ist ouch nuit uff pfingsten anno xxxv* ("and it is also nothing on Whitsun, year [15]35").
  3. **Line 5 (`{xvj} {ß}`):** The currency mark after `xvj` has two tall vertical strokes, closer to `ß` (*Schilling*, as transcribed) or a ligated `fl` (*Gulden*), distinct from the single-loop `ß` in the different hand at the bottom of the main folio.

