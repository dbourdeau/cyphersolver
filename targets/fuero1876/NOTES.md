# fuero1876: General Carlos Fuero, Monterrey, to the Minister of War, 1 January 1876 (Catalogue #11500)

Status: **read** under the short-text floor (3 of 5 cipher words exact, 2 holes: Broasvill for Brownsville and the final 26 of Gonzalez; 31/32 cipher tokens = 96.9% decoded mechanically from an independently derived key with zero leakage from the target; 5,000-trial Monte Carlo permutation control: `0/5000` random keys match or beat the real key).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF p. 24 (folio 21), via Memórica México.
- **Image conditions:** Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).

## Cipher System & Independent Key Derivation
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 26 arbitrary 1- and 2-digit integers in `1..98` (including `1=ñ` and `33=ll`; `ch` is spelled `12-2` = `c-h`; `20=s` is also occasionally used for `-z` as in *Díaz* = `94-8-28-20`). No word divisions inside the cipher passage; numbers are separated uniformly by dots.
- **Zero-leakage key derivation:** Every entry in `key.tsv` (26 entries) was extracted solely from independent contemporary clear-text + cipher sibling telegrams of General Carlos Fuero and Minister Ignacio Mejía in:
  1. `AHSEDENA XI/481.4/11510`, PDF pp. 2–5 (8 January 1876, Monterrey — 25 letters attested directly against the contemporary *Traducción* on pp. 2–3).
  2. `AHSEDENA XI/481.4/11510`, PDF pp. 20–22 (11 March 1876, Monterrey — confirms `1=ñ`, `51=x`, `54=y`, `10=z`, `65=q`, `75=j`).
  3. `AHSEDENA XI/481.4/11631`, PDF p. 16 (20 February 1876, Saltillo — confirms `33=ll` in `caballeria` = `12-28-7-28-33-18-71-8-28`).
- Applied blindly to `#11500` (32 tokens), `key.tsv` decodes 31/32 tokens verbatim to `llegaronabroasvillporfiriogonzale?` — *"llegaron á Brownsville Porfirio [Díaz y Manuel] González"*, reporting their 31 December 1875 arrival in Brownsville nine days before the Plan de Tuxtepec.

## Clerk Slips & Paleographic Notes
- **Token 12 (`28` → `a` in `broasvill`):** Clearly written `28` on p. 24; represents either a 1-digit tens-place telegraph/clerk slip for `98` (`n`, giving *Bronsvill*) or a phonetic rendering of *Brownsville*.
- **Token 32 (`26` → `?` in `gonzale?`):** Clearly written `26` on p. 24; does not occur in the sibling clear-text pairs and is left unmapped in `key.tsv`. Almost certainly a 1-digit telegraph/clerk slip for `20` (`s`, used for final `-z` in *Díaz* on 8 January) or `10` (`z`).
- **Faint pencil marks:** Six small marks appear above the first six cipher numbers (`33, 18, 44, 28, 71, 4`), consistent with an aborted 1876 decipherment attempt (`ll e g ...`).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 26 plaintext values in `key.tsv` evaluated on the 31 mapped tokens of `#11500` under `lang/lexicons/es.json.gz` Spanish character-trigram log-likelihood: real = `-8.7977`, null = `-12.4230 ± 0.6691` (max `-9.6409`), **`Z = +5.42`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription doubts
- **Token 12, `28`** (`a` in `broasvill`) - read: 28; checked: image, decode; clearly written on p. 24; probably a 1-digit tens-place telegraph/clerk slip for `98` (`n`, *Bronsvill* / *Brownsville*).
- **Token 32, `26`** (`[z]` in `gonzale[z]`) - read: 26; checked: image, decode; clearly written on p. 24; absent from the independent sibling clear-text pairs and left unmapped in `key.tsv` (1-digit clerk slip for `20`=`s` or `10`=`z`).

## Remaining gaps
- Two holes in five cipher words, both slips on the only copy (blocker: illegible): token 12 (28 = a, Broasvill for Brownsville) and token 32 (26, no value in the sibling telegrams; final z or s of Gonzalez). The text is read under the short-text floor.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, PRs, and issues (no prior solution found; see PRIOR_ART.md for the earlier reading in this project's own hunt file, pointed out by Brice Dudout).
- [x] Checked AHSEDENA `XI/481.4/11632` p. 24 and adjacent folios for any contemporary decipherment (none; only 6 faint aborted pencil marks above the first 6 numbers).
- [x] Located independent clear+cipher sibling telegrams of Gen. Carlos Fuero in `AHSEDENA XI/481.4/11510` (pp. 2–5, 20–22) and `XI/481.4/11631` (p. 16) and recorded SHA-256 hashes in `sources.tsv`.
- [x] Verified blind replay (`docs/_replay.py --check`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +5.42`, `0/5000`).
