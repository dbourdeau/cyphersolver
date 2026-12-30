# A check of the disputed signs in four letters (Vincent Johansson, 30 December 2026)

Contributed with issue #5207, assisted by Google Gemini. It is a third look at the scans, with both earlier transcriptions known, so it is no independent transcription. It changes none of the files above.

| letter | words.tsv | second transcription, same letters and sure | this audit |
|---|---|---|---|
| 8924 | 92 of 104 | 95 of 102 | 98 of 102 |
| 8925 | 76 of 81 | 77 of 81 | 78 of 81 |
| 8926 | 84 of 94 | 87 of 95 | 92 of 95 |
| 8928 | 20 of 24 | 23 of 24 | 23 of 24 |

The middle column counts the firm words of this audit that Andrew Aymeloglu's transcription also has, without a doubtful sign. 25 of the 31 words that were open in words.tsv stand already in his files.
All firm words of the audit stand in one of the two earlier transcriptions, but for *uiant* (8925) and *geschuts* (8926), which join parts of both.

- [diff_audit.tsv](diff_audit.tsv): 54 places, each with the earlier signs, the new sign and what was seen.
- [tokens.tsv](tokens.tsv), [key.tsv](key.tsv), [words.tsv](words.tsv): the signs, the key and the words. `python check.py` applies the key and counts.
- Clerk's slips (*alse, em, enicr, edige, seloe, kngaende, iden, beslelt, an*), the struck stroke in *geschieden* and the whole sign for Groningen count as holes.

**Not settled.** The project's review (30 December 2026) ran the key and the counts; they are right. It could not open the scans: the archive's image server refused the request. The counts and classes of the folder stay as they are until someone has looked at these 20 places on the scans:
8924 A.L08.24, A.L09.25, B.L12.29, B.L13.8, B.L13.29, B.L14.37, B.L15.28-29, C.L18.12; 8925 A.L04.16, A.L07.18, C.PS01.1, D.PS03.8-15; 8926 A.L01.5, A.L02.32, A.L04.22-27, A.L05.11, C.L08B.9, E.L14.30, E.L14.37, E.L15.18-23.

License of the audit tables: MIT, copyright 2026 Vincent Johansson; the scans are not included.
