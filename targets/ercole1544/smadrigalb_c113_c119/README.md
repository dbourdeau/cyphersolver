# ercole1544: Independent blind transcriptions and continuous readings of c. 113r (letter 1) and c. 119r (letter 6)

Catalogue 1554 (Biblioteca Estense Universitaria, Modena, *Autografoteca Campori*, Lettera G, Gonzaga, Ercole, sfasc. I, cc. 113–120):
- **Letter 1 (`c. 113r`):** 287 of 313 word units verbatim from our settled transcription (**91.7%**), of which **235 / 313 (75.1%)** are **sure** under the strict two-transcription rule (both our transcription and WAINUT's published transcription agree on every non-null sign).
- **Letter 6 (`c. 119r`):** 148 of 159 word units verbatim from our settled transcription (**93.1%**), of which **125 / 159 (78.6%)** are **sure** under the strict two-transcription rule.

Contributor: **Sergio Madrigal Bermúdez** ([`smadrigalb`](https://github.com/smadrigalb)), with AI assistance from **Antigravity / Gemini** (Google DeepMind), 30 December 2026.
License: **CC BY 4.0** (texts, transcriptions, readings, translations); **MIT** (`build.py` and verification scripts). No archival images from the Biblioteca Estense Universitaria or Biblioteca Apostolica Vaticana are redistributed here.

## Relationship to prior work in `targets/ercole1544`

- **Key:** WAINUT (`LcCompany`), as published in `targets/ercole1544/key.tsv` and `key_frozen.tsv`, plus Andrew Aymeloglu's additions in `aymeloglu/key.tsv` (`55 = ben`, `15 = mm`, `21 = uu`, `L^22 = Stato di Milano`, `95 = pace`) and `opus56_c117/key_values.tsv` (`L^o = Imperatore`).
- **Counting & verification methodology:** Follows Brice Dudout's strict two-transcription "sure" rule and `opus56_c117/build.py` (deterministic character-by-character alignment with zero unmarked departures).
- **New in this submission:**
  1. **Truly blind pass 1** of both `c. 113r` (`blind_pass1_0113r.txt`, SHA-256 `58d9dd8e9ecff1aa...`) and `c. 119r` (`blind_pass1_0119r.txt`, SHA-256 `f2aec0bfef57234c...`) transcribed directly from native-resolution Estense IIIF strips *before* opening WAINUT's published transcriptions or running key decoding.
  2. **2,000-trial permuted-key controls** on the frozen blind pass 1 (pure single-letter signs only, zero nomenclator/doubles assistance):
     - `c. 113r` blind pass 1: Italian 4-gram LL/char = `-2.6705` vs null `-3.9954 ± 0.1080`, **`z = +12.27`**, **`0 / 2,000`** exceedances.
     - `c. 119r` blind pass 1: Italian 4-gram LL/char = `-2.6151` vs null `-4.0532 ± 0.0934`, **`z = +15.40`**, **`0 / 2,000`** exceedances.
  3. **Verification of the Duke of Orléans reading on `c. 113r` (`A04`):** `NOTES.md` explicitly flagged the Duke of Orléans marriage proposal as unverified. Re-inspection of 3x–6x Estense IIIF crops confirms `xyqhpnqbeyxraf` = *il duca d'Orliens* directly in the ink.
  4. **Exact dating and archival provenance of `c. 113r` (7 & 24 November 1543, enclosed in Ercole Gonzaga's dispatch of 9 January 1544):** In BAV, `Barb. lat. 5792, f. 7v` (9 January 1544), Ercole explicitly tells Ferrante: *"A corroboration di questo mando a V. Ecc.a copia d'una l[ette]ra della moglie di Pierluigi scritta a suo fr[ate]llo pervenutami alle mani per ottima via, & alcuni pochi avisi di Francia."* Crucially, Ercole did **not** copy the enclosure into his outgoing register — so **`c. 113r` survives solely in cipher at Modena**, with no clear-text minute in `Barb. lat. 5792`.
  5. **Resolution of the unexplained `z5` group (`NOTES.md`, `H15`):** On `c. 119r` (`H15`), the group previously transcribed `z5` (*"del negotio de la [z5] et massime Salviati"*) is **`95 = pace`** (matching Aymeloglu's `95 = pace` from `B174v13/BAV f. 6v`). This is independently confirmed by BAV, `Barb. lat. 5792, f. 8v` (9 January 1544), where Ercole thanks Ferrante for replying *"circa il negotio n[ost]ro della Pace"* and notes he forwarded the reply to **Cardinal Salviati**. That also dates `c. 119r` tightly to **late December 1543 – early January 1544** (just before Ferrante's reply arrived by 9 January 1544). Survey of `Barb. lat. 5791` (ff. 185v–190v, mid–late Dec 1543) and `Barb. lat. 5792` (ff. 1r–21r, Jan–Mar 1544) found no clear-text minute of `c. 119r`.
  6. **Additional code findings:**
     - **Second attestation of `21 = uu`:** `A09` reads `21 byr` = *uuole* (*vuole*), confirming Aymeloglu's single prior attestation (*hauuta*, `B174r`).
     - **`L^7` (proposed `[?Re di Franza]`):** Clearly legible at `A08` (blotted `L` with crisp `7` above, previously `L^?`) and `A22` (`il L^7 non ha laudato`), matching Aymeloglu's note on `L^2` (*"superscript may be 7"*).
     - **`L^8` (proposed `[?Imperatore]`):** Clearly legible at `A23` (*al figliuolo del L^8*) and `H11` (Count Filippo's offer of the investiture of Mirandola *a nome del L^8*).
     - **`L^3` (left open):** Sovereign giving his eldest daughter (*la sua primogenita*) to the son of `L^8` (`A23`; historically consonant with King John III of Portugal marrying his eldest daughter Maria Manuela to Prince Philip of Spain on 12 November 1543, twelve days before the 24 November France report, though left open pending an independent attestation).
     - **`29` (left open):** Appears once after initial null `24` before *copia* (`A01`); likely a null.

## Files

| File | Description |
|---|---|
| `blind_pass1_0113r.txt`, `blind_pass1_0119r.txt` | Frozen raw pass-1 blind transcriptions before opening WAINUT files or decoding |
| `blind_hashes.sha256` | SHA-256 hashes of the frozen blind pass-1 files |
| `transcription_0113r.txt`, `transcription_0119r.txt` | Settled independent transcriptions after 3x–6x Estense IIIF crop checks |
| `decryption_0113r.txt`, `decryption_0119r.txt` | Unedited key output generated by `build.py` |
| `reading_0113r.md`, `reading_0119r.md` | Continuous Italian readings with strict editorial marks |
| `editorial_0113r.md`, `editorial_0119r.md` | Complete table of every departure from the key's raw output |
| `translation_0113r.md`, `translation_0119r.md` | English translations mirroring all holes and marks |
| `key_values.tsv` | Values used, proposed, or left open beyond `base_key.tsv` |
| `reading_source_0113r.txt`, `reading_source_0119r.txt`, `build.py` | Source files and deterministic zero-dependency verifier/builder |
| `base_key.tsv`, `base_transcription_0113r.txt`, `base_transcription_0119r.txt` | Unchanged copies of WAINUT's published files used by `build.py` |

Run `python3 -I build.py` inside this folder to regenerate and verify zero unmarked departures.
