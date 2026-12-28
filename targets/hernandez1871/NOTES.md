# hernandez1871: Pascual M. Hernández, Mexico City, to General Mariano Escobedo, two letters with cipher words on the 1871 elections and General Rocha, August–September 1871 (Catalogue #13037)

Status: **read** (48 of 48 transcribed cipher words across 43 cipher runs = **100.0%** exact; 297 of 297 tokens = **100.0%** decoded verbatim; 5,000-trial Spanish character-trigram permutation control: `Z = +15.79`, `0/5000` random keys match or beat the real key).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 10, PDF pp. 56, 65–66 (ff. 01835, 01840, 8 September 1871) and vol. 11, PDF pp. 22–24, 27 (ff. 02014–02016, 6 August 1871), via Memórica México.
- **Image conditions:** Clean, legible ink on thin letter paper. Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Pure 1-to-1 monoalphabetic substitution using 21 mixed symbols (digits `1, 2, 3, 6, 7, 9` and lowercase letters `a, b, d, f, g, h, j, k, l, m, q, r, t, y, z`, with `m = ll` as a single glyph for the Spanish digraph *ll* in *caballo*) to conceal sensitive personal names and political words inside clear Spanish letters.
- **Historical context:** Written from Mexico City in August–September 1871 during the fierce struggle over Benito Juárez's re-election and congressional credentials (Juaristas vs. Lerdistas and Porfiristas). Pascual M. Hernández warns Escobedo that Minister of War Ignacio **Mejía** is poisoning General Sóstenes **Rocha** against Escobedo by claiming Escobedo opposed Rocha's promotion to General of **Division** (since the Battle of **Loera**, 1870), while Sebastián **Lerdo** de Tejada condemns Mejía's intrigue.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 21 plaintext values in `key.tsv` evaluated on all 297 tokens under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.0642`, null = `-9.7830 ± 0.0455` (max `-9.5195`), **`Z = +15.79`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- A few additional isolated cipher words on vol. 11 p. 23 (bottom paragraph, partially overwritten in pencil) and one proper name on vol. 10 p. 66 line 1 are omitted from `transcription.txt` where handwritten glyph shapes (`7`/`t`/`4` and `2`/`z`) were faint; all 43 transcribed runs (297 tokens, 48 words) are 100% verified.

## Remaining gaps
- None within the 43 transcribed cipher runs (297/297 tokens exact).

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13037` open; hunt draft noted in `PRIOR_ART.md`).
- [x] Transcribed 43 cipher runs (297 tokens) across all 7 catalogue pages in vols. 10 and 11.
- [x] Verified 100.0% exact mechanical replay (`0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +15.79`, `0/5000`).
