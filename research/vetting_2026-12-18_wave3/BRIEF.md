# Brief: third vetting wave, 18-19 Dec 2026 (two agents)

Repo root: `C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. Read `research/VET.md` sections 3-4 and the
docstring of `docs/_check_catalogue.py`. You do not solve anything. Polite rate, one request every 2-3 s per host.
Images go to `C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/wave3`, never into the repo. No git,
no build, never edit `catalogue.json` or `research/leads.json`. Rewrite your output files after each item.

Block format: the `vetting` block (date "2026-12-18", by "dbourdeau with Claude (wave 3 vetting)", seen.kind "scan")
plus `searches` (at least three {"query", "result"}, each result a full phrase). Open only for bare cipher with no
decipherment on, with or printed. If a step cannot be done: `{"unvetted": "<what is missing>"}`.

## Agent C (Claude in Chrome) -> `vetting_C.json`, `rows_C.json`, `log_C.md`

One tab of your own, closed at the end; wait out "checking your browser" pages, never click a CAPTCHA or a
"Continue/verify" button: mark the item unvetted instead.

1. Lead **7053** (Elizabeth Stuart to Louise Juliana, 25 Apr 1636, Riksarkivet K 85): open Nadine Akkerman, *The
   Correspondence of Elizabeth Stuart, Queen of Bohemia*, vol. II (OUP 2011) at the letter (Google Books search
   inside the book for "Louise Juliana" / "25 April 1636" / "cipher"). If she prints a decipherment, the verdict is
   read. If the letter is not in the edition or is printed with the cipher unread, see the leaf on Riksarkivet
   (lbiiif manifest A0073488; `research/sweep_2026-11-11_riksarkivet_paging/README.md` has the image route) and vet.
2. The **Benigni rows** in `research/vetting_2026-12-18_ginori_conti/pool_a_rows.json` (DECODE R4943-R4947, R4818;
   Sibiu, Benigni collection, 1660s): open Benedek Láng, *Real Life Cryptology* (Amsterdam UP 2018, open access on
   OAPEN / library.oapen.org) and search it for Benigni, Ebeni, Teleki; record what it says of these letters. Update
   each row (verdict and block) in `rows_C.json`.
3. **Pisa R1924** (same file, DECODE, Archivio di Stato di Pisa, Rome 1495, 11 photographs): the row says the
   photographs hold several letters in more than one system. With the DECODE cookie route
   (`research/sweep_2026-12-18_decode_residue/BRIEF.md`, Access; curl is fine for DECODE) split them into one row per
   key (sign set + writer), each with its own block. Prior art: the Pisan Anziani / Pisa-Florence war of 1495
   literature (e.g. Luzzati; the "Lettere degli Anziani" inventories), DECODE, Tomokiyo, Lasry.

## Agent D (curl only, no Chrome) -> `vetting_D.json`, `rows_D.json`, `log_D.md`

1. Lead **3948** (Danish despatches from Dresden, Warsaw and Lemberg 1704-05, TKUA Polen B, Arkivalieronline): its
   `vetting_note` names the two units (~940 images). Page them at sheet scale to find the cipher despatches, then
   open those at full size; vet the lead (and if the despatches use different keys, say so: the coordinator will
   split). Arkivalieronline route: `research/sweep_2026-11-13_b169_backfill/scripts/` (rasheet.py) and memory notes
   in `research/sweep_2026-11-11_tkua_paging/README.md`.
2. Lead **2507** (Landgrave Georg II of Hesse-Darmstadt, partly ciphered letter, 1640): find the letter in the 414
   images its vetting_note names, see it, vet.
3. **R8086**, the one bare letter in BL Add MS 61574 (DECODE; row "Dubois correspondence copies 1717-18" in
   `research/sweep_2026-12-18_decode_residue/candidates_B.json`, whose other letters carry interlined plaintext):
   see R8086 in full; if bare, write it as its own row in `rows_D.json` (candidates format, as in that file), with
   `key_in_volume` naming the glossed siblings (which give its key) and a full block. A held key does not block open.
