# RAION Radiogram nr. 1463 / 1962 — Pyotr Voikov to Boris Stomonyakov & Viktor Kopp (29 April 1921, Catalogue #12110)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#12110` (*RAION radiogram w42, 01223-20723, Voikov 1962, 29 April 1921*)  
Status: no write-up (one of the Soviet radiograms of 1921; see targets/swet1921). Read in part: two groups are lost, and only 3 of 13 words stand whole (23%). Ten more lack one or two letters or have one wrong; the sense is clear.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Result:** seven columns. The contributor found the order of six columns (best of all 720 orders; none of 50 searches on shuffled text and none of 5,000 shuffled texts reaches the score) and saw that every row lacks its last letter. The review of PR #4410 found where the lost letters stood: two whole groups after `vdims`, that is the last two letters of one column and the first eight of the next (`key_w7.txt`, `decryption_w7.txt`).

[Transcription](transcription.txt) · [Recovered Key (6 of 7 cols)](key_w6of7.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance & Key Recovery

- **Archive:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 4, PDF p. 33 (`f. 452` middle), `de moscou nr. w. 42 . le 29/4 18.5`, `01223 20723`, `29 aprelia`, `nr. 1463 Voikov nr. 1962 ar.`
- **Recovered Surviving Column Order (`6` of `7` columns, `62` letters = `2 × 11 + 4 × 10`):**
  - 0-based readout (`block k → grid column c`): `[1, 0, 5, 2, 3, 4]`
  - 1-based readout: `[2, 1, 6, 3, 4, 5]`
  - Exhaustive scoring of all `6! = 720` permutations against strictly external `origin/main:targets/swet1921/dvp.u32.gz` yields this **unique** maximum (`-3.64920`), beating `50/50` exact exhaustive `6!` shuffled-CT nulls (`mean -4.2965`, `max -3.9577`, `z = +4.74`).
- **The lost letters:** the last column is missing. With the order `[1, 0, 5, 6, 2, 3, 4]` (seven columns, 72 letters) one gap of ten letters, exactly two groups after `vdims`, explains every row, also the ends *[v]y* and *chlit[e] nam*, where the six-column table has a letter too many. The ten letters would be `veeao evoap`; they are supplied from the sense and stand as `?` in `decryption_w7.txt`.

---

## 2. Decrypted Plaintext & Historical Discovery

> **Unedited 6-col output:** `vydaitkoppuzchetintdelavchekadamillinagermrokrasiskuiychlitnam`  
> **Russian:** *Выдайте Коппу за счет Инотдела Вечека два миллиона гермарок, расписку вышлите нам* (see `reading.md`)  
> **English:** *Pay Kopp two million German marks for the account of the Foreign Department of the Cheka and send us the receipt.*

Companion to **Catalogue `#12111`** (`RAION 410`, 28 April 1921, `14/14` columns = 100% complete) on the exact same Polish intercept sheet (`p. 33`).

---

## Transcription doubts

- `vt` (last group) - read: vt; checked: image (review of PR #4410) and both transcriptions of 22 December 2026. The v is plain. `transcription.txt` has `it`, which gives the word *i* ("and"): a correction from the sense.
- `catzn` - read: catzn; checked: image. The crossed t is plain.

## Remaining gaps

- Two lost groups (10 letters), which spoil 10 words - blocker: illegible; not on the only copy.

## Escalation

- [x] siblings: catalogue 12111 (`targets/raion1921no410`) is on the same sheet and has another key; no second copy of this message known.
- [x] known keys: no other RAION message with 7 columns is known here.
- [x] key rebuild: all seven columns placed.
- [x] retry: the last group looked at again on the scan.
- [ ] print: Soviet document editions not searched.

## 3. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies exact 62-letter unwrapping, unique optimality among all `6! = 720` permutations, byte-for-byte `decryption.txt` reproduction, and external DVP 4-gram score (`-3.64920`), exiting with status `0`.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Pyotr Voikov to Boris Stomonyakov, Berlin, copy to Kopp, 29 April 1921](https://www.ww1ciphers.com/m/15126). 23% of the words of his text stand without brackets. Our own key on our own transcription gives 23% letter for letter. State kept.
