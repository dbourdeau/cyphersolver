# Checks, 25 Dec 2026

The protocol is in French, the language it was frozen in. `FREEZE.sha256` was made before the copies; `COPIES.sha256` lists the copies as hashed before the key was applied (`final.txt` there is `../transcription.txt` before plate 228: one doubt mark has been removed since, in 15.1433.1, `38?` to `38`; SHA-256 of the file is now different).

| File | What it is |
|---|---|
| `A1.txt`, `A2.txt` / `B1.txt`, `B2.txt` | the two copies of the groups |
| `LIEUX.tsv`, `ARBITRE.tsv` | the 91 places of doubt, and what the third agent saw there |
| `P.txt`, `Q.txt`, `clear_agreed.txt` | the two copies of the period notes, and the words they share |
| `second_reading.tsv` | second division into words of six letters |

`COPIES.sha256`, the word count and the division (`../words.txt`) are later than the protocol; `clear_agreed.py`, `merge.py`, `places.py` and `count_words.py` were written after it, before the key was applied except the last.
| `plate228_*`, `result_plate228.txt` | a person's pick of two overtyped figures of 15.1433.1, made after all the counts: rule, key of the questions, answers, score ([NOTES](../NOTES.md#plate-228)) |

`plate228_rule.md` has SHA-256 187e425c5c3e2ce8a150815ea073a4b12dabfe42e5dbaf000069535baeb07027, taken on 25 Dec 2026 at 23:22:44 (Paris), before the plate and the answers.

Run from this folder:

```
python3 compare.py .
python3 calibrate.py key_frozen.tsv ../transcription.txt clear_agreed.txt 11.1054.2 11.1068.2 11.1091.2 11.1110.1 12.1199.1 12.1200.1 12.1201.1 12.1214.2 13.1302.2 15.1450.1 16.1546.2
python3 count_words.py key_frozen.tsv ../transcription.txt ../words.txt
python3 plate228_score.py
```

`control.py` needs a corpus of Spanish prose, not included: 599,069 letters, SHA-256 766fa610ee2e475753525e49918afb08fc73348503364db782c0dbc0ff41f6f8.
