# Catalogue #9170 — SWET Funkspruch Nr. 544 (18 June 1921, 21-Column Order `076`)

**Now read on two copies: 69 of 71 words (97.2%), date 18 June 1921.** The second copy (PDF p. 40) was found by Vincent Johansson (issue #4571); see NOTES.md. The text below describes PDF p. 93 alone, whose heading has "08 juni 1921".

**Target slug:** `swet1921no544`  
**Catalogue ID:** `#9170` (`D=3, S=2`, `first_break: true`)  
**Archival source:** CAW-WBH (Central Military Archives — Military Historical Bureau, Warsaw), NDWP Division II, `I.301.8.660` part 1, PDF p. 93 (forwarding docket `L 328`)  
**Route:** Yuri Lutovinov (`luti inoff`, Berlin, via Nauen) → Georgy Chicherin / Andrei Lezhava / copy Ignaty Yakubovich (Moscow)  
**Cipher system:** Soviet 1921 SWET — frozen Russian 90-cell dinome table (`targets/swet1921/key.tsv`, unchanged) + **21-column transposition Order `076`** (absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`; previously published in merged sibling targets `targets/kopp1921no313` `#9079` and `targets/lutovinov1921no191` `#6486` by `agp1p7`, PR `#3095`, 22 Dec 2026).

---

## Summary of Results

- **First break of virgin Catalogue `#9170` (`first_break: true`):** Explicitly listed as `not read` on David Oranchak's Dec 21, 2026 SWET table (where its order was mislisted under `new 063 (9091)`), and still open in `catalogue.json`. Here we independently recover 21-column **Order `076`** (`[0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]`, matching `targets/kopp1921no313` and `targets/lutovinov1921no191`), resolve `#9170`'s three intercept anomalies mechanically from its own 25-group counters without inventing a single digit from sense, and cross-verify Order `076` across both sibling intercepts (`#9079` and `#6486`).
- **Reading & historical content:** Lutovinov writes to Deputy People's Commissar for Foreign Trade **Andrei Lezhava** (copy to **Ignaty Yakubovich**, routed via **Georgy Chicherin**), citing wires of 24 May (No. 909) and 26 May (Nr. 117-A) and negotiations with **Leonid Krasin** in Berlin: Moscow refused entry visas to foreign/German fur merchants because Soviet furs will be sold abroad and at international auctions (trial consignments already arriving in Germany), making preliminary inspection in Russia superfluous; after lengthy talks yesterday, the fur merchants themselves abandoned the trip (*"Continuation follows."*).
- **Verbatim word & pair share:** **61 / 71** Russian cipher words stand whole verbatim (**85.92%**, `read_share = 0.859`, 10 holes); **273 / 278** dinomes mapped (**98.20%**; all 5 `?` stem solely from the short 4-char sheet group `6106 -> 6?106` and the counter-proved missing group `?????` at `00075+15`).
- **Zero-leakage external controls (`targets/swet1921/dvp.u32.gz`, frozen `key.tsv`):**
  - **Primary `#9170` (`556` digits / `278` pairs):** observed DVP **`+1.022951`** (`+1.041686` over 273 mapped pairs), **`0 / 210`** improving 2-opt swaps | Ctrl 1a (`5,000` random `w=21` orders): `0/5,000`, **`z = +23.23`** | Ctrl 1b (`5,000` shuffled CTs): `0/5,000`, **`z = +23.72`** | Ctrl 2 (`20` SA refits `48 × 25,000`): `0/20`, **`z = +58.97`** (`mean -0.916057`, `max -0.852641`).
  - **Sibling cross-check #1 (`#9079`, `targets/kopp1921no313`, `420` digits / `210` pairs, `210/210` mapped):** observed DVP **`+0.701530`**, **`0 / 210`** improving 2-opt | Ctrl 1a `0/5,000` **`z = +18.50`** | Ctrl 1b `0/5,000` **`z = +19.18`**.
  - **Sibling cross-check #2 (`#6486`, `targets/lutovinov1921no191`, `128` digits / `64` pairs, `64/64` mapped — *"Viking"* spy warning):** observed DVP **`+1.045962`**, **`0 / 210`** improving 2-opt | Ctrl 1a `0/5,000` **`z = +11.40`** | Ctrl 1b `0/5,000` **`z = +11.65`**.

---

## Reproducing & Verifying

```bash
python replay.py /path/to/cyphersolver_repo
python control.py /path/to/cyphersolver_repo
```

`replay.py` requires only Python 3 standard library + `numpy` and exits `0` iff Order `076` is absent from `pool.tsv`/`catalogue.tsv`/`orders.tsv`, all indicators match (`a = b = 076`, `c = e = 556`, fill `4`), the mechanical Order `076` decryption matches `decryption.txt` byte-for-byte, and the external Russian DVP score reproduces `+1.022951`.

## Package Contents

- `transcription.txt` — verbatim scan-direct transcription of CAW-WBH I.301.8.660/1 p. 93 (125 typed tokens, zero sense edits)
- `order_076.txt` — 21-column transposition Order `076` (0-based and 1-based readout order)
- `key.json` — structured key, indicator, alignment, and sibling cross-check summary
- `decryption.txt` — raw mechanical plaintext output via frozen `targets/swet1921/key.tsv`
- `reading.md` — segmented Russian reading, 10-hole inventory, and historical notes
- `translation_en.txt` — full English translation
- `replay.py` — standalone zero-leakage replay verifier (stdlib + `numpy`)
- `control.py` / `control_results.json` — Numba external controls (Ctrl 1a, 1b, 2 + sibling `#9079` & `#6486`)
- `NOTES.md` — visual scan audit, `## Transcription doubts`, alignment provenance, and prior-art disclosure
- `profile.json` — Cyphersolver target metadata (`schema_version: 1`)
- `CITATION.cff`, `LICENSE.txt`, `SHA256SUMS.txt` — citation, CC BY 4.0 license, and SHA-256 manifest

## Credits

- **First decipherment of `#9170`, scan audit, mechanical alignment, reading, translation, and external controls:** João Costa (`joaocpst-code`) assisted by Antigravity (Gemini Neon).
- **Frozen SWET Russian dinome table, decimal table, contacts, and DVP model:** `vandergalien` (`targets/swet1921/`).
- **Prior publication of 21-column Order `076` in Cyphersolver:** Feng-Yi (Hamilton) Wang (`agp1p7`, merged `targets/kopp1921no313` `#9079` and `targets/lutovinov1921no191` `#6486`, PR `#3095`, 22 Dec 2026) and David Oranchak (`oranchak`, Dec 21, 2026 SWET table and companion transcripts; marked `#9170` itself as `not read`).
- **Archival scan & catalogue pointers:** Polish Central Military Archives (`caw-wbh`, I.301.8.660/1 p. 93) and `bourdeau` (catalogue entry `#9170`).
