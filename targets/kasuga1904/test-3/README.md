# Third test: the second key is confirmed on ten telegrams of 1900 that had no part in making it

23 December 2026. The rule (`RULE.md`) was written and hashed at 17:24 CET, before any of these images was opened; the program ran once, at 18:34 CET (`runs/run.txt`).

## Result

**41 of 45 entries (91.1 %) have the frozen meaning**, 73 of 78 occurrences. The rule asked for at least 30 entries and 75 %.

- **Controls.** Best of 200 keys with shuffled meanings: 6 of 45. Best of 200 keys shifted by one to three lines: 4 of 45.
- **Each clear copy alone:** 41 of 45 on both.
- **By class:** G (glossed in 1903-1904) 19 of 20; A (aligned by us) 22 of 25.
- **By volume, for information:** Asahi 1900 15 of 17 (C11081503900), 25 of 25 (C11081504000), 4 of 4 (C11081504100); Shikishima 1900 7 of 10 (C11081497300). An entry met in two volumes counts in both.
- **Old character forms.** The table added to the program changed nothing: without it the figures are the same.
- Ten of the fourteen telegrams are kept. A3-p34, A5-p08, A5-p16 and A5-p23 have too few key words.

## What it does and does not show

- **It is the third try for this key**, on traffic chosen because the messages are longer. The telegram of 1899 left nothing to count, and the two series of the second test were inconclusive (8 of 9; 23 of 33). Those verdicts stand.
- **45 of the 421 entries are tested here**, 31 of them for the first time; 14 had already been met in the second test.
- **The key does not read these telegrams.** Only 78 of the 305 words in the ten telegrams (26 %) are in it. Their sense comes from the clear texts of the time, not from the key.
- **It says nothing about the first key.** The entries added to that key after its first test remain unconfirmed (11 of 19 in the second test).
- The ships' papers are of 1900 and the key was made from telegrams of 1903-1904: the same book was in use at both dates.

## Looked at after the score (not counted)

- **The five entries with a miss** all have a close wording in the clear text:
  - `assumir` ト認ム: the text has 認メサル, "does not consider";
  - `algerive` 二隻: 二艘, another counter for ships;
  - `cahidico` ヲ要シ: ヲ要ス, another ending;
  - `alemmar` ニ於テハ: ニ於テ;
  - `enfiteosis` ノ為メ: right in 2 of 3 places, so it counts as right; the third has ノ為.

  The first four are the four entries counted wrong. The score stays as it was. `alemmar` and `cahidico` also missed in the second test, so their exact wording in the key deserves a second look.
- **Proposals met: 4 of 41**, two found at their place. None is counted or added to the key.
  - `apara` "almost" (殆ント, strong): found.
  - `infortuna` サル (medium): found, inside 認メサル, right after `assumir`. Two kana only, so weak evidence.
  - `trapacear` "for Port Said" (medium): the text has ポートサイドニ向ケ where the proposal has ヘ向ケ. With T08 and T36 of the second test this is the third telegram where the word stands at that phrase.
  - `desvao` ニ付 (medium): not found; the text ends 途ニ就ク. The two sound alike (*tsuki*, *tsuku*), so the proposal may have the sound and the wrong word.

## How it was done

- **Images.** One Claude agent took the views in the JACAR viewer, one tab, at least 30 s between pages, with no download link and no refusal. It covered the Japanese on the pages in code by hand and cut the clear texts into separate images. The images are kept privately and are not in this repository.
- **Masking checked before anyone copied.** A second agent looked at the 48 covered images and found no recognisable Japanese sign (`copies/mask_check.tsv` lists 23 stray strokes). This was the main weakness of the second test.
- **Code words: two blind copies**, 350 of 365 words the same. An arbiter ruled on the 12 differences: 10 decided, 2 left out.
- **Clear texts: two blind copies**, 8 of 14 telegrams identical after normalisation, 10 differences in 888 signs. Another arbiter decided 8; 2 are left out (two forms of the figure 2).
- The copyists and arbiters had seen neither the keys nor this folder. All copies were hashed before the run (`copies/COPIES-RAW.sha256`, `copies/SETTLED.sha256`).

## Departures from the rule and limits

- The rule gave the word differences to the agent that checked the masking; a new agent, just as blind, ruled instead.
- The rule's writer opened no image and no clear text before the run, but saw the disputed code words and a few signs quoted in the agents' reports.
- `copies/settle.py` was written after the arbiters' answers were seen and before any score. It applies the rule and holds no choice of its own.
- The covering damaged some Latin letters, and one word (`puite` or `purte`) could not be decided for that reason.
- Two bracketed remarks of the 1900 clerk stay in the clear texts (A5-p26, S3-p04), as both copyists gave them.
- Other coded telegrams listed in the same volumes were not used; the fourteen were fixed in the rule.
- All copies and rulings were made by Claude agents. No person has checked them.
