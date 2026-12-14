# Catalogue 4135 and 4137 in the onate1648 key: contributor's files (Charles Bartenbach V, with Claude)

The files of issues #1506 (catalogue 4135) and #1504 (catalogue 4137), as attached there, plus the held-out test of
the key frozen on #1023. Sent as a pull request because the issue attachments answered 403 in the review
environment (comment on #1506, 8 Dec 2026). Text and notes CC BY 4.0, code MIT, as the repository.

Credit: Charles Bartenbach V (GitHub: @cmerchant98), with Claude.

## Catalogue 4135 (Oñate to Secretary Pedro Coloma, Naples, 7 July 1648; old item 12, PARES frames 35-38)

Read in part: 545 of 595 words (91.6%) by our count. Files as attached to #1506:

| file | what |
|---|---|
| `4135_transcription.txt` | the three cipher pages, one manuscript line per line (two blind readers; doubts settled on the image) |
| `4135_decryption_lines.txt` | line by line against the transcription, unedited key output (94% of 1,257 signs valued) |
| `4135_key.txt` | every sign used in 4135 with its value and source (margin, grid rule, CraigVG's key, 4137 clear folio, context) |
| `4135_reading_es.txt` | Spanish reading, holes marked in place |
| `4135_translation_en.txt` | English translation with the same holes |
| `4135_NOTES.txt` | document, system, how the key was obtained, tests, transcription doubts, remaining gaps |

## Catalogue 4137 (Oñate to Philip IV, Naples, 29 Sept 1648; old item 64, frames 213, 218-222)

The clear folio on frames 220-221 is the plaintext of the ciphered passage (issue #1504).

| file | what |
|---|---|
| `4137_cipher_transcription.txt` | the cipher on frames 218-219 and 222 (two blind readings, 94-98% agreement; reader M's) |
| `4137_decryption_lines.txt` | line by line, key v5 (built without the folio) |
| `4137_clear_folio_f220-221.txt` | provisional collation of the clear folio |
| `4137_NOTES.md` | the finding and the measure |
| `4137_CHECK_CLEAR_FOLIO.md` | how to reproduce the 82.1% figure (scribe map, `--min-prob 0.3`, seed 0) and input hashes |

## Held-out test of the key on frames 41-42 (frozen on #1023)

The test of 4135 reported in #1506 (frames 67-70) was registered only in our private repository, so it has no
public proof. It is replaced by this one: key v7 tested on the letter of 10 July 1648 (frames 40-42; Oñate to
Albornoz, glossed at the time, not a catalogue item), which no key had used.

- Freeze: https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7531625032, posted before the run;
  manifest `heldout_f041-042/MANIFEST.md`, SHA-256 `e13d92248217889ed67431a6da1b87902fb85483f6d92bc5b2eac98f0e63b133`.
  The manifest names the files by their paths in our working repository; they are here under the same relative
  paths inside `heldout_f041-042/`, byte for byte, so `sha256sum` on each matches the manifest.
- Transcription: two blind passes, O and P (Claude Fable), from the PARES images only, without any key or other
  transcription; scored separately, not arbitrated. Token agreement O/P: 85.3% (f041), 83.3% (f042).
- Bar, declared in the freeze: letter accuracy against the margin >= 0.634 (0.85 x 0.746, key v7's mean accuracy on
  the ten readings of the letters it was built from) and >= best of 1,000 shuffled-key controls + 0.30, for both readers.
- Result, run once at 2026-12-08T21:21:17Z after checking every frozen file: **pass**.

| reader | letter accuracy | best of 1,000 controls | gap |
|---|---|---|---|
| O | 0.666 | 0.300 | 0.366 |
| P | 0.667 | 0.292 | 0.375 |

`RESULT.txt`, `measured_at.txt` and the full outputs (`output_O.txt`, `output_P.txt`) are in the folder. The
manifest names three files of our decoder (`cipherlab/cli.py`, `keyfile.py`, `crib.py`); they are included so the
hashes can be checked, but the rest of the toolkit is not, so the command cannot be re-run from this folder alone.

Key v7 is key v6 (the key of #1506) plus eleven values read from the margins of the other glossed letters of the unit.
The fuller reading of 4135 it gives will be sent separately on the Fuller reading form; this pull request does not
change the reading of #1506.

## Images

PARES (Archivos Estatales, https://pares.cultura.gob.es), unit 3939460. Not included; we did not confirm reuse terms.
Viewed in the public viewer only.

## Tools

Our own toolkit (crib aligner, double-keying compare, decode with shuffled-key controls). Anthropic Claude: blind
transcription passes as independent instances (Claude Opus 5.5 for 4135, 4137 and the key letters; Claude Fable for
frames 41-42), key building, reading and translation drafts, the held-out run. Charles Bartenbach V checked the
doubtful signs of 4135 on the images. No human specialist has checked the reading word by word.
