# work/: the frozen readings, the plan, the scripts and the checks (25-26 Dec 2026)

Copied unchanged from the working folder in which the list was read, in the same layout, so the scripts' relative paths
still work. No image or crop is included: the readers worked from the National Archives catalogue's native TIFFs of M254
reel 6, frames 1052 and 1054 (https://catalog.archives.gov/id/673214034). The crops named in the checkers' reports are not
included; the region boxes in `blind/regions.tsv` and `blind/crop.py` rebuild them from the frames.

## blind/: what the image shows (no decoding)
- `BRIEF.md` (the two blind transcribers' brief: no key, no language, no word-making), `BRIEF_ADJ.md` (adjudicator),
  `BRIEF_P2.md` and `P2_lines.tsv` (second image pass, T4 and T5), `BRIEF_CL.md` (shape judge), `regions.tsv`, `crop.py`.
- `frozen/T1_*`, `frozen/T2_*`: the two blind transcriptions and their sign tables; `frozen/ADJ_classes.md`,
  `frozen/ADJ_settled.tsv`: the adjudicator's class rules and settled lines; `frozen/T3_*`: third blind reading of the
  unread lines; `frozen/merged.tsv`: settled reading after the T3 merge (`decode/merge3.py`); `frozen/T4_transcription.tsv`,
  `frozen/T5_transcription.tsv`, `frozen/CL_classes2.md`: second image pass and shape judgement; `frozen/merged2.tsv`: the
  counted transcription (`decode/merge5.py`), which is `../transcription.txt` without the ten non-entry rows;
  `frozen/image_allowed.tsv`: every reading any blind reader allowed for each unread entry, frozen before the context test.
- Hashes: every `*.sha256` file names its files relative to its own folder, so `tools/frozen_attributes.py --verify` checks
  them. As first written, most named them relative to another folder (`work/`, `work/blind/` or `work/decode/`) and the tool
  passed over them; the paths were changed on 26 Dec 2026 after Brice Dudout's review. No hash was changed. A date line in
  `ADJ`, `T1` and `T2` is the UTC time of the freeze.

## decode/: the plan, the solve and the counts
- `PLAN.md` with `PLAN.sha256` (three hashes: the plan, then the plan with each addendum, each written before the step it
  governs). The last is the committed file. The first two are the same file cut before the blank line above Addendum 1 and
  above Addendum 2; they are listed in `tools/hash_exceptions.json`.
- `PLANTS.md`, `plant*`: the planted lists and what the solvers recovered (the first, naive climb failed and was replaced).
- `openfast.py`: the cipher-alone solver (run 1: `run1.log`, `run1_cipheralone.json`, from `nofix.json`, a key with
  every sign open). `solve.py`: decoder, climb (run 2: `run2.log`, `run2_start.json`, `run2_key.json`), shuffle control
  and plant builder. `run3_key.json`: run 2 plus the two two-valued signs; `run6_key.json` = run 3 plus the overlined n
  (the counted key, the source of `../key.tsv`). `sens_r_is_t.json`: the sensitivity key with `{r}` = t (not counted).
- `variants.py`: the count (`run3_tiers.txt`, `run5_tiers.txt`, `run6_tiers.txt`; tier T1 is the strict count, its tier T2
  "variant spelling" was withdrawn after the cold check). `merge3.py`, `merge5.py` with `merge_log.tsv`, `merge5_log.tsv`:
  the merges by the fixed rules. `compare.py`, `compare.tsv`, `confusions.py`: T1 against T2.
- `context.py`, `context_test.tsv`: the context test (second figure).
- `COLDCHECK.md` (two independent checks of the count) and `CONTEXTCHECK.md` (independent check of the context test).

## Rerunning
The word list is `data/allwords.txt` of github.com/JorgeDuenasLerin/diccionario-espanol-txt (93,937 lines, 1,002,776
bytes, sha256 36c3ad154954b5fcd8e8bff9d29babd0d7cab29adf5bea17438da266edc45ee0), not committed. `solve.py` looks for it
at a path in the original working folder; `count.py` points it at your copy:

    python3 -I count.py allwords.txt           # the count: 148 of 211 exact (output identical to decode/run6_tiers.txt)
    python3 -I count.py allwords.txt shuffle   # 200 permuted keys: max 9, median 2 (it counts 212 rows, the pointer row too)

`openfast.py` and `context.py` read the word list through `solve.py` in the same way (set `solve.LEX` before running them).
