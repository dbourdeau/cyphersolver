# Catalogue #12679 — SWET-Latin Funkspruch Nr. 291 (23 April 1921, intercepted 26 April 1921, Order `059`, `w = 23`): KPD March Action Protest Continuation & Brandler / Felix / Koenen Postscript ("Thomas")

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#12679` (Cyphersolver; GH=0 prior art)
- **Archive Witness:** NARA, RG 59, M316, roll 42, frame 0247 (Funkspruch Nr. 291 of 23 April 1921, intercepted 26 April 1921, 10:20 p.m.; WWI Cipher Repository: `https://www.ww1ciphers.com/message/nara-rg59-m316-r42-0247-unidentified`)
- **System:** Soviet 1921 `SWET-Latin` — German/French two-digit substitution (`targets/swet1921_latin/key.tsv`, 80-cell frozen; `extended_key.tsv`, 90-cell) + **columnar transposition Order `059` (`w = 23`, 816 payload digits)**
- **Key Provenance & Novel Contribution:** Order `059` was already held in the **Russian** SWET pool (`targets/swet1921/pool.tsv`, `M42-0869_02`, Craig Vander Galien), but had **never before been applied to `SWET-Latin`** (absent from `targets/swet1921_latin/orders.tsv`). Catalogue `#12679` is the missing **Part 3 continuation** (`Prod. dwa dewjat nol.` = Continuation of Nr. 290) of the 23 April 1921 KPD opposition declaration in `targets/swet1921_latin` (`289` and `290`), and supplies **independent second-witness confirmations** for two previously unextended `SWET-Latin` cells (**`62 = fi`** in *offizioese*, **`93 = x`** in *Felix*) plus three cells of `extended_key.tsv` (**`27 = ph`** ×2 in *telegraphische/telegraphisch*, **`30 = im`** in *beschimpft*, **`75 = su`** in *Freilassung*).
- **Indicators & Block 3 Alignment:** Opener `79153` (all-odd = `SWET-Latin`); early `19139 59236` (`a = 059`, `c = 316` slip for `816`), late `16436 65319` (`e = 816`, `b = 059`). Block 3 (`00050..00075`, 27 groups) contains 2 surplus groups: exact adjacent duplicate `54107 54107` (`body[54..55]`) and near-duplicate correction pair `50095 55195` (`body[49..50]`, for original `50195`). Exhaustive scoring of all 351 pair removals selects dropping `(50:55195, 55:54107)`, restoring exact raw length `820` ending in `10000` (4 fill zeros -> exact `816` digits matching `e = 816`).

## Verbatim Whole-Word Counts (Unmodified `ww1ciphers.com` Transcription)

| Table | Unmapped Pairs | All Cipher Words (`N = 84`) | German Body Only (`N = 80`, excl. 4-word Russian prefix) |
|---|---:|---:|---:|
| Frozen 80-cell (`targets/swet1921_latin/key.tsv`) | `9 / 408` | **65 / 84 (77.4%)** | **64 / 80 (80.0%)** |
| Extended 90-cell (`targets/swet1921_latin/extended_key.tsv`) | `4 / 408` | **67 / 84 (79.8%)** | **66 / 80 (82.5%)** |
| With confirmed `62=fi`, `93=x` (92 cells) | `2 / 408` | **69 / 84 (82.1%)** | **68 / 80 (85.0%)** |

## Decrypted Plaintext & English Translation

> **German (reading):** *Prod. [dwa] [dewjat] [nol]. ... und ihre Sprengung anstrebt, in welcher die weisse Justiz der Ausnahmegerichte mit [grausamen] Fangarmen der Partei ihre Besten raubt und das [offizioese] Wolff-Telegraphenbuero ihren verhafteten Vorsitzenden als auslaendisches [Gesindel] [beschimpft]. Wir [verurteilen] das [parteizerruettende] Vorgehen der [Zentrale], das die Kraft [der] revolutionaeren Vorhut zersetzt, und erheben gegen [dasselbe] den schaerfsten Protest. Momentan keine Aussichten auf [Brandlers] [Freilassung]. Bitte [telegraphische] Mitteilung, [wann] [Felix] Koenen abreisen. Halte ihre Anwesenheit hier dringend notwendig. [Gleichzeitig] geht an euch Material ab. Empfang [telegraphisch] bestaetigen. Thomas.*

> **English:** *"Continuation of [no.] [290]. ... and strives for its breakup, at a time when the White justice of the emergency courts with [cruel] tentacles robs the party of its best members, and the [semi-official] Wolff Telegraph Bureau [reviles] its arrested chairman as foreign [rabble]. We [condemn] the [party-wrecking] conduct of the [Central Committee], which undermines the strength [of the] revolutionary vanguard, and raise the sharpest protest against [it]. At the moment there are no prospects for [Brandler's] [release]. Please send [telegraphic] notice [when] [Felix] [and] Koenen depart. I consider their presence here urgently necessary. [Simultaneously] material is being sent off to you. Confirm receipt [by telegraph]. Thomas."*

## Zero-Leakage Statistical Controls (`lang/cache/de-modern.o4.ns.npy`, Frozen 80-Cell Table)

- **Observed score (frozen 80-cell `key.tsv`):** **`-2.244821`** (`extended_key.tsv`: `-2.278823`; `+62=fi, 93=x`: `-2.324803`)
- **Ctrl 1a (`5,000` random `w = 23` keys):** `0 / 5,000` (mean `-4.496521`, sd `0.182559`, max `-3.788001`, **`z = +12.33`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-4.500954`, sd `0.185578`, max `-3.746617`, **`z = +12.16`**)
- **Ctrl 1c (`5,000` length-preserving key-table redeals):** `0 / 5,000` (mean `-5.496168`, sd `0.271608`, max `-4.595351`, **`z = +11.97`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-3.226942`, sd `0.035496`, max `-3.138697`, **`z = +27.67`**)

## Standalone Verification

```bash
python replay.py /path/to/cyphersolver_repo
python control.py /path/to/cyphersolver_repo
```
