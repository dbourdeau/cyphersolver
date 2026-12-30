# Verification of George Lasry's readings (30 December 2026)

George Lasry's list of 30 December 2026 gives fuller readings on ww1ciphers.com of nine of the ten cables (all but
7443), by Prilep and George Lasry (`ww1ciphers_lasry.md`). His group lists were aligned on `ciphertexts/<no>.txt` (they
agree group for group in 7440-7445, 7447 and 7449; in 7446 and 7448 his lists also carry the clear letters and longer
passages, and only the groups that align with ours were used).

## How

- **Key:** `codes_816.tsv` and `bridged_ahpr1918.tsv` (the key held here) give none of his new values.
- **Consistency:** a value of his for a group without a value here is verified when the group stands in at least two of
  the cables, he gives it the same value at every occurrence, it fits the order of the code (rows alphabetical within a
  page: the value falls between the known entries of the same page in `codes_816.tsv`, or the page has no known entry),
  and it does not put a word already on another row of that page a second time. 84 groups pass: among them 23741
  *Cysne* (seven times in four cables), 60329 *submarino* (seven times), 55623 *afundado*, 87638 *carga*, 00195
  *presas*, 15911 *Londres*, 54283 *Madrid*, 35244 *Governo americano*. They are the recurring words of the Cysne and
  Naulila affairs, and they make sense in each cable.
- **Plausible, not counted (399):** the groups that stand in one cable only (most), 41 that break the alphabetical
  order of their page in our table, values that differ between his occurrences, and 23218 *recebeu* (row 21 of page 218
  is already *recebeu*).
- **Clear text:** none held here for these cables.
- **Rejected (11):** where his value differs from a value of `codes_816.tsv` taken from the decoded controls (59401
  *prévia* / *de que*, 00407 *aqui* / *noticias*, 38049 *queixas* / *verbaes*, 04525 *tornar possivel* / *impossivel*,
  01051 *possa* / *deixar*, 48297, 25924, 49725). Ours kept; the maintainer may want to look at these against the
  controls, since some of his readings make better sense.

## Counts (groups)

| Cable | Groups (ours) | Ours before | His claim | Verified | Ours after |
|---|---|---|---|---|---|
| 7440 | 108 | 56 | 109 | 5 | 61 |
| 7441 | 15 | 7 | 15 | 0 | 7 |
| 7442 | 24 | 12 | 24 of 31 | 3 | 15 |
| 7443 | 6 | 2 | (not in the list) | 0 | 2 |
| 7444 | 76 | 49 | 76 | 2 | 51 |
| 7445 | 105 | 66 | 105 | 5 | 71 |
| 7446 | 225 | 87 | 297 | 21 | 108 |
| 7447 | 244 | 127 | 244 | 24 | 151 |
| 7448 | 109 | 38 | 179 | 21 | 59 |
| 7449 | 39 | 20 | 39 | 3 | 23 |
| All | 951 | 464 | | 84 | 548 (0.576) |

No text entry exists here (outcome.texts is empty), and the class stays "not read".
