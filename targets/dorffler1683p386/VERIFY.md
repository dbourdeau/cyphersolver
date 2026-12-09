# How the transcription was made and checked

All readers were AI sessions (Claude) given only the page image, with no key, no decode and no other file. They also wrote down the clerk's interlinear line, so they were not blind to the German; the freeze shows only that no digit was changed afterwards.

1. Readers A and B each transcribed the whole page (19 cipher lines, 352 groups). They agreed on 345 of 352 groups. Reader C read the five lines where they differed. Files: `work/blind/A.txt`, `B.txt`, `C.txt`.
2. Rule, fixed before decoding: the first reading of a group is the one most readers gave first (A where no two agree); every other reading any reader gave is kept after a slash (`work/blind/consensus.py`). That text was frozen: `work/transcription.txt`, SHA-256 `403cef74698a43c27cbb82a9787178fc21a4a4d87620bfbcd28a15c0b9368469`. 37 groups carry an alternative. A number struck out by the writer in R10 is left out.
3. The key was applied. In 5 places the first reading gave no word and another reader's reading did; that reading is taken (`work/edits.tsv`, kind `alt`).
4. Five groups give the word only with one digit changed against what every reader saw (kind `slip`). They are not changed in `transcription_1683-06-18.txt`; the reading marks them. Four are inside a word; the fifth (131 for 231, *ein*) is a whole-word group and is counted here as a hole.
5. Two independent AI reviewers (Codex; Gemini 4 Neon through Antigravity) read the files against the image, read-only. Each read twelve groups from the image on its own. Codex's twelve agree with the frozen text; Gemini's first, unzoomed pass differed on three of its twelve and it withdrew all three on a second look. Their findings are applied: the exchange of 223 and 225, two words that lack a letter moved to holes, two clear words corrected.

`python3 work/verify.py` (run from this folder) checks the hash, every edit against the frozen text, that the letters of `work/words.txt` are exactly the key output, and the word counts (`work/counts.json`). `work/` is the contributor's own count, which takes all five slips as read (119 of 123); the figures in `profile.json` follow this project's slip rule (118 of 123).

Independent transcription: Mike German's one-pass transcription agrees on 343 of 352 groups (NOTES.md, Transcription doubts).
