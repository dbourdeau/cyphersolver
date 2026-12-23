# Settling rule for the bare Constable letters (no translation of the time), written before the two readings are compared

22 Dec 2026 (about 00:25 UTC), lead agent (Claude Opus 5.5), eighth Villahermosa round. Letters: Mss/2414 nos. 34, 73, 89;
Mss/2409 nos. 54, 123, 144, 156; Mss/2410 no. 40 (files B034, B073, B089, B054, B123, B144, B156, B040).

- **Readers.** V: `output/villahermosa_finish7_2026-12-21/blind/helper_V/B*_cipher.tsv` (seventh round, one blind helper, hashed).
  W: `blind/helper_W/B*_cipher.tsv` (this round, one blind helper, hashed; W never saw V's files). Pivot: V. V's declared fault
  (B034, the overflow group `38` after p095 L line 23) is written in before comparing, as V's own note gives it.
- **Comparison.** Per page, the whole cipher sequence aligned (difflib) after normalising names, not readings, as in C9/C11:
  doubt marks, points, colons ignored; `^` dropped; marks above the line `\X/` kept as such; j = f, to = 10, b = 6, #paren, `(` and
  #lpar = l; `2d`/`ld` = id; flourished opening and closing marks (#open, #sbar, #ploop, #Pflour, #Fflour, #crossloop, #Abar) = #sbar;
  a c-like barred sign (#cbar, #tbar, ~e) = #cbar; #rpar = 7 only if the other reader wrote 7. Clear text, `[cancelled]` lines
  and marginal notes are compared but carry no count.
- **Decision.** At each differing place the lead looks at an enlarged crop **by shape only, before any decode of that letter** (the
  lead knows key v7/v8 but decodes no bare letter until all its places are settled and the settled file is hashed). The pivot is
  changed only where the crop clearly shows W's reading. Where the crop does not settle the place, the settled file keeps both as
  `a|b`; a word containing such a group counts as strict only if both readings give the same key value. Partly visible gutter
  groups read differently become `[lost]`. Struck groups stay struck. Doubt marks do not decide. Every place goes in
  `decisions_B*.tsv` with the crop name. Words that rest on a place the lead changed are marked † in the reading.
- **Counting.** Readings are judged word by word with `recount/judge.py` against the counted key (key v8 if C11 passes, else v7),
  one definition for every letter: a word is strict when the key's values for its groups spell it (spelling normalised as stated in
  judge.py); every other word and every unread stretch is a hole.
