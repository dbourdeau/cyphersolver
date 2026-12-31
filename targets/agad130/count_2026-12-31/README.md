# No. 128, page 1: count with the old decipherment (31 December 2026)

| 71 words | | |
|---|---|---|
| grille alone (as filed) | 60 | 84.5% |
| **with the sheet on page 3 (in `profile.json`)** | **68** | **95.8%** |
| every word of the sheet, whatever the letters give | 71 | 100% |
| bar (95%) | 68 | |

By the answer to #4889 a word counts as read when it stands in a clear copy of the same message. `RULE.md` was written before the script was run, but with the words known. `count_words.py` checks that its words are exactly the output of the grille and exactly the sheet, and writes `words.tsv`.

- **Filled (8):** votre, très, commission, compte, vu, omettre, esprits, leur. One letter differs in each.
- **Open (3):** *contente* (cells *cotante*) and *Bialystok* (cells *ßiaTystok*): two letters differ. They may only be the writer's spelling and letter shapes. *Rosen* (cells *Xosen*): one letter differs, but the blind copy marks the word as doubtful (Rosen or Rozen; the R is over-inked).
- **Blind copy of the sheet.** After the first count (69) we opened scan 3 of the unit. A new AI reader copied the sheet without knowing the letter, the cipher or our words (`blind_copy.txt`). Rule, written before: a word filled by the sheet stays filled only if the copy gives it at its place without a doubt mark. Eight of nine stay; *Rosen* is lost.
- **Same message.** The sheet follows the grille from the first word to the last. It leaves out *de* before Rosen, has *les* for *ses*, and corrects spelling (*entendu, circonstances*), so it was not made from our output. Krzysztof Atlasiewicz read page 1 before seeing it.
- **Margin: none.** 68 for a bar of 68.
- **Limits.** The grid was not read again. It and the first copy of the sheet are by one AI reader, the same one; about seven cells of the grid were corrected after the text was known, and which ones is not recorded. That the sheet is of the time is the judgment of the folder, from its hand. No person has checked this.
