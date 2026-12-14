# Lu Zhengxiang (陸徵祥) at The Hague: catalogue 8572 in the Hong (洪) book

## Source
晚清國際會議檔案 (First Historical Archives of China; Guangling shushe, 2008), vol. 3, items 272-278, PDF on Wikimedia Commons:
https://upload.wikimedia.org/wikipedia/commons/5/57/SSID-12447207_%E6%99%9A%E6%B8%85%E5%9C%8B%E9%9A%9B%E6%9C%83%E8%AD%B0%E6%AA%94%E6%A1%88_3_part_14.pdf
(PDF pages 37 = docket of item 274, 38 = telegraph form of 8572). SHA-256 of the file 9505933e…a87e473, as in
`research/sweep_2026-12-12_qing_lu/README.md`. No image is in this PR.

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

## The other seven telegrams (not claimed here)
8570 (signing of the 1907 conventions, 164 codes, docket item 272 為保和會條約畫押事) has 64 codes from the tested key and about 80 more
probable values, most from the extension that failed T2 (畫押, 期限, 入約, 和政府, 陸地戰例約, 第九十三條…): not read; 8571 (item 273), 8573 (item 276
為和會約文事), 8574 (item 278 為補送會約事, with the clear word "haiti") and the 1907 telegrams 8567-8569 are partly decoded.
They will follow separately.
