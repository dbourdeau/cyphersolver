# Notes on figaro1880oct03 (Le Figaro, 1880-10-03, Catalogue #5573)

## Overview
Printed personal notice under the rubric `L. C. 15` in *Le Figaro* (1880-10-03), using the 1879–1880 L. C. 15 mixed-alphanumeric substitution table (`targets/figaro1879lc15`).

- Ciphertext (30 signs, 16 distinct): `Ym6h2m93y73pt66mg962dgp8365sys`
- Mechanical output: `mercletamiadorrentrlundparmbmb`
- Reading: Merc[i] let[tre], ami ador[é]. Rentr[e] lund[i] Par[is]. M. B. M. B.

## Prior art
Matches Reinhard (aureleindicia) Lectures confirmées line 58; independently transcribed from Müller's Gallica crop and mechanically verified here.

## Transcription doubts
- none: all 30 printed characters in `crops/notice_5573.jpg` are sharp and reproduce the reading mechanically with zero emendations.

## Escalation
- [x] siblings: cross-checked the 1879–1880 *Le Figaro* `L. C. 15` series (`targets/figaro1879lc15`, `5569`, `5570`, `5571`, `5572`, `5578`)
- [x] clear-pages: checked the surrounding Gallica newspaper page; no plaintext key or solution accompanies the classified notice
- [x] known-keys: applied the established 1879–1880 `L. C. 15` mixed-alphanumeric table (`targets/figaro1879lc15`) and verified 100% reproduction (`30/30` signs)
- [x] print: compared against Reinhard (`aureleindicia`) *Lectures confirmées* line 58 and Didier Müller's Gallica crop (`crops/notice_5573.jpg`)
- [n/a] key-rebuild: all 16 distinct signs conform to the established `L. C. 15` table with zero unassigned codes
- [x] retry: verified `docs/_replay.py figaro1880oct03 --check` (`unmarked 0 (0.0%)`) and 5,000-trial French trigram permutation control (`0/5,000` exceedances)
- [n/a] physical: the printed Gallica facsimile crop (`crops/notice_5573.jpg`) is completely legible throughout
