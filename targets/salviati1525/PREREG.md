# PREREG — Salviati, 16 Oct 1525, BnF Français 2933 (written 2026-12-22, before any transcription of f. 56r)

Already seen when this was written: Lasry's key chart and readable text; low-size images of all views (f. 56r included,
looked at once as a whole, nothing decoded there); two half-line images of f. 54r (l. 1-4), of which the first line was
read by eye with Lasry's key ("io [s]pa[cc]io questo corri[ere]").

1. HELD OUT: f. 56r, whole page. Its half-line images are not opened before the key is frozen.
2. TRAINING: ff. 54r, 54v, 55r, 55v, 56v, 57r, 57v. Neutral shape labels (base.mark), one line per manuscript line.
   Key = Lasry's values, plus cells completed by the regularity of the grid, plus cells fixed by the Italian context.
   Every value is graded: L (his), G (by grid), C (by context). Signs without a value stay without one.
3. FREEZE: key.tsv, decode.py, score.py and the model corpus list are hashed (SHA-256) in FREEZE.txt before f. 56r is
   opened. No value changes for the measure afterwards; later changes, if any, are listed as after the measure and are
   not measured.
4. TRANSCRIPTION of f. 56r: labels first, saved and hashed, then decoded once by script.
5. MEASURE (one): mean log-probability per letter trigram of the decode of f. 56r (cipher runs only; signs marked null
   deleted; signs without value and clear text break the run), Italian letter-trigram model, j=i, v=u, accents off,
   no spaces, built from 16th-c. Italian (Gutenberg 56498, Machiavelli's comedies; documents of the appendices of
   Villari, Gutenberg 61705 and 61706). Control: 2,000 keys in which the values of the key are shuffled at random among
   the valued (non-null) signs, seed 1525.
   PASS: the true key scores above all 2,000 shuffled keys. Otherwise: "decoded, not read", key "proposed".
6. WORDS: strict count by script from the marked reading: sure / {probable} / [restored] / [?]; only sure counts as read,
   a probable is a hole. No page is called "read" without a second blind reading of the shapes.
