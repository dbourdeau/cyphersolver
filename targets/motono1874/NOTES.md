# motono1874: Motono (London) to Ōkuma, Telegram No. 170, 6 November 1874: a warship offered for £110,000

Status: in progress (read in part; page, ledgers, DECODE queue and reading review left to the maintainers)

DB leads 2879 (this telegram) and 2881 (the 1874 grid). Waseda University Library, Ōkuma Shigenobu Papers (大隈文書),
i14_a4582 (repository record 34552, handle 2065/27375), image 1. The images are not included; the PDF is open at
https://waseda.repo.nii.ac.jp/record/34552/files/i14_a4582.pdf. Credit: Waseda University Library.

## Result first

- **The registered test missed.** The frozen plan (test/v1, stamped by DigiCert's RFC 3161 service at
  12 Dec 2026 00:14:24 GMT before any decoding) asked for three things. Its best decode passed the null
  (S = -6.050 against a 99th percentile of -6.587 and a maximum of -6.387 in 1,000 shuffled replicates). It failed
  the lexicon bar (W = 0.141 against 0.50). The frozen word list (194 words) held general telegram words and a few
  purchase words (フネ, グンカン, ネダン, ポンド), but none of the measure, number or gun words below, and the text
  writes ネデン, not ネダン. Under that plan the telegram is not read.
  - The search covered 373 keyed variants of the grid in five reading orders (1,865 decodes); the decode above ranked
    first. (The round-2 note in `test/round2` says "2,170"; that figure is a miscount.)
- **The reading after it (round 2, stamped 00:21:36 GMT):** the figures are the 1874 grid read ROW digit first. That
  is the reverse of the grid's own rule and of the red kana the clerk wrote in 1874, which is why his stream does not
  read. Eight groups in rows 3-4 read only column digit first.
  - The text: 〔スウゴネン〕 長サ二百フウト、幅三十三〔?〕フウト、深サ二十フエト、馬力三百、十二トン半ノアルムストロング二門、
    然シ弾薬ナシ、値段〔ネデン〕十一万ポンド (110000).
  - In English: "[?] Length 200 feet, breadth 33(?) feet, depth 20 feet, 300 horsepower, two 12½-ton Armstrong guns,
    but no ammunition; price 110,000 pounds." The clear English after the figures says "above is not in England".
  - Count: 24 words, 16 certain, 5 probable, 3 holes. Sure words only: 16/24 = 66.7%; with probable: 21/24 = 87.5%.
- **Who read it before:**
  - In 1874 a clerk in Tokyo wrote a red kana over every group. He used the grid column digit first, which gives no
    sense. No 1874 decode of this telegram is filed with it.
  - Daniel Bourdeau's sessions (16 Nov and 5 Dec 2026) matched the red kana to the grid and left the stream unread.
  - No other reading is known (Daniel's prior-art search of 5 Dec: DECODE, Tomokiyo's lists, Lasry's list, the web).
  - Not checked: Waseda's printed 大隈重信関係文書.

## The document (seen on the image)

- **Form:** a Government Telegraphs form, Telegram No. 170 (the first figure is blotted).
  - Given in at Nagasaki on 7.11.1874, 10.50 am; station Tsukiji 7/11/1874; from "Motono" to "Okuma Sangi, Yedo".
  - Pencil note: "Received 1.50 pm by Taku". At the foot: "(London 6th. 1.38 pm)". A red 済 stamp.
- **Clear head:** "Reply to telegram 3rd instant 23 76." The clerk wrote red kana over 23 and 76 too; they are not
  counted here.
- **Cipher:** nine lines of figure groups, 83 groups in all.
  - They are two-digit groups, with 5500 four times; the last group is 97110000.
  - Each group has a small red kana written above it by the clerk.
- **Clear tail:** "abone [above] is not in England."
- The back of the form (image 2) carries the printed rules and, at the foot, upside down, a red docket
  本野公使ヨリ大隈公ヘ 暗号電報 ("cipher telegram from Minister Motono to Ōkuma"), a later filing note.

## Transcription

- **Figures:** reader A (the main agent, written first, `transcription/reader_A_figures.txt`) and blind reader B (an AI
  helper, `transcription/reader_B_blind.txt`) agree on all 83 groups.
  - Reader B proved it had loaded the image by the station, date, time and pencil note.
- **Red kana:** reader B read them blind. 68 agree at sight with the grid value read column digit first.
  - 10 more fit once the shape is explained: ヿ (コト) seen as a 丁 shape, トモ seen as ?モ, and グ seen as ヅ/ゾ.
  - 2 are blotted.
  - 3 differ: 93 (faint), 22 (ン|レ against ル) and 24 (faint).
  - Reader A checked 26 of them on crops.
  - The settled list is `transcription/settled.tsv`.
- No images or crops are included.

## Key

- `key/grid_1874.tsv` is the 電信秘號九九格: Yanagiwara Sakimitsu's 9 x 9 grid of 10 Apr 1874 (i14_a0133, image 2;
  the same grid is in i14_a0147 and i14_a0172).
  - Its rule sheet (i14_a0133, image 3) numbers each cell column digit first: "イハ一行ノ一タルヲ以テ十一トス".
  - A voiced sign missing from the grid takes 00, so 5500 = ジ. The sheet's usage example (用例) reads column first.
- **This telegram:**
  - 60 of the 68 groups whose two digits differ read row digit first, that is, with the two digits swapped;
    the other 15 groups (11 22 33 44 55 5500) read the same either way.
  - Eight groups read column first: line 3 groups 8-10 (25 49 14, フカサ / ニ-) and line 4 groups 6-10
    (71 19 51 49 37, バリキ サン).
  - Reader B notes that each of these equals the swapped figures read row first, so the sender probably swapped the
    digits over that stretch.
  - Symmetric groups (11 22 33 44 55) read the same either way.
  - The last group is 97 (ド) followed by the figure 110000, which repeats the kana ジウイチマン (110,000) just before it.
- **Likely slips by the sender:** 64 (エ) where 63 (ウ) is wanted in サンジエサン, and 87 (デ) for 67 (ダ) in ネデン.
  Both are counted as holes.
- `scripts/decode.py` writes `reading/DECRYPTION.txt` with both values of every group and recounts
  `reading/READING_table.tsv`.

## Tests

1. **Registered v1** (`test/v1/freeze/PLAN_v1.md`; manifest `MANIFEST_v1.sha256`, stamp `MANIFEST_v1.tsr`, DigiCert
   12 Dec 2026 00:14:24 GMT).
   - Families: the clerk's values; shifts of the 81-cell index and of each digit, in both digit orders; digit
     complements; iroha shifts of the clerk's kana; five reading orders.
   - Score: a character trigram model trained on Fukuzawa's 学問のすすめ (converted to katakana) and the kana-telegram
     plaintexts in this repository; lexicon coverage W.
   - Plants: 20 of 20 recovered. Null: 1,000 shuffled replicates.
   - Result: the best decode is "row digit first, no shift", S = -6.050 against a null 99th percentile of -6.587 and
     a null maximum of -6.387. W = 0.141 against a bar of 0.50: **miss**.
   - The clerk's own values score S = -8.361 and W = 0.220.
2. **Round 2** (`test/round2`, stamped 00:21:36 GMT): the reading above, written after the v1 run and before the
   independent reading check. It counted フエト as certain (17/24); after reader B's check it is probable (16/24).
3. **Independent reading check** (`reading/reading_check_readerB.md`): reader B, an AI agent (Claude Opus 5.5) that
   had not seen our reading, was given both values of every group. It reached the same text and the same eight
   column-first groups, and also left スウゴネン unread.
4. **Re-run:** `python -I test/rerun_v1.py` checks every shipped frozen file against the manifest and the stamp. It
   reruns the test and finds both ranked outputs byte-identical to the stamped ones (run twice, 11 Dec 2026).

The S figures are from a small, rough language model; that the eight column-first groups were chosen by sense is a
freedom the score did not test. No held-out telegram in this key exists: the 9 Nov telegram from the same sender
(decode i14_a4584 and i14_a0187) survives without its figures.

## Transcription doubts

- Figures: none (83/83 agree).
- Telegram number: the first figure is blotted; 170 as read.
- Red kana (not used for the reading): 95 in line 1 and 75 in line 7 are blotted; 93 in line 2, 22 in line 6 and 24 in
  line 8 were read differently by the blind reader (faint rhomb; ン|レ; ソ|ク) from the grid value.

## Remaining gaps

- The first five groups, スウゴネン (95 63 56 23 73), are not understood. Perhaps 五年 ("five years"). Blocker:
  workable.
- サンジエサン and ネデン read only with one sign changed. Blocker: workable (a second copy or the sender's draft may
  exist in the Foreign Ministry records).
- The ship is not identified. Blocker: workable (British and Japanese ship-sale records of Nov 1874; Tokyo's
  telegram of 3 Nov; i14_a0187 and i14_a4584 concern ships from "Brown").
- No held-out test of the swapped-digit reading: no other telegram from the London legation in this key with its
  figures is known. Blocker: workable (Foreign Ministry records, JACAR).
- The printed 大隈重信関係文書 (Waseda, 2004-2015) was not opened. Blocker: workable.

## Escalation

- [x] siblings: the 9 Nov telegram (i14_a4584 decode, i14_a0187 copy) is about buying ships; no figures survive.
  Waseda's repository holds only these three Motono items (repository search, 11 Dec 2026).
- [x] clear-pages: clear head and tail on the form used.
- [x] known-keys: the 1874 grid (i14_a0133) and its copies (i14_a0147, i14_a0172).
- [ ] print: 大隈重信関係文書 not opened.
- [x] key-rebuild: not needed beyond the digit order; the grid is complete.
- [x] retry: two blind readers on figures and red kana; reading checked by a second reader.

## Credits

- Waseda University Library, for the images.
- The 1874 clerk, for the red kana (a decipherment that failed).
- Daniel Bourdeau's sessions of 16 Nov and 5 Dec 2026 (leads 2879 and 2881), for matching the red kana to the 1874
  grid.
- Andrew Beling, with AI agents (Claude Opus 5.5): two transcriptions, the registered test, the digit order, the
  reading and the translation. No person has checked the reading.
