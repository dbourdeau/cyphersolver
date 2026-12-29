# Adam Ludwig Lewenhaupt (Riga) to King Charles XII, 7 April 1707 (Riksarkivet *Livonica II*, `R0000913`)

**Archive:** Riksarkivet (Stockholm), *Livonica II*, *Skrivelser från guvernörer i Riga 1706–1709*, `SE/RA/2402/2402.1/C/III/122`, digital volume `R0000913`, images `00181R`–`00186R` (nine-page unglossed cipher original, signed *"Riga d. 7 Aprilis Ao 1707 — Adam Lewenhaupt"* on `00186R`), followed in the same volume by a contemporary interlinear-glossed chancery duplicate (`00187R`–`00190`). Uncatalogued; not in DECODE.

## Summary & Connection to `targets/lewenhaupt1706`

This dispatch uses the **exact same 795-code bilingual Swedish/German nomenclator (`1–795`)** previously studied on King Charles XII's outgoing Swedish letters to Lewenhaupt in `targets/lewenhaupt1706` (Uppsala UB `F 470`, 1706–1707)—where the 286-code key had remained unvalidated at the programme's bar (`v1` and `v3` failed; `v2` passed only a lowered threshold; 12 codes left doubtful).

Applying `lewenhaupt1706/key.tsv` to the unglossed opening spreads `00182`–`00183` (`1,066` numeric groups) immediately covered **93.2% (`994/1,066`)**, revealed the bilingual word-slot correspondence (Swedish `fiende`/`icke`/`med`/`och` = German `feind`/`nicht`/`mit`/`und`), **corrected 6 structural errors** in `lewenhaupt1706/key.tsv` (`10=ck`, `52=h`, `82=bi` [formerly marked null], `162=mu` [formerly `den`], `227=wu` [formerly `kommit`], `371=lich`), and recovered **33 new codes** (`319` total in `key.tsv`).

Before opening the virgin spread `00185L`–`00185R` (or `00188`–`00190`), we pre-registered `verification/key_v1.tsv` and an independent German lexicon (`verification/lexicon_de_v1.txt`, derived from `lang/lexicons/de.json.gz`) under a DigiCert RFC 3161 timestamp (`KEY_FREEZE_v1.sha256.tsr`, `2026-12-15T15:41:51Z`). Two independent blind readers then transcribed the unglossed virgin spread `00185L`–`00185R` (`503/509 = 98.82%` exact agreement; all 6 disagreements conservatively masked as `?`). One-shot measurement with `tools/holdout/measure.py` (DigiCert RFC 3161 stamped `MANIFEST_v1.sha256.tsr`, `2026-12-15T15:52:33Z`) achieved:

- **Coverage:** `94.50%` (`481/509` total slots; `481/503 = 95.63%` of consensus groups)
- **Lexicon score:** `0.6369` (threshold `0.45`, bar `0.4935`)
- **Shuffled-key controls (`n = 200`, seed `20261215`):** best `0.2935`, mean `0.1754`, SD `0.0404`
- **Significance:** **`z = +11.43`**, `0 / 200` controls at or above (`p_empirical = 0.005`) -> **`VALIDATED`**

## Historical Content

Lewenhaupt opens in German plaintext (`00181R`–`00182L`) by explaining that he must write in cipher because Russian forces have intercepted the post around Danzig and captured a letter from King Stanislaus to Prince Wiśniowiecki. In cipher he then reports:

1. **Enemy buildup at Dünaburg (`00182L`–`00182R`):** Russian forces have established a base at Dünaburg (*Daugavpils*) with Cossacks, Tatars, and infantry regiments reinforced daily from Polotsk and Mogilev, assembling river barges (*Strusen* and *Pramen*) up the Dvina to attack Riga's field troops and the city itself at the first spring grass. Severe shortages force Lewenhaupt to disperse his troops despite the danger.
2. **Encirclement of Polish Livonia and Lithuania (`00183L`–`00183R`):** Regiments from Viborg have filled Polish Livonia up to Pskov, while General Zawisza reports Muscovites marching through Lithuania toward Vilnius; anticipating simultaneous attacks from all sides, Lewenhaupt plans to pull key regiments and battalions (including his own and Stahl's) into Riga as soon as the ice leaves the Dvina.
3. **Personal bankruptcy & Polish-Lithuanian intrigue (`00185L`–`00185R`, virgin holdout):** To re-equip the stripped Åbo County Regiment (*Åbolehnschen Regiments*), Lewenhaupt must pledge his own meager property (*Armuth*) to Riga burghers. Meanwhile Field Hetman Sapieha is marching from Tilsit into Samogitia, and Prince Wiśniowiecki has sent notice of his reconciliation with the Sapieha house—to which Lewenhaupt replies that Wiśniowiecki must publicly declare himself and strike the Muscovites like Śmigielski before receiving Swedish support.

## Files

- `key.tsv` — Exact 319-entry pre-registered German table (`verification/key_v1.tsv`).
- `key_v2.tsv` — the key used for the reading since 29 December 2026: `key.tsv` with 26 added and 8 changed values (345 entries); `word_ledger.tsv` — one row per cipher word (717 of 742 read).
- `transcription_{00182,00183,00185}.txt`, `decryption_*.txt`, `reading_*.md`, `translation_*.md` — Full texts for spreads `00182` (511 groups), `00183` (555 groups), and virgin holdout `00185` (509 groups).
- `verify_replay.py` — Verifies `key.tsv == verification/key_v1.tsv` and replays all 3 spreads (`0` mismatches).
- `verification/` — Two-stage DigiCert RFC 3161 pre-registration (`KEY_FREEZE_v1.sha256` + `.tsr`, `MANIFEST_v1.sha256` + `.tsr`, `PROTOCOL_v1.json`, `holdout_00185.txt`, `lexicon_de_v1.txt`, `RESULT_v1.json`).
- `NOTES.md` — Six structural key corrections to `lewenhaupt1706`, 33 new codes, post-measurement observations on `00185`, impact on `lewenhaupt1706` Letter 119, and `## Transcription doubts`.
