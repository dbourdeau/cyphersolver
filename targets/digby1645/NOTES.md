# Digby 1645 (Catalogue #4703 and #4704)

Two English Royalist letters partly in cipher from George Lord Digby after Naseby:
- **#4703**: to George Lord Goring, Raglan Castle, 4 July 1645 (Bodleian MS Nalson 4, item 7; HMC *Portland* I, pp. 231–232; 138 printed cipher groups).
- **#4704**: to John Lord Culpeper (copy to Goring), 12 August 1645 (Bodleian MS Nalson 4, item 34; HMC *Portland* I, pp. 245–246; 163 printed cipher groups).

Colonel J. S. Rothwell (1894) published a partial key and reading of both letters in HMC *Portland* III, pp. xi–xiii. Andrew Aymeloglu (issue #2122) located Rothwell's printed key and ruled out BL Add MS 72438 nos. 131 and 105. Satoshi Tomokiyo summarised the same key on Cryptiana ("Lord Digby's Ciphers, 1645"). Brice Dudout (issue #2671) transcribed Rothwell's corrected key CSV and all 301 printed groups (`research/digby1645_rothwell_key/`, 280 of 301 checked on page images). Vincent Johansson (issues #2637 and #2663) proposed that only multiples of 10 below 90 are nulls.

## Summary of findings (22 December 2026)

1. **Full scan verification (301 of 301 printed groups):** Checked the remaining 21 groups on HMC *Portland* I page images (`manuscriptsofhis01grea`, `p. 232` = `n263` for `4703/126–138`, `p. 245` = `n276` for `4704/1–8`). All 21 agree verbatim with Dudout's TSV. Also checked `p. 231` (`n262`), `p. 246` (`n277`), and *Portland* III `p. xiii` (`n16`).
2. **Test of Johansson's `1–89` hypothesis (#2637) — refuted:**
   - Multiples of 10 below 90 (`10, 20, ..., 80`) occur **only once** (`60`, at `4703/28`) out of 99 strict `1–89` tokens (excluding `1, 11–18`): **1.0%** vs 10.0% uniform (`p = 0.00035`, 20,000 Monte Carlo trials; in `20–89` alone: 1/56 = 1.8%, `p = 0.01970`; control on `90+` word list: 7/80 = 8.8%, normal).
   - Single digits `2–9` make up **43/99 (43.4%)** of strict `1–89` tokens (`6` ×14, `8` ×10, `9` ×8), plus `79` ×8.
   - `6` (12× in `#4704`, 2× in `#4703`) is never doubled and sits directly between known complete words (`also [6] find`, `so [6] some`, `again [6] any`, `danger [6] for`, `of [6] 1`, `Scots [6].`) — incompatible with either a single letter spelling an English word or a grammatical function word.
   - Strict `1–89` run lengths are mostly singletons (37) and pairs (21), with only 5 triples and 1 quintuple (`4704/117–121`), unlike the 4–8+ letter runs seen when spelling proper nouns in Digby/Charles I homophonic ciphers (e.g. HMC *Portland* I, 1642–43 Henrietta Maria cipher).
3. **Test of Rothwell's assertion ("all 1–89 are nulls"): the numbers were not chosen evenly. This does not show that they carry meaning, since a clerk can favour or repeat some nulls:**
   - In `20–89` alone (56 tokens across 70 slots), IC = **0.0416** vs uniform 0.0143 (`p < 0.00005`, 20,000 trials; excluding `79`: IC = **0.0319**, `p = 0.00040`).
   - Cross-letter overlap in `20–89`: **12** shared numbers (`23, 31, 48, 56, 61, 69, 71, 73, 75, 79, 83, 87`) vs ~5.0 uniform (`p = 0.02975`).
   - All **8 of 8** tokens with total count 2 (`5, 7, 61, 71, 73, 75, 83, 87`) split **`(1, 1)`** across `#4703` and `#4704` (`p = 0.00375` under permutation of observed counts).
   - Permuting the observed strict `1–89` tokens across their existing slots (20,000 trials):
     - Low-touch repeated bigrams: **12** vs 4.65 expected (`p = 0.00135`).
     - Rare-low (`freq ≤ 4`) repeated bigrams: **4** (`9 3`, `9 73`, `73 11`, `69 83`) vs 1.14 expected (`p = 0.02770`; holding `{6,8,9,79}` fixed: `p = 0.01760`).
     - Low-touch repeated trigrams: **5** (`u8 9 3`, `9 73 11`, `k4 79 h6`, `79 h6 n10`, `457 8 e7`) vs 0.39 expected (`p = 0.00020`).
   - **Conclusion:** Neither evenly chosen nulls (Rothwell says only that they are nulls, not how they were chosen) nor multiples-of-10-only nulls with `1–89` letters (Johansson) fits the data. High-frequency low tokens (`6`, and likely `8, 9, 79` in part) behave as favoured nulls, while the cross-letter repeated sequences (`9 73 l1`, `69 83`, `k4 79 h6 n10`, `u8 9 and 3`, `457 8 e7`) and 8/8 `(1, 1)` doubleton split show that either a subset of `1–89` carries semantic content (short words/codes/names) or the clerk reused fixed short null/filler phrases across both letters. No unverified values are assigned to `1–89`.
4. **Key audit and corrections (`key.tsv`, `control_test.py`):**
   - **Typo fixed (`f1`/`f2` → `e1`/`e2`):** Rothwell's *Portland* III `p. xiii` key grid puts `far` at `f1` and `fear` at `f2`. Neither `f1` nor `f2` appears in either letter. Both *Portland* I (`pp. 232, 246`) and Rothwell's own *Portland* III prose reprint (`pp. xi–xii`) print **`e1`** (×2: `4704/54, 127`) and **`e2`** (×1: `4703/128`).
   - **Monotonicity verified (5,000 shuffles):**
     - Word list (`91–561`): sure `210/210` (1.000, `p < 0.0002`); sure + guessed + prose glosses `990/990` (1.000, `p < 0.0002`). Not monotonic by second letter (e.g. `460 these → 465 that`, `478 while → 497 ward`), proving first-letter-bucketed construction.
     - Grid (`a1–u10`): sure `45/45` (1.000, `p < 0.0002`); sure + guessed `552/561` (0.984, `p < 0.0002`). **Sole first-letter violation:** `o9 (would) → u8 (supplies)` (2 occ in `#4703`), marking `u8` as either an addendum row or a questionable guess.
   - **Refuted guess:** Rothwell's `l4 = turn` fails grammar in 4 of 7 occurrences of printed `14` (`4704/35 c1 14 f6`, `4704/46 and c1 14 457 d6`, `4704/105 c1 14 504`, `4704/7 k4 14 e7`); `then`/`that`/`this`/`there` fit better but remain unconfirmed (`l4` marked `refuted` in `key.tsv`).
   - **Self-contradiction:** `k6` (×2) is glossed `and` on `p. xi` (`4703/73`) and `or` on `p. xii` (`4704/68`); its grid position strictly between `k5 (other)` and `k8 (some)` allows `O/P/Q/R/S`, ruling out `and`.
   - **Absent entries on `p. xiii`:** `92`, `401`, and `561` are listed blank on *Portland* III `p. xiii` but do not appear in either `#4703` or `#4704`.
   - **Duplicate clear/cipher `and`:** At `4704/45`, the print reads `and c1 : 14 : 457` (clear `and` immediately before `c1 = and`).
   - **Strict policy on single-occurrence / prose glosses:** All 1-occurrence guesses and Rothwell's `pp. xi–xii` prose glosses left blank on `p. xiii` (`281 late`, `287 levies`, `340 much`, `355 Newark`, `387 ready`, `409 Scots`, `440 starting`, `462 this`, `490 Wales/West`, `l3 trust`, `m1 use`, `n10 Wales/West`, `rr or`, plus `224 Hopton(?)` and all single-occurrence italic entries) stay marked `[?word]` and counted as holes. Note the strong alphabetical-bucket fits: `355` (`N` bucket, clear text mentions Newark forces), `409` (`S` bucket, next sentence opens with hopes from Scotland), `462` (strictly between `460 these` and `465 that`), and `n10` (repeated 4-token phrase `k4 79 h6 n10` in both letters, `m=U < n < o=W`).

## Transcription doubts

- **Digit `1` vs lowercase `l`:** Indistinguishable in the 1891 HMC *Portland* I typeface. Nine occurrences of printed `11` fit `l1 = to` cleanly (9/9 across both letters) and are normalised `11→l1`; printed `13` (`4704/130`), `14` (`4704/140`), and `18` (`4704/29`) are normalised where Rothwell glossed `l`-cells; `4704/29` prints `1 8` with a slight space and `4704/91` prints `1 2` at line start.
- **Digit `0` vs lowercase `o`:** Five occurrences (`4703/53, 83`, `4704/70, 107, 136`). On `p. 246`, `4704/136` is printed `*0` with a footnote stating: *"Throughout this letter and that of July 4th it is doubtful whether 0 or o is intended."*
- **`442` vs `412` (`4704/52`):** Confirmed `442` on the HMC *Portland* I `p. 246` scan; *Portland* III `p. xiii` only looks like `412` due to a faint diagonal on the second `4`.
- **`4704/149` (`4`):** Confirmed clearly printed between `k5` and `457` on *Portland* I `p. 246`; omitted in Rothwell's *Portland* III `p. xii` reprint.
- **Bodleian originals unseen:** All readings rest on the 1891/1894 HMC prints, not MS Nalson 4 items 7 and 34.

## Remaining gaps

- **Word-list open / unconfirmed codes:** `208, 209, 374, 405, 442, 501, 502` have no value; `224, 281, 287, 340, 355, 387, 409, 440, 462, 490` and Rothwell's single-occurrence italic entries remain `[?word]` holes.
- **Grid open / unconfirmed cells:** `d9, d10, e3, e4, h9, k1, k6, m3, q7, q8, y4` have no confirmed value; `l2, l3, l4, l5, l7, l8, m1, n10` remain open or unconfirmed (`l4=turn` refuted; `u8=supplies` violates grid ordering).
- **Isolated signs:** `o`/`0` (×5), `s` (×1, `4703/30`), `rr` (×1, `4704/113`), lone `1`/`l` (×2, `4704/80, 159`).
- **Low numbers `1–89` (excl. normalised `l*`):** 53 tokens in `#4703`, 60 in `#4704` (113 total). Demonstrated non-uniform and non-random (`control_test.py`), but too short (301 tokens total) to separate fixed filler phrases from semantic short words/codes without a surviving key table.
- **Key archival check:** No matching key table in the repo; BL Add MS 72438 nos. 131 and 105 were tested negative by Aymeloglu (#2122).

## Escalation

- Inspect **Bodleian MS Nalson 4, items 7 and 34** directly to settle `0` vs `o`, `1` vs `l` (especially `1 8`, `1 2`, lone `1`, and `14`), `rr` (`4704/113`), `s` (`4703/30`), and `and c1` (`4704/45`).
- Check the remaining Digby key sheets in **BL Add MS 72438** (ff. 25–99) and **TNA SP 106/10** for a table with first-letter-bucketed grid `c=A, d=C/D, e/f=F, g=G, h=H/I, k=O/S, l=T, m=U, o=W` and word list `91–561` (`457=the`, `362=our`, `312=men`, `228=horse`).
- **Maintainer credit note:** Colonel J. S. Rothwell (1894) is not yet an entry in `contributors.json`; consider adding him so he can be tagged directly with `role: "prior solution"`.
