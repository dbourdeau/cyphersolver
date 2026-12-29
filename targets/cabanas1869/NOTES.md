# cabanas1869: Colonel Lorenzo Cabañas, San Fernando, to General Mariano Escobedo, two letters in a private step-of-3 cipher, June–July 1869 (Catalogue #13035)

Status: **read** (182 of 185 cipher words = **98.4%** exact; 825 of 828 cipher tokens = **99.6%** exact with 3 single-token scribe slips bracketed; 5,000-trial Spanish character-trigram permutation control: `Z = +18.40`, `0/5000` random keys match or beat the real key).

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico2/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 3, PDF pp. 213–214 (f. 01528, dated San Fernando, 17 June 1869) and vol. 4, PDF pp. 29–31 (ff. 00615–00616, dated San Fernando, 19 July 1869), via Memórica México.
- **Image conditions:** Crisp cursive ink on blue paper. On vol. 4 p. 29, the extreme left binding edge slightly clips the first digit of `24` (*hace*) on line 1 and `54` (*están*) on line 2 (`4` visible in both). Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Structured 1-to-1 monoalphabetic numerical substitution advancing in steps of 3 through the Spanish alphabet in two halves:
  - First half reversed (`a` down to `i`, step `-3`): `45=a, 42=b, 39=c, 36=d, 33=e, 30=f, 27=g, 24=h, 21=i`.
  - Second half ascending (`l` up to `z`, step `+3`): `48=l, 51=m, 54=n, 57=ñ, 60=o, 63=p, 66=q, 69=r, 72=s, 75=t, 78=u, 81=v, 86=y, 89=z`.
- **Full coverage:** While the catalogue's initial screening counted 417 numbers, both letters together contain **828 numbers** (362 in Letter 1 on vol. 3 p. 214, and 466 in Letter 2 on vol. 4 pp. 29–30), all decoded here in full.
- **Historical context:** Writing from San Fernando, Tamaulipas, during the 1869 campaign against rebel forces in Tamaulipas, Colonel Lorenzo Cabañas reports his severely depleted garrison (70 infantry, 15 dismounted dragoons, 10 National Guardsmen), vows to hold *"hasta quemar el último cartucho"*, and warns a month later that rebel scouting parties are probing the town while one of his captains is going blind and the other is ill.

## Scribe Slips & Paleographic Notes
- **L2 (`v3 p. 214`):** `comanfante` (`30=f` slip for `36=d` in *coman[d]ante*); `patruya` (standard yeísta spelling of *patrulla*); `ecsito` and `gefe` (standard 19th-century orthography).
- **L3 (`v4 p. 29`):** First digits of `24` (line 1, *hace*) and `54` (line 2, *están*) are clipped at the left binding edge, leaving `4` visible.
- **L4 (`v4 p. 30`):** `capitanes e esta` (dittography of `33=e`); `creecia` (omitted `54=n` in *cree[n]cia*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 23 plaintext values in `key.tsv` evaluated on all 828 tokens under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.0904`, null = `-9.8012 ± 0.0386` (max `-9.5873`), **`Z = +18.40`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- **L3, tokens 1 and 21 (vol. 4 p. 29)** - read: `24` and `54`; checked: image, decode; the left margin clips the tens digit and leaves `4` visible; the sense (*hace cuatro noches están viniendo*) fixes both.

## Remaining gaps
- None; all 828 tokens across both letters are decoded.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13035` open; hunt draft noted in `PRIOR_ART.md`).
- [x] Transcribed all 828 tokens across both letters from 220 DPI renders of `exp. XI/481.4/14609` vol. 3 p. 214 and vol. 4 pp. 29–30.
- [x] Verified mechanical replay (`0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +18.40`, `0/5000`).
