# Stephen Pichon, French Minister at Peking: 4 June 1900 System 1 Telegrams (`PAAA RZ 201/18497`, images 473–474 and 475)

## Overview

Two cipher telegrams sent on **4 June 1900** by Stephen Pichon, French Minister in Peking, using the French Legation's **System 1** four-digit unenciphered two-part codebook (`1000–7299` words with homophones across thousands; `9000–9999` shared geographical names), written out in five-digit telegraph groups:

- **Catalogue `#12406` (`img473`)**: `PAAA RZ 201/18497, images 473–474`, 4 June 1900, 4:35 p.m., Peking → Governor General of Indochina (Cap Saint-Jacques). **53/63 code groups (84.1%)** read; 10 unread groups strictly marked `[...]`.
- **Catalogue `#12407` (`img475`)**: `PAAA RZ 201/18497, image 475`, 4 June 1900, 6:45 p.m., Peking → French Consul, Tientsin (G. du Chaylard). **59/76 code groups (77.6%)** read; 17 unread groups strictly marked `[...]`.
- **Combined**: **112/139 code groups (80.6%)** read, with no counted document below 60%.

## Key provenance and verification

- **Base codebook (156 of 157 entries in `key.tsv`)**: George Lasry, *The WWI Cipher Repository* (`https://www.ww1ciphers.com/code/french-diplomatic-1900`), who reconstructed 154 System 1 word groups plus `9156` (*Ta-kou*) and `9597` (*Tché-fou*) from a contemporary French copy of the 30 May 1900 Tientsin telegram (`PAAA RZ 201/18309`, images 131–132) and parallel French Yellow Book texts (`Documents diplomatiques: Chine, 1899–1900`, Nos. 36–39, 41, 50, 52, 57, 61).
- **Newly confirmed entry (1 of 157 entries in `key.tsv`)**: `3303` = *et que le*, directly attested verbatim in both `img473` (pos. 27) and `img475` (pos. 27) by *Documents diplomatiques français (1871–1914)*, 1re série, Tome XVI, T. 149 (5 June 1900, parallel to Yellow Book No. 41): *"avec les lignes chemin de fer et télégraphe coupées, **et que le** gouvernement insurrectionnel peut devenir maître de la capitale."* Thus 156 of 157 entries in `key.tsv` are George Lasry's, and `3303 = et que le` is the 1 newly confirmed entry.
- **Historical corroboration**: Baron Albert d'Anthouard (First Secretary of the French Legation in Peking), *La Chine contre l'étranger : Les Boxeurs* (Paris, 1902), p. 27, independently summarizes the exact 4 June decision (*"remettre aux amiraux le soin de prendre toutes les décisions que comportera la situation et de délivrer éventuellement Pékin"*).
- **Statistical control (`control.py`)**: Fitted-table permutation control (5,000 random shuffles of the 157 codebook values scored on an independent French word-bigram LM from Anthouard 1902 pp. 61–200; `z = 6.11`, `0/5,000` exceedances). Explicitly a fitted-table control, not a blind test — and because 156 of 157 entries are Lasry's, it measures mostly Lasry's reconstructed table.

## Remaining gaps

- **`img473` (`#12406`, 10/63 unread)**:
  - Preamble (`1235`, `1763`, `5559`, `2418`, `6406`, `5036`, `3195`): introduces the relay of the Paris telegram following the Diplomatic Corps' decision; not printed verbatim in Yellow Book No. 41 or DDF T. 149 (which print only the Paris body).
  - Transition clause (`2704`, `2043`, `5873`): connects *Dans cette éventualité* to *a fait l'Amiral Ta-kou de se concerter*; wording differs from the Paris version (*je vous demande, d'accord avec mes collègues...*).
- **`img475` (`#12407`, 17/76 unread)**:
  - Same 9 preamble/transition groups as `img473` (with `2506` replacing `5036 3195`).
  - Closing sentence (`3676`, `2420`, `2525`, `5133`, `4402`, `7161`, `2672`, `3900`): Tientsin-specific postscript mentioning *pouvoir* and *l'Amiral ... à Ta-kou*, absent from the Indochina copy (`img473`) and from Yellow Book No. 41.

## Transcription doubts

The original PAAA archival scans (`PAAA RZ 201/18497, images 473–475`) are not publicly hosted online and were not inspected directly. The four-digit code groups in `decryption_473.txt` and `decryption_475.txt` are listed position by position from George Lasry's published transcriptions on The WWI Cipher Repository (`https://www.ww1ciphers.com/message/paaa-rz201-18497-img473` and `https://www.ww1ciphers.com/message/paaa-rz201-18497-img475`) with full attribution. In `img473` pos. 19–20 (`2957 3919`, *pouvons Pékin*) and `img475` pos. 18–20 (`2957 2373 3919`, *pouvons être Pékin*), the phrase *bloqués dans* from DDF T. 149 is absent from the cipher stream.

## Escalation

Checked upstream `dbourdeau/cyphersolver` (open PRs, Issues, `main` `targets/`, and PR #4276 `research/peking1900_french_admiral_sittler/`), searched *Documents diplomatiques français* Tome XVI (Gallica `bpt6k6574111q`), *Documents diplomatiques: Chine, 1899–1900*, and Baron d'Anthouard's 1902 memoir. All other 26 System 1 telegrams (`#12389–#12405`, `#12408–#12416`) remain below 60% coverage (highest: `#12401`/`img426` at 60.0% and `#12416`/`img513` at 54.3%), and all 24 Admiral system telegrams (`#12417–#12440`) use a separate 10,000-entry two-part codebook with only 7 known values and no published parallel plaintexts.

## Open avenues

1. Archival inspection of the French *Ministère des Affaires étrangères* (La Courneuve) *bureau du Chiffre* / *Chine 1900* correspondence registers for the incoming clear copies of Pichon's telegrams to Cap Saint-Jacques (`img473`) and Tientsin (`img475`).
2. Archival inspection of Governor General Paul Doumer's Indochina telegraph registers (ANOM, Aix-en-Provence) for the exact preamble of `img473` (`1235`, `1763`, `5559`, `2418`, `6406`).
3. Recovery of the physical Quai d'Orsay System 1 codebook (`1000–7299`), which would immediately unlock all 28 System 1 telegrams (`#12389–#12416`).
