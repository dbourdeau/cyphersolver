AI work (Claude, for Malcolm McBratney), not checked by a person.

# ogrodzki1774 page B (s584 L02-L17): a fresh full pass, 6 Dec 2026

**Result: READ, 337/352 = 95.74%.** The read bar is ceil(0.95 × 352) = 335, so the page clears it by 2. As declared in advance, this pass is the figure of record for page B. The 5 Dec near-miss pass gave 334/352 = 94.89%.

## Read this first: the borderline calls and the no-tolerance figure
- **The judge flagged 11 of its own SENSE groups as borderline.** Each reading needs letters that no shown group supplies:
  - L05 groups 19-20, "l", "ca": "l(e) ca(s)" of "tout le cas possible".
  - L06 groups 1-3, "i", "b", "le": the end of "possible", whose first half is NOT on L05.
  - L09 group 1, "zy": "[nale]zy".
  - L17 group 1, "iakim kolw": "iakimkolw(iek)".
  - L17 groups 2-5, "ty", "nu", "u", "ie": "(kon)tynuuie".
- **On a no-tolerance standard those 11 flip, giving 326/352 = 92.6%,** below the bar.
- **The declared judge's verdicts stand as scored:** 337/352. Both figures are reported here so neither is hidden.

## What was done (each step once, frozen and stamped before the next)
1. **Plan and packet frozen and declared:** #1023 issuecomment-7446928553. Freeze MANIFEST 945d79a8… (stamps/freeze), covering plan/, packet/ and tools/.
2. **Four label-blind readers:** Fable (effort max) and Opus (each Read and Write only), and Gemini and GPT-6 Astra (via Perplexity, web search off). All four were back inside the 4-hour window. They were frozen together before combining: score/s0_readers, MANIFEST 7c133ed4….
3. **2-of-4 combination** (`ogrodzki_convert.py`, #1298 version): 363 groups written, 361 stood, 2 holes. Output in score/s1_convert.
4. **Decode and judge packet:** `decode.py` and key `key_spa_v4.tsv`, both unchanged; `make_packet_j1.py`. 352 groups shown, 5 of them ∅. Output in score/s3_packet.
5. **Judge:** a fresh blind strict judge (Fable, effort max, Read and Write only), working to INSTRUCTIONS.txt verbatim plus #1023 ruling 1 (every ∅ is NOT). Its judgments.py was frozen before scoring (stamps/judgments).
6. **Score:** `score_j1.py`, run once. Result in score/s4_score/out (stamps/result).

## NOT (15)
- **The 5 ∅ groups** (ruling 1): L04 8, L10 1, L15 1, L16 1 and L17 16.
- **10 misfits:** L05 21-23, L10 21, L13 17-20, L15 18 and L16 20.

## Disclosures
- **Earlier passes:** this is a further pass after R4, R5 and the 5 Dec near-miss pass.
- **Exposure:** Fable on this account read page B in the 5 Dec pass. The fresh agents carry no memory of it.
- **Coordinator:** it knew the earlier figures, but did not see any reader output before the combined freeze.
- **#1023:** result issuecomment-7449185978.
- **Freeze files:** plan/FREEZE_J1_time.txt records the freeze as 5 Dec 2026 22:29:26 UTC (6 Dec AEST).
- The checks were done with AI tools and no person checked each record by hand.
