# ww1ciphers.com full cases: undeciphered WWI messages copied with George Lasry's permission

George Lasry allowed us (13 Dec 2026, at first for up to 50) to copy the transcript and metadata of undeciphered or unidentified
messages from his WWI Cipher Repository (https://www.ww1ciphers.com/) and to present them as full cases on the
catalogue's solve pages, instead of a bare link. His terms:

- no scans: link the archive and his page; he does not distribute copies of archive images;
- transcriptions may be copied; keys, codebook analysis, codebook reconstructions and decryptions are his and are
  only linked;
- every result goes to him, and he alone updates his site. In December 2026 he lifted the limit of 50 on condition that he is
  notified: `tools/ww1_notify.py` e-mails ww1.ciphers@gmail.com when a World War I result is sent and when it is accepted. A result
  that comes in by e-mail is still forwarded to ww1.ciphers@gmail.com. If the notices stop working, add no more cases.

Files:

- `cases.jsonl`: the cases, one per line (50 of 13 Dec 2026, 23 of 24 Dec 2026), keyed by catalogue id (`cat_id`). `docs/_catalogue_page.py` reads it
  and adds "The case" to `docs/solve/<id>.html`: summary, facts, ciphertext as he transcribed it, his transcription
  notes, a background line in our words with his cipher page linked, and the credit. The `omitted` field names
  what was on his page and left out (analysis, translations, group statistics).
- `CASES.md`: the list, by batch and group, with catalogue ids and links.
- `ADFGX_CASES.md`: the 17 ADFGX messages written out with background, the first group he asked for.

Copy checks: each ciphertext was counted against the size he gives (letters for letter ciphers, groups for codes),
and every message was on his live lists on the day it was copied.

Adding cases: small batches, open entries only (`python tools/ww1_sync.py` first), pages opened one at a time and never in
bulk: his terms ask for written permission before systematic automated retrieval. Leave out what his page calls not solvable.
