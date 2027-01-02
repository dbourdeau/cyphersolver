# nevers1593_gesvres (catalogue #13195)

**Status:** `read in part` — matched against Satoshi Tomokiyo's **Turenne–Nevers Cipher** (`NeversTurenne.png`, *Cryptiana*, reconstructed from `BnF fr. 3633, no. 3, f. 3`), **not** any of the 76 keys preserved in `BnF fr. 3995`.

- **Source:** `BnF, Manuscrits, Français 3985, no. 53, f. 89v` (Gallica `btv1b90606498`, view 179), Duke of Nevers → M. de Gesvres (`Mr de Gievre`; endorsed *a mrs de Sancy, de Revol et de Gievre*), **Nevers, 21 August 1593**.
- **Strict legible confirmed reading:** **40/86 tokens (46.5%)** inside coherent French words (`chate_uneuf`, `de orlean est`, `de`, `et se nome la bare`, `il a`). With inferred ink blot `#16 = a`: **41/86 (47.7%)**; adding unconfirmed table-nulls `diam` (`#30`) and `star4` (`#33`): **43/86 (50.0%)**.
- **Historical discovery:** Written **six days before Pierre Barrière's arrest at Melun (27 August 1593)**, the postscript names a man of Orléans who calls himself **La Barre**. He is very probably **Pierre Barrière** (*dit La Barre*, natif d'Orléans), who planned to kill Henri IV. The plot itself is not in the words read so far. The names **Brancaléon** and **Châteauneuf d'Aubespine** are proposals: some of their signs are not settled.

## Reading (with clear framing)

> `Ung nomme` **[Brancaléon: `b r a [?] e a l e [?] n`]** `me vient de dire qu'il est a` **[`chatea[blot]uneuf` `d'O[L]esp[h_dot]ne`]** `et qu'il a apris a` **[Island 3: 10 open]** **`de orlean est`** **[Island 4a: 3 open]** **`de`** **[Island 4b: 7 open]** **`et se nome la bare il a`** **[Island 5: 7 open]** `il ma assure voir le Roy bientost et luy f[aire] au long le discours car Je p[ars] demain matin dicy`

*(Note: all unconfirmed, blotted, contested, and table-null signs remain marked `[..]` in `decryption/nevers1593_gesvres.txt`.)*

## Statistical verification (`control.py`, official `fr-1600-letters`, order 4, no spaces)

`N = 5,000` random value permutations (seed 42):

| Configuration | Tokens | Letter types | 4-grams | Real (ln p/char) | Null mean ± SD (max) | **Z** | Exceed (`p`) |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| Full 86 tokens, strict unmodified (`blot=?`) | 86 | 40 | 51 | **`-2.9277`** | `-4.5535 ± 0.3767` (`-3.2660`) | **`+4.32`** | **`0/5,000` (`0.00020`)** |
| 40 strictly legible confirmed (`blot=?`) | 40 | 27 | 26 | **`-2.5317`** | `-4.4099 ± 0.4709` (`-2.7728`) | **`+3.99`** | **`0/5,000` (`0.00020`)** |
| 41 confirmed (`blot=a` in `chateauneuf`) | 41 | 28 | 30 | **`-2.4621`** | `-4.3838 ± 0.4321` (`-2.9338`) | **`+4.45`** | **`0/5,000` (`0.00020`)** |

## Files

- `transcription/nevers1593_gesvres.txt` — 86-token (49-type) diplomatic transcription of `f. 89v`
- `decryption/nevers1593_gesvres.txt` — unedited mechanical decryption via confirmed `key.tsv` entries
- `reading.md`, `translation.md` — the reading with its gaps, and English (added by the maintainers)
- `key.tsv` — 49-glyph table anchored to `NeversTurenne.png` (`BnF fr. 3633, no. 3, f. 3`)
- `replay.py` — reproducible key replay (`docs/_replay.py --check`)
- `control.py` — official `lang/lm.py` (`fr-1600-letters`, order 4, no spaces) permutation control
- `NOTES.md` — paleography, `fr. 3995` elimination, Island 3–5 negative proofs, historical context
- `profile.json` — machine-readable target profile (`1 unknown`: `system.key_order`; no `reading_review`)
- `SHA256SUMS.txt` — file checksums
