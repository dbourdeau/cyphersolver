# malaspina1571: the cipher of Guglielmo Malaspina, Prague to Mantua, 30 May 1571

Status: **decoded, not read** here; **already known in clear** (two slips of the time lie on the letter). New here: the key, rebuilt from the
first slip and tested on the second passage. Test passed (0.949) only under a rule amended
after the cipher had been seen; the rule first fixed would have failed. Key proposed, not validated: see "Test".

Archivio di Stato di Mantova, Archivio Gonzaga, b. 452, ff. 117-118 and 121-122 (Vestigia 6488), with the slips numbered 116 and 118.
Photographs: vestigia.hu, used for reading only, none reproduced here.

## The cipher
The digits 0, 1, 2, 3, 4, 5, 8, 9, and a second 2 with two dots, each standing for **two letters**: 0 p, 1 r/f, 2 e/d, 2: a/c, 3 o/s, 4 i/b, 5 n/u, 8 t/m, 9 l/g. h stands for itself.
Four signs (barred 7, barred b or 6, q, d) only mark word ends. So the reader chooses between two letters at each digit, with the words given.
Common words and persons have codes: a digit written twice (55 che, 33 et, 99 del), or three digits, the last dotted (023: il, 534: Duca di Fiorenza).
q, x and z are not seen as letters. `key.tsv` gives every value and how often it was met; `decryption.txt` (from `build.py`) gives every letter the key allows.

## Test (`test/`)
- Protocol hashed before any transcription; hashes are local, in `GEL.txt`.
- Two agents copied the cipher from crops without the slips. They differ in one digit (part 2, line 2: 5 or 3, inside a code) and in dots on three 1s. Another agent copied the clear without the cipher.
- `align.py` learned the key on part 1 alone, with no value typed by hand. It was frozen, then applied once to part 2.
- Part 2: 56 of 59 letter signs fall on the slip in order, **0.949**. Best of 200 keys with their letter sets shuffled 0.661; best of 200 shuffles of the signs 0.729.
- The three misses: the 1 of *fano* (f had been met once in part 1, below the threshold of two) and the 4 1 of 4 1 5 4, where the slip has the q of *qui*.

**Limits.** The first protocol asked for one value per sign and 0.80 of all the letters of the clear. The cipher turned out to have two letters per digit and word
codes, so the score was changed (`AMENDMENT-1.md`), before any run but after the writer had seen part 2 beside its slip. Counted on all 104 letters of the clear, the
share is 0.538, because the codes for *Ambasciatore di Ferrara*, *quegli del Duca di Fiorenza* are left out: under the first rule it would have failed.
Part 2 was held out from the script, not from its author.

## Not on the slips
4 9 8 3, between "li dissi" and "che poi": the key allows sixteen strings; the only word found is *ilmo*, "Illustrissimo", the address to the Duke. Probable.
No other cipher of this letter lacks a clear.

## Transcription doubts
- line beginnings 2 to 6 of part 1 - read: hidden, [..]; checked: image; the folded slip covers them in the only photograph that shows these lines, and the letters missing there are the ones wanted
- occo[..]ndo (part 1, line 5) - read: hidden, [..]; checked: image; repair or stamp in the paper, r and e wanted
- first sign of 5 3 4: (part 2, line 2) - read: 5; checked: image, decode; one copy has 3
- 5 2: 9 3 2: 4 (*negoci*) - read: 2:; checked: image, decode; 2: is a or c, e is wanted: slip of the writer
- 4 1 5 4 (*qui*) - read: 4 1 5 4; checked: image, decode; 41 for q, or a slip; seen once
- 3 2 3: - read: del ch'; checked: decode; the code may cover only one of the two words

## Prior work and what was not checked
- 23 December 2026: repository, its issues and pull requests ("Malaspina", Vestigia numbers): only `gatico1582`, which names this letter as a key tried and rejected. DECODE public search "Malaspina": no record. Two web searches: nothing on the cipher.
- **Not opened**: E. Venturini, *Il carteggio tra la Corte Cesarea e Mantova (1559-1636)*, 2002, which may list or print this letter; the key sheets of b. 423 on DECODE were not compared with this key. The HCPortal AI register was searched at the PR review: no record of Malaspina.
- Vestigia 6489 (ff. 119-120), the enclosure: clear text on the small photographs, no cipher.
- Thirteen other records of Malaspina, 1569-1571 (Vestigia 5783, 6478-6487, 6490, 6491): no cipher seen on reduced photographs.
- No person has checked the transcription, the key or the reading.
