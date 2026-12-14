# 7142 collated with the Ministry's text (item 10), and a time-stamped held-out test of the values it gives (K4)

Answers the round-31 review of PR #1616 ("collate 7142 with item 10 character by character ... Please timestamp the
next frozen test"). Work of 11 Dec 2026 by an AI agent of ours (Claude Opus 5.5) with one key-blind AI helper (Claude
Opus 5.5). No person has checked it.

## Result
- **The registered test passed by its own rule, but it does not show that the new values are right.** K4 is 41
  code values taken from 7142's alignment with item 10. Decoding the held-out telegrams 7146, 7147 and 7152 with
  K1 + K4 gives 42 adjacent pairs that involve a K4 character. 13 of them (0.310) are bigrams of the reference texts.
  - A check made after the run (`scripts/k4_hits.py`, not registered) shows where the hits come from. Only 14 of the
    41 values occur in the held-out bodies. All 13 hits involve 7 values that the K2 list in `data/K2_wu_key.tsv`
    already held (已 0356, 提 1593, 萬 3695, 行 3871, 辦 4922, 電 6449, 等 7364). K2 was inferred earlier from contexts in
    these same telegrams (議辦專賣, 無切實辦法), so for those values the held-out text is not held out. One hit pair
    also involves 9404 道. Without the 7 K2 values, K4 gives 11 pairs in the held-out bodies and no hit.
  - 12 of the 41 values give a character that K1 already codes with another code, mostly one digit away in this
    hand's confusions. 7142 itself writes 由 as 6310 and 6210, and K1 has 6260. These may be readings of one code,
    not new codes.
  - What the alignment does show: 7142 aligned with item 10, without K2, gives the same codes as 7 of K2's inferred
    values. That is independent support for those 7. The other 34 values are untested.
  - The pass mark was set before the run: the score must reach the maximum of 1,000 permutations of K4 (0.214) and
    3 x the mean of 1,000 random-code controls (mean 0.008). The score clears both.
  - The pass rests mostly on 7152 (27 pairs, 11 hits). 7146 and 7147 have too few pairs to decide alone (8 and 7).
    7151 is reported apart: 6 pairs, undecided.
  - The pairs read as official prose, for example 提議, 辦法, 電稱, 萬國, 議辦專(賣), 電請, 實行, 商辦, 原已.
- **Collation.** The quoted telegram in item 10, from 據滬道電稟 to 祈電示飭遵 (171 characters, 5 left open), was
  aligned with the 247 body groups of 7142 (`results/align_7142_item10.tsv`).
  - 170 groups face a character of the Ministry's text.
  - 77 groups face a gap. These are the passages the Ministry left out when it quoted the taotai: 中有大會未開之前 ...
    不滿意之處, 殆為覘吾意向 ..., 將來會議之期 ... 特派大員, and the signature 方. The 28 K1-decoded groups among them are
    characters of those passages of item 8 (中, 大, 會, 之, 政, 府, 宜, 法, 禁, 輸, 當, 各, 國, 不, 滿, 為, 于, 事, 是, 方),
    with one 烟 where the alignment left a gap by 禁煙.
  - Of the 58 K1-decoded groups in the aligned stretch, **58 give the Ministry's character**.
  - So item 10 abridges the taotai's text, and 7142 carries it in full. Item 8 (the taotai's own clear telegram)
    supplies the omitted stretches, and item 10 alone supplies Duanfang's own closing, 查美國發給在滬開萬國禁煙大會已否照會鈞部作何預備祈電示飭遵.
- **What this means for 7142's count (for review, not applied here).** 165 of 247 groups face a settled character
  of the Ministry's own text: the 170 aligned groups less the 5 facing open characters. That text is the decryption
  of the time, as the Ministry received and quoted it. Read from that decipherment, those groups would be read. The
  rest stand on item 8, a clear text of the forwarded telegram, so they are probable. Whether item 10 counts as the
  decipherment of 7142 for the read bar is the maintainers' call. `profile.json` and its counts are unchanged.

## How it was done (order of events)
1. **Before 19:26:58 GMT** (the order of the steps after each stamp rests on local file times). Pre-registration `freeze/PREREG_K4_item10.md` was written: inputs, alignment, the K4 rule, the
   held-out test, the pass mark and the nulls. It was hashed together with the upstream inputs
   (`freeze/MANIFEST.sha256`). DigiCert's RFC 3161 service stamped the hash at **19:26:58 GMT**
   (`freeze/manifest.digicert.tsr`). This came before item 10 was transcribed and before any alignment.
2. **Transcription.** Item 10 was transcribed by the lead agent (`transcription/A_item10.txt`) and by the helper,
   which saw only the image (`B_item10.txt`). They agree on 226 of 239 characters as written. Most differences are
   written variants of the same character; the settlement is in `SETTLEMENT.md`. 日領 (B: 日頃) was settled on the
   image; five characters stay open (聞/門, 諗/識, 復/覆, 諸/訛, 否/不). Hashes of A, B and the settled text:
   `transcription/PRE_ALIGN.sha256`.
3. **Alignment and K4.** The alignment used upstream `scripts/nwalign2.py`, unchanged, seeded with K1's A/B entries
   (`results/K1_AB.tsv`). The 7142 body is the `settled` column of `data/settled_7142.tsv` after the 午 marker, with
   two unsettled groups written ????. This gave the collation counts and K4 (`freeze/K4.tsv`): 41 entries, not in K1
   or K3. Four codes that faced two different characters were dropped.
4. **19:33:05 GMT.** K4, the test script and the inputs were hashed (`freeze/K4_MANIFEST.sha256`) and stamped
   (`freeze/k4.digicert.tsr`).
5. **The test.** It was run once and then rerun identically (`results/k4test_run1.txt`).

Check: `python3 -I replay.py` (from this folder) rebuilds the working layout in a temporary folder and reruns the
alignment, the collation and the test. It checks every hash against the stamped manifest. All as recorded, run twice.
The stamps: `openssl ts -reply -in freeze/k4.digicert.tsr -text`. The imprint is the SHA-256 of `K4_MANIFEST.sha256`
(likewise for `manifest.digicert.tsr` and `MANIFEST.sha256`).

## Limits
- The reference bigrams come from three texts of the same affair and the same office (no. 267, item 8, item 10). The
  hits are telegram formulae as much as content. The random-code control (b) answers chance matches, not that.
- K4 values each rest on one aligned place. One-group alignment slips can pass this test (lesson of the 洪 key), and
  the code order of the 午 book (re-ordered) cannot be used to check them.
- 7146 and 7147 contribute 15 pairs together. The pass is in effect a 7152 result.
- Item 128 (part 06 pp. 10-11) was transcribed once, blind (`transcription/B_item128.txt`, 593 characters). It is
  not yet read by a second reader and not collated with 7146.

## Credits
The Ministry's clerks, who quoted the decrypted telegram (item 10). Daniel Bourdeau, whose sweep notes named the pairs.
The First Historical Archives of China, for the volume.
