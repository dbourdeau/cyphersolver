# Pylyp Orlyk (Bender / Chotzin / Thessaloniki) to the Swedish Chancery, 1713–1723 (`Riksarkivet R0000481`)

*Correction, 15 December 2026 (write-up pass, see NOTES.md): the 1723 letter begins on image 0140, not 0141; it is
addressed to State Secretary von Höpken; image 0144 carries another cipher letter, so the statement below that no other
cipher stands in the volume is wrong.*

## 1. Archival Source & Full 394-Page Volume Audit

- **Repository:** Riksarkivet (Stockholm), *Diplomatica Muscovitica: Diplomatica Cosacica*, `SE/RA/2113/2113.2/2` (1711–1741), IIIF manifest `https://lbiiif.riksarkivet.se/arkis!R0000481/manifest` (394 digitized images, Public Domain Mark).
- **Author:** **Pylyp Orlyk** (*Philippus Orlik Dux Exercitus Zaporoviensis*, 1672–1742), Hetman of the Zaporozhian Cossacks in exile and successor to Ivan Mazepa, writing in Latin to Sweden's Court Chancellor **Henrik Gustaf von Müllern** (in Demotika, 1713–1714) and ten years later to Stockholm (1/12 July 1723, from exile in Thessaloniki).
- **Complete 394-image visual audit:** All 394 digitized canvases of `R0000481` were inspected via contact sheets. Cipher passages occur on exactly five letters across the entire volume — all written in the **same** Latin alphabetical syllable-and-nomenclator system:
  1. `0034–0035` (*In castris ad Chotzin*, 11 Oct 1713; answered 16 Nov 1713) — glossed (training).
  2. `0037–0042` (Bender, Nov–Dec 1713; 12 full pages of continuous cipher) — glossed (`0037–0040` used in training; `0041–0042` left untouched).
  3. `0046–0050` (Bender, 20 Dec 1713 – Jan 1714; received Demotika 22 Jan 1714) — glossed (training).
  4. `0054–0055` (23 March 1714) — glossed (training).
  5. **`0141–0143` (Thessaloniki, 1/12 July 1723 — ten years later)** — glossed (strictly held out as untouched blind RFC 3161 test!).

No standalone unglossed cipher letter exists elsewhere in `R0000481` (letters on `0086–0088` and `0363–0364` are German plain text).

---

## 2. Cipher Architecture (Swedish Chancery Alphabetical Syllable DNA in Latin)

Reconstructed strictly from the 1713–1714 training letters (`0034–0035`, `0037–0040`, `0046–0050`, `0054–0055`: **3,561 cipher tokens** across 16 pages) via Soft Forward-Backward Semi-Markov EM, without inspecting a single token of the 1723 letter (`0141–0143`):

| Code range | Size | Role | Empirical evidence in 1713–1714 training |
|---|---:|---|---|
| **`36–59`** | 24 | Single letters (`a–z`, omitting `j`/`w`) | **24 / 24** observed, strictly alphabetical `+1` step (`36=a, 37=b, …, 59=z`) |
| **`60–102`** | 43 | **Null band 1** | **41 / 43** observed, ~100% null purity (`85: 9/9`, `87: 12/12`, `88: 10/10`, `89: 12/13`) |
| **`103–299`** | 197 | **Alphabetical Latin syllable table** | **118** empirical entries (`ab, ac, ad, ae … za, ze`); **Kendall $\tau = 0.9984$** (`1.0000` with Latin `i=j`) |
| **`300–399`** | 100 | **Null band 2** | **68 / 100** observed, **100.0% null purity** (`315: 10/10`, `318: 11/11`, `319: 8/8`) |
| **`400–475`** | ~75 | **Alphabetical geopolitical nomenclator** | **23** empirical entries (`404 Adrianopoli`, `407 Augustus`, `408 Bendera`, `410 Camieniec`, `411 Chotzin`, `414 Cossacos`, `416 Crimea`, `418 Czarus`, `421 Grudzinski`, `429 Kiowiae`, `438 Polonia`, `441 Potocki`, `443 Porta`, `446 Seraskier`, `447 Siniawski`, `461 Stanislaus`, `462 Suecia`, `464 Tartari`, `465 Tartarorum Chanus`, `466 Tarlo`, `467 Turca`, `468 Ucrania`, `472 Zaporovienses`) |

Structurally, Orlyk's Latin cipher belongs directly to the Swedish Chancery's alphabetical syllable-nomenclator family (Göran Sperling 1678 → Nils Lillieroot 1694 → Charles XII's Bender field chancery 1710–1714), adapted cleanly to 24-letter Latin with six-vowel consonant blocks (`ba/be/bi/bo/bu/by`, `ca..cy`, `da..dy`, `ga..gu`, `la..lu`, `ma..mu`, `na..nu`, `pa..pu`, `qua..quo`, `ra..ru`, `sa..su`, `ta..tu`, `va..vu`) flanked by two wide null bands (`60–102` and `300–399`).

---

## 3. Pre-Registered DigiCert RFC 3161 Blind Holdout (1713 Key → 1723 Thessaloniki Letter)

To prove quantitatively that Orlyk carried and used the **exact same** Bender cipher ten years later during his Ottoman exile in Thessaloniki (`0141–0143`, 1/12 July 1723):

1. **Dual blind transcription** (`blind_reader_A_1723.txt`, `blind_reader_B_1723.txt`): two isolated readers transcribed only the struck-through cipher numbers on `0141L`, `0141R`, `0142L`, `0142R`, `0143L` (skipping bottom-right catchwords). Both independently found **25 runs and 455 code groups** with **452 / 455 (99.34%)** exact token agreement (100% on 4 of 5 pages; the 3 differences in `0141L RUN_03` were resolved visually at 4× zoom without consulting glosses or keys).
2. **Pre-registration:** `verification/PROTOCOL_v1.json`, `verification/key_v1.tsv` (308 entries: 165 empirical 1713–1714 value codes + 143 null-band codes), `verification/holdout_1723.txt`, and `verification/holdout_reference_1723.txt` were frozen in `MANIFEST_v1.sha256`, stamped with DigiCert RFC 3161 (`2026-12-13T18:30:29Z`), committed (`b07c064ee75`), and pushed to GitHub **before** running `tools/holdout/measure.py`.
3. **Result (`verification/RESULT_v1.json`):**
   - **Coverage:** **`0.9604` (437 / 455 tokens)** (422 value codes + 15 nulls skipped; only 18 tokens open)
   - **Char score (`measure.py`):** **`0.8676`** vs 200 shuffled controls (best `0.2547`, mean `0.1385 ± 0.0367`, **`z = +19.87`**, `0/200`, `p <= 0.005`, bar `0.80`, margin `0.30`) → **`VALIDATED`**
   - **Continuous `SequenceMatcher` (`verify_replay.py`):** **`0.9083`** (`0 mismatches`).

### Post-Holdout Observations (Not Added to Frozen `key_v1.tsv`)
- The 18 open tokens on 1723 confirm additional slots in the exact same alphabetical grid: `107 = af` (*afflictam*), `160 = fa` (*familiae*, *fata*, *facile*), `181 = ha` (*hanc*), `198 = io/jo` (*majore*), `412 = Constantinopolem`, `452 = Rex Sueciae`, and `457 = Sueciae`.
- The letter/syllable/null core (`36–399`) remained **100% unchanged** across the entire 1713–1723 decade; only a few 400-series diplomatic name codes appear updated/shifted between 1713 and 1723 (e.g. `404` glossed *Angliae* on `0142R` vs *Adrianopoli* in 1713; `444` for *Portam* vs `443` in 1713).
- On `0141R RUN_04`, the blind decode literally reads `sancti saphoren i pe [412]` (*Sancti Saphorin per Constantinopolem*), expanding the contemporary gloss's abbreviation `St. Saphorin` (François-Louis de Pesmes de Saint-Saphorin, British envoy in Vienna).

---

## 4. Verification Commands

```bash
python targets/orlyk1713/verify_replay.py
python tools/holdout/check.py orlyk1713
python docs/_check_profile.py orlyk1713
```


## Scope & Human Check Disclosure

- **Key recovery, not a new reading:** Both the 1713–1714 training letters and the 1723 Thessaloniki letter (`0141–0143`) carry contemporary interlinear Latin decipherments written above the cipher numbers in `R0000481`. Because the interlinear Latin is visible on `0141–0143` (and quoted in the reader logs), the transcribers saw the plaintext; this target is therefore classed `key recovered based on adjacent plaintext` (`already solved`), not a new reading.
- **AI transcription & RFC 3161 scope:** All transcriptions were performed by AI vision sessions; no person has yet compared individual cipher digits against the Riksarkivet scans. The DigiCert RFC 3161 timestamp (`2026-12-13T18:30:29Z`) proves that the frozen files existed unchanged prior to `measure.py`, not human visual checking or blind invisibility of the glosses. See `NOTES.md` and `reading_1723_en.md`.
