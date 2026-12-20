# Vienna (HHStA/AIS) and BnF deep paging (20 Dec 2026)

Strategy: `research/strategy_2026-12-20_deep_paging/STRATEGY.md` (wave 2). Cipher clusters by volume. These units already
hold one catalogue entry each; page them in full for the sibling cipher letters.

**Units, in this order**
1. HHStA Staatenabteilungen, Polen I (Polonica): the Kartons with Franz Paul von Lisola's reports, 1655-1660. Catalogue
   2508-2512 cover Kartons 66, 69, 70 and 74, one report each. Page Kartons 66 to 74 in full: every report, and every
   ciphered passage or Beilage. Take the AIS ids from the `links` of catalogue 2508-2512 and move along the AIS tree
   (`detail.aspx?ID=` parent and child records) to the sibling Kartons.
2. HHStA StAbt Frankreich Varia 3 (catalogue 10869-10872 cover items 3-36, 3-41, 3-54 and 3-98): every digitised item
   of Frankreich Varia Karton 3, then Karton 2.
3. BnF Gallica volumes in full: fr. 15567 (ark btv1b90639282, catalogue 2838-2839), fr. 15568 (btv1b9063927n,
   2840-2841), fr. 3659 (Béthune, Italian embassy 1617, 2737), fr. 4687 (3995) and NAF 6638 (btv1b525105423, 7045).
   Find the arks of fr. 3659 and fr. 4687 in those catalogue entries' links.

**Routes**
- AIS: memory note "ais-hhsta-image-route". GET `https://www.archivinformationssystem.at/detail.aspx?ID=<veid>` with a
  cookie jar, then `getimage.aspx?veid=<veid>&deid=10&sqnznr=<n>&width=1600&klid=9`. `deid=0` gives thumbnails. The
  response is a JPEG labelled text/html. One request at a time, about one a second.
- Gallica: `https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/<ark>/manifest.json`, and images at
  `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/<ark>/f<n>/full/1200,/0/default.jpg`. Never use
  `gallica.bnf.fr/iiif`, which is behind Cloudflare.
- No Chrome. Images go to the scratchpad `vp_deep/`, never into the repo.

**Method**
- Make contact sheets at about 400 px a tile and view them all.
- Open each suspect at 1,200 px or more and crop the cipher. A large part of 17th-century cipher in these series is
  already deciphered: look for an interlinear decipherment, a decipherment written alongside, or a deciphered copy
  ("Dechiffrat", "déchiffrement") on the next leaves before calling a piece bare.
- One row per report or letter.
- Before each row, check it against `catalogue.json` and `research/leads.json` (grep the Karton, folio, ark and date),
  and run `research/known.py`.
- Cap: about 3,000 images. Stop a unit after 300 images with no cipher.
- Append to `log.md` as you go.

**Output:** `candidates.json`, with rows shaped like catalogue 2508 for AIS and 2838 for Gallica, plus a `vetting` block
(`research/vet.py` gives the fields). A row is `open` only when its cipher is bare, at least 12 symbols long, and seen
at full size. Give each block at least 3 `searches` `{query, result}` with full-sentence results, covering DECODE,
Tomokiyo, Lasry and the literature (for Lisola: the published Lisola correspondence, Pribram 1887). Give each row its own
`prior_art` text, and fill in `key_held` / `key_in_volume` and `duplicates`. Glossed pieces get `read` or `partly_read`.
Do not touch git, `leads.json`, `catalogue.json` or anything outside this folder.
