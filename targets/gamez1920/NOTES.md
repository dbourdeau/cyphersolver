# Notes — E. Gámez to General Plutarco Elías Calles (Nogales, April 1920)

## 1. Provenance & novelty
- **Archive:** Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT), digitized openly at El Colegio de México (`https://repositorio.colmex.mx/concern/archival_documents/g732df04d`, PDF `https://repositorio.colmex.mx/downloads/44558h98g`).
- **Shelfmark:** Fondo Plutarco Elías Calles, `CFCC_0020_2821`, pp. 2–6 (pencil draft/copy of a partially enciphered telegram; cipher passages on pp. 5–6).
- **Status prior to this work:** Uncatalogued (`catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, `research/hunt_2026-12-23/mexico*/held.json`, and GitHub issues all had zero matches for `gamez`, `g732df04d`, `CFCC_0020_2821`, or `Topolobampo`). No contemporary decryption or gloss appears anywhere in the 7-page file.

## 2. Historical context
Sent from Nogales, Sonora, to General Plutarco Elías Calles at Agua Prieta in April 1920 — right at the outbreak of the **Plan de Agua Prieta** rebellion against President Venustiano Carranza (launched 23 April 1920). General Ángel Flores commanded rebel forces in Sinaloa/Sonora; the intelligence warns of Carrancista amphibious landings aimed at Guaymas and Topolobampo. The sender enciphers only the two passages that would identify his source ("a chief of the intelligence department of this place" — i.e., Nogales) and the source's plea for anonymity ("this gentleman begs me that it not be said that he was giving this information").

## 3. Cipher system & verification
- **System:** Monoalphabetic letter substitution over Spanish (19 distinct ciphertext letters attested across 88 letters in 2 passages; `j` represents both `n` and `ñ` in *senor*).
- **Self-correction confirming the reading:** On p. 5, line 6, after *Un qpmp* (*Un jefe*), the writer wrote `eph` (*dep.*), realized he had omitted *del*, crossed out `eph`, wrote `epu` (*del*), and then wrote `eph ep kjtpuk / zpjykc ep pwtp uozcf` (*dep. de inteligencia de este lugar*).
- **Cross-passage held-out check:** The 14 cipher letters attested in Passage 1 alone cover 44 of the 53 letters (83.0%) of Passage 2, immediately yielding `este sen_r _e ruega _ue n_se dijera _ue el da_a esta inf_r_aci_n`, which uniquely determines the remaining 4 letters (`v=o`, `i=m`, `g=q`, `d=b`).
- **Statistical control (`control.py`):** Against 5,000 random monoalphabetic permutations scored by Spanish unigram + bigram log-likelihood, the recovered key scores `-534.33` vs. control mean `-847.27` (SD `49.28`, best control `-703.54`), giving **`z = 6.35`** (`0/5000` exceedances).

## 4. Transcription doubts
- `kjtpuk` (p. 5, last word): The initial letter is written with a rounded loop resembling `q` (probably a cursive `k` or momentary slip for `k`, as `k` is clear in `intel-i-genc-i-a` and `i-nformac-i-on`).
- `jvwp` (p. 6, line 8, first word): *no se* is written without a word break; the long descender of `f` from `wpjvf` (*señor*) on the line directly above overlaps the right edge of `jvwp`.
- `ekqpfc` (p. 6, line 8, second word): Partially crossed by the `FAPECFT` watermark (`A` leg over the third letter `q`), but 600 DPI grayscale enhancement confirms `e-k-q-p-f-c` (*dijera*), matching the imperfect tense of `ecdc` (*daba*).
- `eph` (p. 5, line 7, first word): `h = p` is attested only here (and in the crossed-out `eph` on the preceding line), reading *dep.* (*departamento*).
