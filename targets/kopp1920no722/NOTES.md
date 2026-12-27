# SALAMBO Radiogram 722 (Cat. #6813) — Notes

Status: in progress. Read in part: 22 of 63 words (34.9%) stand exactly as the key gives them; 30 words carry a bracketed correction and 11 spans are unread. Decoded via the frozen 24-column SALAMBO Key 93 (`targets/kopp1920no667/key.json`, 5 December 1920), applied unchanged to Cat. #6813 (11 December 1920, indicator `93617`, 617 cells).

## Key Findings & Archival Note

- **Sheet collation:** The catalogue note lists PDF pp. 53 and 39-40, but direct inspection of the scans shows that PDF p. 39 bears Toruń docket `5441` (sheet No. 5), whereas PDF p. 53 (sheet No. 1, 103 five-letter groups = 515 letters) and PDF p. 40 (sheet No. 2, 20 five-letter groups + `ah` = 102 letters) both bear docket `5141` and sum to **exactly 617 letters** matching closing indicator `93617`.
- **1-letter wire slip:** Consistent with the same Toruń scribe's 4- and 6-letter group slips in `kopp1920no667`, correcting a 1-letter offset between wire position 127 (4-letter group `epmt` on p. 53 line 5) and wire position 255 (1-letter missing mask `?` on p. 53 line 8) snaps the entire 617-letter dispatch into continuous Russian diplomatic prose.
- **Historical content:** Relays Paweł Łapiński's intelligence from Berlin on the Polish Council of Ministers' resolution to conclude peace no later than 1 January 1921, Foreign Minister Eustachy Sapieha's upcoming mission to Paris, London, and Bucharest to present a draft reorganization of the Little Entente, and the failure of negotiations for an American loan.
- **Statistical control (`control.py`):** 5,000-trial non-circular random 24-column permutation test using general Russian Latin-transliteration bigrams: `obs=0.55447`, `null=0.33329 +/- 0.01940`, `z=+11.40`, `0/5000` ties.

## Transcription doubts

- As in `kopp1920no667`, the Toruń scribe's cursive introduces local 1-letter slips (`p/k`, `b/s`, `z/r`, `g/q`, `n/u`, `c/e`) and non-standard group lengths (`adpyeh`, `epmt`, `baaleg`, `eesbor`, `edou`, `yschvs`); 11 heavily corrupted spans remain marked `[…]`.

## Remaining gaps

- 30 words read only with a corrected letter; the letters have not been checked again on the scan - blocker: workable.
- 11 short corrupted spans remain unread (`[…]`) due to radio/scribe letter corruption in the single Toruń witness.

## Escalation

- [ ] Collate against a second receiving station's intercept of Berlin relay 174 (dispatch 722, 11 Dec 1920) to resolve the 11 corrupted spans.
