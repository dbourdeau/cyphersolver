# charisius1655 (Catalogue #2542) — Notes & Forensic Summary

## Provenance
- **Target:** Rigsarkivet (Copenhagen), Tyske Kancelli, Udenrigske Afdeling (TKUA), Speciel del, Nederlandene B.44 (1646–59), folder *Relationer fra Resident Peder Charisius 1655*, Arkivalieronline unit `261381`, image `441` right (`https://api.rigsarkivet.dk/ao/v1/images/48902531`).
- **Sibling key witness (100% external training source):** Paul von Klingenberg, embassy journal A (1665–1667), TKUA Nederlandene, Arkivalieronline unit `673416` (`https://arkivalieronline.rigsarkivet.dk/da/billedviser?epid=23897977#673416,95906962`), marginally-glossed cipher passages on images `145` (p. 270), `349–350` (pp. 685–686), `432–434` (pp. 851–854), `450` (p. 886), `454–455` (pp. 894–896), `480` (pp. 946–947), `550–551` (pp. 1086–1088), and `650–651` (pp. 1280, 1288–1289).
- **Dating note (`likely 7 June 1664 or 1665`):** The leaf gives only `'s Gravenhag: 7 Junÿ` with no year; the archival folder assigns it to `[1655]`. Because the decoded text names the French Ambassador at The Hague as **Comte d'Estrades** (*Godefroi, Comte d'Estrades*, French ambassador to the Dutch Republic **January 1663 – 1668**, see *Lettres, mémoires et négociations de M. le comte d'Estrades*, London/The Hague, and biographical entry in *Dictionnaire de biographie française*), whereas **Pierre Chanut** was French Ambassador at The Hague in June 1655 (*A Collection of the State Papers of John Thurloe*, vol. III, dispatches of Chanut dated Hague, 11 June and 25 June 1655), and because the cipher matches Klingenberg's 1666–1667 Hague journal byte-for-byte, the letter is **likely dated 7 June 1664 or 7 June 1665** (subject to maintainer review of the catalogue entry).

## Transcription doubts

- **Human check status:** Both independent blind transcriptions of image `441`, the 6× zoom adjudication, and the extraction of the sibling key from Klingenberg's Journal A (`unit 673416`) were performed by AI vision sessions (`Gemini / Antigravity`). **No person has yet compared individual cipher signs directly against the Rigsarkivet scans.**
- **Raw dual-reader agreement on `#2542`:** `80 / 84` (`95.24%`) exact token match between Blind Reader A and Blind Reader B before adjudication. The 4 raw differences resolved visually at 6× zoom were:
  1. **L09 token 4:** `HBAR` (Reader A) vs `HBAR|XSIGN` (Reader B) — adjudicated `HBAR` (`s` in *Versammelung*).
  2. **L11 token 5:** `103|105` (Reader A) vs `103` (Reader B) — adjudicated overlined `105_bar` (rounded lower bowl of `5` beneath thick horizontal bar; kept separate from unlined `105 = sondern`).
  3. **L15 token 2:** `[DEL:?]` vs `[DEL:???]` — heavily crossed-out illegible code (`?`).
  4. **L16 token 8:** `d|[SIGN:crossed-d]` (Reader A) vs `d` (Reader B) — adjudicated `HSIGN` (`h` in *Reiche*, crossed-d).
- **Paleographic equivalence of Charisius's hooked digit `1`:** Both blind readers initially wrote `2a`, `6a`, `202`, `266` (matching the catalogue note's `2a`/`6a`), preserved untouched in the frozen holdout `verification/holdout_charisius2542.txt`. Microscope comparison against Klingenberg `unit 673416` (`pp. 270, 894–896, 1288–1289`) shows these correspond to codes `21` (*Holland*), `61` (*König von Franckreich*), `201` (*Equipage*), and `166` (*in*).
- **Line-break duplicate & final glyph:** L09–L10 writes `LAM` at end of L09 and again at start of L10 (`versamme-elung`). L18 ends `Destradeu` with `CURL` (`u/v`) rather than `HBAR` (`s`), likely a scribal slip or variant spelling for *d'Estrades*.
- **RFC 3161 scope:** `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T20:17:40Z`) proves that the frozen files existed unchanged prior to `measure.py`; it does not prove human visual verification of the images.

## Remaining gaps

- **5 unattested nomenclator codes (`105_bar`, `142`, `145`, `272`, `283`×2; 6 of 83 non-deleted tokens) — blocker: `workable`.** Mechanical decode stands at `77 / 83` (`92.77%`), below the `95%` bar for full `"read"`, so the target is classed `"read in part"`. Context indicates `283 = bey` (parallel to Klingenberg's `∞3 = bey`), `272 = Hofe`, `105_bar = Flotte / naval force`, and `142`/`145 = King of Denmark`, none yet attested verbatim in the 11 sampled Klingenberg spreads.
- **1 crossed-out token on L15 (`?`) — blocker: `damaged`.** Heavily cancelled in original ink.
- **Independent human sign check — blocker: `workable`.** No human has yet compared the cipher signs on image `441` or Klingenberg `unit 673416` directly against the Rigsarkivet scans.

## Escalation

1. **Sample further spreads of Klingenberg Journal A (`unit 673416`):** Only 11 spreads of the 740-image volume were read; additional marginally-glossed dispatches (e.g., pp. 1295 ff. and pp. 1–680) likely attest `105_bar`, `142`, `145`, `272`, and `283` directly and could bring mechanical coverage above `95%`.
2. **Human verification & catalogue date review:** A human reviewer should spot-check the curved-`1` readings (`21`, `61`, `201`, `166`) and graphic signs on API image `48902531` and Klingenberg `95906962` (`outcome.human_check`), and the maintainers can decide whether catalogue `#2542` should be re-dated to likely 7 June 1664 or 1665.
