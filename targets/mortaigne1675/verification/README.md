# Files

- `test_plan.md`: the test, written before it was run. `key_F_frozen.tsv`: the key as it was hashed (sha256 in the plan). Its third column counts the clerk's letters met by each sign when the two texts are laid side by side, slips and different spellings included.
- `heldout_output.txt`: output of `scripts/heldout.py`.
- `second_transcription.tsv`: second copy of both letters, clear words included, by a Claude Opus agent that saw only the images. `?` = its own doubt, `[..]` = its second choice. The gloss column is its reading of the clerk's words.
- Third reader (Claude Opus agent, 25 December 2026): copied all 866 signs, decoded 12 lines drawn at random before opening the solution, read both French texts and the translation against the images. Result: no sign or cipher word changed; 162 of 163 confirmed; eight clear words and one address corrected in `transcription.txt` and `reading_fr.md`. The clerk's words stand on the images, so no reader was blind to them.
- No person has checked the signs or the text.
