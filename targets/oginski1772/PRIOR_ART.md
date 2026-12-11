# PRIOR_ART: AGAD ZbPop 317 (Ogiński, Vienna, 1772-1774) v1.0, 4 Dec 2026 (UTC)

Verdict: **CLEAR as far as checked, with RISK.** No reading, transcription or key match of ZbPop 317 found. RISK: the unit title says the letters were deciphered at the time ("iuż decyfrowanych"), so the King's/Department's clear copies exist or existed (not located in the ZbPop inventory; see row 6), and historians may have used them. The key card ZbPop 454 (Ogiński/Burzyński) is public on szukajwarchiwach; no published match of it to ZbPop 317 found.

| # | Source | Query | Date (UTC) | Result | URL / file |
|---|---|---|---|---|---|
| 1 | Cyphersolver catalogue.json + leads.json (fresh copies 3 Dec) | Ogi, Ogiński, Oginski, Popiel, ZbPop 317, Wiede, Stackelberg | 2026-12-04 | 0 hits for Ogiński / ZbPop 317 (only Ogilvy, Ogier, Busbecq; ZbPop hits are other units) | /home/claude/bigbooks/catalogue.json, leads.json |
| 2 | Local cyphersolver checkout (HEAD a536957, 14 Nov) | grep ogi[nń]ski, ZbPop 317 in *.md, *.json | 2026-12-04 | 0 hits | local checkout (path removed 4 Dec 2026) |
| 3 | Dossier #1 (3 Dec): DECODE public search, Polish web search, Dukwicz/Zielińska 2017 | (sourced) | 2026-12-03 | none; IH PAN 2017 edition covers King-Stackelberg 1773-75, not these letters | /home/claude/bigbooks/TOP10_DOSSIER_v1.0_3Dec2026.md |
| 4 | WebSearch | Ogiński poseł Wiedeń 1772 1774 depesze szyfr korespondencja Stanisław August | 2026-12-04 | Found the IH PAN series "Korespondencja polityczna Stanisława Augusta: Wiedeń" (Jusupović, Danilczyk) | https://findit.library.nd.edu/Record/004445245 |
| 5 | RCIN PDF of that series, t. I | fetched (WebFetch, first 100k chars) | 2026-12-04 | t. I covers 1 Jan 1788 - 25 Dec 1790 only; sources ZP 90 and 424; no Ogiński 1772-74. Notes that Vienna letters survive "as originals or decipherments" | https://rcin.org.pl//Content/128045/PDF/WA303_158432_II13912-1_Jusupovic-Danilczyk.pdf |
| 6 | AGAD inventory ZbPopiel12 (local parse) | ogi[nń]sk, Wied, Vienn, Zawisz, 1769-1776 | 2026-12-04 | No unit of Ogiński clear despatches 1772-74 found. Related: ZbPop 48 (Ogrodzki to Ogiński No 30, 15 Aug 1772, annex), 150/151 Miscellanea Polono-Austriaca 1769-78, 154, 156 Misc. Austriaca, 385 Zawisza chargé d'affaires Vienna 1772 (with the ministry), 425 Everhardt 1774 "8 Briefe a Mr. Ogiński". Not opened | /home/claude/books_next_3Dec/dl/ZbPopiel12.txt |
| 7 | WebSearch | "Andrzej Ogiński" poseł Wiedeń 1772 | 2026-12-04 | Envoy identity not confirmed from the results (pl.wikipedia fetch needed an approval nobody could give). Brief says Michał Kazimierz; the 1772-74 Vienna envoy is more probably Andrzej Ignacy Ogiński (1740-1787): NOT CHECKED | - |

Not done: Tomokiyo / Lasry pages (fetch needs approval tonight), archive.org full-text, Czartoryski Library catalogue, AGAD Archiwum Królestwa Polskiego. These are the open prior-art checks.

## Envoy identity (4 Dec 2026)
- pl.wikipedia "Michał Kazimierz Ogiński" (raw text fetched by curl, web/mko.txt): hetman, joined the Bar Confederation 1771, routed at Stołowicze 23 Sep 1771, then emigrated; "Do 1776 roku przebywał w Wiedniu, Paryżu" as a private émigré. So he was NOT the King's envoy in Vienna in 1772-74 (the brief's name is wrong). [sourced]
- Andrzej Ignacy Ogiński (1740-1787): the probable envoy; NOT CONFIRMED from a source tonight (wiki fetch refused; two web searches gave no line). The key card names only "JmPan Ogiński".

## Added 4 Dec 2026 (filing)
| # | Source | Query | UTC | Result | URL |
|---|---|---|---|---|---|
| 8 | Cyphersolver GitHub issues and PRs (REST search API) | Oginski; Ogiński; "ZbPop 317"; "Popielów 317" (is:issue and is:pull-request) | 2026-12-03T15:20Z | 1 PR hit (#747 lewenhaupt1706, unrelated) and 1 issue hit (#317, number collision, unrelated); nothing on this unit | https://github.com/dbourdeau/cyphersolver |
| 9 | Cyphersolver main: targets/oginski1772 and catalogue.json | raw GET | 2026-12-03T15:20Z | folder absent (404); catalogue 0 hits for Ogiński / sygn. 317 | https://raw.githubusercontent.com/dbourdeau/cyphersolver/main/catalogue.json |

## Full references
- Monika Jusupović and Adam Danilczyk (eds), Korespondencja polityczna Stanisława Augusta. Wiedeń. Tom I (1788-1790), Warszawa: Instytut Historii PAN, 2016. Covers 1788-90; not these letters. RCIN PDF above.
- Archiwum Główne Akt Dawnych, inventory of Zbiór Popielów (ZbPopiel12.xml, https://www.agad.gov.pl/inwentarze/ZbPopiel12.xml), entries 48, 150-156, 317, 385, 425, 444-454.
- Stanisław Staszic, Przestrogi dla Polski (1790), text from Wolne Lektury (https://wolnelektury.pl/media/book/txt/przestrogi-dla-polski.txt, fetched 3 Dec 2026, md5 1dbdae862d942785a21de0255901dbb7): control lexicon only. INCOMPLETE: edition and licence of the Wolne Lektury text not recorded.
- IH PAN edition of King-Stackelberg talks 1773-75 (Dukwicz and Zielińska, 2017), as cited in the 3 Dec dossier. INCOMPLETE: full title, pages and persistent id not recorded in this folder.

## Gaps (not checked)
Tomokiyo (Cryptiana) and Lasry pages; DECODE logged-in search; archive.org full text; Czartoryski Library; AGAD Archiwum Królestwa Polskiego; the clear copies the unit title implies (not located). Verdict unchanged: CLEAR as far as checked, with RISK (the cabinet deciphered these letters at the time; the clear copies were not found and may have been used by historians).
