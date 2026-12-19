# hopken1739_treaty2digit: a two-digit Latin cipher for the secret Swedish-Ottoman treaty of December 1739 (Riksarkivet R0003582, images 287-293; catalogue 1771, issue #2534)

Status: in progress (17 Dec 2026). Two passages of a seven-spread enclosure are decoded with a 22-value substitution key that is new in this repository: image 288 left (318 groups, Article 1) and images 293 left and right (678 groups, the closing ratification clause). Both decode letter for letter into Latin; the transcriptions are the contributor's, not compared with the images by the project; the other spreads (287, 289-292) are not transcribed. Not written up; no page.

Catalogue 1771 is multi-system: the Höpken-Carlson correspondence of 1739-41 uses several systems in one volume (`../hopken1739/`, `../hopken1740/`, `../hopken1740_code3/`, `../hopken1739_3digit/`, `../hopken1740_3digit/`). This is a further one key, one target.

## What was submitted

Issue #2534 (Vincent Johansson, GitHub OrjanLax345, 16 Dec 2026; the work was done with an AI assistant, Antigravity / Gemini, under his direction, as he states) reports a "blind crack" of a two-digit cipher on R0003582 images 288L and 293LR, with the table of 22 values,
the 318 tokens of 288L, the decrypted lines of both, and a reading and English. Tokens of 293LR (678) are in his `results_constantinople_1740.json`
(github.com/OrjanLax345/computational-philology-cryptanalysis, `early_modern_wave2/data/`), fetched here read-only on 17 Dec 2026 and filed as `transcription_293LR.txt`.
The same issue also carries three other items, handled elsewhere: "Code 1" and "Code 2" are the codes of `../hopken1739/` and `../hopken1740/` and are not new; the postscript of images 263 and 264L is a proposal held in `../hopken1739/NOTES.md`; image 115R repeats issue #924.

## The system

A monoalphabetic substitution of Latin letters by two-digit numbers, in reversed blocks: A-F as 15 down to 10, G-L as 16 to 20, X 21, M-U as 30 down to 22 (U and V one value), Z 40 (`key.tsv`). 22 values; no nulls, no word division, no I/J or U/V distinction.
Its structure is regular enough that a table of this kind is easy to recover from a text this long: 996 letters in all.

## What was checked here (PR review of #2534 and integration, 17 Dec 2026)

`python targets/hopken1739_treaty2digit/decode.py` prints:

- 288L: the 318 tokens of the issue equal those of the contributor's JSON; all 318 groups have a value in `key.tsv`; the decode equals his literal lines
  ("ARTICULOS SEQUENTES CONCLUDERE STATUIMUS ART PRIMUS INTER SER ET POTENT REGEM FRIDERICUM ...") letter for letter, and the divided Latin of `reading_288L.md` equals the decode;
- 293LR: all 678 tokens of his JSON have a value and the decode equals his 31 literal lines; the divided Latin of `reading_293LR.md` equals the decode except at the three one-digit scribal slips he names (D for I in IMMUNITATIBUS, CT for ET, B for C in CONSTANTINOPOLI).

Not checked: the transcriptions against the images (Riksarkivet R0003582; the images were not opened here); the 293LR tokens are not in the issue body and were not compared with any image; the
superscript corrections the contributor reports in the manuscript (a "(25 18)" over the group FRIDERICUM, "(29)" in SPONDEMUS, "(28)" in MAIOREM); the Latin against the printed treaty.

## Not blind, and what "new" means

- The text is printed: the treaty of December 1739 appears in Sverges Traktater VIII:1, pp. 278-283 (Latin version, as given by FriVer+) and in F. A. W. Wenck, *Codex iuris gentium recentissimi*, vol. 1 (1781), pp. 504-518; `../hopken1740_code3/NOTES.md` had already named Wenck and identified images 282-293 as this treaty.
  The contributor's "published before: none found" should read "text printed, key not": no earlier key or decipherment of this cipher on the images was found here (grep of `targets/hopken*` for a two-digit key; DECODE and Cryptiana not searched on 17 Dec 2026).
  The Latin sense and the historical sense were available to his model and to the reviewer.
- Method: key recovered from ciphertext-only. The re-encryption test and the language-model z in the issue (+14.8 and +19.9) only show that the table is applied consistently and that the output is Latin; the key itself is what the 996 letters of Latin give.

## Remaining gaps

- The transcriptions of 288L and 293LR against the Riksarkivet images - blocker: needs-physical-access; the images were not opened here (the 293LR tokens are not in the issue body)
- Images 287, 289, 290, 291 and 292 (the other spreads of the enclosure) are not transcribed - blocker: workable; the same key applies, the contributor offers no reading of them
- The decode against the printed text (Wenck 1781 pp. 504-518 or Sverges Traktater VIII:1) - blocker: workable; neither was opened for this target

## Escalation

- [x] siblings: the volume's other systems (`../hopken1739/` and the folders named above) opened; none holds a two-digit key
- [x] clear-pages: the treaty is printed (Wenck 1781; Sverges Traktater VIII:1), not glossed on the images
- [n/a] known-keys: the key is a simple substitution; no archive sheet is known
- [x] print: Wenck and Sverges Traktater identified from `../hopken1740_code3/NOTES.md` and the review; not opened
- [n/a] key-rebuild: the contributor's key stands, reproduced here by the decode
- [x] retry: the key applied to the 996 transcribed letters: all decode

## Credits

Vincent Johansson (OrjanLax345; an AI assistant, Antigravity / Gemini, as he states): the key, the transcriptions, the readings (issue #2534). The treaty text is printed in Wenck 1781 and in Sverges Traktater VIII:1.
`../hopken1739/` and `../hopken1740_code3/`: the volume's work that identified the enclosure.

## Files

| File | Content |
|---|---|
| `key.tsv` | the 22 values |
| `transcription_288L.txt`, `transcription_293LR.txt` | the groups, line division from the contributor's decoded lines |
| `decryption_288L.txt`, `decryption_293LR.txt` | his literal decryption, line by line |
| `reading_288L.md`, `reading_293LR.md`, `translation.md` | the Latin, divided, and English |
| `decode.py` | applies `key.tsv` to the transcriptions and compares with the decryptions |
| `profile.json` | the target profile |
