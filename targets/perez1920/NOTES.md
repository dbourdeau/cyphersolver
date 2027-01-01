# perez1920 (Catalogue #13015)

Status: read in part. 87 of 99 cipher words come straight from the key (87.9%). The other 12 have a slip on the sheet; their sense is clear, but the only copy does not give the right numbers.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Earlier key: Daniel Bourdeau recovered this key from the ciphertext on 27 December 2026 and noted a short draft reading (catalogue #13015, `vetting.key_held`). The key and the full reading here were made independently; this is not the first break.

## Identification
- **Catalogue ID:** 13015
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 61–64.
- **Date:** 20 April 1920 (No. 5 / 153, quoting Gov. Francisco Figueroa's message of 15 April 1920).
- **Correspondents:** Col. Francisco J. Pérez (Atoyac, Guerrero) → General Fortunato Maycotte (Ciudad Bravos, Guerrero), quoting Governor Francisco Figueroa.

## Cipher System
Two-digit homophonic substitution using 66 distinct codes for 22 Spanish letters (with `u=v` and `b/v` folded).

## Historical Context
Days before Guerrero went over to Obregón under the Plan de Agua Prieta, Governor Francisco Figueroa telegraphed district volunteer chiefs warning of the Sonora uprising and urging loyalty to the legally constituted authorities; Col. Pérez forwards the message to Maycotte noting that it only caused alarm.

## Verification
- `docs/_replay.py perez1920 --check`: 507/522 units exact (97.1%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Transcription doubts

- none: all 522 numbers were compared with the scan (PDF pp. 61-64) by an AI agent in the review of PR #4717; no difference changes a word.

## Remaining gaps

- Gerónim[o], in[quietos], pa[z], di[s]frutando, volunta[r]io[s], dist[r]ito, prime[r], concerba[r], auto[r]idades, [República], a[f]tte., F[r]ancisco - blocker: no-key-material; slips on the only copy; several write 03 (s) for 07 (r). The sense gives the words.

## Escalation

- [x] siblings: the other Guerrero telegrams of April 1920 in this volume (Rubio, Noriega) were tried; they have other keys.
- [x] clear-pages: no clear copy was found by the author in the file.
- [x] known-keys: compared by script with 659 key files of the repository on 28 December 2026; none fits.
- [x] print: the notes of the author and one repository search; no printed text was found.
- [x] key-rebuild: every number in the text has a value, except those listed above.
- [x] retry: the marked places were looked at again.
