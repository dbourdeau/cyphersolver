# print3: editions and source journals on archive.org, 24 December 2026

Host: archive.org only. Ready 9, held 21, attached 0. 434 volume texts and 68 phrases done; exact lists in `units.json`.

## What was searched

- Volume texts (`_djvu.txt`) from a queue of 6,656 editions and source journals in German, Latin, Italian, Dutch, Portuguese, Polish, Russian,
  Hungarian, Czech, Danish and Swedish, plus reports of the Historical Manuscripts Commission. The queue was built by title search and leaves out the
  volumes of print, print2, print_runs, print_runs2 and wave16.
- The texts kept by print and print2 were read again with a list of editors' phrases (unaufgelöst, nicht entziffert, senza decifrato,
  oupplöst chiffer, шифр не разобран and so on). This gave the Gyllenstierna and Urbich records.
- The full-text search service, with phrases in the same languages.
- In every text: runs of numbers, and editors' phrases near a word for cipher.

## Ready

1. Thököly to Du Vernay-Boucault, 26 April 1682: about 130 number groups printed, key missing. A key for this correspondence was printed in
   "An Account of the secret services of Monsieur de Vernay" (Wing L57). It is not on archive.org; the Oxford Text Archive has it as A49695.
   It has not been opened. **Test it first.**
2. Faigel to Akakia, 3 February 1682: about 55 groups printed, other values.
3. Eberstein and Landgrave Georg II, 1645.
4. Frederick II to Keith, 1757. 5. To Finck, 1758-59. 6. To de Grant, 1762.
7. Karl XI to Johan Gyllenstierna, 1677-80. 8. Berlin dispatch to Gyllenstierna, 1679.
9. Urbich and Dolgoruky, 1708.

In 3-9 the print does not show the cipher; the originals are in archives and were not seen.

## Already in the catalogue (met again, no action)

2227, 2591, 4023, 4485-4488, 8967, 8970, 11457, 11843, 11844, 11845, 11925, 11926, 11928, 11929, 11931, 12087, 12090, 12091.

## Terms, routes and trouble

- robots.txt closes only `/control/` and `/report/`. The terms page came back as an empty script shell and was not read directly. A web search
  quotes it as giving access for scholarship and research; no clause against scripts was found.
- One request at a time, three seconds apart, generic user agent. No 403, 429 or challenge.
- The full-text service often answered 400. Its message reports a 502 from its own search backend, so it is an outage and not a refusal.
  One 503 and ten 500 answers also came back.
- Page images: `https://archive.org/download/<id>/page/n<leaf>_w600.jpg`. The word-position files of some Google items return 404.
- Slips: for about 20 minutes three local processes ran instead of two, and a few short helper scripts ran beside the two later. A stale lock of
  this lane's own was removed a few times, so one three-second gap may have been missed.

## Left

- 6,221 of the 6,656 queued volumes (`volumes_left` in `units.json`). Only the first 10 to 24 volumes of most series were read. Portuguese (369),
  Russian and Ukrainian (about 1,080), Polish letters and memoirs (about 1,080), Italian letters and documents (about 820) and the Latin
  editions (600) were hardly begun or not begun.
- 459 of the 522 phrases (`phrases_left`), because the search backend was down most of the time. Phrases found more than whole volumes did,
  so run these first when it is back.
- The volumes of the Historical Manuscripts Commission read here (Sixth and Eighth Reports among them) gave only known targets:
  ormond1678, hm1648, yard1699.
- The Hungarian series on Thököly's diplomacy has more parts; only the volumes `magyartrtnelmit01bizogoog`, `00trgoog` and `02trgoog` were
  read. `bub_gb_dJTzAAAAMAAJ` (1891) was not.

## Second reader, 24 December 2026

All 9 records checked (`verified.json`): 1 ok, 4 corrected, 4 rejected to `held.json`. Ready is now 5.

- Thököly 1682 and Faigel 1682: every group checked on the full-size images (n773-n774, n551). Thököly has 130 groups in nine places; Faigel's
  cipher is on p. 536 (n551), not p. 535. The key pamphlet (OTA A49695) could not be tested: ota.bodleian.ox.ac.uk timed out and
  llds.ling-phil.ox.ac.uk refused the connection, so no terms page was read and nothing was fetched. A bounded crib attempt on Thököly's letter
  (gratiam, suam, Budam) gave consistent values but no reading; lead 1919 (Vat. lat. 13153) probably carries part of the same key.
- Eberstein: the 27 January letter is the landgrave's to Eberstein. Karl XI and the Berlin dispatch stay: the 1881 list gives the bundle.
- Rejected: Keith, de Grant and Urbich-Dolgoruky (print only, no cipher and no precise place); Finck (the 1759 cipher is printed in substance
  from the king's pencil notes; the 1758 letter is print only).
- Routes: archive.org only (one request every 3 s or slower, no 403/429). Texts read: Történelmi Tár 1887 and 1891, Revue des questions
  historiques 39, Eberstein vol. 3, PC XVI, XVII, XVIII/2, XXII, the Espelunda list, Guerrier 1873, HSH (two volumes, searched only).
