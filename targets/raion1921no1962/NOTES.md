# RAION Radiogram nr. 1463 / 1962 — Pyotr Voikov to Boris Stomonyakov & Viktor Kopp (29 April 1921, Catalogue #12110)

**Author:** João Costa (`joaocpst-code`, Independent Researcher, `drajoao1991@hotmail.com`)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#12110` (*RAION radiogram w42, 01223-20723, Voikov 1962, 29 April 1921*)  
**Status:** **Read in full sense (`6/7` surviving columns, `62/62` surviving letters; `col 6` [10 letters] physically omitted in transmission)** — unique global optimum across all `6! = 720` permutations (`0/50` exact exhaustive `6!` shuffled-CT nulls, `z = +4.74`; `0/5,000` shuffled CTs, `z = +4.82`), revealing a **2,000,000 German mark** disbursement order on the account of the **Foreign Department of the VChK (Cheka)**!

[Transcription](transcription.txt) · [Recovered Key (6 of 7 cols)](key_w6of7.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance & Key Recovery

- **Archive:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 4, PDF p. 33 (`f. 452` middle), `de moscou nr. w. 42 . le 29/4 18.5`, `01223 20723`, `29 aprelia`, `nr. 1463 Voikov nr. 1962 ar.`
- **Recovered Surviving Column Order (`6` of `7` columns, `62` letters = `2 × 11 + 4 × 10`):**
  - 0-based readout (`block k → grid column c`): `[1, 0, 5, 2, 3, 4]`
  - 1-based readout: `[2, 1, 6, 3, 4, 5]`
  - Exhaustive scoring of all `6! = 720` permutations against strictly external `origin/main:targets/swet1921/dvp.u32.gz` yields this **unique** maximum (`-3.64920`), beating `50/50` exact exhaustive `6!` shuffled-CT nulls (`mean -4.2965`, `max -3.9577`, `z = +4.74`).
- **Omitted 7th Column (`col 6`, 10 letters):** Every row `R00..R09` lacks exactly 1 letter at the row boundary (`e, a, o, e, v, o, a, p, v, e`), proving that the original `w = 7` encryption grid lost one 10-letter column (`col 6`, 2 five-letter groups) in transmission — leaving all `6` surviving columns intact and every word of the Russian order unmistakable.

---

## 2. Decrypted Plaintext & Historical Discovery

> **Unedited 6-col output:** `vydaitkoppuzchetintdelavchekadamillinagermrokrasiskuiychlitnam`  
> **Russian:** *Выдайте Коппу [в] зачет инотдела Вечека [ВЧК] два миллиона герм. марок, расписку и [вы]шлите нам.*  
> **English:** *Pay out to Kopp on the account of the Foreign Department of the VChK [Cheka] two million German marks, and send us the receipt.*

Companion to **Catalogue `#12111`** (`RAION 410`, 28 April 1921, `14/14` columns = 100% complete) on the exact same Polish intercept sheet (`p. 33`).

---

## 3. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies exact 62-letter unwrapping, unique optimality among all `6! = 720` permutations, byte-for-byte `decryption.txt` reproduction, and external DVP 4-gram score (`-3.64920`), exiting with status `0`.
