# Protocol, written before any table was applied to these three telegrams

Date: 26 December 2026. Telegrams: A = JACAR C09083745600, B = C09083745700, C = C08052416600.

Already known when this was written: the table rule (table n = shift 8 - 2n of the reversed iroha; Tomokiyo, and
targets/kagoshima1879), and the clear header of C, ダイニゴウ (No. 2). A and B carry no header. No table had been applied
to A, B or C, by hand or by program. The transcription was settled from the images, with a second, blind copy by another
model for comparison; that second copy was seen before the transcription was frozen.

1. Hypotheses. A and B: one of the 22 tables, unknown, chosen by score. C: table 2, fixed by its header.
2. Test: scripts/table_test.py, run once on the frozen transcription (first choice of each doubtful sign).
3. Controls: 5,000 random cipher alphabets per telegram, each maximised over the same 22 shifts (this pays for the choice
   among 22 tables); the 22 odd shifts, which the Army did not use, as a second control.
4. Three telegrams are tested, so the bar is 0.01 / 3: a table is accepted if its family-wise p <= 0.0033 AND it scores
   above every odd shift. For C the best table must also be table 2.
5. If a telegram fails, its best table is reported as "not identified" and no reading is claimed from it by this test.
   Any later idea (other alphabet, other system) is written as an addendum before it is tried.
6. Reading: the output of the table is kept unedited. Words are then graded sure / probable / corrected / open; a word that
   needs a changed sign is never counted sure. No doubtful sign is re-read to improve a word without being listed.
