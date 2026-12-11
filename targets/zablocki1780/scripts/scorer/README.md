# Zabłocki scorer A v1.0 3Dec2026

Scorer for the key v6 held-out test (FREEZE_v6.txt rules A1-A13, plus the A14 additions asked by the main chat).
Written 3 Dec 2026 by an AI agent working only in this folder. Not checked by a person. Python 3.13, numpy; run everything with `python3 -I`.

Read-only inputs used: `<workdir>/zablocki1780/` FREEZE_v6.txt, key/key_v6.tsv, key/key_v6_report.txt, transcription/align_v6_pairs.txt, transcription/align_A_v5.txt, transcription/clear_373_No200_v6.txt, transcription/clear_373_No201_p1_v6.txt, HELDOUT_v6.md; `<workdir>/advice_3Dec/ADVICE.md`. Nothing else in zablocki1780 was opened (scripts/build_v6.py and subscripts_v2.tsv included). No held-out or barred page was opened.

## Files

| File | What it does |
|---|---|
| `scorer_A.py` | Scorer A for one despatch: ledger, all A5 x A6 lines, R, K, controls |
| `zcommon.py` | Shared parsing and the A3 normaliser |
| `pool_A.py` | A5 pooled counts over several despatches (R and K are never pooled) |
| `build_key_loo.py` | Re-implementation of the key v6 build rule, for the leave-one-out dry run |
| `loo_dry_run.py` | Dry run on training data only (Nos 200 and 201 p1) |
| `alpha_audit.py` | Alphabetical audit of a key: out-of-bracket S/P values and 3/5 twins |
| `test_dp.py` | Brute-force check of the A4 dynamic programme (300 random cases) |
| `dry_run/` | Dry-run keys, cipher files, ledgers, figures, controls, reports |
| `audit/` | Alphabetical audit of key_v6.tsv |
| `tests/` | Path test (A10 wavy and A12 glimpse code paths, on training data), test logs |

## How to run on a held-out despatch

```
cd <workdir>/zablocki_scorer
python3 -I scorer_A.py --key <workdir>/zablocki1780/key/key_v6.tsv \
  --cipher <cipher transcription of No 205> --clear <clear copy of No 205> \
  --name No205 --out <output folder> --glimpse '[s338]:2'
```

- Cipher file: one despatch, lines `label | group group ...` (or bare groups). Group as written: `2770a` (letter under), `~2264` (straight underline), `2853?` (doubt, counts as no value per A13), `≈1234` or `1234{w}` (wavy underline, A10). The align format `code=value/conf` is accepted; the values are ignored.
- Clear copy: same layout as clear_373_No200_v6.txt. Lines starting `[` are page markers; `[...]` spans inside a line are dropped.
- `--glimpse '<page marker prefix>:2'` gives the A12 lines (first two written lines of that page removed). Use the marker the clear-copy transcriber writes for 372 s695 (No 119), 373 s214 and s215 (No 176), 373 s338 (No 205).
- Controls run by default: A7 (100 key shuffles, seed 20261203) and A14a (5,000 key shuffles within status and 5,000 ciphertext shuffles, at seeds 20261112 and 7). About 1.5 minutes per despatch. `--no-controls` skips them.
- Pooled A5 figures: `python3 -I pool_A.py out/No119_figures.json out/No176_figures.json out/No205_figures.json`.

Outputs per despatch: `<name>_report.txt` (R with the 65% line, K verdict, every line), `<name>_ledger.tsv` (one row per group; outcome S = hit, E = valued but not matched, N = no S/P value; S+P and S+P+T alignments with matched spans), `<name>_figures.json`, `<name>_controls.json`.

## Named outputs

- **R**: A5(c) hit rate, S+P only, strict (preamble and closing kept), short values in, whole clear copy, exact lookup. Per despatch, never pooled. 65% line marked MET / NOT MET. The A12-netted R is printed beside it when `--glimpse` is given.
- **K**: rule A7 as frozen: S+P precision with short values left out at least 0.80 and above the maximum of the 100 shuffles at seed 20261203. The A14a shuffle maxima and ranks are reported beside it.
- **Class I**: if the key has rows with status `I`, an S+P+I line is reported on its own. Never in R. Key v6 has no I rows, so no line is produced.

## Choices the rules leave open (made before any held-out page is scored)

1. A4 tie-break: among chains with the most matched characters, the one with the most hit groups. The ledger chain comes from backtracking, matching where the optimum allows and taking the occurrence that ends latest.
2. A6 "without short values": groups whose value (in the class in use) normalises to one or two letters are left out of numerator and denominators and not aligned.
3. A11: the cut is at the earliest 3381 followed by fewer than 12 scored groups (No 200: cuts the 8 groups after "toujours.").
4. A9 second line: groups before that line's own first hit, at most 8, are left out.
5. A12: the groups that fall out are those between the last hit before and the first hit after the removed span, in the same line's alignment on the whole clear copy. The rest are then aligned on the stream with the lines blanked. (A first version used the alignment on the blanked stream; it let short values slide into the gap and cut precision by about 5 points. Changed on training data only.)
6. Shuffles: values permuted among all key codes of the same status, in key-file order, with `random.Random(seed)`. Ciphertext shuffles permute the scored groups. Rank = 1 + shuffles scoring at least the real figure.
7. A3: `ł` becomes `l`; quotation marks and `/: :/` brackets are punctuation and drop out.

## Key build re-implementation (dry run only)

`build_v6.py` was not opened. `build_key_loo.py` re-derives the rule from key_v6_report.txt and the key's evidence column: tokens S/P/T with a value (not N, X, `?` or unsure); `[sub]` tokens only when nothing else; agreement on lower-case, accent-free, hyphen-free value; score S 3, P 2, T 1, plus 1 per 1791-pair token; ties to the first seen; status S if 2+ tokens with one S, P if 2+ without S, T if one. `python3 -I build_key_loo.py --verify` rebuilds key_v6.tsv from all sources with **0 differences in value or status over 726 codes**.
