# The blind second reading of text B and the check of every doubtful group (26 December 2026)

| file | what it is | sha256 |
|---|---|---|
| `BLIND_SHEET.txt` | what the second reader was given: the cipher of leaves 17-19 with the 99 doubtful groups replaced by ?1 to ?99, and nothing decoded | 69bc564e8ed7ead33a32e708eda1f7470ed63cafa39f4a110aa532b55b693877 |
| `CHECK.tsv` | the second reader's record: the signs of each group, with every other shape the image allows in [ ] | 0841cce41c92c596c40a7deaa8c512ed9e4e0c4241238da9d6ba542d925a74cc |
| `RULE_CHECK.tsv` | each doubtful group tried with every shape in that record, with the word each shape gives; by an agent that built none of the reading | not hashed |
| `LOOK_p3.05.md` | the new look at two places of p3.05 (*très* and item 88), by another reader who had only the crops of the scan, no key and no expected word | 761ce1e97f90a8e2b437d015486c19e6f26d09510e84b6c597e08eae6fafb674 |

- In `CHECK.tsv` the columns `your_signs` and `ambiguous_signs` were written before decoding. The same reader added `decodes_to` and `verdict`
  afterwards, so the hash covers the finished table and does not by itself prove the order.
- The hashes were taken on our own machine on 26 December 2026, without an outside time stamp. They are a local record.
- `RULE_CHECK.tsv` tries only the groups marked doubtful, so it did not catch p1.05 *depineuses* and p3.05 *les*, which were marked clear. The second is
  now corrected from `LOOK_p3.05.md`: `fcld`, *très*. That reader named the places A (`fcld`) and B (item 88); the crops are not here.
- `RULE_CHECK.tsv` still marks item 88 as "counts". That was overruled in the review of #4146 and by `LOOK_p3.05.md`: it is a hole.
- Readers and checker were AI agents. No person has checked the signs.
