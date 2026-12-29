# Vincenzo Armanni, Cologne, 5 October 1642 — ASI 4th ser., XV, p. 17 (cat. 13087)

**Status:** in progress (read in part: 17 of 28 cipher words exact = 60.7%, 2 with a corrected letter, 9 open codes; alphabetical key recovered from ASI 4th ser. Vol. XV p. 17, 73 of 84 tokens in R01–R10 valued, word separator `28` included; the codes `26, 27, 55, 57, 63, 70, 82` and the companion letters in ASI 4th ser. Vol. XII remain open).

**Not a first break.** Daniel Bourdeau (23 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-23/print_runs/held.json`. The work in this folder was done without it.

## Source
- **Author & Date:** Vincenzo Armanni (secretary to papal nuncio Carlo Rossetti at Cologne), postscript to letter of 5 October 1642 to his brother.
- **Printed edition:** Giuseppe Mazzatinti (ed.), *Lettere politiche dal 1642 al 1644 di Vincenzo Armanni*, *Archivio storico italiano*, 4th series, Vol. XV (Florence, 1885), p. 17 (Internet Archive `ArchivioStoricoItaliano4s15`, leaf 30).
- **Catalogue:** Cyphersolver catalogue `#13087` (which also cites ASI 4th ser. Vol. XII, not yet digitized/fetched in this pass).

## Cipher System
A two-row alphabetical numerical substitution with word separator `28` and nomenclator codes:
- **Row 1 (`11–21`):** `11=a`, `13=c`, `14=d`, `15=e`, `17=g`, `19=i`, `20=t`, `21=u/v`
- **Row 2 (`29–99`, tens ending in `9`):** `29=l`, `39=m`, `49=n`, `59=o`, `69=p`, `89=r`, `99=s`
- **Special signs:** `28` = word separator/null (8 occurrences between words); `X` = homophone for `a` (2 occurrences: `di [m]ano`, `mia`).
- **Single-occurrence (`probable`) letter entries:** `17=g` (in `luogo`), `69=p` (in `padr[o]ne`) — both independently fixed by the exact alphabetical progression.

## Remaining gaps
1. **Open nomenclator codes on p. 17 (7 codes, 11 tokens in R01–R10 + 2 standalone):**
   - `57 26` (2×: `una 57 26`, `te le mie 57 26`): contextually *lettera / lettere* (or *cifra / cifre*).
   - `27` (3×: `ne la 27 si scriveva`, `82 27 63`, `mi 27 ma`): *che* would fit the first two (*nella [che] si scriveva [82] [che] [63] havrebbe lasciato*; so the draft of 23 December 2026), not the third.
   - `82 27 63` (1×: subject of `havrebbe lasciato il secretario in suo luogo`, likely a person/title such as Rossetti/Nuncio).
   - `70` (1× standalone: `in S. Martino appresso la 70`, likely *Corte* or *Regina*).
   - `55` (1× standalone: `che trattano d'55`, likely *Inghilterra*).
2. **ASI 4th series Vol. XII:** The catalogue entry also cites Vol. XII (1883), which was not retrieved in this Internet Archive pass.

## Escalation
- Acquire scans of *Archivio storico italiano*, 4th series, Vol. XII (1883) to collect additional occurrences of Armanni's nomenclator codes (`26, 27, 55, 57, 63, 70, 82`) and confirm the remaining alphabet slots (`12=b, 16=f, 18=h, 79=q`).

## Verification
- **Key replay (`docs/_replay.py`):** 0.0% unmarked differences across R01–R10.
- **Statistical null control (`control.py`):** 10,000 random value-permutation trials over the 16 alphabetical codes scored by Italian bigram log-likelihood pass with 0/10,000 exceedances (p < 0.0001).
