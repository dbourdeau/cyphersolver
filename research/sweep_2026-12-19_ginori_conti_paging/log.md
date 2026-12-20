# Ginori Conti 29 paging, log (19 Dec 2026)

- Units: Manus search "Ginori Conti" (521 records, `manus_gc.json`, via `enum.py`) -> 111 distinct Teca idr (volumes; several Manus records share one idr)
  -> `units.json` (idr, records, image list). **Total 6,330 images in 111 units.** Cap for this pass about 3,000 images; order in `order.json`
  (shelfmark order; units known to carry cipher already, deferred to the end: 29.18, 104, 105.a, 114.a, 125, 125bis, 132, 136, 140, 141, 111, 79, 91.d/e, 137, 107 partly).
- Images to scratchpad `ginori2/<idr>/NNN.jpg`; 24-up contact sheets `ginori2/sheets/`.
- Paged (all sheets seen): 29.1, .3, .4, .5/.7 (14+2+2+4 images), 29.9 (218 images, 17th-c. ambassadors' instructions copybook): no cipher.
- Paged: 29.10.g (98 images; Dieci di Balia minutes 1502, Pisa): no cipher. Sheets s0000-s0013 seen (stream index 0-335). From stream 336 on, near-blank leaves are dropped from the sheets by an ink test (sheets2.py).
- Paged (sheets2 t0000-t0004): 29.10.i, .15, .16, .17 (Braccesi to Michelozzi, 1480s-99), .20, .21, .23, .24: no cipher. 29.17 c. 50r (6 Aug 1499) ends with a row of letters 'E M V S B' beside the signature, looks like a signature mark, not cipher.
- Paged (t0005-t0009): 29.27.1 (Dionigi Zanobi/Cappello letters etc. to Michelozzi), 29.24, 29.26 etc. up to #114: no cipher. sheets3.py (ink threshold raised to drop address-only versos) from 29.27.1 #115 on.
- Paged (u0000-u0014): 29.27.1 (354 imgs, commissari letters to Michelozzi 1480s-90s), 29.28 (168, 16th-c. Florentine administrative papers), 29.30, 29.31 start: no cipher.
- Paged (u0015-u0022): 29.31, 29.32 (124 imgs, treatise/legal texts), 29.33, .34, .35 (Lorenzo di ... letters 1470s-90s), .36 (Piero d'Ardinghelli? Rome 1492 letters), .37 start: no cipher.
- Paged (u0023-u0026): 29.36-29.39 (letters of Lorenzo/Giovanni de' Medici, Clarice etc.), 29.38bis, 29.39 (Rome, 1490s letters to Michelozzi): no cipher.
- Paged (u0027-u0034): 29.39 end, 29.41 (cc. 1-92, Giovanni de' Medici to Michelozzi, Rome 1490s), 29.42-.46, 29.47 (Lorenzo/Giovanni letters), 29.48-.51 (Cosimo I, 1550s-60s): no cipher. Mirror-image show-through (29.49 c.1v, 29.46 c.3v) checked at full size: clear text.
- Paged (u0035-u0038): 29.51-.53 (Cosimo I, grand-ducal letters 1550s-1680s; 29.53 Medici and Soderini-era printed/secretary letters), 29.54 (Latin letters, Rome 1490s-1510s): no cipher. 29.54 cc. 18r and 25r end with spaced initials 'E. V. R.me ...' / 'D. V. R. ...' (title abbreviations in clear Latin letters), checked at 1.6x: not cipher.
- Paged (u0039-u0051): 29.54 end, 29.55.1-.3 (288 imgs, Soderini/Latin letters to Michelozzi 1490s-1516), 29.56, .57, .58, .59 (letters to Michelozzi 1490s), 29.60.1.. (Andrea Cambini, 1497): no cipher seen at thumbnail scale.

## Close (19 Dec, 17:05)
- Paged to the ~3,000-image cap: 54 units, about 3,040 images downloaded and viewed (order.json idx 0-52, stopped at 29.67/idr 830579 c. 24r). Remaining ~57 units (incl. the 14 deferred known-cipher units) and ~3,290 images not paged.
- 29.60.1-29.66 (830251, 830294, 833305 = 29.63.1 506 imgs, 833812, 830525, 830562, 830579): no cipher. 833305 cc. 234r and 239r are plain-text lists (names; titular churches of cardinals, ca. 1503), not cipher. 833305 c. 35v (#72) is a mirror show-through, not cipher. "F. D. V." signatures are clear.
- Rows: 0 open, 0 closed. candidates.json = [].
- Resume point: order.json idx 53 (29.67, idr 830579 from c. 24r), sheets in scratchpad ginori2/sheets3 (u0080 last).

## Pass 2 (19 Dec): deferred known-cipher units first
- Download by `python -I dl2.py 97 111` (plain `python` fails here: this folder's `enum.py` shadows the stdlib; always run the scripts with `-I`). Sheets: `sheets4.py a b tag` (any order.json range, optional ink threshold), `big.py` (6-up at 520 px), `crop.py` (strips).
- 29.18 (94 imgs, Baccio Ugolini 1485-93): paged fully. Only cipher: c. 21r (Bracciano 26 Nov 1485), one line, glossed at its start. 7r (Italian postscript by 'Castellano in Roma'), 12r (Latin note) are not cipher. Row written (partly_read).
- 29.79 (18 imgs): cc. 1-2 cipher already catalogue 11296; cc. 3r-9v clear (Acciaiuoli 1525, Roberto Acciaiuoli); c. 7r/8r clear. No new piece.
- 29.91.d/e (128 imgs = cc. 1-64; cc. 1-26 are Calderini Latin/Italian letters 1474-96, 27-35 Salviati/Vespucci/Giudantonio, 36-46 Antonio da Colle 1490-91, 47-64 Carlo Martelli 1496): **new cipher: c. 41r and c. 44r (Antonio da Colle, 1491), c. 49r, c. 54r (glossed), c. 60r, c. 64r (Martelli to Bonsi 1496)**, besides the known 40r and 62r. 7 rows now in candidates.json together with 29.18 (6 open, 1 glossed). c. 83r (42r) and others with bleed-through are clear text, c. 63r and c. 59r clear (postscripts are clear Italian).
- 29.104 (26 imgs, Piero Alamanni 1486-92): paged. Known cc. 5r-6v (cat. 2216). **New: c. 12r (Naples 27 July 1492), one cipher line.** Rest clear. Row written (8 rows now).
- 29.105.a/b (76 imgs; Pucci/Antonio letters 1487, Piero Dovizi da Bibbiena to Michelozzi 1513): known 105.b c. 27 (cat. 11299). No further cipher: c. 37r bottom lines clear (postscripts), c. 34v marginal marks are scribbles, cc. 26r-36r (Bibbiena on Italian wars) clear.
- 29.111 (8 imgs): cc. 1r-2v (glossed only in part, new row partly_read), cc. 3r-4v = cat. 11291. No other piece.
- 29.114.a-d (80 imgs): Florentine key sheets (cc. 1r-19v alphabets and nomenclators, already in the repo as the key-sheet entries), then copy texts (cc. 21r-40v) and letters (to 37r): no ciphertext found, no new piece.
- 29.125 (26 imgs): c. 2r (Lorenzo to Michelozzi, Nov 1483) cipher, glossed in part: new row (partly_read); rest clear.
- 29.125bis (18 imgs, Lorenzo to Michelozzi, Jul-Aug 1484): lead 2213 = cc. 5r-6v. **New: c. 7r-v and c. 8r-v (1 Aug 1484), both heavily cipher with interlinear glosses**: 2 rows (partly_read). cc. 1r, 2r(3r), 4r clear (5, 21, 25 Jul 1484).
- 29.132 (92 imgs, Lorenzo to Michelozzi Dec 1489-Apr 1490, 46 leaves): lead 2212 = cc. 2r-3v (7 Dec 1489). **New: cipher (glossed) on cc. 16r-18r (25 Dec 1489), 25r-v, 31r-v (11 Jan 1490), 37r (14 Feb 1490), 39r-v, 41r-v**: 6 rows (partly_read). Rest clear letters/biglietti (cc. 1r, 7r-14r, 19r, 21r, 23r, 24r, 26r, 27r, 29r, 30r, 33r..., 43r-46r checked at 520 px). c. 35r and c. 43r not zoomed: dense and stained, no cipher seen at thumbnail.
- 29.136 (10 imgs): cc. 2r-3v = lead 2214; c. 1r clear. No new piece.
- 29.137 (202 imgs, Medici-circle copybook and letters 1481-1500s): known c. 13r (lead 2217), c. 16r (cat. 11294), c. 96r (lead). Everything else paged at thumbnail scale: dense clear text; suspects ruled out: c. 51v (arithmetic sums), c. 62v (bleed-through), c. 66v (clear Italian with ink bleed). No new piece.
- 29.140, 29.141 (14+4 imgs): c. 5r known (cat. 11292), c. 2r of 141 = lead 2215; rest clear (c. 3r Latin letter of Lorenzo/Giuliano, c. 4r clear). Deferred known-cipher units all paged (idx 97-110). Next: idx 53 on.
- idx 53-54 (pass 2 resume): 29.67 (BNCF0003830579, 48 imgs, Ivani/Michelozzi-circle letters c. 1r-24r and so on) and 29.68 (BNCF0003830628, 180 imgs, cc. 1r-90r: Michelozzi correspondence 1477-1517 from Rome, Naples, Germany) paged at thumbnail scale, all leaves. Seen and ruled out: 29.68 c. 77v (calligraphic pen flourishes with letters A, C, Q and "GRAVE": a writing exercise, not cipher). **New: 29.68 c. 90r** (Salzburg, 1 Mar 1490): three-line subscription in reversed or cipher-like script under a Latin letter; row 19 (open, solvability 2). Everything else clear.
- Pass 2 total: about 1,050 images this pass (dl3 796 + dl4 228 approx; cap 3,000 not reached because the deferred units were smaller than expected). Resume point: order.json idx 55 (next unit after 29.68), then on.
- idx 55-58 (29.69 cc.1-36, 145 imgs: Filippo Strozzi/Florentine letters 1490s; 29.70, 29.71, 29.72, 1-2 imgs each): all leaves viewed, clear Italian, no cipher.
- idx 59-60 (29.73, 6 imgs; 29.74, 88 imgs: Florentine/Roman letters to Lorenzo, 1480s-90s, with sealed address leaves): all leaves viewed, clear Italian; the only marks are small numerals on c. 12v addresses. No cipher.
- **Pass 2 closes here.** Images downloaded this pass about 1,150 (dl3 796 + dl4 402 less overlap), all viewed. Downloader stopped by me. Resume point: order.json idx 61 = BNCF0003831060 (29.75.a, 38 imgs), then 62-96 (2,336 images left in those units, listed by `python -I` over order.json/units.json).
