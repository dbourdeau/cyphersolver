# PARES sibling paging log (20 Dec 2026)

## Blocked at the start: HTTP 403 from curl, no images fetched

- 20 Dec 2026: every request to pares.cultura.gob.es from this machine (public IP in Chicago, US, AT&T) returns
  `403 Forbidden` (239-byte Apache page): `catalogo/show/3688100`, `catalogo/description/3688100` and the site root,
  each with a fresh cookie jar, with and without a browser User-Agent and Accept-Language es-ES headers.
  It is not a 429, and the root page is refused too, so it looks like a geo block (non-Spanish IP), not the
  IP-wide rate limit of 28-29 Oct. STRATEGY.md says PARES wave 1 runs "in Chrome over the Spanish VPN"; the brief for
  this run forbids Chrome and gives a curl route, which cannot work from this network.
- Units paged: 0. Images: 0. Rows written: 0. candidates.json not created.
- Unit list prepared (124 PARES volumes in volumes.json, minus AHNOB Toreno 79 and Santa Cruz 9; 36 remain). PARES ids from
  the catalogue links: AGS Alemania leg. 641 bis = 3898743 (4642-4645); AGS Flandes leg. 510/516/518 = 4303417
  (4735-4738, 4734); AGS Alemania leg. 692 = 4293208 (4647); AGS Guerra y Marina leg. 19 = 4735509 (7043);
  AHN Diversos-Colecciones 161 N.5 = 3738591, 161 N.1 = 3735700, 155 N.13 = 3688100, 50 N.2 = 3528993, 195 N.51 = 4180419;
  AHNOB Baena 6354614, Osuna CT.80 D.10-12 = 3920970/1/2, Osuna CT.8 D.5 = 3939460, D.2 = 3939457, Osuna C.1635 D.133 = 5608534,
  D.164 = 5612014, Frias C.28 D.1 = 3964726, Frias C.1887 D.93-98 = 13187073; AGI 300401, 121902, 64073;
  CDMH 660690.. (rows 10873-10885), Consejos 12204 = 12925819, FC Primo de Rivera 3378890, Exteriores 12628647.
- Resume point: start of unit list (AGS Alemania leg. 641 bis, PARES 3898743), once a Spanish exit (VPN or Chrome on a
  Spanish connection) is available. Test with `curl -s -o /dev/null -w "%{http_code}" https://pares.cultura.gob.es/`.

## Chrome attempt (20 Dec 2026, after the corrected brief): HTTP 429, stopped

- Opened one own tab and loaded `catalogo/show/3898743` once. PARES answered "429 Too Many Requests"
  ("The user has sent too many requests in a given amount of time"). One request only from this session, so it is the
  IP-wide limit seen on 28-29 Oct (the Spanish VPN exit is probably shared, or other sweeps are running), not this run's pace.
- Stopped at once per the brief. Tab closed. Units 0, images 0, rows 0; no candidates.json.
- Resume point unchanged: AGS Alemania leg. 641 bis (PARES 3898743). Wait (hours), then test the root page first.
