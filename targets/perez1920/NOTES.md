# perez1920 (Catalogue #13015)

## Identification
- **Catalogue ID:** 13015
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 61–64.
- **Date:** 20 April 1920 (No. 5 / 153, quoting Gov. Francisco Figueroa's message of 15 April 1920).
- **Correspondents:** Col. Francisco J. Pérez (Atoyac, Guerrero) → General Fortunato Maycotte (Ciudad Bravos, Guerrero), quoting Governor Francisco Figueroa.
- **Status:** read (507/522 cipher tokens exact = 97.1%, 0.0% unmarked; minor telegraph/transcription slips marked in brackets).

## Cipher System
Two-digit homophonic substitution using 66 distinct codes for 22 Spanish letters (with `u=v` and `b/v` folded).

## Historical Context
Days before Guerrero went over to Obregón under the Plan de Agua Prieta, Governor Francisco Figueroa telegraphed district volunteer chiefs warning of the Sonora uprising and urging loyalty to the legally constituted authorities; Col. Pérez forwards the message to Maycotte noting that it only caused alarm.

## Verification
- `docs/_replay.py perez1920 --check`: 507/522 units exact (97.1%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
