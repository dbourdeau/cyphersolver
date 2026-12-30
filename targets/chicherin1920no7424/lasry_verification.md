# Verification of George Lasry's readings of 6886 and 6716 (30 December 2026)

**What was checked.** George Lasry's readings on ww1ciphers.com were compared with the output of key 02
(`key.json`, Bryce Adams) on our transcriptions. The readings are copied in [ww1ciphers_lasry.md](ww1ciphers_lasry.md):
m/15628 is 6886 and m/15629 is 6716. `decode.py --check` re-ran the key, and the output is the same as
`decryption_6886.txt` and `decryption_6716.txt`. His read-out order is the inverse form of our sending slots, so the
key is the same.

## 6886 (m/15628)

**The words are ours.** His 116 words are, word for word, the readings of our ledger `reading_6886.tsv`.

**No new units.** The 42 words we count as holes are the same 42 words he corrects: s for h, u for v, lost cells.
The key gives other letters there, so none of them is key-verified. They are listed as plausible, with the key
output.

**His count differs only by rule.** His "none unread" counts corrected words as read. This target counts any corrected
letter as a hole.

**Brackets where our transcription reads.** He brackets letters in 17 words that our transcription reads exactly
(Эйд[у]к, Германп[р]а, мор[ю] ...). Those are places where his copy of the groups is weaker than our 300-DPI re-check.

## 6716 (m/15629)

**His transcription differs from ours.** He keeps the repeated `nstdp nstdp` and has other letters (`kvo?p enair`
for our `kposp eiaiv`, `ibgpe`, `aoiao`, `oahbo`, `chayp`). His frame of the damaged second line is shifted against
ours. Where his reading departs from ours, the words come only from his transcription, and we use ours:

- отсутствует, where we have ходатайствует
- наверно остался, where we have вернется
- его … бегство, where we have даете ли поручительство
- Германии, where the key gives Германию exactly

These are rejected for this text.

**The rest needs corrections.** His other words are our own corrected words, or need lost cells.

## Counts

| Message | Ours before | His claim | Verified after |
|---|---|---|---|
| 6886 | 74 of 116 words as received (63.8%) | 116 of 116 words | 74 of 116 (63.8%): 0 key-verified, 42 plausible |
| 6716 | 10 of 35 words as received (28.6%) | a reading with gaps (no count given) | 10 of 35 (28.6%): 0 key-verified, 14 plausible, 4 rejected |

**State.** Nothing changed: 6886 stays "read in part", 6716 stays "decoded, not read", and fraction_read stays 0.637931.
