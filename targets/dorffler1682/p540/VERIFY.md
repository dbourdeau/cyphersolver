# How the transcription was made and checked

All readers were AI sessions (Claude) given only the page images, with no key, no decode and no other file. They also wrote down the clerk's interlinear line, so they were not blind to the German; the freeze shows only that no digit was changed afterwards.

1. Readers A and B each transcribed both pages (25 cipher lines, 340 groups). They agreed on 332 of 340 groups. Reader C read the six lines where they differed. Files: `work/blind/A.txt`, `B.txt`, `C.txt`.
2. Rule, fixed before decoding: the first reading of a group is the one most readers gave first (A where no two agree); every other reading any reader gave is kept after a slash (`work/blind/consensus.py`). That text was frozen: `work/transcription.txt`, SHA-256 `e6ab1b1bd24dac5d831785804a7f785457f49544a27dfa428774b7b464b70bbe`.
3. The key was applied. In 8 places the first reading gave no word and another reader's reading did; that reading is taken (`work/edits.tsv`, kind `alt`).
4. Ten groups give the word only with one digit changed against what every reader saw (kind `slip`). They are not changed in `transcription_1689-07-22.txt`; the reading marks them. Eight are inside a word. Two are whole-word groups (123 for 223, *wie*; 117 for 317, *König*) and are counted here as holes.
5. Two independent AI reviewers (Codex; Gemini 4 Neon through Antigravity) read the files against the images, read-only. Applied from them: one slip of the contributor's withdrawn (the cipher's *bey dem* is right as written), and the last group of L02 recognised as 31 with a further digit in the binding fold, not a writer's error.

`python3 work/verify.py` (run from this folder) checks the hash, every edit against the frozen text, that the letters of `work/words.txt` are exactly the key output, and the word counts (`work/counts.json`). `work/` is the contributor's own count, which takes all ten slips as read (115 of 121); the figures in `profile.json` follow this project's slip rule (113 of 121).

Independent transcription: Mike German's one-pass transcription agrees on 330 of 340 groups (NOTES.md, Transcription doubts).
