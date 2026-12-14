# Freezes of the bare letters of 11 Sep and 9 Oct 1675 (6 Dec 2026)

Not a held-out test: key v2 was applied unchanged to these letters, which gives a decode share only. The two freezes show that the transcriptions were fixed before any decode.

- `MANIFEST_raw_readings.sha256`: the two blind readings of each letter, as the readers saved them (FreeTSA stamp 2026-12-06 02:12:14 UTC). Working names: `reader_C/bare_127.tsv` = `transcription/raw/0911_cipher_RC.tsv`, `reader_D/bare_127.tsv` = `..._RD.tsv`, `bare_233` = `1009`.
- `MANIFEST_settled_bare.sha256`: the settled texts, image decisions and dispute lists, with `key.tsv` and `verification/key_v2.tsv` (FreeTSA stamp 2026-12-06 02:15:09 UTC), before the first decode. Working names: `settle/127_*` = `transcription/0911_*`, `settle/233_*` = `transcription/1009_*`.
- Check: `shasum -a 256` of the repository files gives the hashes listed; `openssl ts -reply -in <file>.tsr -text` gives the stamp time and the imprint (the SHA-256 of the manifest).
