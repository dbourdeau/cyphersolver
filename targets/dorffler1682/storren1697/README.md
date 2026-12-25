# Resident Johan Henrik von Storren, Warsaw, May-October 1697 (`Riksarkivet R0003658`)

Six enciphered dispatches from Swedish Resident **Johan Henrik von Storren** in Warsaw to **King Charles XII** during the 1697 Polish Royal Election (`Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/21/107`, `R0003658`, Public Domain Mark 1.0), previously missed by the November 2026 repository sweep (`research/sweep_2026-11_riksarkivet_turcica/findings.md` line 44: *"no cipher seen"*).

All six passages use Dörffler's exact original archival key (`../key.tsv` + `../key_corrections.tsv`, *Clavis Positiva et Resolutiva mit Resident Dörfler*, Chifferklaver vol. 3, III:20, transcribed by Mike German / Steps Ventures, CC BY 4.0) with **0 unmapped codes across 556 groups** (118 distinct), proving the direct archival chain **Dörffler (1682–1690) → Storren (1697) → Wachschlager (1699–1700)**.

| Doc | Double date (OS / NS) | Images (`R0003658`) | Witness | Groups | Cipher words | Strict read | Holes | State |
|---|---|---|---|---:|---:|---:|---:|---|
| D1 | 25 May / 4 June 1697 | `00030R-00031L` | pale-brown Stockholm interlinear glosses | 159 | 41 | 38 (92.7%) | 3 | read in part |
| D2 | 8 / 18 June 1697 | `00037R` (dated `00038L`) | pale-brown Stockholm interlinear glosses | 93 | 21 | 16 (76.2%) | 5 | read in part |
| D3 | 15 / 25 June 1697 *(written "1679")* | `00051L` | pale-brown Stockholm interlinear glosses | 89 | 13 | 11 (84.6%) | 2 | read (`floor_used`) |
| D4 | 3 / 13 August 1697 | `00083L` (dated `00084L`) | **completely bare (zero glosses)** | 13 | 5 | 5 (100.0%) | 0 | read |
| D5 | 24 August / 3 September 1697 | `00101R-00102L` | pale-brown Stockholm interlinear glosses | 178 | 37 | 32 (86.5%) | 5 | read in part |
| D6 | 8 / 18 October 1697 | `00132L` | pale-brown Stockholm interlinear glosses | 24 | 8 | 7 (87.5%) | 1 | read (`floor_used`) |
| **Total** | **May–October 1697** | **8 cipher pages** | **5 glossed + 1 bare** | **556** | **125** | **109 (87.2%)** | **16** | **3 read, 3 read in part** |

## Methodology & Honesty
- **Transcription:** Transcribed by AI vision sessions (`Gemini / Antigravity`) from 4K Riksarkivet IIIF scans without consulting the key beforehand, with dates, clear-text bridges, glosses (`233` = *gemelte drey*, `165.112.35.44.28` = *zur neuen*), and `00102L` (`deß 8`, `351`) verified against the scans during review. **No human palaeographer checked all individual digits against the scans.**
- **Strict holes (16):** All 16 strict holes are Storren's own enciphering slips/omissions (including `305` written as a null inside *gezweifelt*, `52=ll` twice for `58=r` in *excipiret*/*declariret*, `165=er` where the Stockholm clerk glossed `165.112.35.44.28` as *zur neuen*, `108=mi` for `102=le` in *electione*, `241=zehen` for *de* in *Printz de Conti*, `233=zwey` in D1 where the clerk glossed *gemelte drey*) or binding-fold clipping (`b[e]sten` on `00031L`), not missing key entries (`0` unmapped groups).
- **Replay:** Run `python3 targets/dorffler1682/storren1697/verify_storren1697.py` to reproduce `decryption_1697.txt` and all counts deterministically.
