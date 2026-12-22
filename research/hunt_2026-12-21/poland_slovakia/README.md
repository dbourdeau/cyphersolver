# Lane poland_slovakia, 21 December 2026 (closed on request, not exhausted)

30 records in `ready.json`, all "not online" (catalogue description only; no scan was viewed). 31 in `held.json`. `check.py`: pass.

## Routes and terms with hits
- **Czartoryski Library printed catalogues** (dlibra.mnk.pl, editions 31840 = sygn. 5214-5319, 31841 = 5320-5441): full text searched for
  szyfr*, cyfrowan*, chiffr*, kryptogr*; 23 and 60 lines. Most of the finds (1831 missions, Hôtel Lambert agents). Edition 31832
  (6000-13522) was swept on 7 Dec and not repeated.
- **Czartoryski OPAC** (opac-bcz.mnk.pl): szyfr 33 record matches, szyfrowane 17, zaszyfrowany 12, chiffre; cyframi, tajnopis and others gave nothing new.
- **Ossolineum inventories** (repozytorium.ossolineum.pl), 21 volumes, stem szyfr*: 8 pending items, now 3 ready and 5 held.
- **Kórnik** (platforma.bk.pan.pl): szyfr* 18, szyfrem 30, zaszyfrowane 2, szyfrowane 11, chiffr, cyframi. Prefix queries for zaszyfr, cyfrowan,
  kryptogr and accented phrases return an error 500, so coverage is partial.
- **archive.org**: 23 printed catalogues (Ossoliński, Kraków Academy, Jagiellonian, Czartoryski, Gdańsk, Elbląg, Prague) searched in OCR text.

## Weak points
- Descriptions rarely say whether an office decipherment is present. The Hôtel Lambert and 1831 groups are the most exposed; keys and clear copies survive.
- Page lists cover whole letter groups; the cipher passages are not itemised. Page numbers come from an OCR text layer.
- Every ready record has its own web search, recorded with the exact query. Cryptiana and Lasry were checked only in the repository's cached material.
- Monographs word-searched in archive.org text (not read through): Pingaud, Lisicki, Skałkowski, Gadon, Barzykowski (vols. 1-2 badly scanned,
  3-4 fragments), Gawroński, Budzyński, Handelsman (1937; Czartoryski vol. 2), Jenerał Zamoyski vols. 4-5, a 2013 life of Waligórski.
  They moved ten records to held (letters printed in clear, or unclear which stay open) and narrowed six to the letters with no copy listed.
- Not checked: Chudzio 2008, Skowronek, Łątka, Panaitescu, Handelsman vols. 1 and 3, Dutkiewicz 1950, the Brlić papers printed in 1934-39.
- Ossolineum 530 has an estimated year, marked in its title. The roman size suffixes of some Ossolineum numbers come from OCR ("/1" read as "/I").

## Excluded
Keys and codebooks (BK 2538, 2539, 1560-3; BCz 6482-6486, 5755, 11725; Ossolineum 412, 18643), items catalogued with decipherments (BCz 624-626, 632, 933,
514, 5308), and BCz items already in the catalogue or held (5462, 5467, 6895, 512).

## robots.txt (kept under Daniel's decision, see BRIEF.md)
Paths used that robots.txt disallows: repozytorium.ossolineum.pl `/dlibra/results*` (2 requests) and `/Content/*/download*` (21, then 7 again
after the decision); dlibra.mnk.pl `/Content/*/download*` (3); katalogi.bn.org.pl `/discovery/search` (1 redirect, not repeated).

## Blocks (each host stopped there)
- Bot check: fbc.pionier.net.pl, jbc.bj.uj.edu.pl, dbc.wroc.pl, rcin.org.pl, zbc.uz.zgora.pl, dlibra.umcs.lublin.pl, kpbc.umk.pl, pbc.gda.pl
  (one script request and then one browser load, which showed the check).
- 403: eais.archyvai.lt, shs.cairn.info. No connection: bazy.oss.wroc.pl, bc.wimbp.lodz.pl, sbc.org.pl, rbc.rzeszow.pl, bibliotekacyfrowa.pl.

## Left
Czartoryski 5442-5999 beyond the OPAC words (no printed catalogue found); Polona/BN manuscripts (data.bn.org.pl works, no cipher term hit);
Raczyński, Rapperswil, Belarus, Hungarian and Transylvanian printed inventories, further minv.sk PDFs: not searched. bc.wbp.lublin.pl: 157 hits
for "szyfrowany", first page only, newspapers.
