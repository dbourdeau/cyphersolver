# limantour1893_caslob (catalogue #12927 + companion Libro1.18)

**Status:** `read` (read with a printed code book; the shifts were recovered from the cipher alone; **31/37** code tokens = **83.8%** decoded verbatim from *The ABC Universal Commercial Electric Telegraphic Code*, 4th edition, 1881, using per-cable Christian-name serial-shift indicators; 6 tokens remain open due to private French supplement words absent from the 1881 book and one anomalous payee code).

## System

Mexican Finance Minister **José Yves Limantour** cabled London financier **Sir Ernest Cassel** (`"Caslob"`, London) using **W. Clauson-Thue's *ABC Universal Commercial Electric Telegraphic Code*, 4th ed. (London: Eden Fisher & Co., 1881; Archive.org `abcuniversalco00clau`)** superenciphered by a **fixed constant serial shift selected by an opening English Christian-name indicator**:

| Indicator | Serial shift | Verified cables | Non-circular control (`control.py`) |
| --- | ---: | --- | --- |
| `Edwin` | `-200` | `Libro1.3` (27 June 1893, `#12927`) | 17/21 1-word headwords, **Z = +12.35**, rank **1/13,638**, *p* = 7.33e-5 |
| `Charles` | `+50` | `Libro1.18` (28 June 1893, companion); `Libro6.412` (1 Feb 1894, `#11422`) | `L1.18`: 2/7 raw OCR (Z = +2.26; mw Z = +2.11, *p* = 0.0122) + exact `£100,000 + £90,000 + £3,000 + £312 = £193,312` sterling table; `L6.412`: 3/4, **Z = +5.38**, rank **1/15,092** (*p* = 1.33e-3) |
| `Henry` | `-100` | `Libro2.420` (12 Aug 1893, `#10821`, sister cable) | 6/10 1-word headwords, **Z = +6.70**, rank **1/14,496**, *p* = 6.90e-5 |
| `Alfred` | `+90` | `Libro2.426` (14 Aug 1893, `#10822`, sister cable) | 2/3 anchors, **Z = +4.08**, rank **5/15,201** (*p* = 0.0143) |

Plain English words and figures are interspersed unenciphered. Words missing from the 1881 4th edition (`montagne`, `chantage`, `cendre`) belong to a small fixed private supplement (e.g., `cendre` appears twice under `Charles = +50` and twice under `Henry = -100` as a counterparty name/firm).

## Decoded readings (primary `#12927` + companion `Libro1.18`)

### `Libro1.3` — Mexico City to `"Caslob"`, London, 27 June 1893 (`Edwin` = `-200`)
*Sent the day after British India closed its mints to free silver coinage (26 June 1893).*
> **[Full instructions have been given (sent)]** to Camacho and Reuters **[agent]** **[here]**. Will **[telegraph]** also as suggested by you, but government has no **[authority]** [to] impose **[duty]** on **[export]** **[montagne: open]**, and **[must wait]** **[chantage: open]** session next **[September]**. Am studying **[serious]** measure; would like [to] **[know]** your **[estimate]** [of] annual **[requirements]** of **[montagne: open]** for Asia, and practical **[sell]** them over price [of] **[silver]** plus **[duty]**. **[What is your opinion (about)]** further **[decline]** [of] **[silver]** and its influence on settlement **[particulars]** of our **[agreement]**.

*(21/24 code tokens = 87.5% decoded; 3 open holes: `montagne` x2, `chantage` x1. `session` and `settlement` are clear English. `smiler` = `13202 - 200 = 13002 Silky = "Serious."`, though plain-English typo for `similar` is also noted.)*

### `Libro1.18` — Mexico City to `"Caslob"`, London, 28 June 1893 (`Charles` = `+50`)
> **[According to]** **[clause]** second **[contract]** signed **[20th day of June]** with **[cendre: open]** **[please pay to]** **[citation: open/anomaly]** at **[disposal]** **[cendre: open]** **[£100,000]** **[£90,000]** **[£3,000]** `312 Lbs.` **[30th day of June]** next.

*(10/13 code tokens = 76.9% decoded; 3 open holes: `cendre` x2, `citation` x1 whose `+50` shift `03154 Clergy = "South coast"` is anomalous and likely a private payee override or clerk slip. The three sterling-table entries decode strictly descending to **`£100,000 + £90,000 + £3,000 + £312 = £193,312`**.)*

## Files

- `transcription/limantour1893_caslob.txt` — diplomatic transcription of `Libro1.3` and `Libro1.18`
- `decryption/limantour1893_caslob.txt` — unedited mechanical decryption via `key.tsv`
- `key.tsv` — complete ABC 4th ed. (1881) serial mapping with Archive.org leaf/page citations
- `replay.py` — reproducible key replay (`docs/_replay.py`)
- `control.py` — non-circular structural headword-length control test (`PASS`)
- `NOTES.md` — full forensic notes, scan hashes, visual verification table, and sister cables
- `profile.json` — machine-readable target profile (`0 unknown`)
- `SHA256SUMS.txt` — file checksums
