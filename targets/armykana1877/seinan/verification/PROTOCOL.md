# Protocol, written before any table was applied by us to these sheets

Date: 26 December 2026. T18 = JACAR C09081642500, T5 = C09082601100, T9 = C09082601200.

Already known when this was written:
- the table rule (table n = shift 8 - 2n of the reversed iroha; Tomokiyo, and targets/kagoshima1879);
- the numbers on the sheets: 十八 in the margin of T18, the clear header ダイコゴフ on T5, 九号 on T9;
- research/sweep_2026-12-12_jacar_kana had already tried the openings: table 18 on T18 ("Sanjō, Kido and Ōkubo") and
  table 5 on T5 ("coherent"). So these two hypotheses are not ours and the openings are not untouched;
- the bold columns of T9 make sense as Japanese, and pairing thin and bold signs column by column gives equal lengths
  if ウア in column 3 is one sign. The first model noticed while pairing that some values repeat (サ/ク, カ/ハ, テ/マ).
The transcription was settled from the images; the second, blind copy was seen before it was frozen.

1. Hypotheses: T18 is in table 18, T5 in table 5, T9 in table 9.
2. T18 and T5: scripts/table_test.py, one run (same script and corpus as armykana1877). PRIMARY for T18 is part T18-P2,
   the second and third pages, which the earlier check of the opening did not report on. T18-P1 is secondary.
3. T9: scripts/pair_test.py, one run. PRIMARY is the BLIND copy. FIRST is secondary.
4. Controls: the other 21 tables; the 22 odd shifts, never used by the Army; 5,000 random alphabets, each given its best
   of the same 22 shifts, so that p pays for the choice among tables.
5. Three sheets, so the bar is 0.01 / 3: accepted if the numbered table is the best of the 22, p <= 0.0033 and the score
   is above every odd shift.
6. A sheet that fails is reported as failed and no reading is claimed. Later ideas go in an addendum before they are tried.
7. Reading: table output kept unedited. A word is sure only if the output gives it with no sign changed and the sense and
   its neighbours support it. A word that needs a changed sign, or a guess at the kanji that matters, is not sure.
   On T9 a word is sure only if the table output and the bold text agree. Signs looked at again after the test are listed.
