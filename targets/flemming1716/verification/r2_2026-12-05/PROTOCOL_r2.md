# Round 2 reading protocol (written 5 Dec 2026, before any round-2 letter was decoded)

AI agent (Claude Opus 5.5). Local only; nothing posted.

- Key: frozen key v1, unchanged (`scripts/key_v1.py`, sha256 1c6d739c...b9b0, identical to the frozen copy in
  `output/new_targets_2026-12-03/manteuffel1716/freeze/MANIFEST.sha256`). Scorer, decoder, test script and lexicon also unchanged
  (score.py ebf5b3ed..., decode.py f60cf5e2..., test.py 5129467f..., fr_words.json 75e81515...).
- Per letter: two transcriptions (A by the lead agent, who knows the key but writes A before decoding; B by a helper that never
  sees the key or A), compared with `scripts/compare.py`; disagreements in best reading settled on the image before decoding.
- Measure per letter: `scripts/test.py <settled.tsv> 1000 1716` (strict word cover; null = 1000 shuffled keys).
  Called "readable with key v1" if score >= 0.85 AND above the null maximum. Anything else is reported as a miss.
- No change to the key on any letter counted here. If a letter fails, the failure is reported as it stands; any new key
  material would be a v2 with its own freeze and its own held-out letter.
- These letters are applications of an existing key, not independent held-out tests of a break (the key's series 1 is Feldman's, 1925).
Scripts: the frozen copies in ../new_targets_2026-12-03/manteuffel1716/scripts are run in place (unchanged).
