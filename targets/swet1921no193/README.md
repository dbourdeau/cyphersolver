# Catalogue #11199 — SWET-Latin Funkspruch Nr. 193 (5 April 1921, Order `071`, `w = 20`) + Brand-New Order `071` Decipherment of `reserve.json N419` & Cross-Check of `#12696`

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#11199` (Cyphersolver, `D = 3, S = 4`; `first_break: false` — fulfills the `open` PR request following David Oranchak's Issue `#3005` report of Order `071`)
- **Archive Witness (directly verified on native scans):** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF pp. 60–61` (folios 59–60, handwritten Polish intercept `nr. 73 berlin w 117 6/4 / tschitsherin msk. funkspruch nr. 193 vom 5 april 1921 - swet`, signed `kopp ar.`)
- **System:** Soviet 1921 `SWET-Latin` — frozen German/French two-digit table (`targets/swet1921_latin/key.tsv`, 80-cell; `extended_key.tsv`, 90-cell, unchanged) + **20-column Order `071`** (`486` payload digits = `243` pairs, `fill = 4`)
- **Indicators:** Opener `73193` (all-odd → `SWET-Latin`); `a = b = 071`, `c = e = 486` (exact; all three counters `000-5`, `00050`, `00075` exact).
- **Completeness (scan-direct transcription, zero sense edits):**
  - **Frozen 80-cell `key.tsv`:** **36 / 49 whole words verbatim (`73.5%`, 13 holes)**; `237 / 243` pairs mapped (`2` scan dashes `508-6`, `345-6` + `4` open cells `35, 57, 28, 62`).
  - **Extended 90-cell `extended_key.tsv`:** **38 / 49 whole words verbatim (`77.6%`, 11 holes)**, resolving `35 = c` (`Kobecki`) and `28 = ba` (`Kabaktschieff`); `239 / 243` pairs mapped.
  - **Independent 3rd-witness confirmation:** `p073 = 62` → `[fi]nanzbe[r]icht` (*Finanzbericht*) confirms `62 = fi`.

## 20-Column Order `071` (`w = 20`, 0-based `block -> col`)

```text
[18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]
```

Independently recovered ciphertext-only via Numba simulated annealing over `w = 14..34` (`0 / 190` improving 2-opt swaps across `#11199`, `N419`, and `#12696`); David Oranchak (`oranchak`, Issue `#3005`, Dec 2026) previously reported Order `071` on `#11199` without a merged PR.

## Plaintext & English Translation (`#11199`)

> **German (80-cell brackets; 90-cell resolves `Kobecki` & `Kabaktschieff`):** *An [Kobecki] von Thomas. Telegramme vom Dritten erhalten. [Bericht] [Kabaktschieff] mit zwei letzten [Kurieren] [gesandt]. [Finanzbericht] mit dem letzten Kurir abgegangen. Einzelheiten uber [Bronskis] Auftreten in georgischen Frage [momentan] unbekandt. Laut [Wiener] Bericht hat er an der Kommission der Zweiundhalb [Internationale] Erklarungen zur [georgischen] Frage [gegeben]. Tschechen [benachrichtigt]. Thomas.*

> **English:** *"To [Kobecki] from Thomas. Telegrams of the third received. [Report] of [Kabaktschieff] [sent] with the last two [couriers]. [Financial report] dispatched with the last courier. Details about [Bronski's] appearance on the Georgian question [currently] unknown. According to a [Vienna] report, he [made] declarations on the [Georgian] question before the commission of the Two-and-a-Half [International]. Czechs [notified]. Thomas."*

## Brand-New Cross-Wire Discoveries Under Order `071`

1. **`targets/swet1921/reserve.json` `N419` (`NARA M316-044-0824`, 16 August 1921, Litvinov → Brodovsky, `DRINGEND Nr 419`, SWET-Latin German):** Counter audit on `M316-044-0824.jpg` reveals 5 missing groups in `[51..75]` and 1 in `[76..100]` (`N = 584`, `fill = 1`). Applying Order `071` yields coherent German (`z = +7.74` raw / `z = +7.69` scan-resolved, `0 / 5,000`, `27/56 = 48.2%` 80-cell, `28/56 = 50.0%` 90-cell): Moscow rejects bringing 56 German political refugees to Russia due to August 1921 living conditions and instructs Thomas / Zentrale / Hertha (Clara Zetkin) to shelter compromised fighters in Germany instead.
2. **Catalogue `#12696` (`NARA M316-043-1198`, 16 July 1921, `Nr 298 SWET`, SWET-Russian, 320/488 intact digits):** Blind cross-verification yields `76` intact Russian pairs (`0` unknown), `mean_base_LLR = +0.153500`, `0 / 5,000` random `w = 20` orders (**`z = +5.21`**).

## Zero-Leakage Statistical Controls (`lang/cache/de-modern.o4.ns.npy`, Frozen 80-Cell)

- **Observed score (`#11199`, `243` pairs, `237` mapped):** **`-2.091524`** (90-cell `-2.197140`; +`62=fi` `-2.199662`)
- **Ctrl 1a (`5,000` random `w = 20` orders):** `0 / 5,000` (mean `-4.500217`, sd `0.234727`, max `-3.594263`, **`z = +10.26`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-4.503470`, sd `0.236749`, max `-3.588823`, **`z = +10.19`**)
- **Ctrl 1c (`5,000` length-preserving key redeals):** `0 / 5,000` (mean `-5.543282`, sd `0.325636`, max `-4.469794`, **`z = +10.60`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-2.995840`, sd `0.038226`, max `-2.899550`, **`z = +23.66`**)
- **Blind cross-check `N419` (raw / scan-resolved):** `0 / 5,000` (**`z = +7.74`** / **`z = +7.69`**)
- **Blind cross-check `#12696` (SWET-RU):** `0 / 5,000` (**`z = +5.21`**)

## Standalone Verification

```bash
python replay.py /path/to/cyphersolver_repo
python control.py /path/to/cyphersolver_repo
```
