# Lu Zhengxiang (陸徵祥) at The Hague: catalogue 8572 read in the Hong (洪) book; 8567-8571, 8573, 8574 decoded, not read

## Source
晚清國際會議檔案 (First Historical Archives of China; Guangling shushe, 2008), vol. 3, items 272-278, PDF on Wikimedia Commons:
https://upload.wikimedia.org/wikipedia/commons/5/57/SSID-12447207_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_3_part_14.pdf
(PDF pages 37 = docket of item 274, 38 = telegraph form of 8572). SHA-256 of the file 9505933e…a87e473, as in
`research/sweep_2026-12-12_qing_lu/README.md`. Other facsimiles: vol. 2 part 04 https://upload.wikimedia.org/wikipedia/commons/e/ef/SSID-12447206_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_2_part_04.pdf
and vol. 3 part 15 https://upload.wikimedia.org/wikipedia/commons/4/40/SSID-12447207_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_3_part_15.pdf
(SHA-256 d96e6efa…7480 and 2f0bc715…83d2, as in the sweep README). No image is in this PR.

## Book
The Hong book of the Waiwubu (1902), rebuilt in `targets/qing1909t331` (Daniel Bourdeau) and `targets/qing1909t331/hong7150`
(Andrew Beling, with AI agents). The receiving dockets of items 272 and 276 note 洪 in red by hand. The figure stream of
Lu's telegrams is cut into four-figure codes from the first figure (as in PR #1873, Craig Vander Galien, open, not merged);
on the forms of 8570 and 8572 the clerk put a dot at a nearly fixed place in each group (column 1 after figure 4, column 2
after 3, column 3 after 2, column 4 after 1), which marks the same boundaries; on 8572 the dots of 68228 and 94499 sit one
figure off.

## Test of the book on Lu's telegrams (pre-registered, before any decoding)
Plan, keys and script hashed and time-stamped (RFC 3161, DigiCert, 14 Dec 2026 11:00:28 GMT). Key = the stricter table of
PR #1873 (218 values from t331 C and 7150 H1, no value from Lu's telegrams). Score: share of adjacent decoded pairs attested as
bigrams in 清史稿, pooled over the 8 telegrams (8567-8574): 23/30 = 0.767 against a 99th percentile of 0.633 in 1,000 shuffled
keys (max 0.733), p = 0.001. The 午 book gives no pair. Most of the signal comes from 8570.

A second test (T2) of an extended key (29 probable values drawn from 8570, 8572, 8573 by code place and context, stamped
14 Dec 2026 11:55:05 GMT) on the held-out telegram 8571 FAILED: 5/9 pairs against a 99th percentile of 0.78, p = 0.30.
None of those 29 values is used here as such. 批 and 件 were among them; here they rest on the docket, and 祥 on the signature
pattern. The day code was 沁 in that key; the date (below) gives 江.

## Transcription
Two blind passes by separate Claude Opus 5.5 agents from the scan, merged by a fixed rule (figure kept where both agree);
no disagreement on 8572; a hostile review re-read the 9 groups on the image. The first figure of 31631 has a closed lower
loop that looks like 8; it is read 3 (the 洪 marker that opens 8570, 8571, 8573).

## Date and day code
Form: "Haag", 2.25 p.m., "1/15" (or "11/15") under Nr. Docket: received 宣統元年十月初四日. Anchor in the same volume (item 277):
宣統元年十一月初三日 = 15 December 1909. New moon computed (Meeus) 13 Nov 1909, 10.20 Peking time, so 十月初一 = 13 Nov and
初三 = 15 Nov 1909: sent 15 Nov at 2.25 p.m. (about 9.45 p.m. Peking), received on 初四. Day 3 = 江 in the 韻目 day codes.
2311 lies in the 水 zone of the book (法 2379, 洋 2397 in 7150), but 決 2228 is graded C in t331 at 水+4, before a 水+3
character at 2311: an upstream conflict, so 江 stays probable.

## The other seven telegrams (decoded, not read)
Files: `transcription-<cat>.txt`, `decryption-<cat>.txt` (reproduced by `python3 decode.py transcription-<cat>.txt key_k0plus.tsv`),
`reading-<cat>.md` (marked decode, fragments, counts), and for 8570 and 8574 `translation-<cat>.md` (English of the fragments only).

- **Key.** `key_k0plus.tsv` = the 84 values (plus the marker 3163) of the wider K0plus table that occur in these telegrams: the PR #1873 strict table
  (grade C, the key tested in T1), values of t331 grade P, 7150 H1 values added after the #1873 test, and one from PR #2254
  (grade P), plus 批 1991 / 件 0395 (fixed by the docket of 8572) and 祥 4499 (signature), as in `key.tsv`. The 29-value
  extension that **failed** T2 is **not used** anywhere; its values count as unresolved.
- **Transcription.** The two blind passes, a third blind look at the 38 disagreements, and two human shape sheets answered by
  Brice Dudout (LZ1: 18 figures; LZ2: 14 figures; 2 controls right on each). Figures still unread are `?`. The LZ2 figures were
  chosen after decoding, where the decode broke; their answers correct the transcription and test nothing. They changed 8 figures:
  8570 51344 → 51346 (辦 6756); 8573 ?7134 → 87134, 353?0 → 35350, 14876 → 14816 (已), 67408 → 67403, 21500 → 26500 (部);
  8574 48586 → 48886, 16409 → 66409 (准, so 批准). They confirmed 6: 8570 43972 and 77564, 8573 75310, 8574 96059 and two figures
  of 48886. Each change is named in the reading-<cat>.md concerned.
- **Counts** (one code = one character = one word; holes = unresolved + probable):

| cat. | item | codes | sure | probable | unresolved | given a value | state |
|---|---|---|---|---|---|---|---|
| 8567 | 91 (vol. 2) | 15 | 4 | 5 | 6 | 9 (60 %) | decoded, not read |
| 8568 | 94 (vol. 2) | 31 | 10 | 4 | 17 | 14 (45 %) | decoded, not read |
| 8569 | 96 (vol. 2) | 33 | 12 | 6 | 15 | 18 (55 %) | decoded, not read |
| 8570 | 272 | 164 | 71 | 21 | 72 | 92 (56 %) | decoded, not read |
| 8571 | 273 | 79 | 3 | 3 | 73 | 6 (8 %) | burned (held out for T2), shifted |
| 8573 | 276 | 26 | 6 | 7 | 13 | 13 (50 %) | decoded, not read |
| 8574 | 278 | 21 | 11 | 3 | 7 | 14 (67 %) | decoded, not read |

  None builds coherent sentences: there are holes in almost every clause, so none is "read in part" under the README rule;
  they are shown for others to improve. Only 8572 is read. 8570 is the richest: the fragments speak of ratification (批准),
  accession (入約), a convention on land (陸{地}‹1965›{例}約: 陸地戰例約 "laws of war on land" would need 戰, which is not in the tested key), five further
  conventions and the number ninety-three (九十三); the accession clause of the 1907 convention on the pacific settlement of disputes
  is its article 93 (context, not a reading: 條 is not in the tested key).
- **8574 alignment.** The code stream starts after the whole first group 31630 (marker 3163 + one figure), because the clear word
  "haiti" follows that group on the form; the other alignment (from the 0 of 31630) gives 0 of 21 codes in the key.
- **8571 is burned**: it was the held-out text of T2. It also seems to lack one figure near group 7; that shift is not corrected.
- **Next.** A new key can only be tested on a new held-out portion of at least 300 figures (other Hong telegrams of the same
  collection); 8568 + 8569 (260 figures) are too short.
- **Dockets of 8567-8569** (vol. 2 items 91, 94, 96, read on the facsimile): 銷假回和乞代奏由 (8567); 駐使事已遵陽電接洽，又預会應有
  敕諭由 (8568, cursive, our reading); 和会需員，請向法部員外郎施紹常參贊… (8569, cursive, our reading). Each has the shape of its
  decode (8569: ‹0794›會‹6982›員 … {法}{部} … 員{外}‹2943› … 來參贊會). These alignments were made after decoding; no value is
  counted from them. ‹0794› occurs 7 times (8567, 8569, 8570 four times, 8571); 和 would fit some of them: a candidate for a future tested key, nothing more.
  会 in the quoted summaries is kept as written on the dockets (diplomatic reading).

## Remaining gaps
- 8567-8570, 8573, 8574: about half of the codes have no value in the tested keys - blocker: no-key-material; the one extension built from the text failed its held-out test (T2), and a new one needs a new held-out portion of at least 300 figures from other Hong telegrams
- 8573 group 9 (three figures under tick marks) - blocker: illegible; two human shape sheets (LZ1, LZ2) applied, this group left open
- 8571 - blocker: no-key-material; held out for T2 and burned, and shifted by one figure near group 7

## Escalation
- [x] siblings: dockets 272-278 of vol. 3 read (272 and 276 note 洪 by hand; 274 gives the clear of 8572); dockets of vol. 2 items 91, 94, 96 (8567-8569) read: subjects and summaries, aligned after decoding, no value counted
- [x] clear-pages: the clear telegram of item 277 and the docket summaries checked; only docket 274 is a summary of a decoded text (8572)
- [x] known-keys: t331 (Bourdeau), hong7150 (Beling), PR #1873 strict table, PR #2254 values, and the 午 book (qingwu1909: no decoded pair) tried
- [x] print: Wikisource period texts of two 1907 conventions (clauses 批准 / 入約 / 咨明和政府) and Tang 2005 (does not transcribe these telegrams) checked
- [x] key-rebuild: 29 values by radical place and context (K1), pre-registered and tested on held-out 8571: failed (p = 0.30), not used
- [x] retry: second human shape sheet (LZ2, 14 figures, 2 controls right) applied; decode redone with key_k0plus.tsv only: 8570 56 %, 8573 50 %, 8574 67 % given a value; none read

## Transcription doubts
- 8573 g9 (?71??) - read: three figures unread; checked: image, decode, transcription; masked by tick marks, left open
- 8573 g4 c1, g6 c4 - read: 8, 5 (were ?); checked: image, decode, transcription, shape sheet LZ2 (10 options); codes 6718 and 5031 have no value
- 8573 g14 c4, g17 c4, g18 c5, g20 c2 - read: 1, 1, 3, 6 (were 7, 1, 8, 1); checked: image, decode, transcription, shape sheet LZ2
- 8574 g2 c2-c4, g15 c1, g16 c4 - read: 8, 8, 8 (48886, was 48586), 6 (66409, was 16409), 5; checked: image, decode, transcription, shape sheet LZ2
- 8570 g77 c5, g56 c2, g129 c1 - read: 6 (51346, was 51344), 3, 7 (both confirmed); checked: image, decode, transcription, shape sheet LZ2; ‹3972› and ‹7756› stay unresolved
- 8571 g26 c1 (?3167) - read: ? (unread); checked: image, decode, transcription; burned telegram, left open
