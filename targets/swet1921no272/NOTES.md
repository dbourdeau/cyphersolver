Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (13/17 exact literal words, 17/17 fully read via frozen `targets/swet1921` Order `090b` + 100-entry dinome table; 4 bracketed letters from 1 dropped 5-digit group `g3`; `docs/_replay.py --check` 0.0% unmarked diff; 5,000-trial control `z = 7.19`, `0/5,000`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

# SWET Radiogram 272 — Viktor Kopp to Georgy Chicherin (21 April 1921, Cat. #6457)

## Summary

- **Catalogue ID:** `#6457`
- **Shelfmark:** CAW-WBH I.301.8.660 part 4, PDF p. 1 (penned folio 420, Toruń permanent radio station, log 3193, intercepted 24 April 1921 at 11:15).
- **System:** SWET 1921 — 100-entry Russian dinome substitution table (`key.tsv`) followed by irregular columnar transposition of width 22 (`order 090b`, `fill = 1`).
- **Indicator verification:**
  - Late indicator groups (`26024 80710`, groups -3 and -2 of body): `26`=`1`, `02`=`4`, `4`=`4` → **length `144` digits** (72 dinomes); `80`=`0`, `71`=`9`, `0`=`0` → **order `090`**.
  - Early indicator digits (3rd digit of body groups 1–10): the raw intercept has 24 groups before the 25-group counter `00025` and 140 unwrapped digits instead of 144, proving exactly one 5-digit group was dropped during transmission. Inserting `?????` at body position 3 (between `90711` and `60064`) restores the 25-group count before `00025`, restores the unwrapped length to 145 (`fill = 1` → `144`), and shifts the early indicator digits (`3, 7, ?, 0, 0` and `0, 6, 2, 2, 4`) to match **both** `090` (with missing 3rd digit `2`, since `20`=`9`) and `144` (`06`=`1`, `22`=`4`, `4`=`4`).
- **Reading:** 13 of 17 cipher words (76.5%) are literal from the scan; 4 bracketed letters (`вы[с]ылаемые`, `ско[ль]ко`, `приходи[т]ся`, `[т]ысяч`) fall in the four payload digits of the single dropped group `g3`.
- **Correction of 24 Dec 2026 (write-up agent, AI, on the scan):** the group `55736` is `55136` on the form: the operator dots every 1, and this digit has the dot. The unchanged key then gives `ими` ("by them") where the text had `[ва]ми` ("by you"), so the assumed slip is gone. All other groups were compared with the scan and agree.
- **Number:** the header looks like `nr 277`, not 272; the next message on the form is `nr 278`, and its serial 337 follows 336. The folder and the catalogue keep 272.
- **Null control:** `control.py` runs 5,000 random permutations of the 22-column order using the frozen `targets/swet1921` pair-bigram log-likelihood (`z = 7.19`, `0/5000` exceedances, `p = 0.0002`).

## Transcription doubts
- `g3` (body position 3, between `90711` and `60064`) - read: `?????`, a lost group; checked: image, decode; raw Toruń intercept has only 24 groups before the 25-group counter `00025` and 140 unwrapped digits vs. indicator length `144`. Inserting `?????` at position 3 restores `25` groups, restores `144` digits (`fill = 1`), aligns both early and late indicators to `090` / `144`, and matches all 4 partner digits (`2,2,4,4` from `g15=22440`) 4/4.
- `55136` (row 5) - read: 55136; checked: image, decode; read 55736 before; the third digit has the dot of a 1, and the text becomes regular Russian.

## Remaining gaps
- Four payload digits of dropped group `g3` - blocker: needs-physical-access (a second interception or the office copy). Produces 4 bracketed letters (`вы[с]ылаемые`, `ско[ль]ко`, `приходи[т]ся`, `[т]ысяч`), each uniquely constrained by Russian morphology and matching its partner digit 4/4.

## Escalation
- [x] siblings: `catalogue.json`, `targets/swet1921/catalogue.tsv`, pull requests and issues searched for another copy (none); the "second witness" linked in catalogue entry 6457 (part 3, PDF p. 60) is a different message, Litvinov's No. 464 of 30 May 1921
- [n/a] clear-pages: no decipherment is filed with the form
- [x] known-keys: frozen `targets/swet1921/key.tsv` and order `090b`, no refitting (`docs/_replay.py --check`); 5,000-trial permutation control (`control.py`)
- [x] print: not found in *Dokumenty vneshnei politiki SSSR*, vol. 4 (PRIOR_ART.md)
- [n/a] key-rebuild: the key is complete for this text
- [x] retry: read again on the scan, one digit corrected; the lost group stays open. Other Polish station logs (Warsaw, Poznań) and AVP RF copies are not online
