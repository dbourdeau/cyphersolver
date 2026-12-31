# The working state of December 2026, before the key sheet

These files are kept as the evidence that the key was recovered from the ciphertext alone. They are not the text of record:
that is in the folder above, since 31 December 2026.

- `key.json`: the key recovered from the ciphertext, with the look-alike sets in `replay.py`.
- `transcription_*.txt`, `decryption_*.txt`, `reading_*.md`, `translation_*.md`, `counts.json`: nine letters, 64.7% of the letters read.
- `replay.*`, `validation.tsv`: the checks of 8 December. `docs/_replay.py` now runs the files of the folder above; `replay.py` here is not run any more.
- `NOTES_2026-12-18.md`: the notes as they stood, with the full log of the ciphertext-only work. Its paths mean this subfolder.

The reading passes that Brice Dudout's scripts in `../dudout/` use as reference stay in `../passes/`, the scripts in `../work/`.
The scripts in `../work/` were written for these files and expect them one level up.
