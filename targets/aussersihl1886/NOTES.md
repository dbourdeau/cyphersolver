# Aussersihl to Hamburg commercial order postcard, 4 April 1886 (Catalogue #7182, HCPortal 1025): not a cipher

Status: not a cipher. A plain German commercial order postcard from Aussersihl (Zürich) to M. Rosenberg, Große Bleichen 65, Hamburg, postmarked 4 April 1886. Not a first finding: Tomáš Pavuk's hcsolve ([hcp-1025](https://github.com/JOPPA5/hcsolve/tree/main/ciphers/hcp-1025)) had it on 3-4 November 2026.

## What it is

- HCPortal entry 1025 (`cpc_1886-04-04_CH_Aussersihl_DE_Hamburg`, Tobias Schrödel collection), catalogued as Cyphersolver `#7182`.
- The message side carries a standard German wholesale order in Kurrent script (`[Bitte] ersenden Sie mir sofort ... Achtungsvoll / R. Boutel[ier]`) followed by two Roman-numeral catalogue sections (`VII` and `VIII`) listing `quantity / article number` pairs.
- In both sections, the article numbers after the slash are **strictly monotonically increasing** (`VII`: `13, 29, 30–32, 33, 34, 37–42, 43, 44, 45, 47, 51, 52, 53`; `VIII`: `9, 11, 12, 14, 17, 18, 19, 20, 21, 23, 24, 25, 26, 29, 30`), with explicit ranges (`30.–32.`, `37–42`) and round wholesale quantities before the slash (`1–4` in `VII`, `5/10/15` in `VIII`). Nothing on the postcard is enciphered.

## Transcription doubts

- Opening word on line 1 (top left): faint Kurrent strokes before `ersenden Sie mir sofort` (likely `Bitte` or `Gefl.`).
- Sender signature (bottom right, partially under the HCPortal circular stamp): `R. Boutel[ier]` (or `R. Banteli`).
- Both minor paleographic uncertainties are in the clear German framing and do not affect the `not a cipher` determination.

## Remaining gaps

- Identifying the specific 1886 Hamburg wholesale catalogue (e.g., textiles, haberdashery, or prints sold by M. Rosenberg, Große Bleichen 65) corresponding to series `VII` and `VIII` is historical trade research rather than cryptanalysis.

## Escalation

- [x] catalogue correction: recommend closing Catalogue `#7182` as `not a cipher` (plain German wholesale order postcard).
