# Le Figaro Personal Notice "P.", 1 July 1899 (Catalogue #7225)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#7225` (*Le Figaro P. cipher notice, 1899-07-01*, D=3 S=2)  

Status: no write-up (decoded, not read; read from existing decipherment by Didier Müller, marked `(dm)` on his *Le Figaro* index). Measured: **4 of 13 words (`30.8%`) exact** in mechanical replay (below the 60% threshold for `read in part`, hence `decoded, not read`; `9` marked telegraphic abbreviations / editorial expansions; **`0` silent, `0` dropped, `0.0%` unmarked**; **`31 / 38 = 81.6%` units exact**).

**Result:** Mechanical Caesar `-5` (`plain = (cipher - 5) mod 26`) verification and transcription package for Catalogue **`#7225`** (*Le Figaro*, *Correspondances personnelles*, Saturday 1 July 1899, notice signed `P.`), which has a prior online reading by **Didier Müller (`(dm)`)** on `https://www.apprendre-en-ligne.net/crypto/Figaro/index.php` (`first_break: false`, `method: "read from existing decipherment"`). An independent 26-shift sweep against frozen external `lang/cache/fr-modern.o4.ns.npy` selects shift `-5` as **rank `#1 / 26`** by **`+1.8023` log-prob/4-gram** (`+2.3237` excluding the three `ii` separators), matching correspondent `P.`'s later sibling notice **`#7227`** (14 October 1899, `targets/figaro1899oct14`). Zero-leakage 5,000-trial French 4-gram controls (`fr-modern.o4.ns.npy`):
- **Full 38 verbatim letters (`obs = -4.722097`):** Ctrl 1a shuffled CT fixed shift `-5` **`z = +3.190` (`3/5,000`, `p <= 0.0008`)**; Ctrl 1b random 26-letter mono keys **`z = +3.898` (`0/5,000`, `p <= 0.0002`)**; Ctrl 1c look-elsewhere max of 26 shifts on shuffled CTs **`z = +3.308` (`6/5,000`, `p <= 0.0014`)**.
- **Excluding the three `ii` separators (`32` letters, `obs = -3.844878`):** Ctrl 1a **`z = +3.472` (`1/5,000`, `p <= 0.0004`)**; Ctrl 1b **`z = +4.351` (`0/5,000`, `p <= 0.0002`)**; Ctrl 1c **`z = +4.222` (`0/5,000`, `p <= 0.0002`)**.

[Sources](sources.tsv) · [Transcription](transcription.txt) · [Key](key.tsv) · [Mechanical Decryption](decryption.txt) · [Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Replay JSON](replay.json) · [Replay TSV](replay.tsv) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Source, Visual Transcription & Prior-Art Disclosure

- **Source Facsimile:** Didier Müller's BnF Gallica facsimile crop (`https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18990701-P.jpg`, SHA-256 `222515d6f1ccc325ad3dc29fdbdc27d81444fd29dcb91dc6cfc6c5002b16e258`; not redistributed in this package).
- **Direct Visual Transcription (verified on 3× upscaled crop):**
  > `Ywnsviiyjxiivwjxyiif Gwzcxjw nyzyatnwyjr. P.`
  - `38` enciphered lowercase/title-case Latin letters (`15` distinct types) in three printed space-separated runs (`20 + 7 + 11` letters), followed by period and clear signature `P.`.
- **Prior Art (`first_break: false`):**
  - **Didier Müller's prior reading `(dm)`:** During PR review (`#4536`), maintainer `@dbourdeau` pointed out that Didier Müller's *Le Figaro* search index (`https://www.apprendre-en-ligne.net/crypto/Figaro/index.php`, date 1 July 1899; also preserved in Aurèle Reinhard's archive of Müller's pages) already gives a reading marked `(dm)`:
    > `Tr[ès] inq[uiet] dd t[u] es dd q[ui] rest[e] dd à Brux[elles]. Ser[ai] ?itu? t[e] voir. T[']em[brasse]. P.`
  - Although Daniel Navarro Leiva's `Dani-Navarr0/Ciphers` listed `#7225` under `Le Figaro Unsolved/Samedi 1.7.1899 - 18990701-P.md` and our Caesar `-5` sweep was run independently, Müller's index establishes prior publication (`conditions.prior_solution.exists: "online"`, `first_break: false`, `method: "read from existing decipherment"`, crediting `didier-muller` with role `"key or decipherment used"`).
  - **Shared Sibling Key with `#7227` (`targets/figaro1899oct14`):** The exact same Caesar shift `-5` and clear signature `P.` appear three and a half months later in *Le Figaro* notice **`#7227`** (14 October 1899, `targets/figaro1899oct14`, packaged by `agp1p7` with prior readings credited to `aureleindicia` and `daniel-navarro-leiva`).

---

## 2. Mechanical Decryption & Comparison of Readings (Müller vs. Alternative)

Applying `plain = (cipher - 5) mod 26` (`key.tsv`) to the `38` verbatim ciphertext letters yields:

- **Unedited mechanical output (`decryption.txt`):**
  > `Trinqddtesddqrestdda Bruxser itutvoirtem. P.`
- **Segmented mechanical output:**
  > `Trinq [dd] tes [dd] qrest [dd] a Brux ser i tu t voir t em. P.`

### Side-by-Side Readings

| Reading | French Text | Handling of `tes` / `qrest` / `itut` |
|---|---|---|
| **Didier Müller `(dm)` (preferred on `qrest`)** | `Tr[ès] inq[uiet] dd t[u] es dd q[ui] rest[e] dd à Brux[elles]. Ser[ai] ?itu? t[e] voir. T[']em[brasse]. P.` | `t[u] es`, `q[ui] rest[e]` (zero letter emendation), `?itu?` left open |
| **Alternative (this package)** | `Tr[ès] inq[uiet] — tes [lettres] [p.] rest[ante] à Brux[elles], ser[a]i t[o]u[t] [à?] t[e] voir, t'em[brasse]. P.` | `tes [lettres]`, `[p.] rest[ante]` (assumes `v`→`u` printer's slip), `ser[a]i t[o]u[t]` |

### Comparison & Preference
1. **`q[ui] rest[e]` (Müller) vs. `[p.] rest[ante]` (alternative):** We keep both readings side by side and **prefer Müller's `q[ui] rest[e]`** (*"qui reste [à Bruxelles]"* — "who stays in Brussels") on parsimony: `qrest` matches the printed ciphertext `vwjxy` with **no emendation to the letters**, whereas `[p.] rest[ante]` (*poste restante*) requires assuming a single-letter compositor `u`/`v` slip (`v` printed for `u = p + 5`). Likewise, Müller's `t[u] es` (*"tu es"*) accounts for `tes` without supplying an extra noun (`[lettres]`). The `[p.] rest[ante]` hypothesis is retained alongside only as an alternative postal interpretation of `rest ... à Brux[elles]`.
2. **Doubled separator `ii` (`→ dd`, ×3):** The bigram `ii` occurs three times in the notice and **exclusively** between the four glued tokens of the first printed run (`Ywnsv ii yjx ii vwjxy ii f` → `Trinq [dd] tes [dd] qrest [dd] a`), never appearing anywhere in the spaced second and third runs (`Gwzcxjw nyzyatnwyjr`). It acts as an explicit doubled null / word separator within the unspaced opening clause.
3. **Telegraphic compression in `nyzyatnwyjr` (`→ itutvoirtem`):** Müller conservatively leaves `?itu?` open (`Ser[ai] ?itu? t[e] voir`); our tentative alignment splits `ser` + `i` (`ser[a]i`) + `tu` (`t[o]u[t]` or `t'ai`/`tu`) + `t` (`t[e]`) + `voir` (exact) + `t'` + `em[brasse]`. Given the extreme brevity, `itu` remains genuinely uncertain and supports classifying the notice as `decoded, not read`.

---

## 3. Zero-Leakage External Statistical Controls

Evaluated strictly on the verbatim `transcription.txt` against frozen external `lang/cache/fr-modern.o4.ns.npy` (`control.py`, `5,000` trials per control):

| Test / Text Subset | Observed (`fr4/4g`) | Rank / 26 | Gap vs #2 | Null Mean | Null SD | Exceedances | `z`-score | `p` upper bound |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Full 38 letters — Ctrl 1a (shuffled CT, shift `-5`)** | `-4.7221` | **`#1 / 26`** | `+1.8023` | `-6.5309` | `0.5671` | `3 / 5,000` | **`+3.190`** | `0.0008` |
| **Full 38 letters — Ctrl 1b (random 26-letter mono keys)** | `-4.7221` | **`#1 / 26`** | `+1.8023` | `-8.1499` | `0.8794` | **`0 / 5,000`** | **`+3.898`** | `0.0002` |
| **Full 38 letters — Ctrl 1c (shuffled CT, max of 26 shifts)** | `-4.7221` | **`#1 / 26`** | `+1.8023` | `-6.1421` | `0.4293` | `6 / 5,000` | **`+3.308`** | `0.0014` |
| **Excl. `ii` (32 letters) — Ctrl 1a (shuffled CT, shift `-5`)** | `-3.8449` | **`#1 / 26`** | `+2.3237` | `-6.2423` | `0.6906` | `1 / 5,000` | **`+3.472`** | `0.0004` |
| **Excl. `ii` (32 letters) — Ctrl 1b (random mono keys)** | `-3.8449` | **`#1 / 26`** | `+2.3237` | `-8.1151` | `0.9814` | **`0 / 5,000`** | **`+4.351`** | `0.0002` |
| **Excl. `ii` (32 letters) — Ctrl 1c (shuffled CT, max 26 shifts)** | `-3.8449` | **`#1 / 26`** | `+2.3237` | `-6.0526` | `0.5228` | **`0 / 5,000`** | **`+4.222`** | `0.0002` |

---

## Transcription doubts

- All 38 printed letters on `18990701-P.jpg` were visually verified at 3× zoom; print quality is crisp, and `v` in `vwjxy` (`→ qrest`) is preserved verbatim (fitting Müller's `q[ui] rest[e]` without emendation).

## Remaining gaps

- Only 4 of 13 words (`30.8%`, below the 60% threshold for `read in part`) are exact without editorial expansion (`a`, `voir`, `t`, plus `tes` in the alternative reading), so the text state is `decoded, not read`. Nine abbreviated telegraphic words (including `?itu?`) and the three `ii` (`→ dd`) separators remain heavily compressed (`0` silent, `0` dropped, `0.0%` unmarked in `replay.json`). Blocker: `open-codes` (telegraphic French abbreviations inherent to short *Le Figaro* personal notices).

## Escalation

- [x] siblings: exact key identity (`Caesar -5`, signature `P.`) confirmed with sibling notice `#7227` (`targets/figaro1899oct14`, 14 October 1899).
- [x] prior art: Didier Müller's *Le Figaro* index (`index.php`, 1 July 1899, marked `(dm)`) and Aurèle Reinhard's archive of Müller's pages give a prior reading (`first_break: false`, `read from existing decipherment`).
- [x] controls & replay: `python replay.py` exits `0`, `docs/_replay.py --check` reproduces with `0.0%` unmarked, and 5,000-trial `fr-modern.o4.ns.npy` controls pass (`0/5,000` random mono keys, `z = +3.898` full / `+4.351` excl. `ii`).

## 4. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
python control.py /path/to/cyphersolver_repo
```
Verifies the 26-letter Caesar `-5` key table, byte-for-byte `decryption.txt` match, external `fr-modern.o4.ns.npy` score (`-4.722097`, rank `#1/26`), and 5,000-trial null controls, exiting with status `0`.
