# Decryptions (unedited output of the key)

- `v6_3_frozen/`: the decryptions with key v6.3 that the readings were made from, as frozen and stamped on 3 Dec 2026,
  each folder with its own frozen `decode.py` (paths shown as `<workdir>/`). `V6_3_CITED.tsv` names the file each reading
  cites. These decoders print 3382/3383 as ":" and "?" and count a written dash as a group; the v6.4 decoder does not.
- `v6_4_frozen/`: all 39 pieces decrypted with key v6.4, frozen and stamped 3 Dec 2026 12:50:07Z (manifest 7330ddc358c91edd).
  Its header line says "md5 6a3f58f3...", which is the md5 of key v6.3: a slip in the header; the key used was
  `key/v6_4/key_v6_4.tsv` (md5 2083dd4c017856537be5a9e5fa3a2d1c), as the rerun below shows.
- Reproduced on 4 Dec 2026 from this folder: `python3 -I scripts/decode.py key/KEY.tsv decryptions/LIST_1792.tsv <outdir> "<header line of the frozen files>"`
  gives all 39 files of `v6_4_frozen/` byte for byte (`KEY.tsv` = key v6.4 plus one column the decoder does not read).
- Marks: plain = S/P value; (x) = T value; [code] = no value; [?code] = doubtful group; {clear} = clear text in the
  original, not transcribed. Values flagged GUESS-ONLY or ONE-ALIGNED+GUESS in `key/KEY.tsv` print as plain values in the
  v6.4 decryption; the readings were made at v6.3, where 139 of these 140 codes had no S/P value and so stand in the
  readings as guesses or T values (holes). The one exception is 2325, P *celui* at v6.3 and ONE-ALIGNED+GUESS *cent* at v6.4.
