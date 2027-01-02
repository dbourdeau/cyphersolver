# Japanese Army serial kana table of 1901: telegrams to the General Staff (JACAR C09122805800 ff.)

Contributed by Harumi-Matsuba (GitHub issue #371, 10 Nov 2026; repository
https://github.com/Harumi-Matsuba/kagigo1901-public, commit 7a627e4, `docs/READING1901.en.md`, `src/table1901.py`; code MIT,
documents and data CC BY 4.0). Integrated and checked here 10 Nov 2026. Not in the catalogue. Page: `docs/army1901in.html`.
Outside the LLM paper's scope (Japanese; contributed). Different tables, each with its own target: `targets/army1901/`
(the General Staff's outgoing drafts of the same months, catalogue 715) and `targets/army1902/` (1902-04).

## The cipher

Telegrams in romanised Japanese (one in katakana) from officers in China and Hiroshima to the General Staff, Feb-Apr 1901:
only the sensitive words are in digits, two per kana, sent in groups of five. The table numbers the syllabary row by
vowel row with voiced kana right after the plain one, 00 (ア) to 67 (ン). `texts/key.md`.

The telegrams were read at the time: each has its contemporary translation in the same file, and in some the recipient
wrote the kana beside the digits. What is new is the reconstruction of the table.

## The telegrams

| JACAR | frame | date, route | role | pairs | agree |
|---|---|---|---|---|---|
| C09122805800 | 0237 | 2 Mar 1901, Taku: Fukushima -> Tamura, No. 93 | build | 23 | 23 |
| C09122805900 | 0241 | 25 Feb 1901, Taku: Fukushima -> Tamura, No. 92 | build | 4 | 4 |
| C09122806000 | 0243 | 22 Feb 1901, Taku: Fukushima -> Tamura, No. 89 | build | 4 | 4 |
| C09122801000 | 0155 | 22 Apr 1901, Taku: Fukushima -> Tamura, No. 9 | build | 11 | 11 |
| C09122724200 | 0325 | 23 Feb 1901, Taku: Lt.-Gen. Yamaguchi -> General Staff | build | 14 | 14 (three digits re-read with the table) |
| C09122796200 | 0071 | 8 Mar 1901, Chungking: Capt. Idogawa -> Fukushima | test | 10 | 10 |
| C09122806100 | 0245-0246 | 18 Feb 1901, Hiroshima: Maj.-Gen. Manabe -> Tamura (kana telegram) | test | 14 | 11 |
| C09122810200 | 0353 (translation 0350-0351) | 8 Mar 1901, Taku: Lt.-Gen. Yamaguchi -> Chief of the General Staff, gogai | later test (added 1 Dec 2026) | 4 | 4 |
| total | | | | 84 | 81 (80 and 77 before 1 Dec 2026) |

C09122806100 was listed as unread in `targets/army1902/` (the 1902-04 table does not read it). With this table:
45 67 18 65 28 = テンシヨク (translation 転任, transfer; the digits say 転職), 67 20 14 = ンチワ (任地ハ), 34 28 37 = フクム (服務).
91 stands twice where the translation has ニ就キ / ニ就テ (Satoshi Tomokiyo's alignment at the group level, meijiarmy2.htm),
69 where 任地 has ニ (the table's ニ is 21). The 〇 at the head and the 一 at the end of the first run are left over when it is
cut into pairs.

## Checks made here (10 Nov 2026)

- `decode.py` written from the stated table (does not import the contributor's code): 77 of 80 pairs give the kana of the
  filed translations; the misses are 91, 91, 69 (`decode_out.txt`). Note: the first version of `targets/army1901/decode.py`
  carried a wrong copy of this table (ヂ, ヅ inserted, 70 values); fixed 10 Nov 2026, its out-of-range count (21 of 148) unchanged.
- Shuffled-table control on the two test telegrams (`python decode.py control`, seed 1901, 1,000 tables): real table 21
  kana agree, shuffled max 5, mean 0.27 (`control_out.txt`). The contributor's figure: 0 of 1,000 random permutations as good.
- The contributor's second transcription (Codex, blind): 123/135 digits, lowest telegram 75.0% (C09122801000).
  JACAR unreachable from this session, so no digit was checked against the images here; no human has checked them.
- The contributor's "16/16" counts the two test telegrams together: the 10 kana of C09122796200 and ンチワ, フクム of
  C09122806100. Counted here per telegram: 10/10 and 11/14 (テンシヨク included, the three off-table pairs as misses).
- Prior work: contributor's search of 10 Nov 2026 (Cryptiana meijiarmy.htm, meijiarmy2.htm, meijijapan2.htm, unsolved.htm;
  this repository; GitHub; web) found no earlier reconstruction. Not checked: the books of Nagata, Sasaki and Ōno; NIDS originals.

## 14 Nov 2026: issue #611 (Brice Dudout), a possible eighth telegram

Brice Dudout reports from his own transcription of 28 Oct 2026 (digits and readings sent, no images): JACAR C09122810200,
Taku, Lt-Gen. Yamaguchi to the Chief of the General Staff, 8 Mar 1901 (frame 0353), with the contemporary translation on
frames 0350-0351, 「号外 機密費一万円更ニ増加アリタシ」. The run `16253 222`, cut 16 25 32 22, gives キミツヒ (機密費) with this
target's table. Checked here: the four pairs decoded with the table of `decode.py`, 16 キ, 25 ミ, 32 ツ, 22 ヒ, 4 of 4;
the 1902-04 table gives チヌ?ユ for the same pairs. The record is already in the repository as a gist crib for the
outgoing drafts (`research/jacar/README.md`, lead L23 vetting). Not checked: the digits on the image. JACAR answered 403
with its access-restriction page (アクセス制限のお知らせ) to two requests from this session on 14 Nov 2026 and was left
alone. The telegram is therefore not added to the table of telegrams or to the 77 of 80 count; it is a test waiting for
an image check and for the rest of the telegram's digits (only one run was sent).

## 11 Nov 2026: the contributor's follow-up on the open points (issue #371, after close)

Harumi-Matsuba, comment of 11 Nov 2026 on https://github.com/dbourdeau/cyphersolver/issues/371 (his repository
`kagigo1901-public`, `docs/READING1901C.en.md` and `docs/OPEN.en.md` §1) [contributor's report, not checked here]:

- 69 and 91: the General Staff draft C09122813500 (31 May 1901, to Lt.-Gen. Yamaguchi), written with this serial table, has
  68 for the numeral 一 in 立花小一郎 (Tachibana Koichirō), 54 68 66 27; the JACAR catalogue transcription (五四六八六六二七,
  glossed コーロウ), his first reading and a blind Codex reading (686627) agree. So values from 68 up seem to be codes for
  numerals or words, and 69 = 二 would give the ニ of 任地 in C09122806100 (conjecture, one occurrence). 91 is not settled.
- The three re-read groups of C09122724200, looked at again on the PDF rendered at full resolution: 25427 is preceded by a
  separate "7" and its last figure is a 2 overwritten with 7 (Codex read "7 25427" twice); 02748 agrees with the image and
  with Codex; the third digit of 45676 looks like 0 to both readers, so its 6 stays a conjecture from the table.
- Image check: these are AI checks (his reading and blind Codex readings); no human has compared the digits with the images.

## 21 Nov 2026: C09122810200 transcribed in full by the contributor (issue #611, after close)

Harumi-Matsuba, comment of 21 Nov 2026 on https://github.com/dbourdeau/cyphersolver/issues/611 (commit 12d2730 of
`kagigo1901-public`: row `later` of `data/telegrams1901.tsv`, last section of `docs/READING1901.en.md`) [contributor's
report, not checked here]: the whole of C09122810200 (8 Mar 1901, frame 0353) transcribed from the JACAR image:
`Googai 16253 222 / ichimanyen saranizoka arit(a)si / yamaguchi`. The run is the only cipher in the telegram, so Brice
Dudout's run is the whole of it: 16 25 32 22 = キミツヒ (機密費), 4 of 4; with 1,000 random rearrangements of the table's 68
kana none gave all four. The 8 digits agree in his first reading (Claude Fable 5.2), in a Claude Sonnet 5.5 reading given
neither the answer nor the table, and in Brice Dudout's transcription of 28 Oct 2026. Codex was not used; no human has
checked the digits. The contributor keeps it out of his build/test counts. Checked here (1 Dec 2026), from the
contributor's file only: the digits of his row match Brice Dudout's, and `decode.py`'s table gives キミツヒ. The image was
not looked at here. Whether to take the telegram into the table of telegrams and the 77 of 80 count is left open
(the condition named on #611, the full digit run, is now met; the project has still not seen the frame).

## 1 Dec 2026: C09122810200 taken into the telegrams (decision by Daniel Bourdeau, 1 Dec 2026)

Decision: take the fully transcribed telegram C09122810200 into the telegram table and the counts. The condition named on
#611 (the full digit run in the contributor's data) is met: the contributor's row `later` of `data/telegrams1901.tsv`
(commit 12d2730, fetched and read 1 Dec 2026) has `16253 222`, the telegram's only cipher, the same digits as Brice
Dudout's transcription of 28 Oct 2026. New file `ct_C09122810200.txt` (digits from that row), reading and English in
`texts/`. `decode.py` re-run (`decode_out.txt`): 16 25 32 22 = キミツヒ (機密費), 4 of 4 against the filed translation
号外 機密費一万円更ニ増加アリタシ. It is a test of the table, not a build telegram: the table was fixed before it was seen,
by the contributor's record and Brice Dudout's. The shuffled-table control (`control_out.txt`) is unchanged; it covers the
two original test telegrams only. The contributor's own control on it: none of 1,000 rearrangements gives all four.

Recount: before 77 of 80 pairs agree (0.9625), 7 telegrams; after 81 of 84 (0.964), 8 telegrams. C09122806100 is still
read in part (91, 91, 69), so the class stays read in part. The image has not been seen here (JACAR access restriction,
14 Nov 2026); the digits rest on the contributor's and Brice Dudout's AI-assisted transcriptions.

## Remaining gaps
- C09122806100 values 91 (twice) and 69 - blocker: no-key-material; outside the table, 91 apparently a code for ニ就キ; 69 = 二 is the contributor's conjecture from 68 = 一 in C09122813500 (11 Nov 2026), one occurrence; no code list found
- C09122724200 three digits re-read with the table in hand (first readings 72542, 45075, 02948) - blocker: illegible; poor image; the contributor's full-resolution look (11 Nov 2026) finds 25427 a 2 overwritten with 7 after a separate 7, 02748 as on the image, and a 0 where the table needs the 6 of 45676; JACAR was not reachable from this session to look again
- C09122810200 (8 Mar 1901, Yamaguchi), in the count since 1 Dec 2026 (4 of 4) - blocker: needs-physical-access; its digits were not checked against the image here (JACAR access-restriction page, 14 Nov 2026)

## Escalation
- [x] siblings: the contributor viewed the 1901 telegram files; the outgoing drafts of the same months use another table (army1901)
- [x] siblings, 14 Nov 2026: C09122810200 reported by Brice Dudout (issue #611) as an eighth telegram in this table, one run 4 of 4 by his digits; image not seen here
- [x] siblings, 11 and 21 Nov 2026 (contributor): C09122813500 (31 May 1901, General Staff to Yamaguchi) written with this table, 68 = 一; C09122810200 transcribed in full from the image
- [x] clear-pages: the filed translations of all seven telegrams used as cribs or checks
- [x] known-keys: the 1902-04 table (army1902) does not read C09122806100 (army1902 NOTES); the outgoing grid (army1901) is a different arrangement, not tried on these
- [x] print: contributor's prior-work list (PRIOR_CHECK.en.md); Cryptiana pages; nothing found
- [x] key-rebuild: 38 values attested, 30 filled from the arrangement; 68-99 unknown
- [x] retry: every telegram re-decoded here with the completed table; 69 and 91 stay off the table

## Files
- `ct_<JACAR>.txt`: digit runs with the translation's kana (contributor's `data/telegrams1901.tsv`; `ct_C09122810200.txt` from commit 12d2730, added 1 Dec 2026)
- `decode.py`, `decode_out.txt`, `control_out.txt`; `texts/<JACAR>_reading.md`, `_en.md`, `texts/key.md`

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Major-General Manabe, Hiroshima, to Major-General Tamura, Tokyo, 18 February 1901](https://www.ww1ciphers.com/m/3898). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
