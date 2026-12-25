# SALAMBO Radiogram 798 (Kopp to Chicherin, 20 December 1920) — Key Confirmation Notes

Status: not read

## Summary

Independent sibling-key confirmation of frozen 24-column SALAMBO Key `93` (`targets/kopp1920no667/key.json`, indicator `93671`) on Viktor Kopp's Berlin-to-Moscow radiogram no. 798 of 20 December 1920 (`SALAMBO 93809`, Catalogue #6721, CAW-WBH I.301.8.660 part 6, PDF pp. 27–28, Toruń reception `5367`).

- **Witness completeness**: Sheets I–II survive (`68` groups on p. 27 including 4-letter `arjx` at L04 right edge; `78` groups on p. 28 including short groups `qdt` and `iohi` padded with `?` to 5-letter slots = `729` grid cells out of `809` declared). Sheet III (`80` cells, filling columns 2, 10, and the lower portion of column 22) is absent before p. 29 (`Toruń 5385`).
- **Non-circular control (`control.py`)**: Applying the unchanged frozen Key `93` readout order over 5,000 random 24-column permutations with general Russian Latin-transliteration bigrams yields observed `0.46242` vs. null `0.35488 ± 0.01943`, **`z = +5.54`**, **`0/5000` ties**.

## Transcription doubts

- `arjx` (p. 27, L04 group 7): 4 letters on the scan.
- `qdt` (p. 28, L14 group 5) and `iohi` (p. 28, L19 group 5): visibly short 3-letter and 4-letter reception groups on Sheet II, padded with `?` (`qdt??`, `iohi?`) to preserve 5-letter group alignment across the remaining blocks.
- Standard handwritten cursive `u`/`n` and `o`/`a` ambiguities occur across Sheets I–II and are noted without plaintext-driven editing.

## Remaining gaps

- Sheet III (`80` cells, columns 2, 10, and lower column 22) is missing from CAW-WBH I.301.8.660 part 6 between pp. 28 and 29, preventing continuous Russian reading (`class: not read`, `state: decoded, not read`).

## Escalation

- [ ] Search other CAW-WBH I.301.8.660 parts or British HW 12 intercepts for a complete copy (or Sheet III) of Berlin radiogram 798 (`93809`, 20 Dec 1920) to complete the missing 3 columns and upgrade from `decoded, not read` to `read in part`.
