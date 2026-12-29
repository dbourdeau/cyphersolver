# neri1871: A. Neri, Guadalajara, to the Minister of War, 18 February 1871 (Catalogue #13023)

Status: **in progress** (`read in part`: 33 of 35 tokens = 94.3% mapped blindly by Minister Romero's independent key from `exp. XI/481.4/10846` p. 16; yields *"tiene aquí [?] ya = [Za]catecas [?]e Aguascal[i]ente[s]"*; 2 tokens `322` and `15` remain open and 2 telegraph slips `40->49`, `9->8` occur in *Aguascalientes*; 5,000-trial Spanish trigram permutation control: `Z = +4.11`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/10846`, PDF p. 30 (target) and p. 16 (contemporary interlinear decipherment of Minister Romero's key), via Memórica México.
- **Image conditions:** Clean calligraphic telegraph copy; linked by URL and SHA-256 in `sources.tsv`.

## Cipher System & Independent Key Derivation
- **System:** Numerical substitution (`Clave del Sr. Ministro Romero`), dot-separated without word divisions. All 22 entries in `key.tsv` were extracted strictly from General Ramón Corona's 24 January 1871 telegram on PDF p. 16, which carries a contemporary pencil interlinear decipherment (*"Suplico nada se resuelva por U. en contra G. de la Cadena hasta que yo informe"*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 22 plaintext values in `key.tsv` evaluated on the 33 mapped tokens (33 characters) under `lang/lexicons/es.json.gz`: real = `-8.2272`, null = `-11.7362 +/- 0.8532` (max `-8.7171`), **`Z = +4.11`**, **`0/5000`** hits (`p = 0.00000`).

## Transcription doubts
- **L1 token 10 (`322`)** — clearly written `322.` on p. 30 (possibly run-together `32. 2.` = *de* or a word/number code); left unmapped in `key.tsv`.
- **L2 token 8 (`15`)** — clearly written `15.` between *catecas* and `2. 21.` (*e a*); not attested on p. 16; left unmapped in `key.tsv`.
- **L2 tokens 18 (`40`) and 23 (`9`)** — attested on p. 16 as `o` and `f` (*informe*), but stand in *Aguascalientes* where `49` (`i`) and `8` (`s`) are expected (1-digit telegraph slips).

## Remaining gaps
- `322`, `15`, the start of [Za]catecas and two slips in Aguascalientes - blocker: no-key-material; 322 and 15 do not occur in the deciphered telegram on p. 16

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up).
- [x] Extracted 22-entry key independently from `AHSEDENA XI/481.4/10846` p. 16 contemporary interlinear decipherment and applied blindly to p. 30 (250 DPI crop verified).
- [x] Verified mechanical replay (`_replay.py --check`, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +4.11`, `0/5000`).
