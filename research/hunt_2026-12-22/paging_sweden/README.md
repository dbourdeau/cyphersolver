# paging_sweden (22 Dec 2026)

Riksarkivet, Stockholm: digitised volumes paged for undescribed cipher. 0 ready, 5 held, 4 key leads, 41 volumes.

## Route
- Images: `https://lbiiif.riksarkivet.se/arkis!<AID>_<nnnnn>/full/900,/0/default.jpg` with Referer `https://sok.riksarkivet.se/`; one request at a time, at least
  2.2 s apart. Viewer: `https://sok.riksarkivet.se/bildvisning/<AID>_<nnnnn>`. No 403 or 429 was met. The host's robots.txt and terms were not read.
- The Stafsund autograph collection (720807/11) answers 401, a login wall. R0002251 and R0002350 refused; not circumvented. The siblings were then not tried.
- Terms searched: none here; the volumes were chosen from the archive's listings (letters of diplomats and commanders).

## Method and its limits
- Each opening is split into halves and scored for digit-like writing. The top 96 halves per volume go on a contact sheet, which was looked at; suspects were fetched at 1800 px with their neighbours.
- Test: the known Sperling cipher pages (R0003391, images 108-109) ranked 1st and 6th of 146 halves among dense cursive.
- A page low in the ranking was not looked at. A cipher in ordinary letters or a few cipher words inside a clear letter can be missed.
- "Every second image" means the odd numbers only: a passage confined to an even-numbered image was not seen.

## Volumes paged
Every image fetched (10): R0002222 (known target casimir1631); 754/2/XXIII/8/2, 5, 7 (A0070132, A0070135, A0070137); 720807/02/6/V/17 a and b (R0003551, R0003552);
720807/02/5/II/9 (R0001293); 1134/14/11/3 (R0003393); 710003 K 193 (A0073597), K 373 (A0073768).

Every second image (31):
- 710003, Kungliga arkiv: K 173 (A0073577), K 179 (A0073583), K 233 (A0073637), K 234 (A0073638), K 252 (A0073656), K 255 (A0073659; images 161-220 in full), K 338 (A0073731), K 1024 (A0076337).
- 710003/03/010, letters to Duke Karl the younger: K 363 (A0073758), K 364 (A0073759), K 374 (A0073769), K 375 (A0073770), and A0073760, A0073761, A0073762 (images 195-290 in full), A0073764, A0073766, A0073767.
  The last six are taken to be K 365, 366, 367, 369, 371 and 372 from the A numbers of their neighbours; no listing confirmed it.
- 754/2: XI/6/2 (A0070126), XI/6/4 (A0070128), XVIII/3/1 (R0003555), XXIII/8/1 (A0070131), XXIII/8/9 (A0070139).
- 720791/01/IV/06/1, 2, 4 (R0000400, R0000401, R0000403).
- 1133.05/7-9 (R0000589, R0000590, R0000591); 1134/14/11/2 (R0003392); 720807/02/5/II/8 (R0000804).

## Finds
- Held after the second reading: Fersen papers, "N° 6. - 1", R0003551 images 301-304. Its clear text is in the next volume, R0003552 images 42-46, under the same number: extracts of
  Berlin dispatches of 21, 24 and 28 January 1792. The first pass missed it. Files: n6_transcription.txt, n6_clear_text.txt, n6_key_partial.tsv; tests and controls in held.json.
- Lead: targets/armfelt1791b, unread, shares about half of its groups with this code (key_leads.json); not read with the partial key.
- Held: apostilles 30 and 31 (deciphered at the time); the slip with key word "adroit" (read); Stenbock 1714 in K 255 (interlinear, already targets/stenbock1714);
  Ekeblad to Duke Karl, 1767-68, A0073762 (sign cipher; one passage has its reading written in and that key reads the two openings tried; the rest of the bare passages were not read).
- key_leads.json: worked examples for the Fersen codes and the Ekeblad cipher.
- The other paged volumes showed no unread cipher on their sheets.

## Not repeated (earlier sweeps)
Diplomatica, Stedingk, Reuterholm, Tessin, De la Gardie, Ericsberg, Oxenstiernska (two digitised), Kanslikollegium, 1133.07, 1133.08, parts of 1133.01-05, and K 368, 370, 376 and R0003389 (existing targets).

## Second reader (22 Dec 2026): searches run
- All of R0003551 images 241-312 and R0003552 images 1-48 on contact sheets for a clear copy or a numbered list; R0003552 images 42-46 at 1800 px. No numbered list was seen there.
- Klinckowström II (archive.org OCR): Carisien, Villette, Jarry, remboursement, "sous la cendre", "double contingent", Alopeus. One paragraph of N° 6 is printed in no. CXLII, pp. 163-165.
- One web search (Carisien, Ségur, Schulenburg, January 1792): no edition of the dispatches found. Söderhjelm, Farnsworth and Evelyn not checked.
- Repository: known.py on the shelfmark, Fersen and 1792; grep of targets/ and research/ for Fersen, Taube, Gustav III, Stafsund, Carisien. No key for this code was held.

## What is left
- Queued, not paged: K 174 (A0073578), K 194 (A0073598), K 343 A (A0073737), K 343 B (A0073738), K 344 (A0073739), K 346 (A0073741), K 1025 (A0076338; 15 or so images fetched, not looked at), K 1027 (A0076340), K 1035 (A0076348);
  720791/01/IV/04/37 (A0076244); 754/2/XXIII/8/3, 4, 6, 8, 10 (A0070133, A0070134, A0070136, A0070138, A0070140); 1134/17/16/1b and 2 (R0003387, R0003388).
- 1133.01/1-5 (R0000447-R0000451), 1133.02/2 (R0000483), 1133.05/6 and 10 (R0000588, R0000592).
- Set aside as unpromising, not paged: K 180, K 225, K 226, K 230, K 235, K 251, R0000402, R0000404.
- Even-numbered images of the 31 volumes above.
- Login needed: 720807/11/I/1-3 (R0002249, R0002250, R0002251), 720807/11/II/21 and 29-32 (R0002350, R0002763-R0002766).
- The archive's handwritten-text search was not used by this lane.
