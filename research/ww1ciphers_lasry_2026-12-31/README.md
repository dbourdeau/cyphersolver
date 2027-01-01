# George Lasry's requests of 31 December 2026: 520 updates

George Lasry sent this list by email on 31 December 2026: credit corrections, fuller readings, new messages and
catalogue entries, each with its evidence and the ww1ciphers.com record. It was checked by him against our main branch of
that day. His file is [requests.md](requests.md); [ledger.md](ledger.md) gives the outcome of every request.

| Part | Requests | Done |
|---|---:|---|
| A, credit corrections | 14 | all made |
| B, mark as read or take the fuller reading | 202 | his record and credit line copied for each target; the state raised where our own check supports it |
| C, new messages | 242 | all added: 181 Kod St I telegrams (with 5 of part B) in `targets/kodst1920c`, 38 Slater cables in `targets/slatercanada1900`, 2 radiograms in `targets/code04455radio1921`, 1 naval message in `targets/skm1916`, the others in `ww1ciphers_lasry.md` of the target they belong to |
| D, catalogue entries | 61 | all updated, except one message that has no entry (copied into `targets/swet1921_latin`) |
| E, names for handles | 1 | done |

## How a reading was judged

The read bar of the README Conventions counts only sure words of the cipher. A supplied letter, a bracketed word or an open
code is a hole. His counts are of code groups, so a message can have every group read on ww1ciphers.com and still fall under
the bar here.

- Kod St I (`kod_match.py`, `kod_apply.py`): a unit is sure when our key table has his value, or when the same value stands
  at the same code number in two or more different telegrams of the list.
- Slater (`slater_check.py`, `slater_share.py`): his key number is applied to each code word with the index of `targets/hill1893`.
- Other targets (`measure.py`, `other_merge.py`): a word is sure when our own decryption file gives every letter of it.
- Folders that count words by a stricter rule of their own, enforced by their replay, keep that count.
- Code 04455, the naval signal books and the Stockholm Satzbuch variant are not held here, so those readings are copied, not checked.

## Where this differs from what he asked

- The Slater cables and the new Kod St I telegrams are in folders of their own, not in `hill1893`, `kodst1920` and
  `kodst1920b`, so that the counts of those finished readings stay as they were. Each points to the new folder.
- Most messages he asks to mark "read" stay "read in part" or "decoded, not read". The ledger gives the measured reason.
- His readings are not printed on the site pages; the pages carry links and credit lines.

## Still to do

Pages for the targets that rose to "read in part": lozano1908, camargo1908, lezhava1920no7796, srslips1907, sudan1913.

## Files

`parse.py` makes `records.json` from `requests.md`; `match.py` and `measure.py` match and measure; `apply_*.py`, `kod_*.py`,
`new_targets.py` and `renew_sums.py` made the changes and are kept as a record, not to be run again.
