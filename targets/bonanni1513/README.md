# `bonanni1513` — Two Cipher Letters of Antonio Maria Bonanni from Piacenza to Ser Giovanni da Poppi (1513, Catalogue 2388)

## Summary

This folder contains a partial ciphertext-only solution of two letters written in mixed clear Italian and cipher by Antonio Maria Bonanni of San Gimignano (`Anto: Maria Bonannius Geminianensis`) from Piacenza to Ser Giovanni da Poppi (`Ser Johanni de Puppio`, Chancellor of the Ten and Florentine Secretary) in Florence, preserved in the Archivio di Stato di Firenze, *Mediceo avanti il Principato* (MAP), filza LXXII, documents 130 and 140 (Cyphersolver catalogue `2388`). Document 130 bears the subscription `vij Martij M. D. xij` (7 March 1512) in the Florentine Incarnation style, which began the new year on 25 March, making its modern date 7 March 1513—three months before Document 140 (`vj Junij M. D. xiij`, 6 June 1513).

## What the Letters Say

- **Document 130 (7 March 1513):** In clear, Bonanni tells Poppi that Poppi's letter reached him at Lodi rather than Milan, apologises for not sending an inkstand, and explains that earlier letters addressed to him fell into the hands of the Ambassador's brother, who withheld them—adding in cipher: *"because for the good news he wanted [...] something."* Asking Poppi for news from Florence, Bonanni writes in cipher: *"if you see any sign that [...] Michelozzi intends to send me abroad again [...] my return,"* and *"I would like [...] to stay a month at home [...] [...]."* He closes in clear with greetings to Ser Girolamo, Ser Luca, and Ruffino.
- **Document 140 (6 June 1513):** In clear, Bonanni asks Poppi to deliver enclosed letters from the Community of Piacenza and the Ambassador to the Treasurer, and notes that another ambassador is coming while the present one remains at Piacenza. Switching to cipher for his personal appeal, he writes: *"through your mediation and advice I wish [?to be able] to advance myself [...] I find myself ground down and [...] to have [...] a single farthing, and still less [?do I hope] for any; [...] matter rest with you,"* closing in clear: *"for I do not want the others to know."*

## How the Key Was Found and Counts

No key sheet or contemporary decipherment survives for Bonanni, and none of the nineteen Florentine and Medici cipher folders in the repository uses his table (`PRIOR_ART.md`). Separating the tokens with superscript figures `1-5` (`85` of `148` live cipher signs) as consonant-plus-vowel syllables from the bare signs (`63` tokens), simulated annealing from random initial assignments recovered the five vowels `1-5 = a, e, i, o, u`, thirteen consonant bases (whose digit row `z, 2, 3, 4, 5, 6, 7, 8` stands in forward alphabetical order `b, c, f, l, n, qu, s, v`), twelve bare single-letter signs (including homophones for `a, i, l, n, o, r, s, t, u`), and four common word signs (`Pe = per`, `E^t = et`, `Co = con`, `lolt = che`).

Counting a cipher word only when every letter comes directly from `key.tsv` without emendation (`replay.py`):
- **Combined:** `50 / 62` strict cipher words (`80.6%`, `12` holes), covering `120 / 148` live cipher signs (`81.1%`; `138 / 148` = `93.2%` signs carry a value in `key.tsv`).
- **Document 130:** `29 / 35` strict cipher words (`82.9%`, `6` holes; `68 / 84` live cipher signs in exact words).
- **Document 140:** `21 / 27` strict cipher words (`77.8%`, `6` holes; `52 / 64` live cipher signs in exact words, plus `1` cancelled ink blot).

## Controls

- Against 200 random shuffles of `key.tsv` scored on sixteenth-century Florentine prose (`controls.py`, `controls.tsv`), zero shuffles reach the real key's score on the combined text (`0 / 200`), on Document 130 (`0 / 200`), or on Document 140 (`0 / 200`), while `2 / 200` reach it on the 38-sign second cipher line of Document 140 tested alone.
- Refitting 20 structure-preserving shuffled ciphertexts by character 3-grams (`controls.py`, `0 / 20` reaching the real refit score at `3 x 3,500` steps) is a light search only. At `2.51` signs per sign type a longer refit by letter statistics alone does not single out one key; the solver that found this key also used an Italian word list, and the same search on 20 shuffled ciphertexts never reached the real text's score (that run is not repeated by `controls.py`).
- Without any alphabetical rule in the solver, the recovered key assigns all five vowel figures `1-5 = a, e, i, o, u` (`1 / 120`) and all seven digit bases `2..8 = c, f, l, n, qu, s, v` (`1 / 5,040`) in forward alphabetical order (`1 / 604,800` jointly). The base `z = b` would continue the row at its front; it is not counted here, because `z` is not a digit and its place in the row was seen only afterwards.
- Applying `key.tsv` unchanged to an external sheet in the same volume—a scratch leaf addressed to Niccolò Michelozzi, `ASF, MAP filza LXXII, doc. 187v`—reads the first eight signs of its first practice cipher line as `m-a, r-a, v-(i or e), [unread sign], g, l-i, o, m-(i or e)`, that is `maravigliomi` or `maravegliome` with one sign unread. The same page carries the clear pen-trials `marauigharmi` and `marauigharsi`. The vowel figures over the third and eighth signs are small and can be read 2 or 3 on the public scan, and two more signs that are not in the key follow on the same line.

## What Remains Open

Twelve cipher word holes remain (`gaps.tsv`): ten one-occurrence cipher signs (`y`, `llbar`, `dob_arch`, `zslash^.`, `8slash`, `tol` in Document 130; `Eu`, `dl_arch`, `Abar`, `O2` in Document 140, across nine holes), one two-sign valued span (`5^5 r^2 = nu re` between `vorei` and `stare` in Document 130), and two single-sign encipherer slips in Document 140 (`x^4 8^2 b = pover` for `po[te]r` and `bbar 5^2 r^4 = snero` for `s[pe]ro`), in addition to one cancelled ink blot before `O2` in Document 140 line 7.

## Files

- `key.tsv`, `transcription.tsv`, `words.tsv`, `gaps.tsv`, `validation.tsv` — partial cipher key, sign-by-sign transcription of both letters, strict word table, gap table, and token-value pairs.
- `texts/doc130/`, `texts/doc140/` — `transcription.txt`, mechanical `decryption.txt`, Italian `reading.md` (`⟨...⟩` around clear text), and faithful `translation_en.md`.
- `replay.py`, `replay.json`, `replay.tsv`, `controls.py`, `controls.tsv`, `SHA256SUMS.txt` — deterministic replay, self-contained controls, and SHA-256 checksums.
- `profile.json`, `NOTES.md`, `PRIOR_ART.md` — structured target profile, archival notes, doubts, remaining gaps, escalation record, and prior-art search log.
