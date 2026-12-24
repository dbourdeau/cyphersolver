# Test 2026 — KEY_UNIFIED applied to the 2026 re-transcription of cc. 3r–4r

Contents:

- `decode_score_2026.py` — the scoring script. The scoring rule is fixed
  in the script header (written 2026-12-22, before the decode was run):
  decode by concatenating key values (dual candidate = first label;
  `[?]`, `[shape:…]` and unknown labels decode to `?`); normalise
  v→u, j→i; S = share of decoded letters covered by a greedy
  longest-match scan against a fixed list of common Florentine chancery
  words; control = 200 permuted keys (seed 20261222); support bar
  declared in advance: S ≥ 0.35 AND S ≥ best control + 0.10.
- `results/` — the readout files exactly as produced by the run
  (`summary.json`, `per_line.json`, `flags.json`, `reading.txt`).
- `SESSION_2026-12-22.md` — the session report for the whole run
  (key provenance, re-transcription, test, verdict).

Result: coverage 2,088 of 2,267 signs (92.1%); S = 0.569 for the real
key; controls max 0.712, mean 0.546, p95 0.660. **The pre-set bar is
not met** — on this metric the permuted controls beat the real key;
the instrument saturates on a continuous, word-boundary-free decode.
The reading gives Italian fragments but no line reads end to end.

Verdict: the unified key does not read the letter on this
transcription — decoded, not read. No key value was changed.
