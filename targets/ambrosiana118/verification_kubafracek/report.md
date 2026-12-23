# Independent blind verification — `ambrosiana118` (f. 154r)

Date: 22 December 2026
Verifier: Jakub Frąckiewicz (`kubafracek`)
Model disclosure: **AI-assisted verification** using `Gemini Helium High` (orchestrated by `Gemini Neon`). **No human palaeographer** has checked these images or transcriptions.
Blind-order caveat: the blind order rests on our own record, because the SHA-256 digest of the frozen blind file is first published together with the comparison result in this PR.

## Source & archive credit

- Repository / archive: **Veneranda Biblioteca Ambrosiana**, Milan, MS **A 118 inf.**, unit 1, n. 6, **f. 154r** (guard-leaf insert; OPAC `ambro:catalog:25605`).
- IIIF manifest: `https://digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/14/a1/a6/0b02da828014a1a6.json`
- Canvas: `https://digitallibrary.unicatt.it/canvas/c0902da82801528d7` (`319_A118inf._c.154r`, native size `1513 × 2000 px`).
- Image service: `https://digitallibrary.unicatt.it/iiif/3/veneranda&SEPdata&SEPpublic&SEPcontents&SEP0b&SEP02&SEPda&SEP82&SEP80&SEP14&SEPa1&SEPa6&SEP319_A118inf._c.154r.jp2`
- Lossless inspection crop (outside git): `/250,60,650,550/max/0/default.tif` (heading and 16-line Latin poem), examined alongside zoomed 4×/6×/8×/10×/12× nearest-neighbour crops of the ciphered heading word and exemplar letters from the same folio.
- No scan images are committed to the repository.

## Phase 1 — Frozen blind transcription

Before checking out or reading any file in `targets/ambrosiana118/`, the heading of the Latin poem on `f. 154r` was transcribed strictly from the IIIF image:

- Diplomatic heading: `Carmiā edita p̲ a?ɔ?fnpflt?fp.`
- Expanded plain Latin: `Carmina edita per <cipher>.`
- Ciphered token alone: `a?ɔ?fnpflt?fp.`
- Frozen file: `targets/ambrosiana118/verification_kubafracek/blind_transcription_f154r.txt`
- Line endings / size: Unix LF (`\n`), 2932 bytes, 30 LFs, 0 CRs
- LF SHA-256: `1a4011243ef12f277519a5cda3f5cf395dd8720b809f448747d4c9bcf6750fe2`

The file was never modified after hashing.

## Phase 2 — Automated comparison & cipher replay

Run from the repository root:

```sh
python targets/ambrosiana118/verification_kubafracek/compare_blind_kubafracek.py
```

Verified script outputs:

- **Blind file SHA-256 check:** PASS (`1a4011243ef12f277519a5cda3f5cf395dd8720b809f448747d4c9bcf6750fe2`, LF, 2932 bytes).
- **Glyph match (9-slot alignment with blind `a?ɔ?` grouped against repo `m`):** **7 / 9 (77.8%)** exact match across all repo positions; **7 / 7 (100.0%)** exact match across all unambiguous blind slots (no `?`).
- **Literal ungrouped comparison (10 blind core slots vs 9 repo letters):** 7 shared unambiguous letters (`f, n, p, f, l, f, p`), plus final punctus `.` preserved in the blind transcript and stripped in `heading_cipher.txt`.
- **Both discrepancies were flagged `?` blindly before comparison** (positions 1 and 7 — the exact same two positions already flagged in `NOTES.md`).
- **Cipher replay (vowel shift `a>b, e>f, i>k, o>p, u>x`, reversed):**
  - `perleonem[::-1].translate(str.maketrans("aeiou","bfkpx")) == "mfnpflrfp"` -> **True**
  - `perleonem[::-1].translate(str.maketrans("aeiou","bflpx")) == "mfnpflrfp"` -> **True**
  - All 6 distinct cipher letters (`m, f, n, p, l, r`) are covered by `key.tsv` (with `p` serving as both shifted `o` and retained `p`).
  - Reversed decode preimages under `i>k`:
    - `mfnpflrfp` (repo): 32 preimages, contains **`perleonem`**.
    - `aɔfnpfltfp` (raw stripped blind): 32 preimages, does **not** contain `perleonem`.
    - `mfnpfltfp` (if g1=`m`, g7=`t`): 32 preimages, does **not** contain `perleonem`.
    - `mfnpflxfp` (if g1=`m`, g7=`x`): 64 preimages, does **not** contain `perleonem` (gives `peuleonem` as noted in `NOTES.md`).

### Complete glyph-by-glyph comparison & raw-ink adjudication

| Pos (written) | Pos (rev.) | Blind reading | Doubt | Repo (`heading_cipher.txt`) | Key role (`key.tsv`) | Raw-ink adjudication (6×/8×/12× lossless TIFF) |
|---:|---:|---|:---:|:---:|:---:|---|
| 1 | 9 | `a?ɔ?` (noted `m?`/`q`/`d`) | yes | `m` | `m -> m` (final `-m`) | **Genuinely ambiguous.** Left part is a closed, left-pointed oval bowl resting on the baseline (unlike this scribe's three-minim `m` in *Carmina*, *formidine*, *male*, *armari*, *fames*). However, the right stroke sweeps horizontally right and curves down-and-left well below the baseline — closely matching **both** the scribe's `con-` mark (`ɔ`, L11/L16) **and** the sweeping descending final stroke of his **final `-m` in *talem* (L16)** and to a lesser degree *regem* (L6). A looped/closed final `-m` ligature is therefore palaeographically plausible (and agrees with OPAC `m`), but cannot be confirmed as ordinary `m` from the ink alone. |
| 2 | 8 | `f` | no | `f` | `f -> e` | **Confirmed.** Unambiguous tall hooked `f`, crossbar at x-height. |
| 3 | 7 | `n` | no | `n` | `n -> n` | **Confirmed.** Unambiguous two-minim `n` stopping at baseline. |
| 4 | 6 | `p` | no | `p` | `p -> o` | **Confirmed.** Unambiguous `p`, no abbreviation stroke. |
| 5 | 5 | `f` | no | `f` | `f -> e` | **Confirmed.** Unambiguous `f`, crossbar touches bowl of preceding `p`. |
| 6 | 4 | `l` | no | `l` | `l -> l` | **Confirmed.** Unambiguous tall looped `l`. |
| 7 | 3 | `t?` (noted `r`/`c`/`x`) | yes | `r` | `r -> r` | **Adjudicated in favour of repo `r` (provisional).** Blindly read `t?` because of the flat top bar extending left and right of the stem. Side-by-side 6×/8× comparison against the same hand's `r` in *credit* (L1) and *formidine* (L3) shows the identical left-protruding headbar/serif, vertical stem, flat shoulder, and curved foot turning right. By contrast, `t` in *credit* (L1) has its stem rising above the crossbar, and `x` in *felix* (L2) has a clear lower-left descending diagonal absent here. `t` and `x` remain minority alternatives at `1513 × 2000 px`. |
| 8 | 2 | `f` | no | `f` | `f -> e` | **Confirmed.** Unambiguous `f`, matching positions 2 and 5. |
| 9 | 1 | `p` | no | `p` | `p -> p` | **Confirmed.** Unambiguous `p`, no abbreviation stroke. |
| (punct.) | — | `.` | no | *(omitted)* | punctuation | Crisp dark punctus at mid-x-height immediately after final `p`. |

### Additional observation: top-right corner group

Inspection of the top-right corner above folio number `154` (canvas 319, JPEG crop `x=1060..1480, y=50..260`) shows three dark, crisp — not faded — letter/abbreviation groups rather than faint barely-visible ink (superficially resembling something like `nd` / `n8` / `rd`, `D`, and `Fr` / `7r` / `7x`). It was not transcribed blindly or analysed here and remains outside the scope of this heading verification; the existing gap note in `NOTES.md` and `profile.json` is left untouched.

## Transcription doubts

- **First glyph (position 1 as written, final `-m` reversed):** read blindly as `a?ɔ?` (two-part ligature/pair) and reconciled only conditionally with repo/OPAC `m`. Its sweeping right descending tail matches this scribe's final `-m` in *talem* (L16) and *regem* (L6), but its closed left-pointed bowl remains unlike every ordinary lowercase `m` on `f. 154r`. Because `perleonem` depends critically on this glyph being `-m`, it remains a genuine palaeographic doubt.
- **Seventh glyph (position 7 as written, `r` in *per* reversed):** read blindly as `t?` with `r/c/x` noted; side-by-side comparison with *credit* (L1) and *formidine* (L3) favours `r`, though `t` and `x` cannot be ruled out with 100% certainty from the `1513 × 2000 px` scan alone.
- **No external attestation:** as already stated in `NOTES.md`, no second manuscript witness or outside attribution confirms Perleone as author of *Altisono similis*.

## Verdict

- **Cipher mechanics & repo consistency:** **confirmed** (`perleonem` <-> `mfnpflrfp` replays exactly under the stated vowel shift + reversal).
- **Transcription:** **7/7 unambiguous blind slots match repo exactly (`f, n, p, f, l, f, p`)**; the two disputed positions are the exact two already flagged in `NOTES.md`. Position 7 adjudicates **in favour of `r`** on hand comparison with *credit*/*formidine*; position 1 remains **palaeographically distinctive/ambiguous** though its descending right tail has an unremarked parallel in *talem* (L16) final `-m`.
- Existing transcriptions, keys, readings, translations, scores, and `reading_review` were **not modified**.
