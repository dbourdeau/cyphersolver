# limantour1893_caslob (catalogue #12927, #10821, #10822, #11422 and the companion Libro1.18)

**Status:** read with a printed code book; the shifts were recovered from the cipher alone. **55 of 65** code words (84.6%) in five cables. Ten stay open: `cendre` (4), `montagne` (2), `chantage` and `calomnie`, French words of a private supplement that are not in the book of 1881, the name or word `Constants`, and the payee code `citation`, which gives no sense. The joined-up English is in `reading.md`.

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

## The three sister cables (PR #6201)

### `#10821` — `Libro2.420` (12 August 1893, `Henry` = `-100`)
> **[Action.]** **[cendre: open]** **[It does not appear]** to me a breach at most **[Think.]** **[Matter(s).]** may be **[Subject to]** diverse **[View.]** notwithstanding would be **[Inclined.]** friendly **[Interfere.]** between you and **[cendre: open]** were I— previously **[Advised.]** about probabilities constant **[Accept.]** government's **[View.]** transmitted by Noetz[lin] **[30th day of July]**.

*(Independent confirmation: `wardens` = pluralized `15055 Warden` -> `14955 Voiceless = View.` occurs twice; `cendre` appears twice unchanged under both `Charles = +50` and `Henry = -100`, confirming a fixed private supplement name/firm.)*

### `#10822` — `Libro2.426` (14 August 1893, `Alfred` = `+90`)
> **[Your telegram to hand]** and will **[WAIT.]** **[Constants: open]** **[View.]** warn you **[Only.]** am strongly solicited on all sides **[Make.]** **[Announce.]** **[Payment in full]** sixes initiative Camacho **[Will.]** confer with you.

*(Clerk transposition `viceregent` = `14898 Vicegerent` + 90 = `14988 WABBLE = WAIT.`; pluralized `verminates` = `14865 Verminate` + 90 = `14955 Voiceless = View.`, sharing the exact destination serial `14955` with `#10821`'s `wardens`. `sixes` is plain English financial slang for Mexico's 6% external gold bonds; `initiative` is plain English.)*

### `#11422` — `Libro6.412` (1 February 1894, `Charles` = `+50`)
> **[Have private information]** from **[calomnie: open]** confirming unlikelihood American government to **[Take.]** initiative may we **[Expect.]** **[Something.]** from Germany

*(Same indicator `Charles = +50` as `Libro1.18` of 28 June 1893; `initiative` is plain English.)*

## Files

- `transcription/limantour1893_caslob.txt` — diplomatic transcription of the five cables
- `decryption/limantour1893_caslob.txt` — unedited mechanical decryption via `key.tsv`
- `reading.md` — joined-up English of each cable, open words in brackets
- `key.tsv` — the ABC Code entries used, with Archive.org leaf and page
- `replay.py` — key replay (`docs/_replay.py`)
- `control.py` (PR #6197) and `control_sisters.py` (PR #6201) — the headword-length controls
- `NOTES.md`, `profile.json`, `SHA256SUMS.txt`
