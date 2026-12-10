# Key Structure — 1955 Free Europe Committee Homophonic Financial Codebook

## Classification
The Free Europe Committee (FEC) / Radio Free Europe (RFE) 1955 telex codebook (used at least from February 1955 until its scheduled replacement on Tuesday, 29 November 1955, documented in `NYC-182`, record `49220`) encodes sensitive monetary figures with a **3-homophone-per-digit word table** plus dedicated currency and scale codewords (`LOBO`, `PEREZ`, `BECKER`, `LEON`, `ARZA`, `HOWE`).

| Plain | 1955 FEC Codewords (3 homophones / digit) | Primary Witness Sources |
|---|---|---|
| `0` | `PAUL`, `RAZA`, `ZUST` | `MUN-220` pen (`3100`, `3500`, `3000`, `4200`), `MUN-13` pen (`$7,000`), `MUN-12` pen (`$50,000`), `NYC-103` pen (`$210,348`), `MUN-196` clear (`$170.22`) |
| `1` | `REIGN`, `SANCHO`, `SLAVE` | `MUN-9/11/12/250/220` & `NYC-103` pen (`SANCHO`, `SLAVE`); `MUN-153` exact 5-term sum (`REIGN`) |
| `2` | `BURNS`, `MOGUL`, `ORYX` | `MUN-11/250/220` & `NYC-103` pen (`MOGUL`, `ORYX`); `MUN-196` clear (`$170.22`) & `MUN-146` (`BURNS`) |
| `3` | `DAHL`, `EBAN`, `HOLM` | `MUN-220`, `NYC-103`, `NYC-112` pen (`DAHL`, `EBAN`); `MUN-146 − $145.83 = CF_MU` & `A − B = C` (`HOLM`) |
| `4` | `KIRBY`, `MILLS`, `ZABRE` | `MUN-220` & `NYC-103` pen (`KIRBY`); `A − B = C` & `MUN-146` (`ZABRE`); `CF_MU − CF_NY = $170.22` (`MILLS`) |
| `5` | `MILNE`, `OSIER`, `PINTO` | `MUN-11/12/250/220` pen (`MILNE`, `OSIER`); `MUN-146 − $145.83 = CF_MU` & `A − B = C` (`PINTO`) |
| `6` | `PIKE` *(+ 2 unattested in #7130)* | `MUN-153` exact 5-term sum (`200+500+700+PIKE×100 ≡ 0 mod 1000 ⇒ PIKE = 6`) |
| `7` | `SINHA`, `SMART`, `THYE` | `MUN-12/250/13` pen (`SMART`, `THYE`); `MUN-196` clear (`$170.22`) & `MUN-153` (`SINHA`) |
| `8` | `TUAN`, `VARMA`, `WADE` | `MUN-9` & `NYC-103` pen (`TUAN`); `CF_MU − CF_NY = $170.22` (`VARMA`); `A − B = C` (`WADE`) |
| `9` | `WEBB`, `WIUM`, `YARON` | `MUN-153` exact 5-term sum (`69,000+10,000=79,000 ⇒ WIUM = 9`); `MUN-146` & `CF_MU − CF_NY = $170.22` (`WEBB`, `YARON`) |
| `cents` | `PEREZ` | Terminates every two-digit cent group (`AND <d1> <d2> PEREZ`) across all 11 amounts in `NYC-128` and both amounts in `MUN-146` |
| `$` / `Dollars` | `LOBO` | Pen-decoded in `MUN-9`, `MUN-11`, `MUN-12`, `MUN-13`, `MUN-250`, `NYC-103` |
| `hundred` | `BECKER` | Pen-decoded in `NYC-103` (`$210,348`); `MUN-146` |
| `thousand` | `LEON` | Pen-decoded in `MUN-11`, `MUN-12`, `MUN-250`, `NYC-103`; `NYC-115` (`DM 10,000`) |
| `00,000` | `ARZA` | Pen-decoded in `MUN-9`, `MUN-11`, `MUN-12`, `MUN-250` |
| `million` | `HOWE` | Pen-decoded in `MUN-9`, `MUN-11`, `MUN-12`, `MUN-250`; `MUN-146` |

## Cross-Document Exact Arithmetic Verification (4 Independent Equations)
1. **`NYC-128` D/M 6-7 Reduction (`A − B = C`):**
   - `$31,588.18 − $145.83 = $31,442.35` (exact to the cent; `$145.83` independently confirmed in plain English in `MUN-196`).
2. **`NYC-128` Control Reconciliation (`CF_MU − CF_NY = DIFF`):**
   - `$5,942,387.37 − $5,942,217.15 = $170.22` (exact to the cent; `$170.22` independently confirmed in plain English in `MUN-196` as `2 × $85.11` from C/M 6-21 misposted as a D/M).
3. **Cross-Telex Adjustment (`MUN-146 OPERATING − B = NYC-128 CF_MU`):**
   - Munich's unadjusted June 30 operating figure in `MUN-146` (21 July 1955): `LOBO MILNE HOWE WEBB BECKER ZABRE MOGUL LEON PINTO BECKER EBAN HOLM AND BURNS ZUST PEREZ` = `$5,942,533.20`.
   - Subtracting NY's D/M 6-7 reduction (`$145.83`) yields **`$5,942,387.37`**, matching `NYC-128`'s *"YOUR FIGURE OF `$5,942,387.37` ADJUSTED BY US"* to the exact cent.
4. **Independent 5-Term Sum (`MUN-153`, 22 June 1955):**
   - `$31,200 + $7,500 + $16,700 + $10,000 + $13,600 = $79,000` (`SINHA WIUM RAZA PAUL ZUST`), uniquely determining `PIKE = 6`, `REIGN = 1`, `WIUM = 9`.
