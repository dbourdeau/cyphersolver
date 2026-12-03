# dudout/ - material asked for in the review of PR #767 (2 Dec 2026)

No image is included. The page images are BnF fr. 16041, views 552 (f. 272 r) and 553 (f. 272 v), source gallica.bnf.fr / BnF.
Files from our working folders are copied byte for byte, so the working notes stay in French; this README gives their content in English.

## 1. `tools_metric.py` (sha256 cf009731...)

This is the loader that `kc05-frozen/mlex2.py` and `kc04-frozen/tools/mlex2.py` import (`from tools_metric import load_key, load_ct`). It was last modified on 29 Oct 2026, before both tests. Our later test folders (K-C10, K-C11) carry identical copies.

- `load_key` skips lines that start with `# ` (hash and space) and blank lines. It reads column 1 as the shape and column 2 as the value.
- `load_ct` skips lines that start with `#`. It drops the first token of every other line, which is the line label.
- These two rules may explain the 13-sign difference in coverage that the reviewer found.

To rerun, `mlex2.py` adds a hard-coded folder of ours to `sys.path`, and it reads the lexicons from `lang/lexicons/` of a local clone. Change those two paths (line 5 and the `B=` line), put `tools_metric.py` in the folder named on line 5, and run the script with `python3 -I`. With this file, on 2 Dec 2026, we got the frozen outputs again, figure for figure:

- `python3 -I mlex2.py K-C05.tsv B-f272v-chiffre.txt 2722`: 522 signs, 508 with a value (0.973); M5bi 0.391 (fr 0.391, it 0.363); best control 0.095; gap 0.296.
- `python3 -I mlex2.py K-C04.tsv B-f272r-chiffre.txt 272`: 752 signs, 732 with a value (0.973); M5bi 0.414 (fr 0.414, it 0.359); best control 0.097; gap 0.317.

## 2. `kc04-frozen/` - the K-C04 test on f. 272 r (17 Nov 2026)

These files are not new work. They are the frozen files of that test, as hashed at the time.

| File | Content |
|---|---|
| `PREREG-KC04.md` (e9d3ea33...) | The pre-registration, hashed at 16:52 CET, before any transcription of f. 272 r. |
| `K-C04.tsv` (ac46f07f...) | The key, the same as `key-f16041-272r.tsv` with headers. |
| `B-passeB-f272r.txt` (80a6862d...), `A-passeA-f272r.txt` (195f1adf...) | The two blind passes. Each was made by an AI sub-agent with no key and no values, and frozen at 17:06 and 17:20. |
| `ARB-REGLES.tsv`, `ARBITRAGE.tsv` | The written rules and the 92 settled differences. |
| `B-f272r-chiffre-sep.txt`, `B-f272r-chiffre.txt` (cbdfabc0...) | The measured block, frozen at 17:25 before decoding. |
| `MESURE-B-f272r.txt` | The output of the single run, with the decision written at once. |
| `tools/` | `mlex2.py` (b57eaff9..., identical to the K-C05 copy), `strip_sep.py`, `arb.py`, `cmp.py` and `cropm.py`. `cropm.py` cut the line crops. Its image paths are on our disk and no crop is included. |
| `SHA256SUMS` | The hashes as written at the time. Pass A is listed under its absolute path on our disk. All 14 entries check against these copies with `shasum -a 256 -c`, once that path is shortened to the file name. |

The order of events rests on our record only: local hashes, no external timestamp. The PREREG of 17 Nov predates the holdout convention of PR #1014.

## 3. `shape-sheet-1711/` - the blind shape sheet of 17 Nov 2026 (sheet "E", version v25)

| File | Content |
|---|---|
| `sheet-soir1711-e-images-removed.html` | The sheet as served, with every embedded image replaced by `[image removed]`. The original file, images included, has sha256 fc6ef1c6a5576961e1780b140ffe547021f1a2b66d9ab378fb8d6855fb2ec33f. We keep it locally and cannot publish it, because of the crops. |
| `answer-key-soir1711-e.json` (sha256 dbdc4f574ff5a7a4c729216f721146d81e276ce9f737f09783bc5c7ef7aa885d) | The answer key, never loaded into the page. For each question it gives the page image, the box of the target sign in pixels, the two candidate shapes with two example boxes each, the expected shape for the controls, and the word that each shape gives. |
| `answers-soir1711-e.json` | The answers as exported by the page on 17 Nov 2026 at 22:58:50 UTC. Hashes: sha256 3cfa97b9699def09a4a2b861d0c38d5937fdb5d702e6798872d0763205d6e8ff, sha1 8d352502c9f66ece016b0a92d18f11ea5f9df613. The sha1 is the one written in our application note on 18 Nov. No hash of the answers was published before today, so the order "answers, then key revealed" also rests on our record. |
| `APPLICATION-1711.md` | Our note of 18 Nov 2026 (French), applying the answers word by word. |

The sheet has 25 questions: 21 targets and 4 controls (q06, q12, q18, q23). Each question showed a strip of the line, with the target sign boxed, and the sign enlarged. Each of the two candidate shapes was shown by one or two examples cut from sure places in the same hand. The sheet showed no value and no word. Brice Dudout answered it; he is the contributor, so he is not an independent checker.

Results:
- **Controls:** 4 of 4 as expected.
- **17 targets confirmed** (// = t and o-with-stem = l). Their words are now certain: 11 on f. 272 r, 6 on f. 272 v.
- **4 targets left open:** q05, q07, q13 and q16, on the small looped sign g8. The answers were "none / other shape" with the remarks "8 ou s", "8 ou s", "5 ?" and "s ?". Those four words stay probable.

The images the sheet used:
- for f. 272 r, view 552, with the two interlinear notes next to the first targets masked (above "oultre", L10-11, and below "frere", L19-20). For v25, the note above "tel" (L09) was masked as well.
- for f. 272 v, view 553, with its ten interlinear notes and the clear text at the foot masked.
