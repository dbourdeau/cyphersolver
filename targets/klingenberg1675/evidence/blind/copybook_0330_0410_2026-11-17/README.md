# Copybook letters of 30 March and 10 April 1675: blind decode with map v4 unchanged (Brice Dudout, 17 Nov 2026)

- Preregistered (our PREREG C08, frozen 17 Nov 2026 21:40 CET, SHA-256 b5efbef7…, before any transcription): key.tsv
  160c5c5f…, maps/words_v4.json 9ac253c2…, maps/table_M3.json 7f2112e3… as on main (d6423a11), unchanged; one decode with the
  `decode_once.py` of #695 (upstream `dec1`/`SIGN`), unchanged; strict count by words; descriptive control = the `shuffle.py`
  of #695 unchanged, N = 200, seed 20261118 ("better than chance" = no shuffle at or above the real decode).
- Transcription: two blind passes by two Claude (Anthropic) readers, each with only `SHEET_copybook.md` (the #695 sheet adapted
  to the copybook hand: names, no values) and the images; neither saw the key, a decode or the other pass. 564 of 583 aligned
  groups agree; the rest settled on the image by the arbiter before any decoding (`FREEZE.txt`: pass files and final files,
  SHA-256, frozen 21:53 CET). Two settlements on 129L (hooked saltire read K) went against the sense found afterwards; a human review on the image (17 Nov 2026, `HUMAN_REVIEW_2026-11-17.md`, two controls answered right) reads the first one X and confirms K for the second. The count does not change.
- Decode: `DECODE_RUN_*.txt`. Judging: intended word written after decoding (`gloss_*.tsv`), counted by `count_words.py`
  (needs `decode_once.py` and `_key_frozen/` of the 41R evidence folder beside it): a word is sure only if its groups decode
  letter for letter to it; no emendation. Result `COUNT.txt`: 30 March 170/202 words (458/552 groups); 10 April 10/14 (14/24).
- Shuffle (texts/*_shuffle_blind.txt): 30 March real -1.9752, 0 of 200 at or above (max -3.3937); 10 April real -1.9603,
  0 of 200 (max -2.4184).
- The other copybook letters to Klingenberg missing from this folder (9 Feb, 18 May, 22 May 1675; images 50R, 186L-187L,
  190L-190R) carry no cipher at all (both readers, checked on the images).
- Images: Rigsarkivet, api.rigsarkivet.dk, ids 48573951 + image number; not committed.
