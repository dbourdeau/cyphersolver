# Notes — `torstenson1645` (Lennart Torstenson & Alexander Erskein, July 1645, Riksarkivet `R0001382`)

## Target and provenance
- **Archive:** Stockholm, Riksarkivet, *Skrivelser till Kristina och förmyndarregeringen för henne*, `SE/RA/1133/1133.08/~/17` (`1645`, image series `R0001382`), uncatalogued in Cyphersolver (`0` matches in `catalogue.json` and `targets/` as of 14 Dec 2026).
- **Documents worked:**
  1. `bil26_torstenson_10jul1645` (`R0001382_00083R–00084R`, enclosure `Bil. N:o 26`, dated *"Signatum im Feldlager vor Brünn den 10 Julij Ao. 1645"*): Field Marshal Lennart Torstenson's memorandum to Prince George I Rákóczi from the Swedish siege camp before Brno (`910` training groups on `083R–084L` + **`464` held-out groups on `084R`**; zero glosses).
  2. `bil15_erskein_2jul1645` (`R0001382_00063L–00063R`, enclosure `Bil. N:o 15`, signed *"Alexander Ersken, Datum Im Siebenbürgischen Lager bey Drnfa [Tyrnau] den 2 Julij 1645"* on `00064R`): Alexander Erskein's secret field report to Torstenson (`934` training groups on `063L–063R`; zero glosses on `063L–063R`; on the opening page `00057R` of the same enclosure, a later pencil hand wrote glosses over the first three cipher words `warumb dieser gesandter`, not used in the blind solve).

## Cipher structure
- **System:** `23 × 5 = 115` homophonic substitution table (`1..115`) for 17th-century German, supplemented by rare 3-digit nomenclator codes (`219`, `220`, `900` on `063R`).
- **Symmetry:** Every one of the 18 common letters (`a, b, c, d, e, f, g, h, i, l, m, n, o, r, s, t, u, z`) has **exactly 5 homophones** (`90` codes, 100% recovered), with a mirrored odd/even pairing between low and high ranges (e.g., `a`: `7, 9, 111, 113, 115`; `z`: `6, 8, 10, 112, 114`; `b`: `2, 19, 101, 105, 107`; `c`: `4, 17, 106, 108, 110`; `d`: `12, 29, 91, 93, 95`; `e`: `14, 27, 96, 98, 100`; `f`: `22, 34, 81, 83, 85`; `g`: `24, 37, 86, 88, 90`; `h`: `32, 39, 71, 73, 75`; `i`: `44, 47, 76, 78, 80`).
- **Doubled-`u` convention (`w = uu`):** German `w` has no dedicated row; the clerks consistently encipher `w` as two `u`-homophones (`11, 15, 28, 92, 94`), e.g. `11.92.111.36.28.51.101` = `uuarumb` (*warumb*), `92.28.7.23` = `uuas` (*was*), `28.94` in `Schuueden` (*Schweden*).
- **Overbarred plain numerals:** On `P84L_L21`, `100` carries a heavy horizontal overbar (`100̄`) to mark the plain numeral **100** (*100 tausendt reichsthaler*) rather than cipher code `100 = e`.
- **Umlauted numerals:** Occasional vowel codes carry two superscript umlaut dots (`62:`, `41:`, `33:`, `9:`, `7:`, `115:`, marked with `:` in transcriptions).

## Method & blind solve (zero-anchor Class A)
- A pure zero-anchor simulated-annealing solver (`40` restarts × `2M` steps, 17th-century German 3-gram + 4-gram model `de17-26-n4.npz` with KL letter-frequency penalty) was run strictly on the `1,838` bare `1..115` training tokens (`083R–084L` and `063L/R`), with **zero anchors** and **zero access to `084R`** or `00057R`.
- On restart 0 alone (35 s), the zero-anchor blind solver broke directly into continuous 17th-century German (`bpt = 3.0428`), independently recovering **20/22 letters (91%)** of the three pencil-glossed words on `00057R` (`dieser` 6/6, `gesandter` 9/9, `uwarumb` 5/7).
- Sixteen remaining low/mid-frequency homophones (`8, 10, 11, 15, 18, 28, 34, 42, 61, 68, 77, 81, 83, 92, 94, 101`) were resolved purely from the training corpus contexts (`083R–084L`, `063L/R`), yielding the **102-code training key** frozen in `verification/key_v1.tsv` — still without ever decoding a single character of `084R`.

## Pre-registered holdout (`verification/`)
- Before decoding `084R`, the 102-code training key (`verification/key_v1.tsv`), the dual-blind reconciled holdout (`transcription_084R.txt`, both blind passes, `holdout_084R.txt`, 464 groups), `PROTOCOL_v1.json`, and the independent German lexicon (`../../chemnitz1631/verification/de_lexicon.txt`, 127,365 words) were frozen with `tools/holdout/freeze.py`, stamped with a **DigiCert RFC 3161** timestamp (`MANIFEST_v1.sha256.tsr`, `2026-12-14T16:03:11Z`), and committed & pushed (`08ace134626`) before running `tools/holdout/measure.py` (`16:03:37Z`).
- **Result (`verification/RESULT_v1.json`):** `lex = 0.8082` vs 200 shuffled-key controls (mean `0.1062`, SD `0.0300`, best `0.1853`, **`0/200` controls at or above real**, **`z = +23.38`**, `p_empirical = 0.005`, bar `0.55`) → **`VALIDATED`**.
- **Post-holdout discovery:** Code `35` appeared once on `084R` (`H21`: `zu attac[35]uiren` = *attacquiren*), giving `35 = q`, added post-holdout to `key.tsv` (while `verification/key_v1.tsv` remains frozen and untouched).
- **RFC 3161 scope:** proves the manifest, blind `084R` transcription, and 102-code training key existed unchanged before `measure.py` ran (`16:03:11Z` vs `16:03:37Z`), not independent human sign verification.

## Transcription doubts
All transcriptions were made by AI language-model readers viewing full-resolution Riksarkivet IIIF scans (`2.1–2.7 MB` per spread); **no human palaeographer has checked the signs**.
- **Held-out `084R` (dual blind transcription):** Two isolated blind AI readers (`transcription_084R_pass1.txt`, `transcription_084R_pass2.txt`) transcribed `084R` independently and agreed on **462 of 464 tokens (99.57%)**. The 2 disagreements were adjudicated visually on 5× crops before applying any key:
  - `H14` tok 10 (`54` vs `51?`): adjudicated `51` (straight `1` with no crossbar, contrasting with triangular `4` in `54` on line `H17`); decodes to *vom* (`92.45.51` = `u-o-m`).
  - `H20` tok 14 (`G` vs `67?`): adjudicated `67` (cursive open `6` sweeping into `7`, matching `67` in `H19` and `H21`); decodes to *neher* (`67.14.39.100.40`).
- **Training pages (`083R–084L`, `063L`, `063R`):** Single-pass AI transcriptions from full-resolution crops. Flagged uncertain digits:
  - `P83R_L04`: `30?` (blotted `30` in *allergnädigsten* — context `t`).
  - `P84L_L03`: `47?` (overwritten `47` in *theil* — context `i`).
  - `P84L_L16`: `78?` (blotted `78` in *ungezweiffelt* — context `i`).
  - `P63L_L13`: `27?` (blotted in *gantz unruhig* — reads `e` where `u` is expected) and `11?` (heavily blotted).
  - `P63L_L18`: `57?` (in *allein* — context `l`).
  - `P63R_L14`: `53?` (in *selbsten* — context `n`).
  - Scribal anomalies kept verbatim: `P84L_L14` `107 = b` in `e[b]pressen`; `P84L_L20` `61 = k` in `kicht` (*nicht*); `P63R_L21` `8 = z` in `hulf[z]u` (*hülffe*).

## Remaining gaps
- Twelve unseen codes in `1..115` (`3, 5, 16, 20, 31, 38, 48, 49, 72, 74, 103, 104`, belonging to rare letters `j, k, p, q, x, y`) - blocker: open-codes; need more pages of this cipher (`058`, `060`, `064`) to attest them.
- Rare 3-digit nomenclator codes `219`, `220`, `900` on `063R` (proposed from context as *Fürst Rákóczi*, *Schweden*, *Frankreich*) - blocker: too-short; each rests on `1–4` occurrences in `063R` only.
- Other bare cipher pages in `R0001382` (`00058`, `00060`, `00064` in this same key; plus the Franco–Transylvanian treaty on `00035–00041`, Rákóczi's son on `00079–00080`, and Rákóczi's Holíč letter of 28 July 1645 + reply on `00086–00088`) - blocker: not-attempted; ready for follow-up work.
- Prior art in print (Sándor Szilágyi, *Actes et documents pour servir à l'histoire de l'alliance de George Rákóczy...*, Budapest 1874, p. 319 — referenced by a 19th-century pencil note on `R0001382_00065`) - blocker: not-attempted; Szilágyi (1874) was not opened, so a 19th-century print of part or all of this dossier or its key is not ruled out and was not used here.
- Human palaeographic verification of the signs - blocker: not-attempted; all transcriptions are AI-reader passes from Riksarkivet IIIF scans.

## Escalation
- [x] siblings: `00063L/R` (Erskein, 2 July 1645) and `00083R–00084L` (Torstenson, 10 July 1645) share the exact `1..115` key; `00084R` held out and validated independently (`z = +23.38`).
- [x] clear-pages: clear-text context on `00003` (Torstenson's memorial carried by Prince Charles Gustav), `00057`, `00063–00064`, `00083–00084` read to establish dates, senders, and historical setting; pencil glosses on `00057R` (3 words) were NOT used in the blind solve.
- [x] known-keys: checked against `targets/rakoczi1644` (`R0003533`, different system with `+8` homophones and zodiac signs) and `targets/transylvania1645` (different system).
- [ ] print: web searches confirmed Sándor Szilágyi (1874), *Actes et documents* (Budapest, MHH Diplomataria XXI), referenced on `R0001382_00065` ("sid. 319"), but the 1874 volume itself was not opened to verify whether `Bil. N:o 15` or `Bil. N:o 26` are printed deciphered there.
- [x] key-rebuild: zero-anchor blind simulated annealing (`de17` 4-gram) recovered the `1..115` homophonic table directly from ciphertext only.
- [ ] retry: remaining bare pages of `R0001382` (`058`, `060`, `064`, `035–041`, `079–080`, `086–088`) left for follow-up.
