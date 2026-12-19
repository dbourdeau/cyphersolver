# Independent Verification & Fuller Reading: `targets/biglia1565` (Catalogue 1338)

**Target:** `targets/biglia1565` — Melchiorre Biglia (Vienna) → Rome, Biblioteca Ambrosiana, `Trotti 22`, `cc. 6v–7v` (Nov–5 Dec 1565)  
**Images:** Biblioteca Ambrosiana IIIF v3 (`https://digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/49/7f/41/0b02da8280497f41.json`, canvases 24–26; no images reproduced here per repository policy).  
**Attribution:** **Feng-Yi (Hamilton) Wang** (`agp1p7`, with Antigravity AI agents, Dec 2026) — independent verification and key/diacritic correction.

> **Status of Letter 1 (`fol. 6v` – `7r` l. 27): UNPUBLISHED.**  
> Letter 1 was first read by Brice Dudout and held back from publication. The transcription and preliminary automated reading in this folder (`letter1_transcription.txt`, `letter1_reading.md`) remain explicitly marked **unpublished** pending Brice Dudout's review and permission, and are not counted as a completed reading under the project's bar.

---

## Summary of Contributions

This folder provides an independent, ciphertext-only verification of `targets/biglia1565` (originally contributed by Brice Dudout on 29 Oct 2026) together with **five substantive additions/corrections**:

1. **Overhead Dot System (`diacritics: used = true`):** 4x IIIF zoom inspection confirms explicit black ink dots above digits in Sinonimi and syllabic codes (`9'7=che/chi`, `5'9=qua`, `6'9=que`, `1'9=per`, `4'9=non`, `30'/3'0=questo`, `40'/4'0=quel/quello`, `1'1=N.S./Papa`, `2'1=Imperatore`, `8'7=connubio`, `1'5=Turco`, `9'4=pace`, `4'5=V.S.`). See [dotted_places.md](./dotted_places.md) for every checked dotted occurrence by manuscript line, token index, and digit column.
2. **Correction of `1'1` vs. `2'1` Referent Inversion:** Because `2'1` carries an overhead dot, it is distinct from undotted `21` (`se`). In Letter 2, dotted `2'1` appears five times (`7r43`, `7v02`, `7v14`, `7v16`, `7v20`), where it was previously read as `se` and `1'1` was labeled `S.M.` (Emperor). Cross-checking Letter 1 (`6v01–06`) and the 4x dot crops indicates **`2'1` = Emperor Maximilian II (`Imperatore / S.M.`)** and **`1'1` = Pope Pius IV (`N.S. / Papa`)**.
3. **Syllable `6'9 = que` & Exact Date (`5 Dec 1565`):** Confirmed in `6'937` (`quello`, `7v09` tok 4, resolving `‹…›`), `6356'9` (`dunque`, `7v09` tok 12, correcting `fundo`), and both occurrences of `1456'9` (`c-i-n-que = cinque`, `7v23` tok 4 & tok 9), directly reading **`vienna alli cinque di decembre del sesanta cinque` (5 December 1565)** (with `6934 = quelli` also on `6v21` tok 4).
4. **Key Architecture & Terminal Consonant Nulls (`1886`, `10869`):** Identifies the cipher as a **10-digit paired-letter cipher** (`Cifra a dieci numeri` with *non usare doppie*, same Pius IV secretarial family as Meister 1906 Key 26), resolves 11 of 19 `‹…›` gaps in Letter 2 (see [audit_vs_dudout.md](./audit_vs_dudout.md)), and identifies `1886` (`7v22`) and `10869` (`7v23`) as pure-consonant terminal nulls (`1,0,8,6,9`, zero vowels).
5. **Unpublished Letter 1 (`fol. 6v` – `7r` l. 27, 72 lines):** Independent transcription (`letter1_transcription.txt`) and preliminary automated reading (`letter1_reading.md`), kept marked **unpublished** for line-by-line comparison by the maintainer.

---

## Archival Reference: Aloys Meister (1906)

- **Primary structural parallel — Meister 1906, p. 252** (*Die Geheimschrift im Dienste der päpstlichen Kurie*, section *Chiffrenschlüssel aus dem Vat. Arch.*, Pius IV, **Key 26**, `[1565.] Col cardinal San Sisto legato in Spagna`):
  - Paired-letter 9-digit alphabet (`al es im ot un bg cp df rz` + `et con`), double-digit word/sinonimo separator (`Nulla 55`), and 2-digit dotted `Sinonimi` (`Nostro Signore`, `Imperatore`, `Che, Chi`, `Per, pur`, `Non`, `Qua`, `Que`, `Qui`, `Quest`, `Quell`, etc.).
  - Exact wording on **p. 252**:
    > *"Nel fine d'ogni dittioni et d'ogni Sinonimo mettere la nulla ma non ne in principio ne in fine della linea."*  
    > *"Avvertire di mettere i punti dove vanno."*
- **Companion Pius IV secretarial rules (*no double letters* and *terminal pure-consonant nulls*)** appear in the same *Pius IV* section of Meister 1906 on sibling paired-letter keys:
  - **Key 7 (p. 234):** *"Avvertire di mettere li punti dove vanno, nel fine di tutto lo scritto in cifra mettervi quattro o sei numeri rappresentanti le consonanti, che in illo loco serviranno per nulle."*
  - **Key 9 (p. 239):** *"Non usare doppie. Nel fine di tutto lo scritto in cifra mettervi quattro o sei note rappresentanti le consonanti che quivi serviranno per nulle. Avvertire di mettere i punti dove vanno."*
  - **Key 10 (p. 240):** *"Non usar doppie. ... Avvertire di mettere i punti dove vanno. ... Nel fine di tutto lo scritto in cifra mettasi tre o quattro note rapresentanti le consonanti che li serviranno per nulle."*
  - **Key 12 (p. 242):** *"Non usare doppie. Nulla 55, ma non metterla mai in principio ne in fine della linea ma si bene in fine di ogni dittione et d'ogni sinonimo. In fine di tutto lo scritto in cifra mettervi quatro o sei note rappresentanti le consonanti che quivi serviranno per nulle. Avvertire di mettere i punti dove vanno."*

---

## Reproducible Code & Replay (`scripts/`)

All measured numbers and `decryption_full.txt` are reproducible directly from the files committed in this folder (`key.tsv`, `letter1_transcription.txt`, `letter2_transcription.txt`, and `scripts/`):
- `scripts/it_words.txt` — base 16c Italian word-frequency list (~8,000 entries, tab-separated `word\tfreq`), compiled from public-domain 16th-century Italian texts (Machiavelli's *Il Principe* and 1536 papal diplomatic prose, normalized for doubled consonants); released under **CC0 1.0 / Public Domain**.
- `scripts/SolveBigliaPaired.cs` — multi-core C# simulated annealing solver & synthetic control.
- `scripts/validate_and_read.py` — self-contained Python validator & replayer (loads `key.tsv` directly, runs the `fol. 6v` structural test of the ten pairs against 1,000 random balanced keys, and reproduces `decryption_full.txt` from `key.tsv` + `letter*_transcription.txt`).

### Commands & Seeds

```bash
# 1. Replay decryption_full.txt from key.tsv + letter*_transcription.txt and run fol. 6v structural test (from repo root)
python targets/biglia1565/agp1p7_audit/scripts/validate_and_read.py

#    Or verify byte-for-byte match without overwriting:
python targets/biglia1565/agp1p7_audit/scripts/validate_and_read.py --check

# 2. Synthetic control (Meister Key 26, 450 words, data seed=42, SA 8 threads seedBase=777)
#    Compile with csc / mcs / dotnet and run:
./SolveBigliaPaired --control

# 3. Real cipher key recovery on fol. 7r + 7v (fol. 6v held out; SA 12 threads seedBase=2026)
./SolveBigliaPaired --nodoubles
```

### What Is Measured vs. What Is Read by Eye

**Measured (mechanically reproduced by script):**
- **Synthetic Control (`SolveBigliaPaired --control`, seeds `42` & `777`):** Recovers **21/21 letters (100.0%)** of Meister 1906 Key 26 on 450 encrypted Italian words.
- **Structural Test on `fol. 6v` (`scripts/validate_and_read.py`, `seed=2026`):** Ten-pair key from `key.tsv` evaluated on `fol. 6v` (`271` undotted tokens of 3+ digits against `scripts/it_words.txt` only, no extras): **`172/271 (63.47%)`** vs. 1,000 random balanced keys (mean **`6.26%`**, std **`3.31%`**, max **`20.66%`**), **`Z = 17.27`** (structural test of the ten pairs against random keys, not a formal blind hold-out).
- **Automated Dictionary Coverage & Mechanical Replay (`scripts/validate_and_read.py` → `decryption_full.txt`):**
  - Letter 2 (`fol. 7r` l. 33 – `7v` l. 23): **`396/413 (95.9%)`** dict-covered (4 dotted-open, 13 unresolved).
  - Letter 1 (`fol. 6v` – `7r` l. 27, **unpublished**): **`685/793 (86.4%)`** dict-covered (16 dotted-open, 92 unresolved; automated coverage count only, not a completed reading).

**Read by eye (palaeographic & historical inspection against 4x IIIF crops):**
- **Transcription & overhead dot positions** (`letter1_transcription.txt`, `letter2_transcription.txt`, `dotted_places.md`): digit strokes and overhead ink dots read directly from Ambrosiana IIIF canvases 24–26.
- **Historical referent & gap interpretation** (`audit_vs_dudout.md`, `letter1_reading.md`): the `1'1` (Pope Pius IV / `N.S.`) vs. `2'1` (Emperor Maximilian II / `Imperatore`) referent correction, the 11 Letter 2 `‹…›` gap resolutions, and the normalized Italian prose / English glosses in `letter1_reading.md`.
