# Verification of George Lasry's readings (30 December 2026)

Scope: no. 269 (catalogue 6461, ww1ciphers m/15301) only. His other entries for swet1921 in the list of 30 December
2026 change the order of credits and are not readings.

What was checked: his reading in [ww1ciphers_lasry.md](ww1ciphers_lasry.md). With what: `texts/269/literal.txt` and
`pairs.tsv` as `replay.py` writes them from our `texts/269/cipher.txt`, the Russian table `key.tsv` and order 086
(`pool.tsv`, 19 columns), under this folder's rule: a word is literal only if the key output is the word exactly,
with э, й and ё folded. His 97 groups are the same as ours, including the same illegible digits. Rows are in
[lasry_verification.tsv](lasry_verification.tsv).

| Message | Ours before (literal/words) | His claim | Verified after |
|---|---:|---|---:|
| 269 | 10/54, decoded, not read | 97 of 97 groups | 12/55, decoded, not read (2 key-verified: Это, у; 19 rows plausible restorations) |

Almost all of his fuller reading fills pairs whose digits are illegible in our transcription (and in his). These are
restorations, and the key cannot confirm them. *курьера[м]* also changes the literal ю to ь without marking it. The
text stays decoded, not read: too little continuous text is literal for a secure sentence. It is left out of
fraction_read, which is unchanged at 6420/7991 = 0.803404.
