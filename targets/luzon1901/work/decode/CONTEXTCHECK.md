# Independent check of the context test (26 Dec 2026)

Checked by an agent that did not build `context.py`, the freeze or the key. Method: METHODS.md, "Context test for doubtful signs". Crops made for this check are in `decode/contextcheck_crops/` (frames M254-006-1054 and -1052, native pixels enlarged 3-5x with autocontrast). Scratch scripts are outside the project.

## Result
The figures reproduce exactly: 10 of 63 settled by context, null 0. The strict count is unchanged. But only 5 of the 10 rest on readings that the image allows. The other 5 rest on a reading the image contradicts, a dot or stroke that is not there, or a word already counted elsewhere. I recommend reporting the second figure as **5** (R03 10, R05 1, R09 5, R19 6, R22 1). The other five should be listed separately as "context suggests, image does not support".

## 1. Freeze and reader coverage
- `image_allowed.tsv`: sha256 `b571d431…01a4ac` matches the `.sha256` file. A fresh `freeze()` run in scratch from copies of the six reader files gives the same hash. The reader files' hashes match T1/T2/T3/P2 `.sha256`.
- Sample of 10 (`random.Random(2612).sample`, from the 63 keys sorted by region and line): R01 1, R04 3, R04 6, R05 3, R05 11, R09 4, R11 2, R11 6, R12 4, R18 7. Every reading in `image_allowed.tsv` is a reader row after the CL/EQ1/EQ2 normalisation, with nothing extra. **One reading is missing:** T5 for R01 1.
- **Defect (all 63, not just the sample):** T5 writes the column head and the first line on one row (`HEAD: A | signs…`). `freeze()` drops any row that starts with `HEAD`, so T5's line-1 reading is lost for 14 entries (R01, R03, R05, R06, R10, R13, R15, R17, R19, R20, R22, R24, R26, R27 line 1). Rerunning with them restored still gives 10 settled with the same words, so the figure stands. The freeze should still be fixed.
- Minor: T2 code `Z3` (= `Ibd`, per the merged2 note on R09 1) is not in EQ2. T5's own Z3, Z4 and Z6 are left raw, and they are not T1's codes of the same names. Both only drop readings (they decode to `?`); they cannot create a settle.
- Code issue: `readings()` keeps only `decode_group(...)[0]`, the first dictionary word per sign combination. With `II`=m|u and `{F}`=p|f, it can hide a second word. A rerun that keeps every word gives the same 10 settled. Only R20 1 changes: it gains *pulcro* as a candidate but stays open.

## 2. Reruns
`python3 -I context.py test run6_key.json 200`, twice: `context-settled 10 of 63`, `null (shuffled keys, n=200): max 0, median 0`. Both runs agree, and `context_test.tsv` is byte-identical to the original (sha256 `70017fc1…10521c`). The null is weak: a fully shuffled key makes almost no Spanish, so it shows only that the rule does not invent words from noise. It does not show that the 10 are right.

Also, the "alphabetical order" condition has little force. The columns are grouped by initial letter but are not in order (R03: clasicio, crapuloso, claudicar, caduco…). For the 10 settled entries the order filter removed no candidate. For 12 other entries it turned a single candidate into "open: none" (asequible, estadista, austero, alucinar, epitafio, estigma, mal, moyo, nunca, omnímoda, prístinas, fortuna). That makes the count more conservative, but it is not a real test.

## 3. The ten settled entries
| Entry | Word | Where the word comes from | Image (this check) | Verdict |
|---|---|---|---|---|
| R03 10 | conferir | T4 reads `[Ib\|X] Ibd` directly. T3 `X Ibd` + X→Ib | c, three strokes, a slanting crossed sign (X or Ib), a descending Ibd. Second group reads *cotejar* | **Stands** (doubt X/Ib offered by T4 itself) |
| R05 1 | estulticia | T2, T3, T4 directly | not image-checked. Final aI contested (T1 Z6, merged J, T5 Z4), allowed by T2, T3, T4 | **Stands** |
| R09 3 | terrosa | T2 only, `…D3 aI` | **Excluded.** Clearly t . :I :I III D3 **III** aI + dash under the foot. merged2's own note says "three strokes after it (T2 missed them)". The majority reading is *terroso,a* (headword + feminine ending) | **Weak**: the lemma *terroso* is very likely right, but this rule does not reach it. The word comes from a dropped sign |
| R09 5 | titánico | T5 only reads the last three strokes as III (others II I) | three strokes, gaps about 16 and 21 px native, the third with a foot. III is not excluded | **Stands, one reader** |
| R09 6 | teocracia | near `.I`→`:I` (sign 5) | **Excluded.** The stroke has a dot fused at the top and clean paper below. In line 4 the `:I` signs show their lower dot plainly | **Weak**: needs a writer's slip (dropped dot) |
| R17 1 | reacio | T1 only, which omits the 4-dot sign | **Excluded.** Four small dots in a column before the aI are visible: *rehacio* | **Remove**: already counted in the variant-spelling tier as *rehacio = reacio*; counting it again would double it |
| R19 1 | monoteísmo | near `II`→`III` (sign 2) | **Excluded.** Exactly four strokes before the n-sign, and all five readers agree | **Weak**: needs a missing stroke (writer's slip). Strong context: the next entry is *monotonía* |
| R19 6 | mojicón | T3 `[LD\|{j}] [I.\|:]`, T5 `[I.\|:]`, directly | sign 4 is a short bar over a dot. It looks more like `I.` than this hand's `:`, but two readers allowed it | **Stands** (moderate) |
| R22 1 | falacia | T2 `[I\|Ib]`, T4 `[Ib\|{l}]`, directly | column head F is clear. Sign 3 is a tall stroke with one bar between it and sign 4, which reads naturally as {l} + aI. *panacia* would need a second bar and a P-word in column F | **Stands** |
| R24 12 | incuria | near `Ibb`→`Ib` (sign 2), against all five readers | heavy, blotted sign with two protrusions on the right, unlike the clean one-bar `Ib` of line 11 just above. It may be overwritten | **Weak**: one bar is not clearly excluded, but the image leans against it. Strong context: between *inconcuso* and *incurioso* |

All ten start with the column letter (Y is taken as I for R24) and pass the two-letter order check against the neighbours in `run6_tiers.txt`. No other dictionary word qualifies for any of them, even with T5 restored and every word kept.

## 4. Strict count
`python3 -I variants.py ../blind/frozen/merged2.tsv run6_key.json` gives output byte-identical to `run6_tiers.txt`: 211 entries, exact 148 (0.701), variant spelling 14, total 0.768. merged2 sha256 `3d6b3c27…9d5350` matches its `.sha256`, and `context.py` writes only `image_allowed.tsv` and `context_test.tsv`. Unaffected.

## OPEN
- Fix the T5 `HEAD: … |` parsing in `freeze()`, add T2 `Z3`→`Ibd` to EQ2, and re-freeze with a new hash. The figure does not change.
- R09 3: treat "headword + `a` + dash" as the dictionary's feminine ending (check R14 3 *omnimod?* and others for the same pattern). That would settle *terroso* on the image, not by context.
- R24 12 (blotted sign) and R19 1 / R09 6 (writer's slips) can only be settled by a better image or by deciding to accept writer's errors. Per METHODS step 5, they stay open in the strict sense.
