# Michał Jan Borch to Chancellor Jan Jędrzej Józef Borch (7 August [1778]) - Catalogue #4555

**Status:** Partial decipherment (677/695 = 97.41% of cipher tokens; 72 7-prefix nulls + 605 non-null tokens; 18 open tokens across 16 distinct codes left as `[?code]`).

## Provenance Disclosure
Pages `633-634` (`rkps 90, fols. 345r-v`) were previously rendered and transcribed as the H2 sibling test in `borch1778` (Catalogue `#4554`). Because the pages were already viewed there, no retroactive holdout freeze was created for `borch1778b`. No published decipherment of `fols. 345r-v` appears in Kurkowski (2021, *Analecta* XXX/2), AGAD *Miscellanea* t. 24, Noyes (2021, *BJAH* 22), DECODE, or Cryptiana.

## Sibling Key, 7-Prefix Null Family, and Extensions
1. **7-prefix null family (`7`, `70..79`, `700..799`):** Zero codes in `borch1778` `key.tsv` start with digit `7`. In `#4555`, 72 tokens across 32 distinct `7`-prefixed numbers occur inside or between intact French words as *non-valeurs* (e.g., `par-[756.78]-ler`, `malg-[700.749]-re`, `depense-[74.736]-r`, `s-[701.7]-ommes`, `beauco-[71]-up`, `no-[798.70.71]-us`, `no-[79.7]-us`). In a 9,999-control frequency-matched permutation test against `fr.json.gz`, treating the 32 `7`-prefixed types as nulls yields `0.9906` lexicon coverage vs control mean `0.971` (`sd = 0.0087`, `z = 2.57`, `p_emp = 0.0005`).
2. **Same-codex 22 July 1777 crib (`rkps 90, pp. 518-519`):** Direct visual inspection confirmed contemporary interlinear glosses `314 = Monsieur` (`p. 518 L04`), `662 = gi` (`p. 518 L05`), and `526 = h` (`p. 519 L08`).
3. **Eight sibling key corrections exposed by `#4555`:** Cross-letter alignment corrected four misassignments and upgraded four truncated values in `borch1778`: `668 = bo` (6x across `#4554+#4555`), `631 = hu` (2x: *hussards*, *humiliation*), `516 = he` (6x), `526 = h` (3x), `25 = ou` (9/9 across `#4554+#4555`: *toujours, souvent, pourra, prouvera, nous, ouvert, d'etourdi, ou*), `64 = ja` (5/5: *jamais, deja, vojage, j'avais*), `624 = ci` (4/4, adjacent to `623 = co`: *ici*), and `148 = a` (7/7: *qu'il nous a ete* and 6x in `#4554`).
4. **Multi-attested (`n >= 2`) extensions:** `580 = ar` (4x), `95 = argent` (3x), `135 = or` (3x), `645 = ex` (2x), `806 = pere` (2x, alphabetical `804 < 806 < 811`), `961 = qui` (3x across `#4554+#4555`), `963 = quel` (2x, `962 < 963`), `362 = jour` (3x across `#4554+#4555`), `695 = fait` (2x across `#4554+#4555`), and `663 = nu` (2x in `#4555`).
5. **Cursive numeral codewords (`Xe`, `far.`, `Mo. qual.`, `Lan qual.`, `pal.`):** Borch uses cursive Latin/French-like syllables for numerals: `Xe = un` (`1`, `n = 2` cross-letter match: `#4554 p585_L01` *J'ai fait `xe` [un] coup d'etat* and `#4555 p634_L18` *pour `Xe`-`14` [un-e] chambre*) and `far. = deux` (`2`, `n = 2` in `#4555`: *dans `far.` [deux] mois et demi*, *chambre a `far.` [deux] lits*). None appear glossed on `pp. 518-519`. All five cursive codewords remain consistently tagged in `{...}` in `transcription_v1.txt` and `reading.md` so `14 = e` aligns directly after `{Xe}` without forcing `[une]` in `replay.tsv`.

## Historical Origin and Catalogue Correction (`Monsieur [H]ennin`)
On `p633_L20-L21`, `314. 591. 518. 504. [797.7] 645. 130. [79.7] 588. 851` decodes mechanically as `monsieur en-n-in ex-c-[?588]-te` (*Monsieur [H]ennin exc[?588]te*). **Pierre-Michel Hennin (1728-1807)** served as French Resident in Warsaw (`1752-1764`), French Resident in **Geneva** (`1765-March 1778`), and First Clerk of Foreign Affairs at **Versailles** from spring `1778`. Although the 19th-century archival wrapper (`p. 572`) filed this undated `"Du 7. Aout."` leaf under August 1778 Rome (`z Rzymu: ... 5 VIII, 7 VIII (szyfr.)`), a letter quoting prices in **`francs de France`** and naming Hennin as Borch's sole local acquaintance cannot have been written from Rome. It points instead to **Geneva** (aligning with Borch's August 1774 arrival roughly two and a half months after leaving Krakow, or a later Geneva/France stay).

## Validation Summary
- **`docs/_validate.py` (full key, `fr-modern`):** `677` tokens, `151` types, score `-1.929`, random keys `z = 12.8`, shuffled refit `z = 25.8`, verdict **`pass`** (`--control` fails/underdetermined).
- **`docs/_validate.py` (sibling-only 155 codes + 7-prefix nulls, zero `#4555`-fitted codes):** passes independently (see `validation_sibling_only.tsv`).
- **`docs/_check_reading.py`:** `readable` (`fr`, `shape = reading`).
- **`docs/_replay.py --check`:** 0 unmarked differences (`reproduces`).

## Transcription doubts
- `122` (`p633_L04` tok 9) - read: `122` (`m` in *manquer*); checked: image, decode, transcription; 6x crop shows dark ink blot over initial `1` (Pass A and Pass B both read `822` under zero-context).
- `668` (`p633_L03` tok 7) - read: `668` (`bo` in *bonté*); checked: image, decode, transcription; small blot on middle `6` confirmed as `668` matching `p633_L25`, `p634_L11`, `p634_L14`.
- `634` (`p634_L05` tok 3) - read: `634` (`ca` in *ducats*); checked: image, decode, transcription; 6x crop shows `3` in middle digit (Pass A read `694`, Pass B read `654`).
- `538` (`p634_L06` tok 9) - read: `538` (`ie` in *envoier*); checked: image, decode, transcription; 6x crop confirms closed `8` (Pass A read `536`, Pass B read `538`).
- `630` (`p634_L08` tok 10) and `686` (`p634_L09` tok 10) - read: `630` (`no` in *nous*) and `686` (`et` in *l'être*); checked: image, decode, transcription; heavy ink blots partially obscure middle digits on both tokens.
- `38` (`p634_L13` tok 3) - read: `38` (author wrote `688.843.38` for *besoin*); checked: image, decode, transcription; 6x crop confirms `38` is clearly written in the ink.

## Remaining gaps
- 16 unconfirmed open codes (18 tokens: `458` 2x, `190` 2x, `87, 558, 946, 139, 588, 642, 498, 392, 598, 120, 109, 110, 596, 169`) - blocker: open-codes; left visibly marked `[?code]` in `decode_v1.txt` and `reading.md` without a full contemporary key sheet.

## Escalation
- [x] siblings - applied `borch1778` (`#4554`) key and checked adjacent `pp. 629-632` (5 Aug 1778 Rome) and `pp. 635-636` (30 Aug 1778 Siena).
- [x] clear-pages - verified `pp. 633-634` is self-contained with no separate wrapper or contemporary decipherment.
- [x] known-keys - checked same-codex 22 July 1777 interlinear crib (`pp. 518-519`), directly confirming `314=Monsieur`, `662=gi`, and `526=h`.
- [x] print - searched Kurkowski (2021), AGAD *Miscellanea* t. 24, and Noyes (2021) for August 1778 itinerary and Orłowski context.
- [x] key-rebuild - identified 7-prefix null family, corrected 4 sibling codes, and extended 10 multi-attested (`n >= 2`) codes.
- [x] retry - re-evaluated all 695 tokens and left all 18 unconfirmed open tokens visibly marked `[?code]`.
