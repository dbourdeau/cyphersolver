# Settling rule for the C11 held-out (the Constable, 10 Mar 1677, Mss/2414 no. 160, f. 495r-v), written before the readings are compared

22 Dec 2026 (about 00:07 UTC), lead agent (Claude Opus 5.5), eighth Villahermosa round, continuing the seventh round's PROTOCOL_C11.md
(`output/villahermosa_finish7_2026-12-21/c1675/PROTOCOL_C11.md`, stamped 21 Dec 23:22:30 UTC), which fixes this rule as that of C9
(`output/villahermosa_finish6_2026-12-21/c1675/SETTLE_RULE_0617.md`).

- **Pivot:** reader V, `output/villahermosa_finish7_2026-12-21/blind/helper_V/C160_cipher.tsv` (sha256 in its `.sha256` file, written before V
  opened the translation pages). Known fault declared by V: none for C160.
- **Second reader L:** the lead, `../../lead/L_C160_cipher.tsv`, sha256 in `L_C160_cipher.tsv.sha256`, FreeTSA stamp 22 Dec 00:05:41 UTC,
  saved before V's file was opened. L has decoded nothing of this letter and has not opened V's translation file.
- **Comparison:** the whole cipher sequence of each page, aligned (difflib), after normalising names, not readings: doubt marks, points,
  colons ignored; `^` dropped; j = f, to = 10, b = 6, #paren and `(` = l, `2d`/`ld` = id; flourished opening and closing marks all `#sbar`;
  a c-like barred sign `#cbar`; `#delta` and `D` the same sign.
- **Decision:** at each differing place the pivot is changed only where an enlarged crop clearly shows the other reading; partly visible
  gutter groups read differently become `[lost]`; struck groups stay struck; doubt marks do not decide. Each place and decision goes in
  `decisions_C160.tsv`.
- **Reference:** reader V's transcription of the translation of the time (images 500-501), the part rendering the cipher only (from the
  first word after the clear opening to the last word before the clear "Mucho he estrañado"), normalised as in C9. It is opened only
  after key v8 is frozen and stamped.
- If the comparison shows the cipher is not in this system, or fewer than 40 groups remain, the test is reported as not run.
