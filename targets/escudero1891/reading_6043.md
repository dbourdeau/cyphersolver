# Reading in part: DLI.31.6043.1 (31 December 1891), with its repetition DLI.31.6047.1 (1 January 1892)

State: **read in part**. 39 cipher groups, 39 letters, one cipher run; 8 words. The table is `key_frozen.tsv`, rebuilt from DLI.31.6053.1 only and not changed after the test.

## Spanish

Sírvase informar por esta vía ⟦lo {que} {sepa} respecto al [general] {Lorenzo} {García}⟧.

⟦ ⟧ = cipher in the telegram. Plain word: read from table values only, on groups read without doubt. {x}: probable. [x]: restored, not counted as read.

| Word | Groups | Table output | Class | Why |
|---|---|---|---|---|
| lo | 35 29 | lo | secure | |
| que | 89 37 33 | que | probable | 89 is a doubtful group in 6043 (84 less likely); 6047 has the same three groups |
| sepa | 80 93 39 32 | s·pa | probable | 93 is not in the table; 6047 has 43 = e there |
| respecto | 88 63 80 39 43 22 87 19 | respecto | secure | |
| al | 32 35 | al | secure | |
| general | 24 33 20 43 88 42 45 | ·enera· | restored | g (24) and l (45) are not in the table; 6047 has "gral" (14 88 32 35, 14 not in the table) |
| Lorenzo | 35 29 88 33 20 38 19 | lorenzo | probable | 38 (z) is a doubtful group in 6043 |
| García | 14 32 78 22 25 62 | ·arcia | probable | g (14) is not in the table |

Count: 3 secure, 4 probable, 1 restored, 0 unresolved. Secure words only: 3 of 8 (37.5%). Secure and probable: 7 of 8 (87.5%).

The same request is summarised in the CEHM catalogue record of DLI.31.6047.1 (see NOTES.md, Prior art). This decryption agrees with that summary. It does not add new content to it.

## Marked runs (for replay.py)

```marked
6043 R1: lo que s[e]pa respecto al [g]enera[l] Lorenzo [G]arcía
6047 R1: lo que sepa respe[c]to
6047 R2: [g]ral
6047 R3: re[n]zo [G]a[rcí]a
```

In 6047 "al" and "lo" are in clear on the form (the second is the first syllable of "Lorenzo"). They are not cipher and are not counted.
