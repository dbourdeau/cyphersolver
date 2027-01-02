# Japanese General Staff drafts to Fukushima, 1901: grid kana table (catalogue 715; JACAR C09122808300 ff.)

Contributed by Harumi-Matsuba (GitHub issues #371 and #374, 10 Nov 2026; repository
https://github.com/Harumi-Matsuba/kagigo1901-public, commits 7a627e4 and 9d53bd6; code MIT, documents and data CC BY 4.0).
Integrated and checked here 10 Nov 2026. Catalogue entry 715 (JACAR sweep, Oct 2026). Page: `docs/army1901.html`.
Outside the LLM paper's scope (Japanese; contributed). Sister target with a different table: `targets/army1902/`.

## The documents

Five drafts of telegrams from the Army General Staff in Tokyo (Maj.-Gen. Tamura) to Maj.-Gen. Fukushima in Peking, Feb-May 1901,
in the National Institute for Defense Studies (NIDS) file 参謀本部 雑, 自明治34年1月5日至同年6月29日 通報綴, viewed by the
contributor on JACAR:

| JACAR | frames | date | pairs | in table | counted as read |
|---|---|---|---|---|---|
| C09122808300 | 0306-0307 | Feb 1901, undated | 11 | 11 | 10 |
| C09122808400 | 0308-0309 | 14 Feb 1901, No. 21 | 15 | 15 | 15 |
| C09122809400 | 0331-0332 | 2 Mar 1901 | 59 | 52 | 53 (48 before 1 Dec) |
| C09122810100 | 0348-0350 | 8 Mar 1901 | 42 | 40 | 38 (37) |
| C09122812300 | 0412-0414 | 1 May 1901 | 21 | 20 | 21 (20) |
| total | | | 148 | 138 | 137 (92.6%; 130, 87.8%, before 1 Dec 2026) |

"Counted as read" since 1 Dec 2026 includes the word codes 99, 60 and 80 (seven occurrences), accepted on the drafts'
context (see "1 Dec 2026" below); `python decode.py --count word_codes_2026-12-01.tsv` gives these figures (`count_out.txt`),
and `python decode.py --count` without the file gives the earlier 130.

Each draft is romanised Japanese in clear with the sensitive words in digits: two digits per kana, written in groups of five,
so the last group of a run is short. All 23 digit runs have even length (checked here). The catalogue entry took the
Latin strings for enciphered romaji; they are plain romaji, garbled in JACAR's record text (contributor, #371).

## The key (contributor, #374)

A grid: tens digit = vowel row, units digit = consonant column. Lower half 01-50 (tens 0-4 = a i u e o; units 1 vowel, 2 k,
3 g, 4 s, 5 z, 6 t, 7 d, 8 n, 9 h, 0 b with b at 10-50); upper half 51-95 (tens 5-9 = a-o; units 1 p, 2 m, 3 y, 4 r;
55 = ワ, 65 = ン). ヲ sent as オ. `texts/key.md`.

How it was found: no contemporary translation of these drafts exists in the file. From the clear romaji after the digits,
`48456 241 mitasigatasi` taken as ノゾミヲ (望ミヲ充タシ難シ) gave spacings ノ-ゾ = 3, ゾ-オ = 4; then `41411 45248 kotowa`
= オオシマノ and `64422 11493` (third pair = sixth pair) = リコウシヨウ. These three words (13 values) and the grid rule fix
the table; the rest came out of it. Method category: key recovered from ciphertext-only, with cribs guessed from the clear
romaji of the same drafts (adjacent plaintext): recorded as "key recovered based on adjacent plaintext".

Not the 1901 incoming table of issue #371 (serial 00-67, ア00 カ01 ガ02 ...; rebuilt by the contributor from five telegrams
of officers in China whose translations were filed with them, then applied to C09122796200 16/16 and in part to
C09122806100). That table was tried on these drafts: 21 of 148 pairs fall outside its range and the rest give no words
(`decode.py`, right-hand column). A different key: by the one-key rule it is not part of this target (see Remaining gaps).

## Checks made here (10 Nov 2026)

- `decode.py` written from the stated rule only (does not import the contributor's code). Over the first transcription
  `ct_outgoing1901.txt` (copied from the contributor's `data/outgoing1901.txt`): 23 runs, 0 odd, 148 pairs, 136 in the
  table (`decode_out.txt`). The contributor's four re-read digits bring it to 138 in the table: 29->21 and 27->21
  (also read so by the blind second reader) change kana but not the count; 96->16 and 98->93 (not confirmed by the blind
  reader, giving the doubtful 〔チ〕 and 〔ヨ〕) bring the out-of-table pairs 96 and 98 into the table. Every
  kana string agrees with the contributor's `outgoing1901.tsv`.
- The names that come out unforced are historical and fit the dates: リコウシヨウ (Li Hongzhang), テウシドウ (Zhang Zhidong),
  セイアン (Xi'an), コウシウワン (Kiaochow Bay), ゲンスイ (the Field Marshal), ヒメジ, クスノセ, シバ, オオシマ, カミオ. Against
  Fukushima's own telegrams read with the #371 table (C09122801000, 22 Apr 1901: the Field Marshal permitted to go to Japan;
  C09122805900, 25 Feb: Shiba to leave early next month), per the contributor; not re-checked here.
- JACAR could not be reached from this session (proxy refused www.jacar.archives.go.jp), so no digit was checked against the
  images here, and no crop is shown. The contributor's figures: second reader (OpenAI Codex, blind, from images) digit
  agreement 285/296; C09122809400 by pairs 53/59. Control (contributor): kana covered by JMdict words of 3+ kana, real
  table 58, 1,000 permuted grids max 37, 1,000 random reassignments max 36. Not re-run here (no Japanese word list in lang/).
- Prior work: contributor's search of 10 Nov 2026 (Cryptiana meijiarmy.htm, meijiarmy2.htm, unsolved.htm and blog; this
  repository; GitHub; web, Japanese and English) found none. Not checked: NDL Search, CiNii, J-STAGE, 日本外交文書 vol. 34.
  No human has compared the images with the transcription (contributor).

## Reading (contributor's, kana reproduced here)

Per document in `texts/<JACAR>_reading.md` and `_en.md`. C09122808400 and C09122812300 read in full; C09122808300,
C09122809400 and C09122810100 in part. In brief: Kamio is not permitted (something) and will be sent to Himeji; Ōshima under
discussion, otherwise Kusunose, Shiba to be sent back; Li Hongzhang's reply to Japanese advice against a secret agreement,
Zhang Zhidong's request that the treaty not come into being, a telegram from Xi'an; the Field Marshal (Waldersee, per the
contributor) wishes to visit Japan from Kiaochow Bay; someone to return home, the number of relief troops undecided.

## 14 Nov 2026: issue #611 (Brice Dudout), a second transcription collated

Brice Dudout collated his own transcription of the five drafts (28 Oct 2026, made before this target existed; digits
only, not sent as a file) with the contributor's. By his report: C09122808300 and C09122812300 identical; in
C09122810100 his 42211 agrees with the contributor's re-reading (42291 in the first transcription), his 41199 falls
outside the grid where 41109 reads ハコ(ウ), and his 94427 is the contributor's first reading, re-read 94421;
C09122809400 first group 99606 in his, 99506 here, both outside the grid. Nothing new is read.
The first group of C09122809400 now has three readings (99506, 77306, 99606) and stays in the gaps below. None of these
digits was looked at here: JACAR answered 403 with its access-restriction page on 14 Nov 2026.

## 11 Nov 2026: the contributor's follow-up on the open points (issue #374, after close)

Context: in an update posted on #374 shortly before it was closed (10 Nov 2026, commit dcba1ec of `kagigo1901-public`,
`docs/READING1901B.en.md`, "Word codes"), the contributor proposed word codes for the five off-grid values: 99 = 露
(Russia), 60 = 清 (China), 80 = 公使 (minister) from context and from the Foreign Ministry minutes of the Chinese Minister's
call of 1 Mar 1901 (JACAR B03030000800, frame 0061), and, as conjectures, 89 = 独 (Germany) and 59 = 政府 (government).
With 99, 60 and 80 he counts 137 of 148 pairs as read (by draft 10/11, 15/15, 53/59, 38/42, 21/21), 89 and 59 not
counted. He also withdrew 決マラザレバ after `[80]ガ` in C09122812300 and gave the first group of C09122809400 as 99506
(two more blind readings; JACAR's catalogue has 99606), a slip for 60 (conjecture). That update was not taken into this
folder when the target was written up; it was recorded here, and the table above kept 130 of 148 until 99, 60 and 80 were accepted on 1 Dec 2026 (see below) [contributor's report,
not checked here].

Harumi-Matsuba, comment of 11 Nov 2026 on https://github.com/dbourdeau/cyphersolver/issues/374 (`docs/READING1901C.en.md`
and `docs/OPEN.en.md` §1b of `kagigo1901-public`) [contributor's report, not checked here]:

- "The rest of the file": the three drafts that follow the Fukushima drafts in the binder were viewed. C09122813500 (31 May
  1901, to Lt.-Gen. Yamaguchi, No. 113) is written with the serial table of the incoming telegrams (`targets/army1901in/`):
  20 words (97 pairs) follow it except at two places, and 68 there stands for the numeral 一. C09122814000 (3 June 1901, to
  Maj. Tachibana) and C09122815900 (June 1901, romaji telegram on the merit survey) use a third table, worked out from the
  kana glosses over the pairs in 15900 (クンセキチヨウ?, ペキンチウザイ) and the gloss オソ in 14000, with ゴロ, コウタイ and
  セシムル read with it afterwards (ゴロ and セシムル from the JACAR catalogue transcription only). The second half of 13500
  cannot be read in the bilevel image. On 21 Nov 2026 (issue #611) he found that this third table is the 1902-04 table of
  `targets/army1902/` (all 65 shared cells agree; his adds the パ column); see army1902 NOTES. None of the three drafts is in
  this target's table: they are in other tables.
- 59 and 89: no new record. 日本外交文書 vol. 34 and the 北清事変 volumes are in the NDL digital collection but in-library only;
  the MOFA digital archive refused access to his script. Both stay conjecture.
- The doubtful digits in OPEN §1b: no change (no contemporary plaintext found).
- Transcription by AI (Claude Opus 5.5; Codex as blind second reader); no human has checked the images.

## 1 Dec 2026: word codes 99, 60, 80 accepted (decision by Daniel Bourdeau, 1 Dec 2026)

Decision: accept Harumi-Matsuba's word codes 99 露, 60 清, 80 公使 (update of 10 Nov 2026 on issue #374, kagigo1901-public
commit dcba1ec) if the drafts' context in this repository supports each one. Checked here against the readings in
`texts/` (the Foreign Ministry minutes the contributor cites, JACAR B03030000800, are not in the repository and were not
seen):

- 99 = 露 (Russia), two places in C09122809400: `[99]〔ボ〕ミツ〔マ〕クノ不利益ナル我ガ忠告` (our advice that the [99] secret
  agreement is disadvantageous) and `[99][60]ゼウハ` ([99][60] articles); the same draft has Zhang Zhidong asking that "this
  treaty" not come into being and Li Hongzhang answering for the Chinese side. In March 1901 the agreement Japan advised
  China against was the Russo-Chinese one on Manchuria. Supported.
- 60 = 清 (China), two places in C09122809400: `リコウシヨウハ[60][80]ヲシテ[59]ニ告ゲサスル` (Li Hongzhang had the [60][80]
  tell [59]) and `[99][60]ゼウ`; one value makes sense in both (清公使, 露清条約). Supported.
- 80 = 公使 (minister), three places: `[60][80]ヲシテ` (the Chinese minister as Li's go-between), `[89][80]ノ都合如何ニ彼ヲ
  引キ受クルカ` (how a [89] minister is placed to receive the Field Marshal), `交代兵ノ数ハ[80]ガ` (the number of relief troops
  ... the minister). The first two fix it; the third only fits (the romaji after it, kimarazareba, is withdrawn by the
  contributor), so it rests on the other two. Supported.
- 89 (独) and 59 (政府) were not part of the decision and stay holes (one occurrence and two; context does not fix them).

Applied as a project-level file, `word_codes_2026-12-01.tsv` (authoritative for the word codes), read by the new count
mode of `decode.py`; `ct_outgoing1901.txt` (the contributor's transcription) is untouched. The readings in `texts/` show
the accepted codes as {露} {清} {公使}. In C09122812300 the withdrawn romaji 決マラザレバ is now bracketed 〔 〕 as open.

Recount (`python decode.py --count word_codes_2026-12-01.tsv`, `count_out.txt`): before 130 of 148 pairs (0.878), after
137 of 148 (0.926); by draft 10/11, 15/15, 53/59, 38/42, 21/21, the contributor's expected figures exactly. The rest of
the holes: [59] twice, [89] once, eight doubtful kana. Under the read bar (95%), so the class stays read in part; the
by-document states are unchanged (C09122808400 and C09122812300 read in full, the other three in part). The word codes
rest on context, not on a code list: a reader who wants the share without them has 130 of 148.

## Remaining gaps
- values 59 and 89 (three occurrences in C09122809400 and C09122810100) - blocker: no-key-material; outside the grid, word codes; no code list found. The contributor's conjectures 89 独, 59 政府 are not fixed by the context (no new record on 11 Nov 2026: 日本外交文書 vol. 34 is in-library only at the NDL). 99 露, 60 清, 80 公使 accepted on the drafts' context, 1 Dec 2026 (see above)
- C09122809400 first group (99506 or 77306; 99606 in Brice Dudout's transcription, issue #611), 22652 (マ vs ヤ for 密約), re-read digits 43962/43162 and 16598/16593 - blocker: illegible; the blind second reader and the first transcription disagree, and JACAR was not reachable from this session to look again
- C09122810100 09626 (ミ vs マ for 漫遊) and 〔モチ〕 (92 16); C09122808300 〔ケ〕コウ (32) - blocker: illegible; the images, per the contributor, show these digits; drafter's slip or misreading cannot be settled without the originals at NIDS
- the rest of the 通報綴 after C09122810000 - blocker: needs-physical-access; JACAR unreachable from this session (proxy), so the sibling items could not be opened here. The contributor viewed C09122813500, C09122814000 and C09122815900 (11 Nov 2026): other tables (the serial table of army1901in and the 1902-04 table of army1902), none in this grid; by his count the binder's items C09122807700-C09122816000 hold no further telegram to Fukushima
- C09122806100 (18 Feb 1901, incoming) values 69 and 91 - blocker: no-key-material; outside the #371 incoming table, which reads the rest of it; a different key from this target's, to go with a separate #371 target not created in this session

## Escalation
- [x] siblings: contributor viewed C09122807700-C09122809900 (22 items, 53 frames) of the same file; only 808300 and 808400 carry digits; the incoming telegrams of the same months use the #371 table
- [x] clear-pages: no Japanese draft or translation of the five found in the viewed items; the clear romaji around the digits supplied the cribs
- [x] known-keys: the #371 incoming table and the 1902-04 table of army1902 tried; neither reads these drafts (decode.py)
- [x] print: contributor's prior-work list (PRIOR_CHECK.en.md); Cryptiana pages; nothing found
- [x] key-rebuild: table fixed by the grid rule from 13 cribbed values; the five off-grid values tried against context only
- [x] siblings, 11 Nov 2026 (contributor): the three drafts after the Fukushima drafts (C09122813500, C09122814000, C09122815900) viewed; other tables
- [x] retry: every doubtful digit re-read by the contributor and judged blind by Codex; the four re-reads kept apart, two confirmed

## Files
- `ct_outgoing1901.txt`: first transcription, digits and romaji (contributor's `data/outgoing1901.txt`, CC BY 4.0)
- `decode.py`, `decode_out.txt`: independent decoder and its output (grid table; #371 table beside it)
- `word_codes_2026-12-01.tsv`: the accepted word codes 99, 60, 80 (1 Dec 2026); `decode.py --count <it>` -> `count_out.txt`
- `texts/<JACAR>_reading.md`, `_en.md`, `texts/key.md`

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Major-General Tamura, Army General Staff, Tokyo, to Major-General Fukushima, Peking, 2 March 1901](https://www.ww1ciphers.com/m/3889). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Major-General Tamura, Army General Staff, Tokyo, to Major-General Fukushima, Peking, 8 March 1901](https://www.ww1ciphers.com/m/3890). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
