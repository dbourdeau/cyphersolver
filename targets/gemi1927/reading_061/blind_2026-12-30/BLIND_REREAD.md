# Blind re-reading of 0049-061 at maximum zoom (30 December 2026)

**What this is.** A second pass on the brush characters of telegram 118-010100-0049-061, planned after the main reading (139 of 233, 59.7 %) because one character was missing for the 60 % line (140). It uses ten zones taken at the viewer's maximum zoom (x2.7, only 1.2 to 1.27 times sharper than the earlier views). It is not a replacement of the main reading: the frozen reading in `reading_061.tsv` is unchanged.

**Method (rules hashed before each step).**
1. Criterion written and hashed before any image was cut (SHA-256 `a5910c2b49c74143fea78311d6a62caefcfb779f94da9ad1a21aeb5dd0dcd593`): 63 crops of up to four neighbouring positions, 246 positions once each, shuffled; 134 witnesses (positions the two first readers agreed on), 80 holes sought, the rest sure positions settled elsewhere, the address and page 3 line 1 apart.
2. One new reader, one pass, who got only the instructions and the crops. Validity: at least 80 % of the witnesses read exactly like the frozen reading.
3. Scoring by a program written and hashed before the key was opened (SHA-256 `9fd24ca73656f082485c24f312d9c8db6130a9aa2a000a5f1fe7dd327251fdb0`), run once. The rule is symmetric: a sure position the reader contradicts leaves the count. A hole is lifted only if the reader gives one sign without doubt, that sign was already given by an earlier vote, and it then leads.
4. A lifted hole enters the count only if another new agent, who does not know the count or the line, finds that it makes sense in its sentence (criterion SHA-256 `abf7b0baaab952023fd5225a844e0674301116d88c84ad968d95367c41b25096`, 39 cases from 11 sentences, one sign at a time).

**Results.**
- The series is valid: 127 of 134 witnesses read (94.8 %; line at 108).
- One counted position is contradicted: position 225 (page 3, line 4, rank 4), frozen 外, read 部|邦. It leaves the count.
- Of the 84 holes outside the address: 39 lifted, 9 contradicted, 36 undecided.
- Sense judgement of the 39 lifted: 26 make sense, 12 undecided, 1 without sense. Three of the 26 name a sequence that includes a character left blank (□); these are counted in the first figure and left out of the second.

| Count (of 233) | Before | After the blind pass |
|---|---|---|
| Official (net) | 139 (59.7 %) | 164 (70.4 %) |
| Without the three verdicts that include a blank | | 161 (69.1 %) |
| Strict (no undecided counted) | 131 | 157 |
| Without the positions settled by T and T2 | 133 | 158 |

The 60 % line is 140: it is passed in every row. The 95 % line (222) is not reached. **The state and the class are the maintainers' to set;** by the rule of 60 % the reading would go from "decoded, not read" to "read in part".

**How fragile this is.**
- Same family of models for the earlier readers, the new reader and the judge; no person has read the brush text.
- 29 of the 39 lifted holes had been read the same way by the first two readers and were then set aside because the checker answered "uncertain"; 9 rest on a single earlier vote. None rests on the settlements of T and T2.
- The new reader saw four-digit codes repeating from crop to crop (for example for 枪|杔 and 职) and opened the crops in batches of 8 to 12, so the series is not fully independent.
- The judge read the 39 cases in one block, so variants of one sentence were visible together; there were no false signs among the cases, so a too lenient judge would not show.
- The sentence of position 224 still shows 外 at position 225, which the pass contradicted; the punctuation may weigh on two neighbouring verdicts (positions 128 and 129).

`positions.tsv` gives, for each of the 246 positions, the frozen status and sign, the new answer, the earlier votes, the verdict of the pass and the sense verdict. The images carry a watermark and are not included.
