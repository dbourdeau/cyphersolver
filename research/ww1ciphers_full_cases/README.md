# ww1ciphers.com full cases: 50 undeciphered WWI messages copied with George Lasry's permission

George Lasry allowed us (13 Dec 2026) to copy the transcript and metadata of up to 50 undeciphered or unidentified
messages from his WWI Cipher Repository (https://www.ww1ciphers.com/) and to present them as full cases on the
catalogue's solve pages, instead of a bare link. His terms:

- no scans: link the archive and his page; he does not distribute copies of archive images;
- transcriptions may be copied; keys, codebook analysis, codebook reconstructions and decryptions are his and are
  only linked;
- every result goes to him at ww1.ciphers@gmail.com (Daniel forwards it), and he alone updates his site.

Files:

- `cases.jsonl`: the 50 cases, one per line, keyed by catalogue id (`cat_id`). `docs/_catalogue_page.py` reads it
  and adds "The case" to `docs/solve/<id>.html`: summary, facts, ciphertext as he transcribed it, his transcription
  notes, a background line in our words with his cipher page linked, and the credit. The `omitted` field names
  what was on his page and left out (analysis, translations, group statistics).
- `CASES.md`: the list of the 50, by group, with catalogue ids and links.
- `ADFGX_CASES.md`: the 17 ADFGX messages written out with background, the first group he asked for.

Copy checks: each ciphertext was counted against the size he gives (letters for letter ciphers, groups for codes),
and all 50 were on his live lists when copied on 13 Dec 2026. The cap is 50 until he says otherwise.
