# Le Figaro COCO personal cipher notice, 1891-10-30 (Catalogue #7209)

Status: no write-up (read in part from existing decipherment; 5 of 10 cipher words sure = 50.0%)

Count: 5 holes, the three corrected letters (`retabl[i]`, `sera[i]`, `ad[o]re`) and the two open spans (`qudne`, `vitre`). The replay figure is 7 of 10, because `qudne` and `vitre` equal the key output.

## Source & Facsimile
- **Publication**: *Le Figaro*, personal notices (*Petite Correspondance*), 1891-10-30, BnF Gallica `ark:/12148/cb34355551z/date18911030`.
- **Facsimile crop**: `https://www.apprendre-en-ligne.net/crypto/Figaro/1891/18911030-COCO.jpg` (SHA-256 `d2d2bd30fad920bb418173f8ea4efd761146af2686c59725814d8f26fa2fecc1`, linked in `sources.tsv`; not redistributed).
- **Printed text**: `COCO htjpqbsqhedrxyjt vhpltithps Rome gksdt / me ieyvdt 2 lyjhtjpschtrxthyt.` (54 enciphered letters, `V = 18`, `IC = 0.0699`, `H = 3.8359` bits).

## Cipher System & Cryptanalysis
- **Key**: Zero-free-parameter **25-letter French Caesar shift omitting `W`** (`a..v, x..z`; encrypt `+15`, decrypt `+10 mod 25`). Standard 26-letter Caesar scans miss this notice because omitting `W` introduces a 1-position phase break between `a..l` and `m..v`.
- **Period-3 illusion**: The repeated 4-gram `htjp` at offsets 0 and 42 (`42 = 3 × 14`) mimics a period-3 polyalphabetic cipher, but under the 25-letter shift it is simply an accidental cross-word coincidence (`réta-` in *rétabli* and across `vitre` and `t'ad[o]re`).
- **Statistical control**: 5,000-trial random key permutation test against `lang/lexicons/fr.json.gz` passes with **`0/5,000` exceedances** and **`z = 4.25`**.

## Reading
- Mechanical output: `L01: retabldbronchitegraveseradqudne` / `L02: soignevitretadmrecherie`
- Reading (strictly matching key output, leaving `qudne` and `vitre` open): *{COCO}, rétabl[i] [de] bronchite grave, sera[i] {Rome} {qudne} {me} soigne {2} {vitre} t'ad[o]re chérie.*
- English: *COCO, recovered [from] serious bronchitis, shall be [in] Rome [qudne] care for me [2] [vitre] adore you darling.*

## Transcription doubts
- **L01 `htjpqbs` (`retabld` -> `retabl[i]`), `ithps` (`serad` -> `sera[i]`)**: read: `retabl[i]`, `sera[i]` (cursive ciphertext `y` = plaintext `i` twice misread by the compositor as `s` = `d`); checked: image, decode.
- **L02 `jpscht` (`tadmre` -> `t ad[o]re`)**: read: `t ad[o]re` (broken cursive `e` = `o` typeset as `c` = `m`); checked: image, decode.
- **L01 `gksdt` (`qudne`) and L02 `lyjht` (`vitre`)**: read: `{qudne}` and `{vitre}` (left open; *qui ne me soigne deux jours* does not make sense as French); checked: image, decode.

## Remaining gaps
- Open spans `qudne` and `vitre` plus 3 single-letter slips (`retabl[i]`, `sera[i]`, `t ad[o]re`) - blocker: too-short; the 25-letter Caesar shift is completely fixed with zero free parameters and no fuller witness exists in print.

## Escalation
- [x] siblings: Checked *Le Figaro* 1891 index on Didier Müller's site for other `COCO` notices; none found under the same key.
- [x] clear-pages: Read clear framing `COCO`, `Rome`, `me`, `2` directly on the crop.
- [x] known-keys: Prior readings by Reinhard (`lectures-P1.tsv` line 9, 29 Nov 2026) and Daniel Navarro Leiva (`18911030-COCO.md`), and listed as decrypted on Didier Müller's site.
- [x] print: Verified directly against Didier Müller's Gallica crop `18911030-COCO.jpg` (SHA-256 `d2d2bd30fad920bb418173f8ea4efd761146af2686c59725814d8f26fa2fecc1`).
- [x] key-rebuild: Zero-free-parameter 25-letter Caesar `+10` shift fixed; 5,000-trial control passes (`0/5,000` exceedances, `z = 4.25`).
- [x] retry: Verified all 54 letters against the scan and confirmed the 3 single-letter compositor slips in `docs/_replay.py --check` (`0%` unmarked).
- [ ] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
