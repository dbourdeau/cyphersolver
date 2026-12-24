# Blind shape tests, ff. 264r-264v (24 Dec 2026)

Question asked: for each word whose reading depends on a choice between look-alike signs, is the shape on the image the
one the key and the 1824 print require? A fresh AI reader saw single signs (with the neighbours greyed out) and
anonymous shape charts: no key, word, context or print. It is not a human check.

| | first test (top folder) | second test (`complement/`) |
|---|---|---|
| reading of the images | 287 crops | 198 crops, a different fresh reader |
| control signs exact | 177 of 177 | 148 of 148 |
| words under test | 75 testable (+3 excluded) and 10 former holes | 45 words already counted (+1 excluded) |
| outcome | 74 confirmed, 1 illegible; 10 holes filled | 44 confirmed, 1 withdrawn |

The first test alone gives 636/663. A hostile review by a second AI agent then found words in the untested base with a
written doubt; that is why the second test exists (it could only confirm or withdraw). After it: 634. The same review
marked two words as holes by the strict rule (emploie[e], ai[l]leurs): **632/663 = 95.3 %**.

Re-run: `python3 -I depouille.py` in each folder. `PROTOCOLE.sha256` also lists the crops and charts; they are cut
from DECODE images and are not published. The protocols are in French, as written and hashed before each reading.

Limits: the person or agent choosing the crops knew the key and the print; controls were picked clean and may be
easier than the targets; several sign pairs have only 8 controls; hashes are local, with no outside timestamp and
nothing sent off the machine before the reading, so this is not a held-out test in the sense of the repository README.
The tests check shapes, not key values, and the reading remains guided by the print.
