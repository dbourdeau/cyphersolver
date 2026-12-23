# Worklog — HAB Cod. Guelf. 123 Blank. (`hab123blank`, catalogue #3807)

## Prior work in repository (preserved verbatim)

- **2026-11-27 / 2026-12-03 (Brice Dudout, PR #1027):** Two blind transcription passes and a blind AI arbiter on f. 59v (scan 00120); recovered key K1 (`key.tsv`) from lines L01–L18; pre-registered held-out lexicon test on L19–L46 failed (`0.406 < 0.503`, double-counting bug in `groups.py`); read f. 59v in part (`106` of `169` cipher words sure, `0.627`, `63` holes; maintainer round-5 reading review grade B). Tested the reciprocal period table on scan 00096 (`f. ~47v`) against f. 59v on 2 Dec 2026 (`0.096`, below random keys), showing the volume uses at least two cipher systems. Left the earlier cipher passages (scans 00098–00100), key validation on a fresh portion, and rare/ambiguous signs (`4`, `7`, `z`) as remaining gaps.

## 2026-12-22 — Extension to scans 00098–00100 (ff. 48v–49v), key completion, and statistical validation

**Contributor:** Jakub Frąckiewicz (`kubafracek`)
**AI models:** Gemini Helium High (Google; image inspection, transcriptions, key extension, control test); Gemini Neon (Google; audit, strict read-bar alignment, deterministic decryption check, statistical validation). No human palaeographer check was performed.
**Images:** Studied from the Herzog August Bibliothek Wolfenbüttel digital library (`http://diglib.hab.de/mss/123-blank/start.htm`, scans 00096, 00098–00105, 00117, 00119–00120; HAB digital scans carry a CC BY-SA 3.0 DE footer badge, no scans or crops committed).

### Chronological steps

1. **Image inspection & blind-order transcription (Gemini Helium High):**
   - Inspected earlier cipher leaves in Cod. Guelf. 123 Blank., locating substantial cipher ingredient lists, recipe headings, and short procedural notes on scans 00098–00100 (ff. 48v–49v), plus short cipher headings/names on scans 00101, 00103, 00104, and 00117.
   - Produced pure-ink transcriptions of scans 00098–00100 (`verification/transcription_98_100_frozen.txt`, LF SHA-256 `265d2951e04254093634408bef37bba28e3141d7e33c0563fda09aa54ba6a0e2`) and f. 59v (`verification/transcription_59v_frozen.txt`, LF SHA-256 `d2d7f18a29028658168a0291bd6daf773ac3362cbaa183c1c9bcc321a682a007`).
   - Built a 22-entry key table from scans 00098–00100 alone (`verification/key_from_98_100.tsv`, LF SHA-256 `b549ab9126d8f948938fc2dcbae0418aa21a624a8c49997a8928003213562cd4`).
   - *Order note:* Because these three frozen files and the control measurement are committed together in a single pull request (not pre-published in an earlier pushed commit or `#1023` registry comment, and f. 59v's K1 was already in `main` from PR #1027), the internal blind/held-out ordering rests on our own record rather than an externally timestamped preregistration.

2. **Cross-folio key extension (`key_extended.tsv`) & spot checks:**
   - Confirmed scans 00098–00100 use the same System 2 substitution as f. 59v and settled the open/rare signs from K1:
     - `4 = f` (*cristoffero*, *fundo*, *flamberger* on 00099–00100; *hofmenen* on 00103; *critoffero* on 00104), completing the `1..9 = b..m` consonant series.
     - `7 = k` (*alkali* twice on 00098; *khrolo* on 00101; alongside *schlacken* on f. 59v).
     - `z = z` (*zinobrii* on 00100; rare `z` slips in f. 59v are cursive `2`/`3`).
     - `y = y` (*rostayscherin* on 00103).
     - Allographs `s = g`, `T = r` (tall tau), `j = b` (kept from K1), and `e = t` (open-top `c`).
   - Preserved Brice Dudout's original `key.tsv` untouched; wrote the extended table to `key_extended.tsv` and deterministic decoder `decode.py`.
   - Spot-checked additional leaves with `key_extended.tsv`: scan 00101 r. 72 `b 76tp8p` → *a khrolo* (index: *aquae Caroli*); scan 00103 r. 81 `6p49fofo rpdcbyd26frko` → *hofmenen rostayscherin*; scan 00104 r. 88 `b2tkcp44ftp` → *a critoffero*; scan 00117 `9btsbtfc` → *margaret*.

3. **Control test & negative control (`control_test.py`):**
   - Verified LF SHA-256 hashes of all three `verification/` files (`verification/SHA256SUMS`; `.gitattributes` updated with `targets/hab123blank/verification/* -text`).
   - Scored `verification/key_from_98_100.tsv` on `verification/transcription_59v_frozen.txt` (161 tokens, 852 chars) under a combined Latin/German trigram model: `-8.1686` per trigram vs 200 shuffled random keys (mean `-13.0789`, SD `0.8788`, max `-10.9826`, `z = +5.59`, beats `200/200`).
   - Confirmed Brice Dudout's negative control: the reciprocal table on scan 00096 (`f. ~47v`) scores `-16.2418` (`z = -3.60`) on f. 59v.

4. **Strict read-bar audit & official statistical validation (`docs/_validate.py`, Gemini Neon):**
   - Generated deterministic unedited `decryption_59v.txt` and `decryption_98_100.txt` via `python -I decode.py` (`--check` passes `MATCH` on both).
   - Audited `reading_98_100.md` and `reading_59v.md` word-by-word against `decryption_98_100.txt` and `decryption_59v.txt` so zero unmarked departures remain (every single-letter slip, supplied letter, or polyphonic secondary value `9->q` / `x->x` is bracketed and counted as a hole):
     - `reading_98_100.md` (ff. 48v–49v): **211 cipher words, 115 sure, 96 holes (`read_share = 0.545`)** — recorded as `state: "decoded, not read"` in `profile.json` (mostly ingredient lists/headings and below the 60% per-document floor; no self-assigned `reading_review`).
     - `reading_59v.md` (independent cross-check of f. 59v): **152 cipher words, 104 sure, 48 holes (`read_share = 0.684`)** — kept alongside Brice Dudout's existing `reading.md` (`106` of `169` = `0.627`, `63` holes, maintainer review grade B), which remains the primary entry for `f. 59v`.
   - Built `validation.tsv` (1,174 rows: 1,167 mapped cipher signs + 7 unmapped signs from `transcription_98_100.txt` under `key_extended.tsv`) and ran `python docs/_validate.py hab123blank` (Latin order-4 character LM against 200 random keys and 6 annealed shuffled-ciphertext refits): reading `-2.733` per letter (polyphony `0.0`), random keys mean `-5.836` (SD `0.511`, max `-4.190`, `z = 6.1`, `p = 0.005`), shuffled refit mean `-3.572` (SD `0.041`, max `-3.525`, `z = 20.7`, `p = 0.1429`), annealer power `-2.680` → **verdict: `pass`**.

## 23 Dec 2026: review of PR #3191 (Claude, run by Jakub Frąckiewicz)

- Transcribed scans 00098–00100 again from the full-size HAB files; kept `q`, `4` and `9` apart; joined words broken at a line end.
- Rewrote `transcription_98_100.txt`, `decryption_98_100.txt` (by `decode.py`), `reading_98_100.md`, `translation_en_98_100.md`, `validation.tsv` and the notes on `9`, `q`, `4`, `e` and `z` in `key_extended.tsv`. No key value was changed.
- New count: 178 of 225 words sure (0.791). `_validate.py`: pass, −2.456 per letter. The failed test of 27 Nov is now named in `outcome.validation`.
- Blind second reading of the three scans by a separate Claude run: 1,257 of 1,267 signs agree. Two missed words added on 00099 (`+ft`, and `xf1ft` as a hole). Count now 179 of 227 (0.789, 48 holes); `_validate.py`: pass, −2.457 per letter.
