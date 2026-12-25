# Test of the 1687 key on inv. 272, scan 39 (23 December 2026)

- `PREREG-HOP272.md` (French): rule, written at 21:16 CET before any decoding. Local hashes in `HASHES.txt`, no third-party timestamp. There `copie_B.txt` is today's `second_transcription.txt`; key and homophones are those of the folder above; `model.tsv` is `targets/crommon1672/settings_test/model.tsv`.
- `test.py`, `RESULTAT-HOP272.txt`: the single run. To replay, put `key.tsv`, `homophones.tsv`, `transcription.txt` and `model.tsv` beside the script.
- `nine.py`, `RESULTAT-NEUF.txt`: after the test, the three free settings tried for indicator 9. A first version of this script turned the letters the wrong way (19 of 21 known rows not rebuilt); this one rebuilds all 21.
- `transcription.txt` has *alderminste* in the clear words; the page has *allerminste*. The clear words play no part in the test.
