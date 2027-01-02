# SALAMBO Radiogram 722 (Cat. #6813) — Notes

Status: in progress. Read in part: 22 of 63 words (34.9%) stand exactly as the key gives them; 30 words carry a bracketed correction and 11 spans are unread. Decoded via the frozen 24-column SALAMBO Key 93 (`targets/kopp1920no667/key.json`, 5 December 1920), applied unchanged to Cat. #6813 (11 December 1920, indicator `93617`, 617 cells).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Key Findings & Archival Note

- **Sheet collation:** The catalogue note lists PDF pp. 53 and 39-40, but direct inspection of the scans shows that PDF p. 39 bears Toruń docket `5441` (sheet No. 5), whereas PDF p. 53 (sheet No. 1, 103 five-letter groups = 515 letters) and PDF p. 40 (sheet No. 2, 20 five-letter groups + `ah` = 102 letters) both bear docket `5141` and sum to **exactly 617 letters** matching closing indicator `93617`.
- **2-group wire slip on p. 53 (`epmt` / `eqnae`):** Consistent with the same Toruń scribe's 4- and 6-letter group slips in `kopp1920no667`, direct 250 DPI inspection of p. 53 line 3 confirms the scan literally reads `aplex epmt toxeo eqnae okbil`: `epmt` has 4 letters (missing its 5th letter at `R18 C23` of `proek[t]a`), while `eqnae` has 5 letters with a spurious scribe-inserted `n` between the end of column `C23` (`eq` in `amerikanskom` / `konchilisq`) and the start of column `C24` (`ae` in `lapinskogo` / `soobshchaet`). `ciphertext.txt` now preserves `epmt` and `eqnae` verbatim (matching the scan's group boundaries through `sqvre?`), and `replay.py` / `control.py` explicitly normalize `epmt` -> `epmt?` and `eqnae` -> `eqae` (net length 617) to maintain exact column alignment.
- **Historical content:** Relays Paweł Łapiński's intelligence from Berlin on the Polish Council of Ministers' resolution to conclude peace no later than 1 January 1921, Foreign Minister Eustachy Sapieha's upcoming mission to Paris, London, and Bucharest to present a draft reorganization of the Little Entente, and the failure of negotiations for an American loan.
- **Statistical control (`control.py`):** 5,000-trial non-circular random 24-column permutation test using general Russian Latin-transliteration bigrams: `obs=0.55628`, `null=0.33328 +/- 0.01944`, `z=+11.47`, `0/5000` ties.

## Transcription doubts

- As in `kopp1920no667`, the Toruń scribe's cursive introduces local 1-letter slips (`p/k`, `b/s`, `z/r`, `g/q`, `n/u`, `c/e`) and non-standard group lengths (`adpyeh`, `epmt`, `baaleg`, `eesbor`, `edou`, `yschvs`); 11 heavily corrupted spans remain marked `[…]`.

## Remaining gaps

- 30 words read only with a corrected letter; the letters have not been checked again on the scan - blocker: workable.
- 11 short corrupted spans remain unread (`[…]`) due to radio/scribe letter corruption in the single Toruń witness.

## Escalation

- [ ] Collate against a second receiving station's intercept of Berlin relay 174 (dispatch 722, 11 Dec 1920) to resolve the 11 corrupted spans.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 11 December 1920](https://www.ww1ciphers.com/m/15173). 34% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
