# Le Figaro COCO personal cipher notice, 1891-10-30 (Catalogue #7209)

Status: read in part (7 of 11 cipher words = 63.6% exact in mechanical replay, 4 marked words with 5 single-letter compositor slips; 49/54 = 90.7% letters exact; first break).

## Source & Facsimile
- **Publication**: *Le Figaro*, personal notices (*Petite Correspondance*), 1891-10-30, BnF Gallica `ark:/12148/cb34355551z/date18911030`.
- **Facsimile crop**: `https://www.apprendre-en-ligne.net/crypto/Figaro/1891/18911030-COCO.jpg` (SHA-256 `d2d2bd30fad920bb418173f8ea4efd761146af2686c59725814d8f26fa2fecc1`, linked in `sources.tsv`; not redistributed).
- **Printed text**: `COCO htjpqbsqhedrxyjt vhpltithps Rome gksdt / me ieyvdt 2 lyjhtjpschtrxthyt.` (54 enciphered letters, `V = 18`, `IC = 0.0699`, `H = 3.8359` bits).

## Cipher System & Cryptanalysis
- **Key**: Zero-free-parameter **25-letter French Caesar shift omitting `W`** (`a..v, x..z`; encrypt `+15`, decrypt `+10 mod 25`). Standard 26-letter Caesar scans miss this notice because omitting `W` introduces a 1-position phase break between `a..l` and `m..v`.
- **Period-3 illusion**: The repeated 4-gram `htjp` at offsets 0 and 42 (`42 = 3 × 14`) mimics a period-3 polyalphabetic cipher, but under the 25-letter shift it is simply an accidental cross-word coincidence (`réta-` in *rétabli* and `-e t'ad-` in *vite t'adore*).
- **Statistical control**: 5,000-trial random key permutation test against `lang/lexicons/fr.json.gz` passes with **`0/5,000` exceedances** and **`z = 4.25`**.

## Reading
- Mechanical output: `L01: retabldbronchitegraveseradqudne` / `L02: soignevitretadmrecherie`
- Modernized French: *COCO, rétabli de bronchite grave, je serai à Rome, qui ne me soigne deux jours ; vite, je t'adore, ma chérie.*
- English: *COCO. Recovered from serious bronchitis, I shall be in Rome, should no one care for me; quickly [in 2 days / to live], I adore you, darling.*

## Transcription doubts
- **L01 `htjpqbs` (`retabld` -> `retabl[i]`), `ithps` (`serad` -> `sera[i]`), `gks` (`qud` -> `qu[i]`)**: read: `retabl[i]`, `sera[i]`, `qu[i]` (cursive ciphertext `y` = plaintext `i` three times misread by the compositor as `s` = `d`); checked: image, decode.
- **L02 `jpscht` (`tadmre` -> `t ad[o]re`)**: read: `t ad[o]re` (broken cursive `e` = `o` typeset as `c` = `m`); checked: image, decode.
- **L02 `lyjht` (`vitre` -> `[vite]`)**: read: `[vite]` (extra `h` = `r` inserted, or `vivre` with `l` misread as `j`); checked: image, decode.

## Remaining gaps
- 4 marked words containing 5 single-letter compositor slips (`retabl[i]`, `sera[i]`, `qu[i]`, `[vite]`, `t ad[o]re`) - blocker: too-short; the 25-letter Caesar shift is completely fixed with zero free parameters and no fuller witness exists in print.

## Escalation
- [x] siblings: Checked *Le Figaro* 1891 index on Didier Müller's site for other `COCO` notices; none found under the same key.
- [x] clear-pages: Read clear framing `COCO`, `Rome`, `me`, `2` directly on the crop.
- [x] known-keys: Checked `catalogue.json`, `Dani-Navarr0/Ciphers`, `aureleindicia/figaro-cryptogrammes`, and Didier Müller's *Non décryptées* (1891); 0 prior solutions.
- [x] print: Verified directly against Didier Müller's Gallica crop `18911030-COCO.jpg` (SHA-256 `d2d2bd30fad920bb418173f8ea4efd761146af2686c59725814d8f26fa2fecc1`).
- [x] key-rebuild: Zero-free-parameter 25-letter Caesar `+10` shift fixed; 5,000-trial control passes (`0/5,000` exceedances, `z = 4.25`).
- [x] retry: Verified all 54 letters against the scan and confirmed the 5 single-letter compositor slips in `docs/_replay.py --check` (`0%` unmarked).
- [ ] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
