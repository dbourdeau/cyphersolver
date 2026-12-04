# fr. 15573 f. 120: blind sign plate of 26 Nov 2026 (Brice Dudout, with Claude)

Follows our image round of 12 Nov 2026 (`README.md`, PR #436). Built on Harumi-Matsuba's transcription, decode and key
(`../f120_harumi/`, CC BY 4.0), Brett Burford's key and Satoshi Tomokiyo's Cipher-2 table. Their files are not changed.

## The plate

Twelve questions on f. 120 (Gallica btv1b90618780, views 246-247): nine doubtful forms and three hidden controls. Each
question shows one boxed sign on its line and clear example shapes cut elsewhere in the letter, with no value or word
shown. The rule and the frames were hashed on 25 Nov before any vignette (`sign_check_2511/REGLE-SELECTION.md`, French,
as hashed; `RULE-2511.md`, English). Brice answered on 26 Nov 2026, one pass, no remarks
(`sign_check_2511/reponses-mayenne1586c2-2511.json`, byte for byte). The hidden option mapping is
`sign_check_2511/key-2511-mayenne1586c2.json`; per question: `sign_check_2511/results.tsv`.

- Controls: 3 of 3 passed (%, π, #).
- Every answer names one shape, so all nine are conclusive.
- Confirmed: r c27 #1 vbar, r c28 #7 w2, r c28 #19 tt, r c30 #1 6b, v c05 #2 S, r c31 #2 q+.
- Changed: r c09 #15 r -> vbar; r c31 #6 curlo -> 6b; v c03 last lambda -> delta.

The changes were applied to `f120_transcription_reread.txt` by `scripts/apply_planche2511.py`, which asserts each old
sign. The result `f120_transcription_planche2511.txt` was frozen by SHA-256 (`6f5e35f0…`) before decoding. It was then
decoded with the key unchanged: `f120_decode_planche2511.txt`. No value is added to the key.

## What changes in the reading

- r c09: "qu'il n'y en doit **qu'un {comme}ndement** pour les [∞]voyer" (was "[?qu'une] [?n de ment]"). "There needs
  only an order to send them."
- r c15: vbar now stands at three places, and "comme" fits all three. It stays a value from sense, so it is
  **probable** everywhere: "quelque {comme}ndement" (was restored) and "{comme} un corps".
- r c28: "entre **les** mains": tt is the shape of "les" (was probable).
- r c30: "qui nous [?le] **fort** particulierement des afaires de [4d]". The б is f, so "fort" is sure. "le" before it
  still has no verb and stays unresolved.
- r c31: "des **finances**": the sign before "inances" is the same б (f), no longer a look-alike.
- v c03: "comprendre **le** tort": the last sign is δ (e), not λ.

## Count (Daniel's 95% rule, `scripts/count95.py`)

| f. 120, whole letter | sure | probable | restored | unresolved | total | read (sure + probable) |
|---|---|---|---|---|---|---|
| after 12 Nov (`f120_reading_reread_annotated.txt`) | 1,335 | 9 | 62 | 87 | 1,493 | 90.0% |
| after 26 Nov (`f120_reading_planche2511_annotated.txt`) | 1,355 | 16 | 55 | 71 | 1,497 | **91.6%** |

Sure letters alone: 89.4% -> 90.5%. By words, `research/reading_audit/v2_score.py` with explicit holes:
`f120_reading_reread.md` 0.548 of sentences, hole rate 0.128 (374 words) -> `f120_reading_planche2511.md` 0.700, hole
rate 0.102 (371 words), so a word read share of **0.872 -> 0.898**. `docs/_check_reading.py --file`: clean share 0.564 ->
0.553. The small drop is an effect of the 12-word windows on one long unpunctuated sentence, which is now three words
shorter. The hole rate falls from 0.152 to 0.146.

The letter stays under 95% and remains **decoded, not read**. `profile.json` is not touched. Most of the remaining holes
are code signs with no value (E, 15, .u., 4d, thb, 7, Sbar, 30, invTl, ∞, D), and they are a key problem, not a shape
problem. The rest are r c24-c26 ("[?s'ay en dray]", "[?suieaent apler]", "[?ts]").

## Limits

- The reader of the plate is Brice, who knows the letter but saw only the boxed sign and the example shapes.
- The vbar = comme value rests on this letter only, so it is not added to the key.
- No image, crop or vignette is committed. The Gallica images were used for study only.
