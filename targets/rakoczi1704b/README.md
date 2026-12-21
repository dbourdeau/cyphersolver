# `rakoczi1704b` — Catalogue `10708` (Láng `C.Rah.02`, 25 April 1704)

Partial out-of-sample reading of **II. Rákóczi Ferenc** to **Bercsényi Miklós**, Taksony, **25 April 1704** (Hadtörténelmi Levéltár, Budapest, Kuruckori gyűjtemény `E. 1704/7`), using Kálmán Thaly's published key **`T.Rak.100`**.

- **Status:** Read in part (**about 12 of 20 words**; `78 / 84` unambiguous `T.Rak.100` slots, `6` flagged slots preserved as gaps, literal `meginehet` preserved without silent emendation).
- **No copyrighted images included:** Per copyright on Láng's book plate at MEK, no plate PNG/JPG is committed here. Source images and hashes are cited below for independent verification.
- **License:** All files in `targets/rakoczi1704b/` (`README.md`, `transcription.tsv`, `trak100_table.tsv`, `replay_rakoczi1704b.py`, `permutation_control_rakoczi1704b.py`) are contributed by Vincent Johansson (`OrjanLax345`) with explicit permission to be published under this repository's **MIT License** (`LICENSE`).

## Provenance & External Sources

- **Letter scan (recto, 3 cipher lines between clear `megyek,` and `töb`):**  
  `https://mek.oszk.hu/04900/04995/html/images/20.jpg`  
  SHA-256: `2da2a249e60c2b42224ca7b886dcbbb3d8ab066ed8716582127f43b9baaeffd6`
- **Address panel (verso, no cipher):**  
  `https://mek.oszk.hu/04900/04995/html/images/21.jpg`  
  SHA-256: `411406c3fe30e843e8def6e0ca934ad69f765730ed77ab13e6063aafbc543a7f`
- **Key (`T.Rak.100`):** Kálmán Thaly, *Archivum Rákóczianum* I. oszt. 4. köt. Melléklet (Budapest, 1875), `archive.org` item `szkesigrfber01bercuoft`, leaf `n0782`  
  SHA-256: `638e8628a4c9b7e6f06e70d08e844ef9ad4489739fd5f4ce5dc90e08f440643b`
- **Permutation-control corpus:** `https://archive.org/download/szkesigrfber01bercuoft/szkesigrfber01bercuoft_djvu.txt` (`1,794,073` bytes)  
  SHA-256: `4d62e19cffa6229a9c02b92b6e9943390e7396cccaa64727ff83bbb682474bd3`
- **Corroborating reply:** Bercsényi to Rákóczi, `C.Ber.196` (28 April 1704, *AR* I/4 pp. 22–25), referencing Taksony, `alábbment` (*going downstream*), `nagy munka ... az Dunán az híd`, and `mely földet`.

## Files

- `transcription.tsv` — 84-slot glyph-by-glyph transcription (`line`, `pos`, `glyph_id`, `trak100_val`, `certain`, `note`), one sign label per slot.
- `trak100_table.tsv` — Thaly's 25-entry printed `T.Rak.100` table.
- `replay_rakoczi1704b.py` — standalone standard-library Python 3 replay script (outputs raw lines, attestation split, flagged slots, and `78/78` forward round-trip check).
- `permutation_control_rakoczi1704b.py` — standalone standard-library Python 3 permutation control (fixed seed `17040425`, `10,000` random permutations of the 17 attested signs over `71` unambiguous within-run bigrams).

## Raw Mechanical Output & Control Summary

```text
L1: espata[?]nalehezha
L2: [?]eil[o?]alkalmato[s?]sagle[o?]e[?]imunkamatelkez
L3: demazonhelisegmeginehetmelifold
```

- **Replay:**
  ```sh
  python3 replay_rakoczi1704b.py
  ```
  `78 / 84` unambiguous slots (`17 / 25` active signs: `14` occurring `>= 2x`, `3` singletons `f, p, u`), `78 / 78` round-trip re-encryption.
- **Permutation control (after downloading `szkesigrfber01bercuoft_djvu.txt`):**
  ```sh
  python3 permutation_control_rakoczi1704b.py --corpus path/to/szkesigrfber01bercuoft_djvu.txt
  ```
  Seed `17040425`, `10,000` perms, `71` unambiguous bigrams: real LL **`-202.7867`** vs. mean **`-332.5782`**, std **`31.1436`**, max **`-227.2172`** → **`z = +4.1675` (`+4.17`)**, **`0 / 10,000` beats (`p < 0.0001`)**.

## Flagged Slots (Gaps Preserved Without Silent Emendation)

- `L1.07` (`ANOM_L107`): anomalous cursive glyph (neither `ς` nor `//`, nor clear `k` in `megyek,`).
- `L2.01` (`DOT5_AMB`): 5-dot cluster (3 low, 2 high, no bar).
- `L2.05` (`DOT3_O`, flagged): low dash + high dot + low open circle (`o`/`v`/`s`?).
- `L2.15` (`DOT2_S`, flagged): middle slanted dot pair crossed by L1 descender loop (`AR I/4` has `alkalmatossag*` `42x` vs `alkalmatosag*` `0x`).
- `L2.21` (`DOT3_O`, flagged): 3 open circles in triangle (ambiguous vs. open-circle diamond `v`).
- `L2.23` (`SQ_D_OR_N`): curved bowl + flat top bar meeting `π` (`i`).
- `L3.15–L3.23` (`meginehet`, literal): unambiguous glyphs; no silent emendation applied.

*(AI-assisted contribution by Vincent Johansson, `OrjanLax345`.)*
