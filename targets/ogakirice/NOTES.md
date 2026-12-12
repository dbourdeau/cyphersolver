# ogakirice: a rice-price report in the Army's 1877 kana table no. 1, Ōkuma papers (undated)

Status: in progress (read in part; page, ledgers, DECODE queue and reading review left to the maintainers)

No catalogue entry or lead of its own. DB lead 2879 names it as a sibling item (folio note and links), and the
16 Nov 2026 vetting (research/vetting_2026-11-16_w20_b25) found that it does not translate the Motono telegram, quoted
its first column and noted that it could be a target in its own right. Waseda University Library, Ōkuma Shigenobu Papers (大隈文書), i14_a4670,
catalogued as 暗号電報訳文 (repository record 34425, handle 2065/27248), image 1. Image 2 is a blank ruled page with a
pasted slip. The images are not included; the PDF is open at
https://waseda.repo.nii.ac.jp/record/34425/files/i14_a4670.pdf. Credit: Waseda University Library.

## Result first

- **The registered test missed.** The frozen plan is shared with motono1874: `../motono1874/test/v1`, stamped by
  DigiCert's RFC 3161 service at 12 Dec 2026 00:14:24 GMT before any decoding. Its best decode, among 293 keyed
  variants, was the Army's 1877 kana table at rotation 6, which is table no. 1. The run results:
  - S = -6.402, above the null 99th percentile of -6.579 but BELOW the null maximum of -6.382 (1,000 shuffles).
  - Lexicon coverage W = 0.120 against the bar of 0.50: **miss**.
  - The plants for this family set were recovered 12 times out of 20 (0.60), exactly at the plan's
    could-not-decide bar, so the tool is only just informative on texts this short.
- **The reading after it (round 2, stamped 00:21:36 GMT):** 当県下大垣町米相場 上米三円七〔ガウ〕五銭 中米三円六〔ガウ〕五銭ナリ.
  In English: "Rice market prices at Ōgaki town in this prefecture: upper rice 3 yen 7[?]5 sen, middle rice 3 yen
  6[?]5 sen."
  - Count: 14 words, 10 certain, 2 probable, 2 holes. Sure words only: 10/14 = 71.4%; with probable: 12/14 = 85.7%.
  - Two signs were settled on the image only after the run: C1 sign 16 is モ゛ (v1 used ビ), and C1 sign 9 is taken
    as リ.
- **Who read it before:** nobody known. The sheet bears no decode, and the catalogue title 暗号電報訳文 ("translation
  of a cipher telegram") does not match what is on it: a cipher text with no translation. The system is published:
  the 1877 tables are described by Satoshi Tomokiyo (Cryptiana, meijiarmy.htm), and table no. 1 is rebuilt in this
  repository in kagoshima1879 by Brice Dudout and the maintainer's check.

## The document (seen on the image)

- **Paper:** red-ruled, with a printed name split across the fold that seems to read 大藏省 (the Ministry of Finance;
  inferred from half-characters).
- **Text:** four columns of katakana, 49 signs.
  - Columns 2 and 3 repeat a 13-sign run with two differences: the upper and middle rice prices.
  - Margin: a faint pencil note, perhaps 暗號の.
  - No heading, date, sender or signature.
- **Transcription:** blind reader B (an AI helper) and reader A (the main agent, not blind) agree on 47 of 49 signs.
  See `transcription/`. Reader B proved it had loaded the image by the stamp and the first column.

## Key

- `key/army1877_table1.tsv` is Army table no. 1 of 1877 (JACAR C09084568800, in force from 15 Jan 1877), rebuilt
  from the reversed-iroha rule in kagoshima1879.
- ン and the voicing marks are carried over.
- `scripts/decode.py` writes `reading/DECRYPTION.txt` and recounts `reading/READING_table.tsv`.
- The rice prices suggest a date of 1877 or later, when the tables were in force. That is inferred, not checked
  against price series.

## Tests

1. **Registered v1:** see motono1874 NOTES and `../motono1874/test/v1`.
   - Families for this item: the 1877 tables at all 44 rotations; iroha shifts (45- and 44-sign); kana-to-kana maps
     from the 1874 grid. 293 decodes in all.
   - Result as above: **miss** on the lexicon bar. The null maximum (-6.382) is above the true score (-6.402).
2. **Round 2:** the reading, stamped 00:21:36 GMT (`../motono1874/test/round2/a4670_reading_v2.md`).
3. **Independent reading check:** `reading/reading_check_readerB.md`. Reader B, an AI agent (Claude Opus 5.5), was
   given the decode with both options for the two doubtful signs. It reached the same text, chose リ and モ゛, and
   proposed ジウ for ガウ.
4. **Re-run:** `python -I ../motono1874/test/rerun_v1.py` reproduces the stamped ranked output byte for byte.

The key is not new, so this is not a key recovery. Table no. 1 is an outside key found to fit, and it does not by
itself confirm the reading. Its use here, apparently outside the Army, is the new fact (inferred).

## Transcription doubts

- C1 sign 9: faint, two short strokes slanting down-left; taken as リ (gives キ in 大垣). Reader B: ク?|ソ?|シ?.
- C1 sign 16: モ with dakuten (gives バ in 相場); the v1 test used reader B's first choice ビ.

## Remaining gaps

- The two ガウ are not understood; ジウ (十) fits the prices. Blocker: workable (a sibling telegram or the clear
  version in the Ōkuma or Gifu records).
- C1 sign 9 is faint; キ (大垣) rests on it. Blocker: workable (a better image or the original).
- Sender, date and how an Army table came to be used for a rice report are not known. Blocker: workable (Ōkuma
  papers series on rice prices, Gifu prefecture records).

## Escalation

- [x] siblings: other cipher telegrams in the Ōkuma papers searched in the repository (暗号, 電報, 電信; 11 Dec 2026);
  none in this table found.
- [x] clear-pages: none on the sheet.
- [x] known-keys: the 1874 grid and the 1877 Army tables tested under the frozen plan.
- [ ] print: Waseda's printed 大隈重信関係文書 not opened.
- [n/a] key-rebuild: the table is complete.
- [x] retry: the two doubtful signs re-examined on 3-4x crops.

## Credits

- Waseda University Library, for the image.
- Satoshi Tomokiyo (the 1877 table system), and Brice Dudout and the maintainers (table no. 1 rebuilt in
  kagoshima1879).
- Daniel Bourdeau's sessions (DB lead 2879; vetting of 16 Nov 2026), which listed the item and noted it as a possible target.
- Andrew Beling, with AI agents (Claude Opus 5.5): transcriptions, the registered test, the reading and translation.
  No person has checked the reading.
