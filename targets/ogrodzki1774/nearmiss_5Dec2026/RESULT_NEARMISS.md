# ogrodzki1774 near-miss pass: result (v1.0, 5 Dec 2026)

Ogrodzki to Psarski at Spa, 1774. AGAD Warsaw, Zbiór Popielów 84 (catalogue 434 as corrected in NOTES.md).

## Bottom line

- All four judged pages clear the 65 % line. None reaches 95 %.
- Page B (s584 L02-L17) is closest: 94.89 %, 0.11 points short of 95 % (it needed 335/352 = 95.17 %, one more group in sense).
- These are blind-judge group shares, not word shares. No read share in words has been measured, so `fraction_read` stays "unknown" and `profile.json` is unchanged. The R4 figures stay on record beside these. This pass does not replace them.

## Result per page

| page | R4 label | this pass (sense / groups shown) | share | R4 figure of record | R4 share | 65 % line | 95 % |
|---|---|---|---|---|---|---|---|
| s587R | A | 308/355 | 86.76 % | 240/349 | 68.8 % | pass | no |
| s584 L02-L17 | B | 334/352 | 94.89 % | 218/352 | 61.9 % | pass | no (0.11 short) |
| s582L | C | 556/607 | 91.60 % | 389/605 | 64.3 % | pass | no |
| s582R | D | 256/289 | 88.58 % | 195/289 | 67.5 % | pass | no |

Arithmetic (checked against `score/s4_score/out/RESULT.txt` and recomputed from `score/s4_score/judgments.py`):
308/355 = 0.86761; 334/352 = 0.94886; 556/607 = 0.91598; 256/289 = 0.88581.
R4: 240/349 = 0.68768; 218/352 = 0.61932; 389/605 = 0.64298; 195/289 = 0.67474.
Page B gap: 95 - 94.886 = 0.114 points; 0.95 x 352 = 334.4, so 335 groups were needed.
Empty (∅) groups, all judged NOT: A 29, B 4, C 33, D 26 (`score/s3_packet/PACKET_MAP_PRIVATE.tsv`).
Groups shown differ from R4 on A (355 vs 349) and C (607 vs 605) because the combined reader transcription differs from the R4 transcription.
`score.py` also prints a pooled line (1454/1603). Under the #1023 ruling it is not reported as a result.

## Trail on Cyphersolver #1023

- Plan posted before any reader output was scored: issuecomment-7438554683
- Declaration: issuecomment-7439124562
- Result: issuecomment-7439258854

Each stage was frozen (md5, sha256 and UTC date) and stamped (FreeTSA, Sectigo, OpenTimestamps) before the next stage was opened. See `stamps/`, `amend1/stamps/`, `readers_stamp_fable/stamps/`, `_scorer_ogrodzki/stamps/` and `score/*/stamps*/`. All ten `MANIFEST.sha256` files check against the files in this folder.

## Method

Only the transcription step changed from R4. Everything else was the frozen R4 chain.

1. Readers: three blind readers, each given only the packet (`packet/README.txt` card, `packet/TEMPLATE.txt` and four archive images): Fable (Claude), Gemini and GPT-6 Astra (both via Perplexity, web search off). Raw outputs: `readers/` and `readers_in/`.
2. Combination: 2-of-3 agreement on each group and its marks (`_x`, `^`, `½`, `?`). Where no two agreed, the group is a hole, decoded to nothing and shown to the judge as ∅. Combiner `_scorer_ogrodzki/ogrodzki_convert.py`, frozen and tested before any reader output was opened (`_scorer_ogrodzki/FREEZE_SCRIPTS.txt`, `tests/`). Output: `score/s1_convert/`.
3. Decode: frozen R4 key `key_spa_v4.tsv` (sha256 4caa8a3e..., the filed `key/key_spa_v4.tsv`) and frozen `decode.py` (sha256 8afae7c5..., the filed `scripts/decode.py`), one run. Output: `score/s2_decode/`.
4. Judge packet: the R4 `make_packet.py` with only its input and output paths changed (`_scorer_ogrodzki/make_packet_nm.diff`). Output: `score/s3_packet/`.
5. Judge: a fresh blind strict judge with no key, no scores and no sources, working to the R4 `INSTRUCTIONS.txt` unchanged. Verdicts: `score/s4_score/judgments.py`, frozen before scoring (`FREEZE_JUDGE.txt`).
6. Score: R4 `score.py` with only its base path changed (`score/s4_score/score.diff`). One run. Output: `score/s4_score/out/`, frozen in `FREEZE_RESULT.txt` and `score/s5_result/`.

Rulings: every ∅ is NOT (#1023 ruling 1). This is stricter than R4, where a ∅ could pass if the text read perfectly without it. Pages never pooled.

Plan: `SCORING_PLAN.md`. Amendment 1 (`amend1/`), made before any reader output existed, dropped Transkribus because it was offline after a security incident. That left three readers instead of four.

## Caveats

- Gemini and Astra both ran through Perplexity and may not be independent of each other. Where they agree against Fable, their agreement sets the group.
- The judge made borderline calls. These include line-initial and line-final fragments, abbreviations, `[a capite]` marks and partial words such as `ia (w-ia-domość)`. Each one is listed with its note in `score/s4_score/judgments.py` and `out/JUDGE_page_*.tsv`.
- The shares count cipher groups judged in sense, not words read. The 95 % comparison is shown only for orientation against the read bar. It is not a read claim.
- This is a further pass after R4 (and the secondary R5 cross-check). It is disclosed as such.
- Transkribus was dropped because it was offline (plan amendment 1).
- No images are committed. `PACKET_MANIFEST.txt` gives the archive references and the sha256 of each image as viewed via szukajwarchiwach.gov.pl (AGAD).

The checks were done with AI tools and no person checked each record by hand.
