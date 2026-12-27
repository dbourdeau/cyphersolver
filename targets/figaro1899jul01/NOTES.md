# Le Figaro Personal Notice "P.", 1 July 1899 (Catalogue #7225)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#7225` (*Le Figaro P. cipher notice, 1899-07-01*, D=3 S=2)  

Status: no write-up. Read in part (`first_break: true`): **4 of 13 words (`30.8%`) exact** in mechanical replay (`9` marked telegraphic abbreviations / single-letter slip; **`0` silent, `0` dropped, `0.0%` unmarked**; **`31 / 38 = 81.6%` units exact**).

**Result:** First decipherment (`first_break: true`) of Catalogue **`#7225`** (*Le Figaro*, *Correspondances personnelles*, Saturday 1 July 1899, notice signed `P.`). Exhaustive 26-shift ciphertext-only sweep against frozen external `lang/cache/fr-modern.o4.ns.npy` selects **Caesar shift `-5`** (`plain = (cipher - 5) mod 26`) as **rank `#1 / 26`** by a **`+1.8023` log-prob/4-gram margin** (`+2.3237` excluding the three `ii` separators), independently confirmed by exact key identity with correspondent `P.`'s later sibling notice **`#7227`** (14 October 1899, `targets/figaro1899oct14`). Zero-leakage 5,000-trial French 4-gram controls (`fr-modern.o4.ns.npy`):
- **Full 38 verbatim letters (`obs = -4.722097`):** Ctrl 1a shuffled CT fixed shift `-5` **`z = +3.190` (`3/5,000`, `p <= 0.0008`)**; Ctrl 1b random 26-letter mono keys **`z = +3.898` (`0/5,000`, `p <= 0.0002`)**; Ctrl 1c look-elsewhere max of 26 shifts on shuffled CTs **`z = +3.308` (`6/5,000`, `p <= 0.0014`)**.
- **Excluding the three `ii` separators (`32` letters, `obs = -3.844878`):** Ctrl 1a **`z = +3.472` (`1/5,000`, `p <= 0.0004`)**; Ctrl 1b **`z = +4.351` (`0/5,000`, `p <= 0.0002`)**; Ctrl 1c **`z = +4.222` (`0/5,000`, `p <= 0.0002`)**.

[Sources](sources.tsv) · [Transcription](transcription.txt) · [Key](key.tsv) · [Mechanical Decryption](decryption.txt) · [Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Replay JSON](replay.json) · [Replay TSV](replay.tsv) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Source, Visual Transcription & Honest Prior-Art Disclosure

- **Source Facsimile:** Didier Müller's BnF Gallica facsimile crop (`https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18990701-P.jpg`, SHA-256 `222515d6f1ccc325ad3dc29fdbdc27d81444fd29dcb91dc6cfc6c5002b16e258`; not redistributed in this package).
- **Direct Visual Transcription (verified on 3× upscaled crop):**
  > `Ywnsviiyjxiivwjxyiif Gwzcxjw nyzyatnwyjr. P.`
  - `38` enciphered lowercase/title-case Latin letters (`15` distinct types) in three printed space-separated runs (`20 + 7 + 11` letters), followed by period and clear signature `P.`.
- **Honest Prior-Art & Sibling-Key Disclosure:**
  - **`#7225` itself is previously unread everywhere (`first_break: true`):** Verified absent from `targets/`, `results.json`, all 124 live open GitHub issues/PRs (27 December 2026), and Aurèle Reinhard's `aureleindicia/figaro-cryptogrammes` catalogue; listed as unresolved on Didier Müller's *Le Figaro* index (`index.php`) and explicitly placed under **`Le Figaro Unsolved/Samedi 1.7.1899 - 18990701-P.md`** in Daniel Navarro Leiva's `Dani-Navarr0/Ciphers` repository.
  - **Shared Sibling Key with `#7227` (`targets/figaro1899oct14`):** The exact same Caesar shift `-5` and clear signature `P.` were used three and a half months later in *Le Figaro* notice **`#7227`** (14 October 1899, `targets/figaro1899oct14`, packaged by Feng-Yi (Hamilton) Wang `agp1p7` with prior readings credited to `aureleindicia` and `daniel-navarro-leiva`). Both independent ciphertext-only ranking (`#1/26` on `fr-modern.o4.ns.npy`) and exact sibling-key identity confirm Caesar `-5`.

---

## 2. Mechanical Decryption, `ii` → `dd` Separators & `vwjxy` → `qrest` Slip

Applying `plain = (cipher - 5) mod 26` (`key.tsv`) to the `38` verbatim ciphertext letters yields:

- **Unedited mechanical output (`decryption.txt`):**
  > `Trinqddtesddqrestdda Bruxser itutvoirtem. P.`
- **Segmented mechanical output:**
  > `Trinq [dd] tes [dd] qrest [dd] a Brux ser i tu t voir t em. P.`
- **Tentative telegraphic French reading (`reading.md`):**
  > `Tr[ès] inq[uiet] — tes [lettres] [p.] rest[ante] à Brux[elles], ser[a]i t[o]u[t] [à?] t[e] voir, t'em[brasse]. P.`

### Transparent Anomaly Notes
1. **Doubled separator `ii` (`→ dd`, ×3):** The bigram `ii` occurs three times in the notice and **exclusively** between the four glued tokens of the first printed run (`Ywnsv ii yjx ii vwjxy ii f` → `Trinq [dd] tes [dd] qrest [dd] a`), never appearing anywhere in the spaced second and third runs (`Gwzcxjw nyzyatnwyjr`). It acts as an explicit doubled null / word separator within the unspaced opening clause.
2. **Single-letter compositor slip `vwjxy` (`→ qrest` for `p. rest.`):** The opening letter `v` (`q + 5`) of `vwjxy` (`qrest`) is almost certainly a typesetter `u`/`v` misread for `u` (`p + 5`), encoding standard French telegraphic **`p. rest.`** (*poste restante*, "general delivery", immediately followed by `à Brux[elles]"). The ciphertext is kept 100% verbatim as `v` (`qrest`) in `transcription.txt` and `decryption.txt`, and marked `[p]` in `reading.md`.
3. **Telegraphic compression in `nyzyatnwyjr` (`→ itutvoirtem`):** Consistent with correspondent `P.`'s heavily abbreviated telegraphic style in `#7227` (*`s aim env suit ce tai den av nouv sant m bais`*), `Bruxser itutvoirtem` runs together `Brux[elles]` + `ser[a]i` (`seri`) + `t[o]u[t]` (`tu`) + `t[e]` (`t`) + `voir` (exact) + `t'` (`t`, exact) + `em[brasse]` (`em`). As in `#7227`, the exact expansion of `tu` (`t[o]u[t]` vs. `tu` / `t'ai`) remains slightly tentative due to telegraphic brevity.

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

- All 38 printed letters on `18990701-P.jpg` were visually verified at 3× zoom; print quality is crisp. The single `v` in `vwjxy` (`qrest` for *p. rest.*) is clearly printed as `v` on the facsimile (likely a compositor `u`/`v` slip from manuscript copy) and is preserved verbatim as `v`.

## Remaining gaps

- 9 of 13 words in `reading.md` carry bracketed telegraphic abbreviations (plus one `v`→`u` compositor slip in `[p]`), and the three `ii` (`→ dd`) separators are marked across bracketed boundaries (`0` silent, `0` dropped, `0.0%` unmarked in `replay.json`). Blocker: `open-codes` (telegraphic French abbreviations inherent to short *Le Figaro* personal notices).

## Escalation

- [x] siblings: exact key identity (`Caesar -5`, signature `P.`) confirmed with sibling notice `#7227` (`targets/figaro1899oct14`, 14 October 1899).
- [x] prior art: checked `targets/`, `results.json`, all 124 live open GitHub issues/PRs, Didier Müller's index, `aureleindicia/figaro-cryptogrammes` (absent), and `Dani-Navarr0/Ciphers` (listed under `Le Figaro Unsolved/`).
- [x] controls & replay: `python replay.py` exits `0`, `docs/_replay.py --check` reproduces with `0.0%` unmarked, and 5,000-trial `fr-modern.o4.ns.npy` controls pass (`0/5,000` random mono keys, `z = +3.898` full / `+4.351` excl. `ii`).

## 4. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
python control.py /path/to/cyphersolver_repo
```
Verifies the 26-letter Caesar `-5` key table, byte-for-byte `decryption.txt` match, external `fr-modern.o4.ns.npy` score (`-4.722097`, rank `#1/26`), and 5,000-trial null controls, exiting with status `0`.
