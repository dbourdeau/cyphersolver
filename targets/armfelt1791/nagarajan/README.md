# armfelt1791: a second glossed letter, 21 June 1791

Nithin Nagarajan (GitHub nithinnagarajan) with AI: ChatGPT, GPT-6.2 Sol (sessions 1-7, survey of sources), and Claude Opus 5.6 in Claude Code (transcription, key, scripts, reading, text).
Built on Brice Dudout's key v1, transcription and first reading (`../dudout/`, unchanged). Meant to support PR #3967 (Viktor Kvant, GitHub Precatio), which has the fuller key and the reading of the letter of 29 July 1791.

**Which key to follow** (maintainers, 26 Dec 2026): `../key_v2.tsv`, with the six values of `values_21jun1791.tsv` that it does not have. `KEY-v3.tsv` stays here only because the decode of 21 June was made with it. The two keys write 18 shared codes differently, most of them as a wider or narrower variant (517 `tt` / `t`, 569, 614, 651, 661, 675, 847, 867 ...); 707 is `op` in `key_v2.tsv` because of the gloss "s'y opposeroient" in F 493.

| File | What it is |
|---|---|
| `values_21jun1791.tsv` | fifteen values the new witnesses add or support |
| `test_21jun1791/` | figures, glosses, frozen files and `MANIFEST.sha256`, decode and score of the **failed** test, check by a person, the passage as sentences with a translation |
| `KEY-v3.tsv` | the key used for `decode-21jun1791-v3.txt`: our key v2 plus eight values from these glosses. Not tested on unseen text; the key of PR #3967 is fuller. |
| `order_v3.txt` | the eight values against the alphabetical order of the code (script output) |

## The witness
Finnish National Archives, Astia 1430327911: 19th-century copies from the originals at Uppsala. Image 162: Armfelt to Gustav III, 21 June 1791, with glosses in ink and pencil by unknown writers. Images 173-174: the training letter, dated Stockholm, 19 July 1791. Images 177-178: the letter of 29 July. No image is included here.

## The test: failed
Key v2 and the passage were hashed on registry #1023 before the decode: https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-8087929642 and https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-8088043004 . Own format, not `tools/holdout`.
32 of 48 glossed groups agree, 66.7 %; pass line 80 %. Best of 1,000 shuffled keys: 10. With the run recognised by eye before the key freeze: 40 of 56. Nine of the 16 misses are codes without a value in v2.
Weak points: both transcription passes were made by the same AI reader with the glosses in view; a person checked three groups only and is unsure of one; the passage is now spent.
Rerun, from `test_21jun1791/`: `python -B decode.py KEY-v2.tsv CT-21jun1791.txt` and `python -B score.py KEY-v2.tsv CT-21jun1791.txt glosses.tsv` (set `PYTHONUTF8=1` on Windows).

## Search for more letters in this code: none found
Astia, Armfelt archive, looked through at reduced size: 1430327911 (Armfelt to the king) images 109-184; 1430320576 (the king to Armfelt, copies) 205-303; 1430033622 (the king's originals) 341-374; 1430045966 (correspondence 1778-1791) 1-209. The code was seen only in the letters named here and in the king's of 7 July 1791 (PR #3967). Not looked through: 1430045966 images 210-721 (family letters, one in thirty sampled).
