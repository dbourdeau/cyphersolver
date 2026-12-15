# WORKLOG — lematin1895mm (catalogues 9646 & 9647)

- 2026-12-14: Checked GitHub issues and PRs for catalogues 9646 and 9647 (Le Matin, M. M. 13 Jan 1895 and M. 19 Jan 1895); neither is claimed or attempted.
- 2026-12-14: Fetched page 4 facsimiles from BnF IIIF (`openapi.bnf.fr/iiif/image/v3/ark:/12148/bpt6k556120v/f4` and `bpt6k5561264/f4`), located *Petite correspondance* in column 1 (bottom-left), and created 3× zoomed crops of both notices.
- 2026-12-14: Transcribed both notices directly from the facsimiles (`transcription.txt`). Corrected OCR errors (`yfxofsjv`/`yfxofxj v` -> `yfxofxjv` on 13 Jan; confirmed printed `sufjee`, `azkejfv`, `nlrsanbe`, `pfqj`, `keyyev`/`keyye` on the 3× zooms).
- 2026-12-14: Ciphertext-only hypothesis: `Oe yslre.` at the end of 19 Jan matches *Je t'aime* (`O=j, e=e, y=t, s=a, l=i, r=m`); `osaplej` after dates `2` and `3 ey 13` matches *janvier* (`a=n, p=v, j=r`); `Osl jebz yev 2 keyyev ey ehjly nsav axrejf nx 2 osaplej.` gives *J'ai re[ç]u tes 2 lett[r]es et écrit dans numéro du 2 janvier*, recovering all 19 active cipher letters (with `x` and `z` both mapping to *u*, 13 Jan using `x` 6× and `z` 1×, 19 Jan using `z` 8×).
- 2026-12-14: Wrote `key.tsv` (19 letters; left single-occurrence printing slips `u` in `sufjee` and `q` in `pfqj` unassigned), `decrypt.py`, `decryption.txt`, `reading.md`, `translation.md`, and `replay.py`.
- 2026-12-14: Ran `docs/_validate.py`, `docs/_replay.py`, `docs/_check_reading.py`, and `docs/_check_profile.py`.
