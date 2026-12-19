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
