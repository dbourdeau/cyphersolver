# charisius1655 (Catalogue #2542) — Notes & Forensic Summary

Status: read in part, open avenues

## Provenance
- **Target:** Rigsarkivet (Copenhagen), Tyske Kancelli, Udenrigske Afdeling (TKUA), Speciel del, Nederlandene B.44 (1646–59), folder *Relationer fra Resident Peder Charisius 1655*, Arkivalieronline unit `261381`, image `441` right (`https://api.rigsarkivet.dk/ao/v1/images/48902531`).
- **Sibling key witness (100% external training source):** Paul von Klingenberg, embassy journal A (1665–1667), TKUA Nederlandene, Arkivalieronline unit `673416` (`https://arkivalieronline.rigsarkivet.dk/da/billedviser?epid=23897977#673416,95906962`), marginally-glossed cipher passages on images `145` (p. 270), `349–350` (pp. 685–686), `432–434` (pp. 851–854), `450` (p. 886), `454–455` (pp. 894–896), `480` (pp. 946–947), `550–551` (pp. 1086–1088), and `650–651` (pp. 1280, 1288–1289).
- **Dating note (`likely 7 June 1664 or 1665`):** The leaf gives only `'s Gravenhag: 7 Junÿ` with no year; the archival folder assigns it to `[1655]`. Because the decoded text names the French Ambassador at The Hague as **Comte d'Estrades** (*Godefroi, Comte d'Estrades*, French ambassador to the Dutch Republic **January 1663 – 1668**, see *Lettres, mémoires et négociations de M. le comte d'Estrades*, London/The Hague, and *Dictionnaire de biographie française*), whereas **Pierre Chanut** was French Ambassador at The Hague in June 1655 (*A Collection of the State Papers of John Thurloe*, vol. III, dispatches of Chanut dated Hague, 11 June and 25 June 1655), and because the cipher matches Klingenberg's 1666–1667 Hague journal byte-for-byte, the letter is **likely dated 7 June 1664 or 7 June 1665** (maintainers decide on the catalogue entry).

## Open avenues
77 of 83 non-deleted cipher tokens (92.77%) and 32 of 38 cipher words (84.2%) are mechanically decoded from Paul von Klingenberg's Journal A (`unit 673416`, 11 spreads sampled out of 740 images), leaving only 5 unattested single-code nomenclator entries (`105_bar`, `142`, `145`, `272`, `283`×2) plus 1 crossed-out illegible sign. Sampling additional marginally-glossed spreads in Klingenberg Journal A (`unit 673416`, e.g., pp. 1–680 and pp. 1295 ff.) and related TKUA Nederlandene folders (`unit 261381`, e.g., catalogue `#5502` frames 522r–523r) can attest the remaining 5 codes verbatim and raise the reading above 95%.

## Transcription doubts
Both independent blind transcriptions of image `441` (80/84 = 95.24% raw exact match), the 6× zoom adjudication, and the extraction of the sibling key from Klingenberg's Journal A (`unit 673416`) were performed by AI vision sessions (`Gemini / Antigravity`); no person has yet compared individual cipher signs directly against the Rigsarkivet scans. `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T20:17:40Z`) proves that the frozen files existed unchanged prior to `measure.py`, not human visual verification of the images.

- L09 token 4 (`HBAR` vs `HBAR|XSIGN` across two blind AI passes) - read: HBAR; checked: image, decode, transcription; 6x crop shows horizontal bar through upright, decodes to s in Versammelung.
- L11 token 5 (`103|105` vs `103` across two blind AI passes) - read: 105_bar; checked: image, decode, transcription; 6x crop shows rounded lower bowl of 5 beneath thick overline, kept separate from unlined 105 = sondern and left open.
- L15 token 2 (`[DEL:?]` vs `[DEL:???]` across two blind AI passes) - read: [DEL]; checked: image, decode, transcription; heavily crossed out in original ink, illegible.
- L16 token 8 (`d|[SIGN:crossed-d]` vs `d` across two blind AI passes) - read: HSIGN; checked: image, decode, transcription; 6x crop shows crossbar through stem, decodes to h in Reiche.
- L09-L10 hooked-1 numerals (`2a`, `6a`, `202`, `266` in raw blind holdout) - read: 21, 61, 201, 166; checked: image, decode, transcription; paleographic match to Klingenberg unit 673416 hooked-1 forms (pp. 270, 894-896, 1288-1289), decoding to Holland, Koenig von Franckreich, Equipage, and in.
- L09-L10 line-break repeat (`LAM` at end of L09 and start of L10) - read: LAM LAM; checked: image, decode; scribal line-wrap duplication giving versammeelung.
- L18 final glyph (`CURL` at end of `Destradeu`) - read: CURL; checked: image, decode; curved u/v tail rather than HBAR, scribal variant/slip for d'Estrades.

## Remaining gaps
- 5 unattested single-code nomenclator entries (`105_bar`, `142`, `145`, `272`, `283`x2; 6 of 83 non-deleted tokens, 6 of 38 cipher words) - blocker: workable; context indicates 283 = bey, 272 = Hofe, 105_bar = Flotte/naval force, and 142/145 = King of Denmark, none yet attested verbatim in the 11 sampled spreads of Klingenberg Journal A (unit 673416).
- 1 crossed-out token on L15 (`[DEL]`) - blocker: illegible; heavily cancelled in original ink on image 441.
- Independent human palaeographic comparison of signs against the Rigsarkivet scans - blocker: workable; all visual readings so far were produced by AI vision sessions.

## Escalation
- [x] siblings: checked Cyphersolver catalogue and Rigsarkivet TKUA Nederlandene siblings — found Paul von Klingenberg Journal A (unit 673416, 1666-1667, 11 spreads sampled) sharing the exact cipher, plus noted TKUA Nederlandene B.44 #5502 (unit 261381 frames 522r-523r, 1656) and Biermann 1675 (#465) / Klingenberg-Heespen 1675 (#602) as later/related Danish diplomatic series.
- [x] clear-pages: checked surrounding clear text of unit 261381 image 441 (German diplomatic dispatch from The Hague, 7 June, no decipherment on leaf) and clear marginalia of Klingenberg Journal A (unit 673416).
- [x] known-keys: extracted and tested the complete 21-sign graphic alphabet and 74-entry nomenclator from Klingenberg Journal A (unit 673416), validating out-of-sample on #2542 (RFC 3161 holdout lex 0.8226, z = +5.59, 0/200).
- [x] print: searched DECODE / Cyphersolver catalogue, Satoshi Tomokiyo's Cryptiana (cryptiana.web.fc2.com), and George Lasry's GL.htm index for other letters or keys in this Danish-Hague Charisius/Klingenberg nomenclator (no prior publication or key found); verified d'Estrades (1663-1668) and Chanut (June 1655, Thurloe State Papers vol. III) in print.
- [ ] key-rebuild: remaining 5 single-code nomenclator entries (105_bar, 142, 145, 272, 283) can be attested by sampling additional glossed spreads in Klingenberg Journal A (unit 673416, 740 images total).
- [ ] retry: re-run verify_replay.py once additional Klingenberg spreads attest the remaining 5 codes. 15 Dec 2026 (write-up): replay.py re-applied the key (77 of 83 tokens, 32 of 38 words, no unmarked difference); none of the 5 codes is in the key files under verification/; no further spread could be sampled (api.rigsarkivet.dk refused connections).

## Checks at write-up (15 Dec 2026)
- validation.tsv carried a header line containing a tab, which docs/_validate.py counted as a 78th token. With the header corrected, the rerun gives 77 tokens, random keys z 5.0, shuffled refit z 2.5 (n = 6): verdict **weak**, not the "pass" of 13 Dec. docs/_reading_verdict.py therefore says "not established"; the evidence for the key is the glossed journal and the holdout of 13 Dec, whose frozen key was the letter signs plus 6 = der and 10 = die only.
- Counts by replay: 50 letter-sign tokens (all valued) and 33 number tokens (27 valued); the earlier "51/51 and 26/32" was off by one. The key file holds 21 letter signs and 81 numbers.
- No crop of image 441 on the page: api.rigsarkivet.dk refused connections on 15 Dec 2026.
