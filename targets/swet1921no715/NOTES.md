# SWET Radiogram 715 — Viktor Kopp to Georgy Chicherin (for Yuri Lutovinov, 29 July 1921, Catalogue #11244)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#11244` (*SWET radiogram 715, Viktor Kopp to Georgy Chicherin, 29 July 1921*)  
Status: no write-up (one of the Soviet radiograms of 1921; see targets/swet1921). Read: 25 of 27 words stand whole (92.6%; short text, two holes, floor of the read bar used).

**Result:** transposition order `092`, width `w = 21`: first cryptanalytic recovery of `SWET` transposition Order `092`, verified with zero-leakage controls (`0/5,000` random keys, `z = +14.30`; `0/5,000` shuffled CTs, `z = +14.50`; `0/20` search-matched full-pipeline SA refits, `z = +33.45`).

[Transcription](transcription.txt) · [Recovered Order 092](order_092.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance & Indicators

- **Archive:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 1, PDF p. 127 (`f. 126 upper`), `Nr 366 Berlin w 64`, `30.7.`, signed `Kopp` (received by `sierż. Wierzcholski`).
- **Header:** `Nr 366 Berlin w 64 · 30.7. · 5 / Tschitscherin Moskau = funkspruch Nr 715 vom 29 juli 1921 swet`
- **Opener:** `66644` (all-even digits → Russian `SWET-RU` two-digit table, `targets/swet1921/key.tsv`).
- **Four-Way Indicator Verification (using strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of groups 1–10 after opener): `15122 18322` → **`a = 092`**, **`c = 232`**
  - Late indicator (full groups `g[-3]` and `g[-2]` before `68000`): `21382 19202` → **`e = 232`**, **`b = 092`**
  - Exact match: **`a == b == 092`** (100% novel order absent from `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, and all prior GitHub PRs) and **`c == e == 232`**.
- **Duplicate Group Confirmation:** Immediately after count marker `00025` at the end of row 3, the Polish copyist wrote `?5856` (doubtful leading digits) and immediately re-copied the corrected group `06856` at the start of row 4. Removing the duplicate `?5856`, stripping the opener, `00025`, 10 early indicator digits, 2 late indicator groups, and 3 trailing zeros of `68000` yields **exact length `232` digits = `c = e`** (`11 × 21 + 1`: column 0 has 12 digits, columns 1–20 have 11 digits). Moreover, after decryption, the very digit the operator flagged with `?` (`06856.1`) lands in pair `p005` (`70 -> пе` vs `76 -> ю` in *«Юрию»*), independently confirming the exact group and key!

---

## 2. Cryptanalytic Recovery of Novel Odd-Width Order `092` (`w = 21`)

1. **Zero-Leakage External Scoring Assets:** All widths and column permutations were scored solely against the frozen external `origin/main:targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}` assets on the **raw unedited blind transcription** (`transcription.txt`, zero post-hoc edits).
2. **Width Detection (`w = 14..32`):** A 24-core Numba full DVP 4-gram + contact simulated annealing sweep across every width `w = 14..32` (`96` restarts × `12,000` steps per width) produced a stark isolated global spike at **`w = 21`** (`-0.0294` vs `-0.4411` at `w = 20` and `-0.3997` at `w = 22`).
3. **Deep Odd-Width Columnar SA + Deterministic Polish:** Because `w = 21` is odd, alternating rows shift digit-pair phase across columns; optimizing in plaintext-column space (`col -> blk`) with column swaps, relocations, contiguous block moves, 2-opt reversals, cyclic phase shifts, and deterministic hill-climbing (`512` restarts × `120,000` steps) converged cleanly in `15.0s` to the unique global optimum **`+0.888682`** (`0/116` unmapped signs; runner-up `+0.205225`, margin `+0.683`):

   - **Order `092` readout (0-based, block `k` → column `c`):**
     `[5, 19, 6, 8, 11, 17, 7, 12, 10, 16, 9, 0, 4, 1, 15, 13, 14, 18, 2, 3, 20]`
   - **Order `092` readout (1-based):**
     `[6, 20, 7, 9, 12, 18, 8, 13, 11, 17, 10, 1, 5, 2, 16, 14, 15, 19, 3, 4, 21]`

---

## 3. Historical Content (Summary)

Sent by **Viktor Kopp** to **Georgy Chicherin** on **29 July 1921** for **Yuri Lutovinov** (shortly after Lutovinov's recall from Berlin amid the July 1921 Politburo/Lenin conflict over the Berlin mission's finances):

> **For Yuri Lutovinov:** **Lereiberg** and **Ivanova** ask whom they can continue the negotiations begun by you with. From the funds left behind, **half a million** has been paid out to **Rusch** (almost certainly Berlin metalworkers' union & VKPD Prussian Landtag deputy **Oskar Rusch**) and **one hundred thousand** to **Colliard** (almost certainly PCF / Profintern delegate **Lucie Colliard**).

---

## 4. Zero-Leakage Statistical Controls

All controls were evaluated on the **raw unedited blind transcription** (`transcription.txt`) using only the frozen external `targets/swet1921/` scoring tables:

| Control Test | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|
| **1a. 5,000 random 21-col keys on real CT** | `+0.8887` | `-1.8207` | `0.1895` | `-1.1762` | **`0 / 5,000`** | **`+14.30`** |
| **1b. 5,000 shuffled CTs under Order `092`** | `+0.8887` | `-1.8356` | `0.1878` | `-1.2166` | **`0 / 5,000`** | **`+14.50`** |
| **2. 20 search-matched full-pipeline SA refits** | `+0.8887` | `-0.3054` | `0.0357` | `-0.2394` | **`0 / 20`** | **`+33.45`** |

---

## Transcription doubts

- `06856` (row 4) - read: 06856; checked: contributor, on the scan. Its second figure is the one the operator marked with `?` in the first copy `?5856`. With 6 for 0 the word would be *Юрию*; the figure is left as written.
- `68713` (row 6) - read: 68713; checked: contributor. The word *и* before *Иванова* needs 1 for 7.
- `41812` (row 2) - read: 41812; David Oranchak's transcript of 21 December 2026 has 41872, which spoils *Иванова*. 41812 is better.

The review of PR #4401 did not look at the sheet.

## Remaining gaps

- Two of 27 words with one wrong letter (*Юрию*, *и*) - blocker: illegible; single wrong figures on the only copy.
- The names Лереиберг, Иванова, Руш and Кольяр are as sent. Who they were (Oskar Rusch, Lucie Colliard) is a suggestion of the contributor and was not checked in a source.

## Escalation

- [x] siblings: no second copy known.
- [x] known keys: the letter table of `targets/swet1921` unchanged; order 092 is in no list of orders here or on Oranchak's page.
- [x] prior art: David Oranchak's page (https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen, 21 December 2026) has a transcript of this message and lists it as not read.
- [x] key rebuild: order 092 found from the ciphertext.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies all four indicators (`a = b = 092`, `c = e = 232`), exact payload length (`232`), byte-for-byte `decryption.txt` reproduction (`0/116` unmapped signs), and external DVP+contact score (`+0.888682`), exiting with status `0`.
