# Re-reading of three settled signs on the image (10 Dec 2026)

A sampled check of 9 Dec 2026 (a further blind reader, on 3.5x crops) found three settled signs probably wrong. Each
was read again on new 3x crops of the DECODE images (licensed; not included), by two readers who decided apart:
- the lead agent (Claude Opus 5.5), who knew the line and the sampled check's opinion;
- a blind helper agent (Claude Opus 5.5) who saw only the three crops (plain and with a marker under the sign) and
  `../SIGNS.md`, and was told nothing of the letters, values, readings or earlier opinions. To show it had loaded the
  images it described the neighbours of each sign; its descriptions match the transcriptions (crop 1: 8/, o, s | oo,
  pib; crop 2: 2, o, w | bt^, 9, B; crop 3: e, 2, o | end of line). Its full answer: `SIGN_RECHECK_blind_helper.md`
  (crop 1 = R5537 L06 sign 39, crop 2 = R5520 L01 sign 26, crop 3 = R5541 L19 sign 61; signs counted from 1 along the
  line's tokens of `../../transcription_*.txt`).

| Sign | Frozen | Sampled check (9 Dec) | Lead agent | Blind helper | Decision |
|---|---|---|---|---|---|
| R5537 L06 sign 39 | o | s | s: an o whose own top stroke joins that of the s before it (two o under one stroke are both s, SIGNS.md) | s 88% (o 7%, bt 5%) | s (corrected) |
| R5520 L01 sign 26 | 1 | sl | sl, about 2 to 1: thin, leaning right, taller than the short upright 1 later in the line | sl 60% (1 35%) | sl (corrected) |
| R5541 L19 sign 61 | p | e | p, leaning: tall straight stem, bowl at top right, unlike the small looped e earlier in the line | p 75% (p^ 18%, e 5%) | p (kept) |

The corrections are applied by `../../transcription_corrections.tsv` (read by `../../count_words_strict.py`); the
frozen transcription files are not edited, since `../verify_freeze.py` checks them against the frozen settled lines.
Effect on the readings: R5537 "mac{+h}inare" becomes "machinare" (s s = c h, so it rests on the probable second value
s = h and stays a hole); R5520 L01 no word changes (a divider before the unread word after "qui"); R5541 "vescovo"
keeps the probable second value p = o (a hole). None changes a name, a date or the tests.
