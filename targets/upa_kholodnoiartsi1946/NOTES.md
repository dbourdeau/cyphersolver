# UPA Kholodnoiartsi-1 and Kholodnoiartsi-2 Casualty Cards (1946)

- **Catalogue ID**: `#13069`
- **Shelfmark**: Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-11-028` to `-048` (Kholodnoiartsi-2) and `acdvr-31-11-124` to `-132` (Kholodnoiartsi-1)
- **Online scans**: `avr.org.ua` records `28406–28426` (21 cards, of which `28414` "Київ" has blank name/birthplace) and `28502–28510` (9 cards, of which `28507`, `28509`, `28510` have blank names and clear birthplaces) — **26 ciphered casualty cards** in total.
- **Date**: March–May 1946 (reporting casualties from Oct 1945 – May 1946)
- **Plaintext language**: Ukrainian (Zhovkva / Yaniv / Lviv area)

## Cipher System

Both companies (Підвідділ "Х1" and Підвідділ "Х2") use the exact same cipher:

- **Alphabet** (33 letters, including `ґ` at index 4 and soft sign `ь` at index 32):
  `а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`
- **Key**: Period-7 additive shift **`1 - 0 - 2 - 1 - 9 - 4 - 6`** (the date **10.2.1946**), running **continuously across all cipher words on each card** (surname/given name → second name → birthplace).
- **Nulls**: Two random null letters are appended to the end of every cipher word and do **not** advance the key index (e.g., on `28423` "Хома": `хетлчок` = `Ферко` + `ок`, `ґуерїкут` = `Андрій` + `ут`, `штсьнїмо` = `Поляни` + `мо`).

## Summary of Contents

All 26 ciphered casualty notifications ("Повідомлення IX про смерть повстанця") are transcribed and decoded, recovering the real names and home villages (including Поляни, Дубровиця, Рокітно, Мокротин, Крехів, Липники, Тернів, Скварява-Стара) of fallen soldiers of UPA companies Kholodnoiartsi-1 and Kholodnoiartsi-2. On the 6 Kholodnoiartsi-1 cards (`28502–28506, 28508`), the birthplace is written in clear text and only the two-word real name is enciphered; handwritten cursive ambiguities on several cards are transparently bracket-marked in `reading.txt`.

## Verification

- **Statistical control** (`control.py`): Scores the continuous period-7 shift `[1, 0, 2, 1, 9, 4, 6]` (after stripping the 2 trailing nulls per word) against 2,000 random period-7 keys on all 26 cards (72 cipher words, 474 core letters).
- **Key replay** (`replay.py` / `replay.json`): All 72 cipher words (474 core letters) verified 1-to-1 via deterministic Cyrillic→Latin transliteration with **0.0% unmarked differences**.
