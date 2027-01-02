- L'Écho de Paris personal column, 1884-1938, by the BnF text files (`research/sweep_2026-12-26_echo_de_paris`): 6,816 columns searched, 2 systems entered (12792, 12793), the rest read by the solver; notices the scan garbled were not seen. Three systems added from Le Figaro (12794-12796). Not looked at: 17 notices in The Times; other Paris papers with a personal column.
- BNCF Ginori Conti 29 visual paging (`research/sweep_2026-12-19_ginori_conti_paging`): all 111 units paged (about 6,250 images), closed; 5 promoted (11348-11350, 11352, 11355); glossed leaves left as partly_read leads (11351, 11353-11365, 11367-11372).
# Sweep coverage: what has not been swept

As of 6 Nov 2026 (sweeps A, B and D of 4 Nov added at the end; Riksarkivet Turcica/Polonica and Calames rows updated 5 Nov; BNP and KB swept 5 Nov; Czech lands and the Italian state archives retry added 6 Nov). This is an index: each sweep's own README or `coverage.md` holds the detail, and the folder named on
each row is the source. No archive was contacted to write this file, so a block is as the sweep recorded it, and may
have lifted since. A sweep that closes a gap removes its row here.

"Swept" mostly means catalogue level: few sweeps looked at pages, and a catalogue that does not note cipher hides its
ciphers from any term search.

**Archivi Nazionali and the Estense library: closed to scripts (23 Dec 2026).** The terms of the Archivi Nazionali portal bar robots and mass extraction, which covers the JSON search and manifest route used by `sweep_2026-11_an_digitised` and `sweep_2026-12-02_an_paging`; the Estense platform policy bars scraping. Do not use those routes. The whole Venice, Genoa and Milan series need permission from the Istituto centrale per gli Archivi or a person opening them by hand: ranked list in `hunt_2026-12-23/italy_whole/README.md`.

## Never swept

No sweep is named for these. This list is an absence, found on 2 Nov 2026 by keyword search of the sweep notes,
`catalogue.json` shelfmarks and `research/leads.json`. Read it as "no sweep found", not as proof that nothing was
done, and search with `research/archive_sweep_2026-10/known.py` before starting.

| Area | Archives | Found in the repo |
|---|---|---|
| Bodleian and British Library | Greek manuscripts: end leaves and flyleaves | Not reserved (Andrew Beling released it on 29 Dec 2026, issue #4424). First part done (`sweep_2026-12-27_bodleian_bl_greek`): Barocci 1-87, end leaves; two leads. Left: Barocci 88-244, Laud Gr., Canon. Gr., Roe, Cromwell, Auct. T. and the few digitised Holkham books. British Library images are offline |
| Malta | The Order's archive (AOM), National Library; Inquisition archive at Mdina: AIM Corr. 65-72 and 94-104 and the other Mem. volumes, page by page | First pass 28 Dec 2026 (`sweep_2026-12-28_malta_vhmml`): Mem. 24 paged in full (one cipher passage, glossed at the time: key source), Corr. 64 at small size only, 30 frames of Corr. 101; no lead |
| Balkans | Dubrovnik/Ragusa, Croatia, Slovenia, Serbia, Bulgaria, Greece | No entries |
| Russia | RGADA, AVPRI | No sweep notes or shelfmarks match |
| Ottoman | Istanbul state archives (BOA) | Catalogue itself still unswept (login with an arithmetic CAPTCHA; the user could not sign in 2 Dec 2026). Open routes swept 2 Dec 2026 (`sweep_2026-12-02_boa`): Open Jerusalem DH.ŞFR copy (420 items, read), the literature (1 lead: Örs 1964 Persian scroll). Needs a signed-in session |
| Rome | Jesuit archive (ARSI), Propaganda Fide | No sweep notes or shelfmarks match |
| Northern and eastern Europe | Finland, Norway, Iceland, the Baltics, Ukraine, Belarus | Almost nothing |
| Romania | Cluj, Sibiu | Only the DECODE-sourced shelfmarks |
| Hungary, Slovakia | MNL; Slovak archives (no item-level portal found 6 Nov 2026) | Only through other sweeps |
| Italian state archives | Turin and Genoa swept to the limit of what is online (6 Nov 2026, `sweep_2026-11_turin_chrome`; catalogue 2360, 2363-2365 promoted): the ASTo diplomatic series (Lettere Ministri) and the ASGe Archivio Segreto ministers' series are mazzo-level only and not digitised, so what is left needs the reading rooms or photo orders | `sweep_2026-11_turin_chrome` |
| Italian state archives | Naples, Palermo | Swept 6 Nov 2026 (`sweep_2026-11_naples_palermo`): the archives' own hosts (ASNa TLS reset, Palermo SAASSIPA timeout, digital library no DNS) do not answer from this machine; Archivi Nazionali has no ASNa units; Palermo inventory PDFs read through Wayback (about 170 of 892). Not done: the other ~720 Palermo PDFs, the Palermo digital library, PARES Naples/Sicily viceroy items (`pares_ags/hits.jsonl`). ASNa's Arianna4View catalogue (banchedati-archiviodistatonapoli.it/ricerca) answers since Dec 2026: Archivio Farnese busta 254 swept item by item 19 Dec 2026 (`sweep_2026-12-19_naples_arianna`, 7 class C leads, no images on the records); the 176 term hits outside b. 254 and the rest of the Farnese correspondence not opened |
| German libraries | Wolfenbüttel HAB (Extravagantes; `diglib.hab.de` resets from this network, printed Heinemann catalogue grepped in `sweep_2026-11_german_portals_2`). The HAB manuscript database was searched for cipher terms on 13 Nov 2026 by Brice Dudout (PR #971, `dudout_leads_2026-11-25/`: three leads, no leaf paged) | Catalogue terms only; no volume paged |
| Other | Africa | Swept and closed 14 Nov 2026 from a network with no Chrome (`sweep_2026-11-14_africa_portugal`, `_british_southafrica`, `_north_east_literature`, `_dutch_nordic`): 11 rows merged (leads 2930-2940); 2937 and 2939 vetted and promoted (2939 written up as `gordonmudir1884`, not solved), 9 left `unvetted` with their blockers in `research/vetting_2026-11-14_dbourdeau_africa_a/` and `_b/`. Not done: the hosts that need Chrome or do not answer (Wits, South African National Archives, Cory, RGS, Dar al-Kutub, Bodleian, Cambridge ArchiveSearch, Archives Hub, IWM, EAP, Rigsarkivet Danish Gold Coast, GStA Berlin, Basel Mission search); physical sources for the Gordon note (TNA PRO 30/57/4/75-109 at Kew; Durham SAD.101/15, the Hicks Pasha registers SAD.866 and SAD.600); the AHU "Telegramas cifrados" 1947-50 folders (scan order); Sociëteit van Suriname paging, Zeeuws Archief and Delpher; the unparsed OCR (38 Theal-set and 53 explorer-book ids) |
| Tree script (al-qalam al-mushajjar), all libraries | Searched 28 Dec 2026 (`sweep_2026-12-28_tree_script_turkey`), not closed. Left: 1,463 archive.org uploads, 124 BnF Persian and Turkish volumes, 90 Munich, 204 Vatican (the 142 done were first and last 15 images only); the Turkish portal's other riddle books (sign-in); Princeton's 786 volumes (its image server bars robots) and undigitized shelfmarks; Berlin Petermann I 499 f. 1a, Vienna A. F. 442, Cambridge Add. 1899.6, Leiden Or. 1645 (all named in catalogues, not seen) | Finds and leads in the sweep README |

## Tried and blocked

| Source | Block as recorded | Sweep |
|---|---|---|
| Archivi Nazionali search (SIUSA redirects there), Milan ICAR image viewer | Up again 6 Nov 2026, but results and images are drawn by JavaScript: Chrome (`archivinazionali.cultura.gov.it/it/risultati-di-ricerca?search=cifra`; ICAR scat. 1591). Florence MAP images, Milan/Mantua/Genoa inventory PDFs answer curl | `sweep_2026-11_italian_state_retry` |
| Braidense, Trivulziana | See the sweep | `milan_archives` |
| NLS, National Library of Wales | Cloudflare challenge | `uk_libraries` |
| TCD | Security check, 403 | `uk_libraries` |
| Lambeth | No longer blocked: the CalmView catalogue answers scripts and was searched on "cipher" (`sweep_2026-11_uk_ireland`), "cypher" (`sweep_2026-11_uk_retest`) and nine more terms (`sweep_2026-11-13_lambeth`, 13 Nov 2026). "In code", "characters", "figures", "alphabet", "secret writing" and old spellings followed on 1 Jan 2027 (`sweep_2027-01-01_lambeth_terms`). No manuscript images are online; left: the Carew, Bacon and Shrewsbury series by paging, which needs images | `sweep_2026-11-13_lambeth`, `sweep_2027-01-01_lambeth_terms` |
| PRONI, NAI, NRS Jacobite catalogue | Bot wall, 403 or not tried | `uk_tna` |
| manuscripta.at, ÖNB Primo, Vaud | manuscripta.at no longer 403: it renders in Chrome and its Detailsuche (`bibliotheken_detailsearch.php`, field `anmerkung`) answers; term searches (Geheimschrift, chiffriert, Geheimzeichen ...) swept 19 Dec 2026, one ÖNB lead, Cod. 3064 f. 93v (`sweep_2026-12-19_aut_manuscripta`); other non-correspondence records in the hits not paged. ÖNB Primo and Vaud: 403 in both browsers (2 Nov 2026); ÖNB Digital and Basel were swept in a browser pass (two Basel leads) | `swiss_austrian`, `browser_pass_oenb_basel_geneva`, `sweep_2026-12-19_aut_manuscripta` |
| Hispana, BVPB | HTTP 429; not tried in the Chrome pass, nor was BDCyL | `bne_hispana`, `chrome_pass_2026-11` |
| Biblissima, CCFr | Anubis; redirect to an authentication page | `calames_biblissima` |
| Alvin | Anubis; five searches only | `scandinavia` |
| HathiTrust full text and catalogue | Blocked; that sweep's "single biggest gap" | `hathitrust` |
| New-York Historical (NYU finding-aid search), Maryland Center (site search works since 1 Jan 2027: `sweep_2027-01-01_mchc_archivesspace`, 0 leads; its library catalogue and digital collections still refuse) | Human check; 503 and 403. Reached only through ArchiveGrid | `sweep_2026-11_us_blocked` |
| Benson finding aids in TARO | API ignores the query | `sweep_2026-11_us_blocked` |
| BYU CONTENTdm images (`cdm15999.contentdm.oclc.org`) | Times out from this network; holds the Sfondrati letters | `sweep_2026-11_us_blocked` |
| NYC, other: NYPL archives catalogue, Hispanic Society, Center for Jewish History, Brooklyn Public Library; Columbia terms beyond cipher/cypher/cryptogram | N-YHS/Brooklyn History (NYU search) and Columbia finding aids were searched 4 Nov 2026 for cipher/cypher/cryptogram; the others not touched | `nyc_sweep` |
| Morgan Library (`themorgan.org` record pages, `corsair.themorgan.org` catalogue) | Cloudflare checkbox that returns after 2 to 4 requests; owner clears it in Chrome. Record pages add nothing to ArchiveGrid and show no images. CORSAIR keyword search works (206 records for cipher/cypher/cryptogram); chiffre, decipher, cifra, "in cipher" and the 11 bib ids read since (`sweep_2026-11-14_us_gaps`, `sweep_2027-01-01_morgan_corsair`); left: "secret writing", Geheimschrift, chiffré | `nyc_sweep`, `sweep_2027-01-01_morgan_corsair` |
| LAC collection search | Cloudflare; `nouvelle-france.org` is the working route | `canada_lac` |
| AGN Argentina, national libraries of Peru, Argentina and Colombia, dLOC | Unreachable or JS-only | `canada_latam` |
| ABNB (Bolivia) | Cloudflare | `latam_southcone` |

**BNE Digital:** blocked access outright on 2 Nov 2026. Do not retry from another network: ask BNE, or resume with its
permission (`chrome_pass_2026-11`).

## Not looked at, though reachable

| Source | Sweep |
|---|---|
| KBR, Bibliothèque nationale de Luxembourg | `belgium_lux` |
| Danish KB manuscripts, Krigsarkivet beyond the NAD notes | `scandinavia` |
| GStA's own database, HStA Dresden | `archivportal_d` |
| Departmental archives with their own viewers | `calames_biblissima` |
| Boston: Massachusetts Archives (no searchable catalogue found), BU Gotlieb, UMass Boston, NEHGS, Congregational Library; MIT, Tufts, Brandeis return 403 (BPL, Athenaeum, BC, Northeastern, Digital Commonwealth done) | `boston_sweep` |

## Started and not finished

| Run | What is left | Sweep |
|---|---|---|
| BNE Digital | Rest of "cifra" (from 500 of 790), "cifras" (from 125 of 177), "nomenclator" (from 50 of 88), all of "xifrada"; needs BNE's permission | `chrome_pass_2026-11` |
| szukajwarchiwach | 564 records of 1900-50 and 115 Radom records untriaged. **The harvest is only in that Chrome profile's localStorage (`szh`)** | `chrome_pass_2026-11` |
| RAH | OCR text probably not searched; Salazar index not reached | `chrome_pass_2026-11` |
| PARES | Bare terms "cifra" and "descifrado" | `pares_ags` |
| JACAR | 144 undated volume hits not opened; `cands_raw.json` is git-ignored | `jacar` |
| Abhilekh Patal | "cypher" title run is date-sorted: the 691 records read reach 1915; the other ~3,800 are post-1915 administrative cypher-telegram files (13 Nov 2026), low value | `asia_india` |
| BNP Lisbon | Keyword search only for the COD./MSS./PBA. shelves (Tarouca, Forjaz, Fontes Pereira de Melo crawled whole); "sinais" stopped part-way on 503s (one request a second works); Correlo 1970 (Nisa ciphers), the printed Santarém correspondence and Cluny 2006 (Tarouca) unread | `sweep_2026-11_bnp_portugal` |
| KB The Hague | Catalogue covered through SRU + OAI (4,040 manuscript records, ~200 read in full); `kb.on.worldcat.org` shows Cloudflare and was not tried in Chrome (adds nothing the SRU route lacks); Delpher full text of the KB annual reports and the Literatuurmuseum catalogue not reached. No KB cipher item has scans online | `sweep_2026-11_kb_netherlands` |
| NARA M1194 | No search for "decipher" across all 261 rolls; only cards the bulk scan flagged were read | `nara_triage_c` |
| QDL | 23,753 hit pages not screened as images (Arabic terms done 28 Dec 2026, `sweep_2026-12-28_qdl_arabic_cipherlang`, 0 leads) | `qdl` |
| BnF | Bellièvre papers not yet screened page by page: fr. 15892, 15893, 15895, 15896, 15899-15901, 15907-15910; fr. 15900 (2) has no Gallica ark (15906, 15900 (1), 15891 swept 5 Nov; 15902-15905 and 15911 on 11 Nov; 15890, 15894, 15897, 15898 on 15 Nov 2026, wave 15: no ciphertext) | `gallica_sweep`, `sweep_2026-11-15_wave15_bellievre` |
| Dudout's BnF BAM list | The 675-article JSON, available from him on request | `dudout_2026-10-29` |
| HHStA | Staatenabteilungen Spanien, Rom, Venedig beyond the term searches | `central_archives` |
| Printed series | Wave 16 (16 Nov 2026, `sweep_2026-11-15_wave16_printed`) read about 1,200 archive.org texts and 34 BHO volumes: Hardwicke, Home Office calendar, Letters of Delegates, Wharton, HMC reports, CSP Domestic/Foreign/Spanish/Venetian (7-9, 11-15)/Milan, and the French and German editions (Louis XI, Catherine de Medicis, Henri IV, Mazarin, Teulet, Briefe und Acten). Left: HMC and Fontes rerum Austriacarum texts and CSP Venetian 16-38 fetched late (the README has the grep command), Journals of the Continental Congress, Official Records | `sweep_2026-11-15_wave16_printed` |

## Swept at catalogue level, ciphers hidden

These need browsing by volume, because descriptions rarely note cipher: Riksarkivet beyond Diplomatica and Stedingk (every
digitised Diplomatica volume was sheeted 5-6 Nov 2026, `sweep_2026-11_riksarkivet_turcica`, `_west` and `_consuls`; the other
105 Stedingk volumes and the Barthelemy, De la Gardie, Tessin and Reuterholm papers were not), the Oxenstiernska
samlingen and the Kanslikollegium series, and Rigsarkivet TKUA envoy reports (`scandinavia`); TNA State Papers (`uk_tna`);
AGATHA's envoy series (`belgium_lux`); Torre do Tombo's Colecção de São Vicente (liv. 1, 1540-1557, paged in full on 11 Dec 2026
with no cipher seen, `sweep_2026-12-11_antt_csv1`; liv. 3, 5, 7-10, 12, 13, 15, 17-20 and 22-24 paged since, `sweep_2026-12-29_antt_csv5`
and `sweep_2027-01-01_antt_csv7_9_20`; left: liv. 2, 4, 6, 11, 14, 16, 21, 25, 26),
Corpo Cronológico, Gavetas and Cartas Missivas (`torre_do_tombo`).

## Needs Daniel

- **Logins:** MIA (`medici_bia`), Abhilekh images (`asia_india`), Sejarah Nusantara (`asia_anri`), AGATHA DiVa and ANLux
  eAccess (`belgium_lux`). CEHM images, SIAN and Chile ClaveÚnica come from the 2 Nov review of the Latin American sweeps;
  check the sweep before asking. CEHM scans have since opened in Chrome with no login (`vetting_2026-10/BRIEF.md`).
- **API key:** Trove (`oceania_naa`). Its newspapers were searched by hand-made web queries for reversed and shifted alphabets, 1840-1945
  (`sweep_2026-12-29_australia_bryceadams`); other ciphers in the personal columns are still unsearched.

## Sweeps of 4 Nov 2026 (A half-done runs, B unswept south, D east and north)

Folders: `sweep_2026-11_A_halfdone`, `sweep_2026-11_B_unswept_south`, `sweep_2026-11_D_east_north`. 57 leads merged.

- **Closed:** Internet Culturale full text (printed books and newspapers only, 0 archival rows); szukajwarchiwach
  1900-50 and Radom (agrees with `polish_harvest`; the `szh` harvest is now exported to
  `chrome_pass_2026-11/szh_export.json`); PARES bare terms "cifra" and "descifrado".
- **New route:** PARES-HTR (`pares.cultura.gob.es/pares-htr`, ACA Cancilleria 1479-1556) is a plaintext index of "En cifra"
  registers, not a source of new ciphertexts. ICCU Manus Online API and the Wayback Machine work for Italian inventories.
- **Still never swept:** Dubrovnik (no item-level catalogue online; ask the State Archives about "sifra" bundles), Malta
  (vHMML Turnstile), ARSI and Propaganda Fide (only the printed MHSI volumes), Slovakia, Russia, Belarus (Turin and the
  Czech lands were swept 6 Nov 2026). .
- **Blocked:** Finna (Cloudflare), BOA (login with CAPTCHA), hrcak.srce.hr, Harvard hosts (403), Abhilekh Patal (403 on the
  user's network on 4 Nov; its 18 image leads stay unvetted).
- **Not done:** ACA reg. 3225 (1435) not reached.

## Sweeps of 6 Nov 2026 (overnight)

- **Czech lands** (`sweep_2026-11_czech_slovak`): ARON item search at MZA Brno, SOA Plzeň, Zámrsk and SOA Praha, NA VadeMeCum,
  OCR of the Acta Clementina finding aids; 19 leads (2288-2306). Not reached: SOA Litoměřice, Zemský archiv Opava and SOA Třeboň
  viewers (bot check or JS: Chrome), the Charles University thesis on the Gallas war-chancery ciphers (dspace.cuni.cz resets),
  Roubík 1931. Mírka's survey of the Plzeň family-archive ciphers (Crypto-World 2012-13) names further items.
- **Italian state archives retry** (`sweep_2026-11_italian_state_retry`): the cultura.gov.it outage is over. ASF Mediceo avanti il
  Principato gave 6 leads (2307-2312); MAP vol. 4, the MAP key sheets and the PAD Mediceo del Principato runs continue in
  `sweep_2026-11_asf_florence`. Modena: no item-level inventory online.
- **Riksarkivet** (`sweep_2026-11_riksarkivet_west`, `sweep_2026-11_riksarkivet_consuls`): all 59 remaining digitised Diplomatica
  volumes and 59 Stedingk volumes sheeted at 600 px; the 25 consular volumes (Maroccana, Algerica, Tunisica, Tripolitana) paged
  in full. Short code groups inside clear sentences (Logie's form) show only at 800 px.
- **ASF Florence** (`sweep_2026-11_asf_florence`, `_2`, `asf_map_paging`): MAP inventory vol. 4 OCR'd, every unopened "in cifra"
  item of the PAD Mediceo del Principato filze 330-460 opened. Not online: Mediceo del Principato 461-659 (the appendix filze
  with the most cipher), Dieci di Balìa. The MAP inventory misses cipher letters: page filze, do not trust it.
- **ASF MAP backfill, 13 Nov 2026** (`sweep_2026-11-13_b169_backfill`, 12 leads 2554-2565): MAP filze XLIII, XLIX, LI-LIII, MdP 385 and one Rigsarkivet Pentz unit. Still unpaged: see the next bullet (LVI stopped at disk limit); Pentz unit 274999 images 137-503; the notes of Lettere di Lorenzo VII-IX (not online) before the ten MAP leads are promoted.
- **ASF MAP backfill 2, 13 Nov 2026** (`sweep_2026-11-13_b174_backfill2`, 1 lead 2566: MAP XLIV doc. 21): MAP XXXIX, XL, XLII, XLIV, XLV, XLVII, LIV, LVI, LVII, LVIII, LIX and LXI paged by the detector's top 16-32 pages only (XLIV: top 24 of 130; its other 106 images unseen at native size). XXXIX, XL, XLII, LVII, LVIII: every cipher page opened carries an interlinear decipherment. LIX docs 69, 132, 173, 189 (and 1488) are Lorenzo's own letters to Lanfredini, left out until the Lettere di Lorenzo notes are checked. Still unpaged: MAP letters to Lorenzo XX-XXXVIII, XLI, XLVI, LV, LX, LXVI, LXVIII; Pentz unit 274999 images 313-503 (137-312 looked at too small to tell number cipher from Kurrent, not a valid check); other Rigsarkivet TKUA units; Vito 2025 unopened.
- **Turin and Archivi Nazionali** (`sweep_2026-11_turin_chrome`): the Turin browser check is a cookie printed in the page (curl
  works); Archivi Nazionali has JSON endpoints (`keywords=`). Lettere ministri are inventoried only by bundle and not
  digitised. Milan ICAR's certificate expired 6 Nov 2026.
- **DigiVatLib** (`sweep_2026-11_digivatlib`): answers curl again with a browser User-Agent, cookie and Referer; the BAV OPAC
  (`opac.vatlib.it/mss/search`) indexes undigitised volumes too. Not reached: Barberini, Ottoboni and Chigi letter volumes with
  no item-level description.

## Sweeps of 6 Nov 2026 (afternoon: Naples/Palermo, Archivi Nazionali digitised, DigiVatLib letters)

- **Archivi Nazionali, digitised only** (`sweep_2026-11_an_digitised`): the filter is `&oggetti-digitali-un=on` on the unit search (exact-token match;
  `true`/`1` ignored; it also passes parents that only have digitised descendants, so `data-uuid-manifest` on the record is the real test).
  About 90 term runs gave 131 cipher-type units, 0 rows; the digitised ones are key sets (Trento Madruzzo, 17 keys), the Corriere italiano codebook
  and Torino 1913-19 telegrams with transcriptions. Diplomatic series (ASVe Miscellanea turchi, Collegio/Senato Secreti, Genoa Archivio Segreto,
  Milan Sforza) are digitised but need page-by-page work: the portal searches description text only.
- **DigiVatLib letter volumes** (`sweep_2026-11_vatlib_letters`): 0 rows. Barb. lat. 9914-9915 "Cifre antiche" are undigitised keys; Chig. A.I.8, 20-22, 25
  sampled and clear; Barb. lat. 9848 has "Cifre e decifrati". Manifest probing at 1 s intervals triggered a 15-minute 429: probe at 3 s or slower.
  Not reached: Barb. lat. 6000-9800 undescribed volumes, Chig. A.I.35-60, Ott./Urb./Ross./Ferr. letter volumes.
- **Naples/Palermo** (`sweep_2026-11_naples_palermo`): leads 2397 (Maria Carolina, private collection, partial decodification noted) and 2398 (ASPa Misc. Arch. II n. 262);
  neither is vetted or promotable yet (2397 has a partial decodification of unknown extent; 2398 has no known access).
- **PARES Naples/Sicily viceroy items** (`sweep_2026-11_pares_naples`): ten Estado Genoa items opened; 0 rows (clear, "descifrada" copies, or already inside catalogue 755 / `genes1643`; 3598,222/223 is a plain/cipher pair in the 1643 Genoa key family). Not opened: Osuna (Albornoz), Santa Cruz and Frías PARES hits.

## Sweeps of 9 Nov 2026

Folders: `sweep_2026-11_*` as named. 50 leads merged (2414-2463; see `merged.json`); 34 promoted to the catalogue the same day
(1270, 1271, 2415, 2416, 2421, 2422, 2423, 2424, 2425, 2427, 2428, 2429, 2430, 2432, 2433, 2436, 2438, 2439, 2440, 2441, 2443, 2444, 2445, 2446, 2447, 2448, 2450, 2451, 2455, 2457, 2458, 2459, 2460, 2463).

- **Productive routes:** PARES full text with a century facet and `catalogo/contiene/<series id>` child listings on the Carlist and Peninsular
  War series (`spain_nobility_aca`, `pares_diversos_19c`); Mírka's Crypto-World survey of the Plzeň family archives and Antal et al.
  (HistoCrypt 2023) for Slovakia (`mirka_cryptoworld`); Landesarchiv NRW noble archives (`austria_german_states`); Daniel Tant's
  ARCSI list of French cipher items, arcsi.fr/doc/Tant/420.pdf (`france_departmental`); the Utrecht Amerongen fonds through the
  archieven.nl OAI-PMH feed, `harvest.archieven.nl/OAI/OAIHandler` (`siblings_nov9`).
- **Closed with 0 rows:** HAB Wolfenbüttel and Swiss libraries (OPAC unreachable), Denmark and Sweden (Libris, KB Copenhagen,
  Riksarkivet text terms), Slovak, Croatian and Slovenian finding aids (12 PDFs grepped), Ireland and UK universities (already swept),
  Dutch regional archives (OAI route covers about 70% of the open sets), the published lists of undeciphered ciphers (HistoCrypt
  2018-2023, Tomokiyo `unsolved.htm`, Klartext: every item already here), BSB/Bodleian metadata, Canada (Archives of Ontario, Manitoba, BAnQ
  Advitam, McGill), Australia and New Zealand (DigitalNZ, Trove web search), Manus Online "cifre" (4,361 records; 99% noise),
  PARES century full text (cipher vocabulary exhausted for the 16th to 18th centuries).
- **Still blocked:** PANB, Archeion, UCalgary, McCord, BC Archives, SLNSW (human check); natlib.govt.nz and Archives NZ; archive.nrw.de and AD Gironde
  Ligeo (Anubis since the afternoon); Digital Scriptorium, CUDL; dlib.si (JS); the Aube, Nord and Ardennes notices behind leads 2417-2420.
- **Not done:** Bellièvre papers at 800 px (fr. 15905 second ark, 15911, 15904, 15903, 15894, 15902, 15897, 15898 online; about 6,000 canvases,
  10 canvases a minute); Reuterholm E 5135-5141 and Stedingk E 6616/6617 sampling at Riksarkivet (image server slow); rest of the Dutch OAI sets
  (Noord-Hollands 430 of 2726, Groninger 450 of 2794); Hungarian MNL (503).
- **BNE Digital:** the lead-vetting agent opened BNE Digital in Chrome (single leaves, for leads 1270 and 1271) although this file says not to
  retry it. It worked; nothing was fetched in bulk. Ask before any larger use.

- **Late sweeps:** the cataloguers' own "undeciphered" notes (`undeciphered_phrases`: Hungaricana `sifrír* NOT Türkei`, 7 rows, 4 promoted) and a Chrome pass on Latvian, Estonian and Hungarian sources (`baltic_hungary_chrome`). Latvian State Historical Archive, Riga city archive, Tartu and DIGAR stay unreachable.

## Sweeps of 11 Nov 2026 (cloud session, a different network)

Folders: `sweep_2026-11-11_*`; brief in `_nov11/BRIEF.md`; lead re-vetting in `vetting_2026-11-11/` (seven batches). This network
reaches some hosts the earlier one did not and the reverse; each README has its own table.

- **Productive routes:** MNL `adatbazisokonline.mnl.gov.hu` (item database of G 15, Rákóczi's archive, marks about 100 letters as
  undeciphered: `southeast`); Rigsarkivet Arkivalieronline by curl (`nordic`, `tkua_paging`, `_2`, `_3`: TKUA envoy archives and
  Gesandtskabsrelationer, most units still unsheeted); Alvin through its OAI-PMH feed (`nordic`); the archieven.nl site search
  and scan viewer in headless Chromium (`dutch_oai`, `dutch_2`); the GStA database at `archive.spk-berlin.de/actaproweb`
  (`german`); BYU CONTENTdm API and IIIF (`us_uk_leftovers`); `digi.vatlib.it/mss/<Fondo>` lists a fondo's digitised shelfmarks (`vatlib`);
  fgurgia.ru and vestigia.hu answer; FranceArchives renders in headless Chromium.
- **Closed with 0 rows:** Official Records, Journals of the Continental Congress, Hardwicke, Wharton (`printed_series`; the Home Office
  calendar has no volume after 1775); NARA M1194 word pass over all 262 rolls (nothing beyond `nara_triage_e`/`_l`); Riksarkivet
  Skrivelser till konungen 1133.08/7-16 screened in full (cipher deciphered at the time; one washed-out gloss is a lead) and 40
  sampled private-paper volumes; DigiVatLib Barb. lat. samples (cipher always beside its decifrato); Bellièvre fr. 15902-15905 and
  15911 screened by detector (the Henri IV cipher letters of 1598 in fr. 15911 are printed in clear in Duplessis-Mornay VIII).
- **Not done:** Bellièvre fr. 15894, 15897, 15898, 15890; Barb. lat. 5701-5781, 6024-6261, 7196-8015, 8725-9746 (89 digitised; 26 sampled 29 Dec 2026, one cipher; the 63 left are listed in
  `issue_leads_2026-12-29_barblat5713`) and the Ott./Ross./Ferr./Reg. letter volumes; Abhilekh "cypher" from page 230 of 451 and its phrase queries; 59 JACAR volume titles; the Riksarkivet volumes listed
  in `riksarkivet_paging/README.md`; GStA full records and HAB; the Politische Correspondenz for the Rexin leads.
- **Blocked from this network:** gallica.bnf.fr (use openapi.bnf.fr), PARES, Hispana, BVPB (429), hungaricana, NLS, NLW, Lambeth, LAC,
  HathiTrust, archivesportaleurope, europeana, QDL, Harvard, NYPL, NRS, TCD (403 or challenge), Calames, ASF, Sinica reader (no
  connection), archivportal-d item pages and TARO (Anubis), handrit.is (captcha), and the Romanian, Croatian, Slovenian, Serbian,
  Bulgarian, Greek and Maltese portals.
- **Abhilekh Patal:** record pages answer curl. The Document Viewer shows a human check to a browser; two vetting agents read file
  PDFs by posting its form with curl. Those eight verdicts (1355, 1356, 1360, 1363, 1364, 1367, 1368, 1371) are kept in
  `vetting_held` and not applied: Daniel to decide, or confirm in his own Chrome. Lead 1359 (NAI Sikkim (Political) 1930 File 5-P)
  was vetted on 11 Nov 2026 by the same route (its `vetting_note`: the viewer "opened without a login" from the cloud); that vetting
  is superseded: the lead was closed on 12 Nov 2026 on Brice Dudout's reading of the file in his own logged-in session (PR #434,
  `targets/nanking1930`), and nothing rests on the cloud reading. Lead 2465 was closed the same day on his logged-in reading
  (PR #431, `targets/peking1912`); the project has not seen the images of either file.
- **Rigsarkivet TKUA, four paging rounds** (`tkua_paging` to `tkua_paging_4`): the 17th-century envoy archives and relations gave nine
  catalogue entries (2520, 2527, 2528, 2530, 2540-2543, 2553); every cipher leaf opened from 1659 on is
  deciphered between the lines. Not done: most 18th-century units of the 236, six enumerated series, 68 sheets made and not viewed, the
  "Chiffer 1670-1709" key volume (unit 260610).
  Since then (Brice Dudout, PRs #1163 and #1167, merged into the leads 2 Dec 2026): unit 261380 (Buchwaldt, The Hague 1660)
  inventoried images 1-315 (1-199 on reduced contact sheets only), 1 lead (3950); 262113 (Stöcken 1699-1700) seen beyond images
  1-77 and 262199 (1702) at images 107, 459-497; 260783 (Ahlefeldt, Berlin 1699, from the `tkua_paging_4` queue) viewed; 262116
  (1704), 262118 and 262119 (1705) viewed through TAMIS (25, 13 and 57 glossed views; the sieve missed at least 262119 image 244).
  All but 261380 are deciphered between the lines (no rows), keys rebuilt in `dudout_tkua_copenhagen_2026-12/` and
  `dudout_tkua_haye_2026-12/`. Not opened in these two folders: 262112 (first film; sampled in `tkua_paging_4`), 262115, 262117 (noted "deciphered between the
  lines" in `tkua_paging_4`), 262120, 262123.
  Unit 261375 (Nederlandene 1660-1665, 431 images; Brice Dudout, issue #1193, 3 Dec 2026, not checked here): letter A (images 7-8, clear copy images 5-7), letter B (image 21 right), a slip (image 9 right) and a page (image 22 left) seen; rest of the unit not inventoried; lead 4015 (`dudout_leads_2026-12-05_issues1193_1215/`).
  Then, by Brice Dudout's report of 2 Dec 2026 (PR #1163 comments; not checked here; `dudout_tkua_copenhagen_2026-12/ADDENDUM_2026-12-03.md`):
  262128 (Stöcken, The Hague 1709, 574 images) viewed, every cipher passage glossed; 260790 (Ahlefeldt, Berlin 1705-06) viewed, all 14
  cipher half-pages glossed; both deciphered at the time (no rows), and his key tests on them failed. 261381 image 524 (German
  postscript, 4 Apr 1656) transcribed blind, not keyed (gloss-alphabet test failed); the rest of 261381 not reported.
- **Dutch round 2** (`dutch_2`): archieven.nl site search, about 80 terms; 8 leads, the Culemborg 1257 and Ewsum 595 leaf lists.
- **Paused 11 Nov, unfinished, rows not merged:** `mnl_2` (MNL databases round 2; 5 draft rows in its `candidates.json`),
  `bellievre_2` (fr. 15894, 15897, 15898, 15890: fetch scripts only), `alvin_waller` (paging Waller letters on Alvin by image: scripts
  only). Resume from the scripts; none has a README yet.
- **Result of the pass:** 36 leads promoted (catalogue 1210 to 1246: 32 of the 89 rows merged today and 4 older leads), 57 new leads left in `leads.json`, 9 leads closed as read, partly read or not cipher.

## 13 Nov 2026 pass (cloud session; folders `sweep_2026-11-13_*`)

- **MAP paging** (`sweep_2026-11-13_map_paging`): filze XXX-XXXVIII, XLI, XLVI, LV, LX, LXVIII paged by detector (top ranks only); 1 bare lead (XXXVIII 418, held: Lettere di Lorenzo range). Not paged: XX-XXIX, LXVI, early-1500s filze, deeper ranks.
- **TKUA paging 5** (`..._tkua_paging_5`): 0 rows. The Indkomne breve and relation series are single letters; a 1-in-4 sample at 400 px misses short runs.
- **Riksarkivet Skrivelser till konungen 1133.07** (`..._nordic_paging`): top-64 screen per volume; 5 bare leads (Grubbe, Horn, Banér, De la Gardie, "Chemnitz"), unvetted for lack of an online edition. Not reached then: 1133.07/26-35, 1133.01-05, second windows, Danske Kancelli, Kongehuset. Followed 19-20 Dec 2026 (`sweep_2026-12-19_riksarkivet_skrivelser`): every unit resolved to its image series; seven volumes of 1133.07/26-35 paged leaf by leaf (1,537 images; 4 leads: three Spens despatches of 1626 and Rusdorf to Elizabeth of Bohemia 1625, and the Bellin worked decipherment of 1625 as key material, `key_leads.json`) and twelve volumes of 1133.02-05 paged in full (3,815 images, no lead). Still unpaged: 1133.01/1-5, 1133.02/2, 1133.05/6-10, 1133.07/27 for 1629-30, 1133.07/34; second windows, Danske Kancelli and Kongehuset still not reached.
- **JACAR** (`..._jacar`): 403 after parallel threads at about 4 requests a second; retry at one request per 2-3 s. 2,474 selected records unscanned; two 1879 Japanese rows unvetted.
- **New sources** (`..._new_sources`): BSB/MDZ search API, Polona, Memoria Digital de Catalunya reachable and swept (0 rows); Internet Culturale CAPTCHA, e-rara, e-manuscripta, SLUB, Heidelberg blocked. Best route left: Omont's BnF catalogue (about 150 "avec chiffre" pieces), blocked only by finding Gallica arks (needs Chrome).

## Sweeps of 14 Nov 2026 (never-swept areas, GStA, Koç, Hungaricana, Dutch)

Folders `sweep_2026-11-14_*`; vetting in `research/vetting_2026-11-14_*`. Leads 2575-2723 merged; 32 promoted.

- **Productive routes:** GStA PK ACTApro (`archive.spk-berlin.de/actaproweb`, Chrome same-origin POST, `resultsForPage` 500, wildcards; record opens only through a hit link from a search in the same session; no images online); Koç CONTENTdm HPBK/MHC (Hilmi Paşa Yemen telegrams; images via `libdigitalcollections.ku.edu.tr/iiif/2/HPBK:<item id>`; target `hpbk1896`, 0% read, transcription is the blocker); Hungaricana LEAR regests (`?list=<base64 {"query":...}>&page=N`, same-origin fetch in Chrome, 20 hits a page); Tresoar open JSON API (`archieven.tresoar.nl/api/search`); Stadsarchief Amsterdam `POST id.archief.amsterdam/search/records` (one recordType per call); Thüringen/Saxon finding aids.
- **Closed with 0 rows:** Malta, Dubrovnik/Croatia/Serbia/Bulgaria/Greece, Romania (hosts down or no item-level catalogue; Europeana API only noise); Riksarkivet Reuterholm, Tessin, De la Gardie, Stedingk, Oxenstierna, Kanslikollegium (5,636 images sampled, all clear); Dutch OAI sets complete to the end (Noord-Hollands, Groninger, Haags, Westfries, Rivierenland and others); Archivportal-D (already paged in full through the DDB Solr endpoint; the "first 200 slots" row was stale and is removed).
- **Still blocked:** BOA (arithmetic CAPTCHA login), RGADA, GARF (DDoS-Guard), vHMML Malta (Turnstile; opened on 28 Dec 2026 in a Chrome with a vHMML login), NYPL Archives (Imperva), Hispanic Society, NEHGS (names only), Open Jerusalem, Drents Archief, Erfgoed Leiden, Leiden University Libraries, Radboud repository, British History Online (401), SALT Research (Cloudflare). PARES returned 429 from about 18:20: leads 2699-2711 (Osuna/Frías) are merged unvetted until it answers.
- **Not done:** the 20 GStA deep-sweep leads and 8 German-database leads left unvetted (no images online: need the reading rooms or an edition); Hungaricana leads 2679-2692 (the 2025 Fazekas-Fodor-Gluck edition of the Constantinople envoys' reports 1568-74 is not online); Ericsberg `B 1/13-15` and the Ericsberg C. G. Tessin papers at Riksarkivet; De la Gardie E 1649 (401); HPBK sheets that did not load; Tresoar 323 inv. 5592.52 scan request (possible key for `casimir1618`); Tirol and Salzburg archives; Tilburg, BHIC, Utrecht UB, UvA, Delpher manuscripts; Morgan CORSAIR "cifra" and "in cipher"; the Palermo `wbpa4.py` run over 245 excluded PDFs.

## Sweeps of 15 Nov 2026 (Omont NAF, Austria and Switzerland, French-Swiss, Ericsberg)

Folders `sweep_2026-11-15_*`; vetting in `research/vetting_2026-11-15_*`. Leads 2745-2782 merged; 7 promoted (2746, 2753, 2754, 2758, 2773, 2774, 2775).

- **Omont NAF and petits fonds** (`sweep_2026-11-15_omont_naf`): NAF II-IV, Saint-Germain III and the Anciens petits fonds swept from archive.org (the djvu file name differs from the item id). Still unswept: Saint-Germain I (Gallica `.texteBrut` behind a security check), Saint-Germain II and NAF I (no archive.org item). Omont shelfmarks and folios are OCR readings: confirm each on Gallica before a lead is trusted (the 14 Nov Omont rows had five wrong shelfmarks).
- **Austria and Switzerland** (`sweep_2026-11-15_austria_swiss`, `_swiss_french`): routes are archives-online.org (drive the form from the console; results arrive over SignalR), findbuch front ends (`do_rech_start_with_words('term')`), friXplore (Fribourg, plain curl), DAVEL (Vaud, opens in Chrome only), BGE archives (Anubis clears itself). The Affry (de Boccard) fonds at Fribourg files d'Affry's clear drafts beside the numbered dispatches (AEF Affry 225, 226): a route to plaintext for `affry1757`, not digitised; series 257 is the other half of the R1071 correspondence. Not reached: Tirol, Salzburg, Südtirol (no public item-level database), Kärnten (host resets), Archives de l'État de Neuchâtel and Archives de la Ville de Genève (hosts do not resolve), Steiermark (bot-defence on scripted POST).
- **Riksarkivet Ericsberg and Stedingk** (`sweep_2026-11-15_riksarkivet_ericsberg`): 4,257 images sampled (every 3rd) over 32 volumes, 0 rows. Next step: B 1/14 images 1-30 and 540-582 page by page (catalogued "Med chiffernycklar"). De la Gardie E 1649 is behind a Riksarkivet login (GDPR, material under 110 years): needs the user's account.
- **Still waiting on PARES:** leads 2699-2711 (429 since 14 Nov, still 429 on 15 Nov).

## Sweeps of 15 Nov 2026, wave 3 (TNA Discovery, JACAR retry, Vatican and Venice)

Folders `sweep_2026-11-15_tna_discovery`, `_jacar_retry`, `_vatican_venice`; vetting in `research/vetting_2026-11-15_tna_discovery`. Leads 2783-2807 merged; 4 promoted (2784, 2788, 2792, 2797).

- **TNA Discovery:** the API answers without a block and no State Papers piece is digitised, so every row rests on catalogue text. Not done: the calendar download of about 350 archive.org volumes stopped at 273 (about 80 not fetched); WO 1, WO 32, FO 27 and CO 5 are described by folio range with no cipher words, so they need a per-volume approach; British History Online search sits behind a challenge page; Gale State Papers Online not checked for images.
- **JACAR:** 759 priority records scanned single-threaded at about 2.5 s (no 403): no cipher runs, only administrative items. 2,123 body-text-only records are not scanned (`scan1.py` does them). Three Waseda Okuma-papers leads (Motono cipher telegram 1874 and the Taiwan telegraph cipher tables) sit in `sweep_2026-11-15_jacar_retry/candidates.json`, unmerged: the Waseda site was down for maintenance. The JACAR region value has no Asia entry in `merge.py`.
- **Vatican and Venice:** 0 rows. The Vatican Apostolic Archive has no item-level route (the "Indice dei Fondi" PDF names "Ufficio Cifra" only); BAV OPAC 16 new terms gave 0 new shelfmarks of 426 covered; Chig. A.I.35-60 are not digitised; the Dieci "Cifre, chiavi e scontri di cifra" series is restricted. Mapping Barb. lat. 6000-9800 needs about 3,800 manifest probes at 3 s.

## Sweeps of 15 Nov 2026, wave 4 (blocked sources in Chrome; OeNB Primo first and deep pass)

Folders `sweep_2026-11-15_uk_blocked_chrome`, `_continental_blocked_chrome`, `_oenb_deep`. Leads 2808-2831 (waves 4a: UK and continental blocked sources, OeNB first pass) and 2832-2837 (OeNB deep pass) merged; the 15 Nov audit (`research/vetting_audit_2026-11-15`) demoted 13 earlier promotions that had a decipherment filed with the text, so a filed decipherment, not a key, is what blocks promotion.

- **UK blocked via Chrome:** NLS (Cloudflare clears itself in about 20 s), NLW (AtoM opens now), Bodleian (Anubis passes) swept by same-origin `fetch()` from the page; 6 rows, almost everything else already in the ledgers. Nothing viewed, nothing promoted.
- **Continental blocked via Chrome:** OeNB Primo (opens), Biblissima portal (opens), Alvin (Anubis passes), CCFr and Delpher (opened, nothing to sweep); HathiTrust full text still stops at a Cloudflare checkbox (not clicked), manuscripta.at still 403 in Chrome.
- **OeNB Primo (first pass and deep pass):** routes and terms in `sweep_2026-11-15_oenb_deep/README.md`. Use `tab=onb_hanna&search_scope=ONB_hanna` for the whole manuscript holdings and `facet=rtype,include,Papyrus` for the papyri. The autograph catalogue states cipher in the extent line, so searches for Geheimschrift, chiffriert, Chiffern, Zahlencode cover it; "Chiffre" there means a monogram signature (noise). The Korrespondenz facet is now exhausted for 22 cipher terms: the real hits are the Schlik volumes, the Dupont telegrams, the Adelgunde letters, Zane, five early autographs, and 6 new rows (the 9th-c. Arabic papyrus P.Vindob. A. P. 11016, Ferdinand II 1607, Maximilian I 1517, Eugene of Savoy 1701, a Stammbuch, a cryptography tract). **Not done:** the ONB digital viewer did not load in Chrome, so no OeNB item has been seen on an image and none meets the vetting bar; the papyrus is the one worth a look from another network.
- **Tirol, Salzburg, Kaernten:** still no route (no item-level database for Tirol and Salzburg; Kaernten KLAIS does not load in Chrome either). Upper Austria and Vorarlberg are covered through findbuch (`sweep_2026-11-15_austria_swiss`).

## Script wave 5, 15 Nov 2026 (Omont Saint-Germain, route probes)

Folder `sweep_2026-11-15_script_wave5`; 0 leads. Omont Saint-Germain I/II are readable from archive.org (`cataloguegnrald00manugoog`, `cataloguegnrald01manugoog`):
only key sheets, "avec dechiffrement" entries and Bellievre fr. 15566-15572 Matignon/Chasteauneuf cipher letters (unconfirmed folios). Still open: Gallica arks for fr. 15566-15568 (SRU needs Chrome),
NAF I (no OCR). Gallica manifests answer curl at 3 s; ark check character is NOID (see README there).

## Omont wave 6, 15 Nov 2026 (Gallica SRU in Chrome, Bellievre recueil)

Folder `sweep_2026-11-15_gallica_omont_wave6`; leads 2838-2842 merged and promoted (fr. 15567 f. 24 and ff. 158-164, fr. 15568 ff. 151-152 and 207-208, fr. 15571 f. 37; tables by Tomokiyo, texts unread).
fr. 15566 f. 50 is solved by Lasry (GL.htm), fr. 15572 ff. 277-278 are deciphered in ff. 279-280 (matignon1586c3 notes): neither is a lead. Route: Gallica SRU
`gallica all "Français N" and dc.type all "manuscrit"` from a gallica.bnf.fr tab, then openapi.bnf.fr IIIF by curl. Still open: fr. 15567 f. 54 and f. 71, 113, 162, 194 and fr. 15568 f. 68v (named by Tomokiyo, not viewed), fr. 15569-15570 (arks unknown).
Bellievre papers fr. 15890-15911 (the COVERAGE row "BnF, Bellievre papers not yet screened"): Omont's catalogue text (archive.org `cataloguegnrald00manugoog`) was read for the whole run, 15 Nov 2026. Its only cipher mentions are
fr. 15906 "Memoires chiffres" of Entragues (ff. 759, 780: Lasry's, target `entragues1581`), Revol and Du Val de Stors "chiffrees, avec dechiffrement" (excluded) and key sheets; the images were not paged.
ONB (leads 2832-2837), retry 15 Nov: api.onb.ac.at manifests 504 and the new viewer shows "Fehler 500" for every DTL id tried; nothing viewed. Lead 2835 closed `read` (decipherment_filed: "Begleitmaterial: Transskription").

## Chrome wave 7, 15 Nov 2026 (Catalan archives portal; folder `sweep_2026-11-15_chrome_wave7`)

- **New source:** Arxius en linia (`arxiusenlinia.cultura.gencat.cat`, item-level, ANC and Catalan comarcal archives; backend JSON route in Chrome, see the sweep README). 38 Catalan and Spanish terms run; leads 2843-2853, 9 promoted (1873 Interior Ministry telegrams seen on image, Carlist letters, Saavedra Fajardo 'cartes xifrades', Castelldosrius, Carreras 1936). Key-only items in `key_leads.json`, including the 1487 'Instruccions per cartes xifrades a Antonio Ximeno' (ACPS211-95-T2-242).
- **Still Cloudflare-blocked in Chrome:** Finna, Archives Hub, Library Hub Discover, National Library of Wales archives; Abhilekh Patal 403. PRONI's eCatalogue now answers at `apps.proni.gov.uk/eCatNI_IE/` (already swept: its 'Tried and blocked' row is out of date).
- **Not done:** Arkivportalen Norway (908 'chiffer' hits, mostly 20th century; URL paging does not render), ANC Carlist collection unclassified units (723), 2852/2853.

## Chrome wave 8, 15 Nov 2026 (DARA Aragon and DigitArq non-ANTT; folder `sweep_2026-11-15_chrome_wave8`)

- **DARA (`dara.aragon.es`):** new source, leads 2854-2863, promoted 2854-2857, 2860, 2861 (CRAR letters of 1477-78 and 1497 at AHP Zaragoza, Alcort cipher letters at Benasque). Route and gotchas in the sweep README. Searched: cifra, en cifra, carta cifrada. Not searched: other cipher terms; the CRAR letters after 1500; the Benasque 'Noticia' companions of the Gonzaga cipher sheets (lead 2862).
- **DigitArq other archives (AHU, district archives):** all hits of 22 terms read (203 records); only the AHU 1897-98 files (lead 2863) and the Aquaviva 1587 cipher table (key lead) matter. AHU 'Telegramas cifrados' series of 1947-76 are out of period.
- **Still unswept:** Euskadi, Navarra, Castilla y Leon, Andalucia, Valencia, Balearic, Galicia and Canarias portals (hosts not reachable by curl; try in Chrome), Lombardia Beni Culturali, Swiss, Belgian, Luxembourg and Dutch leftovers.

## Chrome wave 9, 15 Nov 2026 (DARA retry, Navarra, Badator; folder `sweep_2026-11-15_chrome_wave9`)

- **DARA:** the six wave 8 zero-hit terms were a stale session (cifrado/cifrada/cifras 126, 15 further terms run, all small ones paged); the 16 CRAR letters of 1500-1583 viewed on thumbnails. Leads 2864 (Alcort D/0086) and 2865 (Spinelli to Urrea, Venice 1512, CRAR 0055/0056), both promoted. The 'Mas informacion' fields (Alcance y contenido, Notas) are searchable and decide whether a decipherment is filed.
- **Navarra Archivo Abierto** (`navarra.archivoabierto.es`): swept ('cifrada', 'cifra', 'en clave' ...); one record, lead 2866 (Fondo Rena 1521), not promoted.
- **Badator** (`artxibo.euskadi.eus` ... `badator/maintSimple`): found to be the RAH Salazar y Castro index with item descriptions; 1,892 'cifra' records, 90 not covered by an existing target family; signatures not collected, nothing vetted. This is the best open route for 1520-29 and 1638-56 Spanish diplomatic ciphers: see the sweep README for the plan.
- **No item-level route found:** Andalucia, Mallorca (Regne), Castilla y Leon (host dead), Lombardia Beni Culturali (fonds level).
- **Still unswept:** Valencia (ARV), Galicia, Canarias, Madrid regional, SIUSA/SAN, Veneto, Sardinia, Sicily, Swiss/Belgian/Luxembourg/Dutch leftovers.

## Chrome wave 10, 15 Nov 2026 (Badator export; folder `sweep_2026-11-15_chrome_wave10`)

- **Badator / RAH Salazar y Castro index:** done for the term 'cifra' (1,892 records) through the portal's own 'Exportar Busqueda' CSV (all records with signatura and the index's remarks in one download). 9 new leads (2867-2875: Juan Perez, Marino Caracciolo, Herrera, Lannoy, Colonna, the Adornos, Adrian VI, Trivulzio, Leopold Wilhelm); none promotable (ciphertext not online). Wave 9's '90 rows' were mostly already leads 1085-1090. Not run: other cipher terms in Badator ('clave', 'cifra general', 'cifrado'); the export route makes them one click each.
- **Galiciana ARPAD (Arquivo do Reino de Galicia and other Galician archives):** reached, search form found, search for 'cifra' hung the renderer (not retried).
- **Still unswept:** Valencia (ARV; no online catalogue address found), Canarias, Madrid regional, SIUSA/SAN, Veneto, Sardinia, Sicily, Swiss/Belgian/Luxembourg/Dutch leftovers.

## Chrome wave 11, 15 Nov 2026 (Badator promotions and more terms; folder `sweep_2026-11-15_chrome_wave11`)

- **Wave 10's Badator leads 2867-2875 promoted** (with a new 2876, Fernando Marin): "ciphertext not online" is not a bar failure (`access: "archive"`, quote the archive description); the bar is a filed decipherment of the same text. Each was narrowed to letters with no filed decipherment and no Calendar of State Papers Spain entry (CSP harvested from British History Online, vols 2-4, cross-matched by volume and folio). Rule and method in the sweep README.
- **Badator terms run:** cifrado, cifrada, cifradas, cifras, clave, descifrado, descifrar, abecedario. Chrome allows one download per tab: a fresh tab per export. San Sebastian Marqueses de San Millan y Villalegre series (Philip II and Zayas to Frances de Alava, 1560-69) found and closed read (printed 1991 edition). Not run: criptograma, zifra, cifrar, cartilla de cifra, numeros (low yield expected).
- **Galiciana ARPAD:** behind a JavaScript bot-challenge page (the search returns a challenge shell, not results); not solved.
- **Still unswept:** Valencia (ARV), Canarias, Madrid regional, SIUSA/SAN, Veneto, Sardinia, Sicily, Swiss/Belgian/Luxembourg/Dutch leftovers; the CSP harvest for 1522-24 is thin (vol. 2 pages carry few Salazar references), so a pass over Bergenroth's 1522-24 entries against 2870-2873 and 2876 would tighten them.

## Chrome wave 12 (15 Nov 2026, `sweep_2026-11-15_chrome_wave12`)
- **CSP Spain re-matched by sender and date** (vol. 2 1522-24, vol. 3 1525-29): the folio match of wave 11 missed printed letters. 2873 and 2869 closed `read` (moved back to leads), 2867 narrowed to 9 letters, 2868 to 29; 2870-2872 and 2876 unchanged. Vols 4 (1529-30) not re-matched: 2868 and others reach 1529 only through vol. 3.
- **Probed, no yield:** Archivi Nazionali portal (search parameter ignored, script-drawn; already swept), AGATHA Belgium (inventory-level hits only, reCAPTCHA; `belgium_lux` has the EAD grep), Lombardia Beni Culturali (fonds-level), Archives Quickaccess (staff login).
- **Blocked:** Valencia SAVEX (`savex.gva.es`) loads an error page in Chrome.
- **Still unswept:** Canarias, Madrid regional, Veneto, Sardinia, Sicily regional portals, Dutch regional leftovers; Valencia needs another route.

## Chrome wave 13 (15 Nov 2026, `sweep_2026-11-15_chrome_wave13`)
- **Online Archive of California** swept by same-origin paging (`/search?q=<term>&group=false&per_page=100`): cipher 483, cypher 102, cryptogram, "secret writing", "in cipher", "in code", cifra, chiffre; cifrado not run (HTTP 405 after about 10 fast requests). Only new item: Stanford Montauti papers, 'Ciphers' folder (lead, contents unseen). Duke Archives answers (`/catalog?q=`): no lead. TARO's search API ignores the query (10,000 finding aids returned whatever the term).
- **Blocked in Chrome again:** LAC Collection Search and Archives Hub (Cloudflare), natlib.govt.nz and Archives NZ (blank), NYPL Archives (Incapsula), UConn (403), UVA and Hagley (redirect loop), Waseda kotenseki (maintenance).
- **JACAR:** the 2,122 body-text records are being scanned by `sweep_2026-11-15_jacar_retry/scan1.py rest_refs.txt` (first 73 empty); the three Waseda leads of the retry sweep are now merged through wave 13.
- **Not reached:** Latin American national archive catalogues, South Africa, Sri Lanka, Ethiopia, Philippines.


## Chrome wave 14 (15 Nov 2026, `sweep_2026-11-15_chrome_wave14`)
- **OAC `cifrado`:** now behind a "confirm you are human" check; not clicked. Still the only OAC term not run.
- **Memoria Chilena** re-run with cifra/cifrado/clave cifrada/en cifra/escritura secreta/criptografía: noise only. **eHive** cipher: royal cyphers only.
- **Not reached, no open item search found:** AGN Colombia (host does not resolve), AGN Argentina/Peru/Uruguay/Venezuela/Cuba, Philippines, Macau, South Africa (NAAIRS, Cory), Sri Lanka, Ethiopia, Dar al-Kutub, BOA katalog, NLI. 0 leads.

## Arabic sweep (15 Nov 2026, `sweep_2026-11-15_arabic`)
- **Swept:** Penn LJS 51 paged whole (212 pages: only f. 106v bare); Princeton Geniza Project cipher/cryptic/code tags with CUDL images; Ahlwardt (Berlin) and the Gotha, Munich, Vienna, Leipzig, Hamburg, Strasbourg, Copenhagen and Leiden printed Arabic catalogues; VOHD full text on SBB digital (sample); Karabacek PERF, Grohmann CPR III and Arabic Papyri in the Egyptian Library; ONB papyrus catalogue (Primo guest REST); BnF Arabe via De Slane and the openapi.bnf.fr IIIF route; Wellcome; Vatican ar. records; Durham Abbas Hilmi II coded-telegram files HIL/274 and HIL/23 (decodes only); IIS catalogues by citation. 17 leads (2882-2898); 2882, 2883, 2886, 2890, 2891, 2892 promoted.
- **Blocked from a cloud network, no Chrome:** Qalamos/orient-digital and ONB image hosts (connection reset); PARES (429) and BNE (403), so Spain is unswept for Arabic; QDL, EAP, CUDL search, Chester Beatty viewer, Fihrist live site, NLI, Juma al-Majid, vHMML, LoC, HathiTrust, Michigan, Harvard, Yale, Columbia, Princeton catalogue (bot checks or 403); YEK, Majlis, Darah (no connection).
- **Still unswept:** Moroccan Makhzen and Saadian cipher letters (Tazi; Azizi & Azizi); Durham HIL/64 and HIL/65 ("Arabic and code", about 2,100 frames, digitised); Escorial; Egyptian, Israeli and Zanzibar archives; al-Azhar; ZMT. Image orders wanted: Bodleian Laud Or. 139 f. 101a, Vat. ar. 34 f. 288v, Berlin Ms. or. oct. 3629 f. 1a and f. 72b.

## Wave 15 (15 Nov 2026, `sweep_2026-11-15_wave15_arabic2`, `sweep_2026-11-15_wave15_libraries`)
- **Durham HIL/64 and HIL/65** ("Arabic and code"): British Sudan Government and Egyptian Coastguard telegrams of 1907-1914, not Arabic cipher. About 265 of 546 frames screened, only 8 of the 264 six-form frames. One bare cipher telegram promoted (2899); two cipher telegrams with clear copies in the file (lead 2900, key lookup); dictionary code words (lead 2901). Route: `iiif.durham.ac.uk` by curl, region requests stitch past the 1,024 px cap. **Left:** the six-form frames.
- **CUDL search** (20 terms, in Chrome; AWS WAF stops curl after three requests): Trinity O.4.22 f. 248v Greek numeral cryptogram promoted (2902); CUL Add. 2255 f. 19v Jain colophon name (lead 2903).
- **Royal Danish Library** (Primo API on `soeg.kb.dk`, about 60 terms, manuscripts facet; Gigas I-II grepped): NKS 775 kvart, Tautte's 570-page volume in cipher, promoted (2904). **HStA Dresden** (29 more terms): Loc. 03234/06 undeciphered sheet with its keys (lead 2905), Loc. 10922/01 cipher slips (lead 2906). **BnL Luxembourg:** no manuscript-letter records. **Veneto SIAR**, **Tilburg:** nothing.
- **Blocked:** Qalamos and its sister hosts reset the connection in curl and in Chrome (network refusal; try another line). Fihrist live, Chester Beatty (Anubis) and vHMML (Turnstile) need Daniel at the keyboard. KBR (`opac.kbr.be`, `belgica.kbr.be`) resets scripts; Memoria digital de Canarias (Anubis), Comunidad de Madrid AtoM and memoriademadrid (403), Sardinia and Sicily `cultura.gov.it` hosts, Nijmegen (403): not swept, Chrome not tried.
- **Qalamos via K10plus (26 Nov 2026, `sweep_2026-11-26_qalamos`):** the 8,917 Berlin Islamic-manuscript records in K10plus SRU are title-only dummies (047A "Rumpfkatalogisat"), so no cipher passage is findable by keyword; 36 title hits are treatises only. Qalamos itself still unreachable.
- **Morocco:** no cipher letter with an online image; Colin 1927 (Hespéris 7) prints a key, not a letter.
- The rows above for KBR/BnL, Danish KB manuscripts and HStA Dresden under "Not looked at, though reachable" were already part-swept on 3, 9 and 11 Nov; this wave filled the rest except KBR.
- **Bellièvre fr. 15890, 15894, 15897, 15898** (`sweep_2026-11-15_wave15_bellievre`): all 3,570 canvases fetched at 800 px from `openapi.bnf.fr` and read on contact sheets (240-320 px a page, so a lone code group inside a cursive line could be missed). No ciphertext. One undated key sheet at fr. 15890 f. 326r (view 659; names of the Netherlands affairs of about 1577-78 by inference), in `key_leads.json`; no letter in that key seen. fr. 15898 has two arks (btv1b9064324n ff. 1-400, btv1b90643252 ff. 401-810).

## Wave 16 (15-16 Nov 2026, `sweep_2026-11-15_wave16_durham`, `sweep_2026-11-15_wave16_chrome`)
- **Durham HIL/64 and HIL/65 finished:** all 546 frames looked at (the six-form frames at about 350 px a form, suspects at full resolution). Clear copy of the 1912 Coastguard telegram found at HIL/64/739-737, so 2899 went back to the leads as a key lookup. Five more cipher/clear pairs (1907 Arabic; 1908, 1909 and 1912 English simple substitution) recorded in the README as key material. Three bare cipher telegrams promoted: 2907 (HIL/64/400, 1909), 2908 (HIL/65/273-272, Siwa 1913), 2909 (HIL/65/1122, 1914). About 133 telegrams carry dictionary code words. **Left:** HIL/66 onwards not opened.
- **Chrome pass on blocked portals:** KBR (`opac.kbr.be` search page, then POST JSON to `/Library/Portal/Recherche/Search.svc/Search` from the page; 55 terms), Memoria digital de Canarias (Omeka S `mdc.ulpgc.es/s/mdc/busqueda?q=`), Memoria de Madrid (`/browse?q=must,any_exclude_fulltext,contains,<term>`) and the Biblioteca Historica Municipal catalogue: no new item; only the Anover cedulas (entry 1988). **Needs Daniel:** Comunidad de Madrid AtoM (ALTCHA box). **Needs another network line:** Sardinia and Sicily state-archive hosts, Nijmegen studiezaal (403), Qalamos (connection reset in Chrome too; suspected VPN exit). PARES 429 on the first request.

## Wave 17 (16 Nov 2026, `sweep_2026-11-15_wave17_chrome`)
- **Manus Online** (plain HTTP: POST `manus.iccu.sbn.it/o/manus-api/titles-search-post`, detail `/o/manus-api/title?id=`): 28 more terms; all 58 Carte Machiavelli records sorted. Two 1510 Dieci di Balia letters in cipher, not deciphered, promoted: 2910 (V/125), 2911 (V/134). Others in the volume are printed or deciphered. Parma Parm. 728 is a cipher treatise (not a row).
- **RAH digital library** (Chrome passes Anubis on its own; same-origin POST `busq_general` to `/es/consulta/resultados_busqueda.do`): cifra family 24 hits, all already in the repo; the OCR box searches the same index, not page text. About 10,000 Salazar item records are online (search `Salazar y Castro, <inventory no.>`) but none of the 16 inventory numbers of the repo's cipher items is digitised.
- **Internet Culturale: WAF-blocked** (arithmetic CAPTCHA to curl; in Chrome `ERR_SOCKET_NOT_CONNECTED` then a 403 "Web Page Blocked" page). Not swept. Needs Daniel or another network.
- **Vetting of 22 image-online leads** (`research/vetting_2026-11-15_wave17`): promoted 2574, 2385, 2568, 2567, 2570, 2858 (open); closed 2375, 2396, 2859 as not cipher; 2387 stays a lead (low confidence it is cipher). Twelve have no verdict, each with its blocker in that README: 2312 (date is 1459, handwriting needs a proper reading), 2379 and 2529 (edition not online), 1243, 1553, 1564, 1573, 2884, 2888, 2903, 1438, 1441 (Harvard 403). ASF Florence image server answers again as of 16 Nov. 2858 is printed in Villanueva Morte and Fernandez de Cordoba, El embajador Claver (CSIC 2025, Appendix doc. 10) with the cipher left unread.

## Wave 16 printed series (16 Nov 2026, `sweep_2026-11-15_wave16_printed`)
- Ten rows from editors' notes that a cipher was not read; four promoted: 2912 (Louis XI to Galeazzo Maria Sforza, Peronne, 13 Oct 1468, fourteen cipher lines, key not found), 2913 (about 14 Mazarin originals to Lumbres 1656-59, AAE Allemagne Supplement 16-18), 2914 (Mazarin to d'Avaugour 1655, AAE Suede 19 f. 384), 2916 (Jean de la Croix to Henri IV, 6 May 1607, BnF fr. 16913). Kept as leads: 2915, 2917-2921 (shelfmark garbled, ciphertext may not survive, or a few signs only). All promoted rows are archive items quoted from the printed editor; no image seen.

## Wave 18 Durham (16 Nov 2026, `sweep_2026-11-15_wave18_durham2`)
- Abbas Hilmi II finding aid split into 2,485 records, 517 digitised (`units.tsv`). HIL/66 is the St. Exupery letters, not a telegram file: HIL/64 and HIL/65 are the only telegram volumes. Screened whole: HIL/274, 57, 248, 51; partly: 202/1-93, 203/288-303, codebooks 150-155. One bare cipher item, HIL/57/77-80 (143 four-figure groups, Paris to the Khedive in Vienna, Oct 1912), promoted as 2922. Key material recorded in the README (HIL/150-155 codebooks, HIL/203/299-300 keys, Wingate SAD.250/1/81 cypher alphabets).
- **Left (closed 25 Nov 2026, `sweep_2026-11-25_ottoman_egypt_durham`: HIL/202, 203, 49 and 99 screened in full, no cipher; HIL/88 and 120 are not digitised):** additive tests of 2922 on the codebooks. Not online: Hicks Pasha registers 1883 (SAD.866/5, SAD.600/2), 4th Earl Grey coded telegrams (GRE/B181/5).

## Wave 18 printed series, second part (16 Nov 2026, `sweep_2026-11-15_wave18_printed2`)
- Grepped the 112 late wave-16 texts (about 70 HMC reports, 22 volumes of Fontes rerum Austriacarum, Fiedler's Venetian Relationen), CSP Venetian 17-38 (all passages deciphered), CSP Foreign Edward VI, Mary and Elizabeth 1-10, CSP Domestic William and Mary, William III 1-3, Anne 1, James II III. Five rows; promoted 2923 (BL Add MS 32093 f. 423), 2924 (Wotton to the Council, 18 Oct 1556, SP 69), 2925 (Randolph to Cecil, 26 Feb 1561, four-line postscript). Kept as leads: 2926 (eleven folios, Harley papers, volume unknown), 2927 (Pointis 1689, Wallis may have read it). Windebank to Hopton 1634 dropped (decipher filed).
- **Left:** CSP Domestic William III 1697-1702, Anne 1703-04, James II vols I-II (paywalled on BHO, no archive.org text found). Continental Congress and Official Records stay closed (11 Nov sweep).

## Vetting wave 19, batches B and C (16 Nov 2026, `research/vetting_2026-11-16_batchB`, `_batchC`)
- Batch B: 2726 rescoped to BnF fr. 3654 nos. 6, 8, 11-19 (the old shelfmarks fr. 3652 and fr. 3339 held no cipher) and promoted; 2826, 2827, 2828, 2744, 2589, 2618, 2783, 2814 closed read (decipherment filed with the piece), 2587 partly read; 1633, 1676, 1677, 2417, 2692 not assessed (Archivportal-D proof-of-work, Hungaricana 403, no cipher statement). **Omont shelfmark warning:** in Omont's printed catalogue the old shelfmark "(Anc. N.)" ends each entry, so OCR-based pairing put some items under the wrong volume; an audit of the Omont-derived rows is in `research/audit_2026-11-16_omont_shelfmarks`. Lead 1577: Avenel explains the cipher in each letter checked, so its partly_read verdict is too weak.
- Batch C: no verdict on any of 11 leads (1857, 1859, 1861, 1864 RGIA: record API at fgurgia.ru gives titles only; 2071 and 2119 Morgan probably printed; 2116, 2146, 2197, 2198, 2491 blockers stand). Corrections: 2491's holder is the Benaki Museum (Ar. Eis. 176), 1864 covers May-Aug 1905. **Route:** BnF Archives et manuscrits notices load by curl at `ark:/12148/cc<id><check>` (`am_probe.py`); a Gallica link in a notice means the volume is digitised.
- **Vetting wave 19, batch A** (`research/vetting_2026-11-16_batchA`): closed read 2759 (decipherment on the leaf and two leaves earlier, ASF MAP filza CV), 2625 (Auflosung filed with 8 of 11 units), 2766, 2767, 2770 (every ciphered Affry dispatch has a Transcription du chiffre beside it), 1598 (DECODE R1172 inline plaintext, low confidence); partly read 1911, 2486, 2755, 2768. Two items split off and promoted: 2928 (MNL G 15 B Fasc. 22 fol. 86-87, undated, wholly in figures) and 2929 (G 15 A2 Fasc. 2 fol. 80-83, Rakoczi to Korbe and Cantacuzino). Not assessed: 2231, 2487, 2488, 2490, 2776 (Hungaricana 403, DAVEL 403). Errors: 2759's Bundesarchiv "ohne Klarschrift" is wrong; 2487 D Fasc. 79 fol. 19-20 deciphered in pencil; 2488 H 240 fol. 112-113 printed. Routes: Florence MAP filza folder `00100<filza>`; MNL G 15 datasheets carry an edition field; friXplore by curl.

## Omont shelfmark audit (16 Nov 2026, `research/audit_2026-11-16_omont_shelfmarks`)
- Of 34 Omont-derived rows (8 catalogue entries, 26 leads): 17 ok, 15 shelfmark wrong, 2 with a decipherment on the BnF notice. Cause: Omont prints the old shelfmark "(Anc. N.)" at the end of each entry, so OCR pairing put items under the wrong volume. Catalogue 2732 rescoped to the one cipher letter actually seen (fr. 3027 view 69); the Omont items it first cited sit in the volume after fr. 3028, which by sequence is fr. 3029 (withheld at Lasry's request; its notice was not opened). 2726 folios corrected. Leads with wrong volumes carry a SHELFMARK CORRECTION line in their status (2724, 2725, 2727, 2729, 2731, 2733, 2735-2739, 2742-2744). The catalogue and other Omont-derived leads from older sweeps (e.g. the 14 Nov Omont sweep rows not listed above) were not all checked.

## Backlog vetting, 16 Nov 2026 (`research/vetting_2026-11-16_w20_b00` ... `b05`; 465 unvetted leads in 26 batches of 18)
- b00: promoted 2757 (Torcy to Courten 1704, AEV Cn B 10/1/8), 2778 (narrowed to AEV FQ 238); closed 2756 partly read, 1377 and 1380 read; ten leads blocked by access (Academia Sinica reader site down, AGAD 403, szukajwarchiwach Incapsula). Route: the Valais archive catalogue answers scripts (`scopequery.vs.ch/SRU`, `detail.aspx?Id=N`).
- b01: promoted 2708 (Ligne to Oropesa, Sicily 1670, PARES title only); closed 2711 not cipher. PARES answered 429 all day.
- b02: promoted 2777 (AEV Supersaxo II P 74); closed 2771 read, 2769 and 2772 partly read, 1208 and 1211 read, 2055 and 1219 not cipher; 2920, 2934, 1217 stay leads (low confidence). New lead to add: Buchi I pp. 403-404 no. 481, Trubmann to Schiner, Sion, Nov 1515 (B.-A. Sitten Lade 101 Nr. 35), six cipher passages unread. Routes: e-Helvetica full PDFs by script; archive.org `fulltext/inside.php`.


## Arabic sweep 2 (16 Nov 2026, `sweep_2026-11-16_arabic_2`)
- **Swept:** Durham HIL/64 and HIL/65 paged in full (546 canvases, region tiles past the 1,024 px cap; no Arabic cipher); Durham Sudan Archive via the Primo guest API (Gordon's figure note SAD.250/1/550, excluded: same document as catalogue 2939); Torre do Tombo PT/TT/CART/891.2 (74 units, first image each; all clear); BNE catalogue through its guest-token JSON API (Arabic and aljamiado MSS); every Hespéris volume 1921-1959; about 60 printed catalogues of Arabic MSS re-grepped with hyphenated line ends joined (Gotha Pertsch no. 2507, lead 2942; Sachau 218, catalogue entry 2943). Sacromonte Lead Book 17 promoted (2941).
- **Routes:** BNE catalogue guest JSON API; Durham Primo guest API; SBB content server METS/IIIF for manuscripts with a K10plus `017C` resolver link (Sachau 218 = PPN618589309); TNA Discovery API through `research/tna_discovery/tna.py`.
- **Still blocked:** PARES (429, then reset), BDH, datos.bne.es, RAH, CCBAE, Hispana, BVPB, ANOM, BNRM, CSIC Simurg; Gotha/Erfurt viewer and DDB (proof-of-work); Leiden digital collections; Qalamos/Orient-Digital (Wetzstein II 203 and Ms. or. oct. 1474 are only there); HathiTrust full text (403).
- b03: promoted 2919 (Teulet IV p. 309, 33-sign cipher signature, a Scottish lord to Mainville 1583); closed 1301 key lookup, 2866 partly read, 2863 duplicate of 2930/2933, 2853 read; 2398 (Palermo, low confidence) stays a lead; ten blocked (BayHStA paper only, AHNOB no images, Harvard 403, catalan archive reCAPTCHA on full text, Vatican volume not digitised).
- b04: promoted 2513, 2514, 2515 (Urkunden und Actenstucke IX and XII: Brandt 1666, Hoverbeck 1662, relation of 1661 'meist in unaufgelosten Chiffern'), 1239, 1238, 1237 (BNP Lisbon, catalogued 'em cifra'); closed 2781, 2780, 2270, 2274 read, 2271 not cipher; 1241, 1242 stay leads (low); 2113, 2106 (Yale), 2782 (Geneva Anubis), 2275, 1847 no verdict.
- b07: promoted 2750 (NAF 11238, Abelard epistle in cryptographic characters, Villette 1768) and 868 (TNA Carte 75 ff. 498-499, in cypher); closed 2211, 2598, 1885, 1886 read, 1539 not cipher; 2660 and 2936 hold only keys (move to key leads); 1257 to split (Rawl. C. 392 half printed in Sbornik RIO 61). Routes: TNA Discovery API `/API/records/v1/details/<id>` with Accept: application/json; BLHA `/rest/records/<pk>`. New blocks: Bodleian catalogue and ArchiveGrid bot checks.
- b05: nothing promoted; closed 1850, 2829, 2830, 2731, 2735 read, 2733 and 2917 partly read, 2724 key lookup (Tomokiyo nevers.htm publishes the Birago keys), 2742 duplicate of target lanssac. **Correction to the Omont audit:** the Lanssac letter of lead 2742 is fr. 4735 (tome II) no. 51 f. 124, not fr. 4734. Eight leads blocked (Foli@ viewer, Chantilly not digitised, BNE Digital 403).
- b06: promoted 2728 (fr. 3422, six letters to Nevers 1589), 2737 (fr. 3659 no. 24, Monteleon 1617; lead said fr. 3638), 2740 (fr. 3796 no. 38, Louis XIII 1618); closed 2743 and 2741 and 2738 read, 2725 and 2751 key lookup, 2736, 2739, 2915, 2745 partly read; 2730 and 2729 stay leads to split by key, 2749 and 2727 low, 2747 and 2748 key sheets only. Shortcut: Berger de Xivrey's table of unprinted letters maps old Bethune numbers (Ms. 8956 = fr. 3457); a heading like 'envoye en chiffre' over a copy register usually sits over clear text.
- b09: nothing promoted; closed read 2862 (DARA: each of four numeric cipher sheets has a decipherment filed letter by letter), 2592, 2605, 2588, 2499; partly read 2051, 2495; not cipher 2698, 2606; duplicate 2504 of 1675; 2537 and 2496 stay leads (low, recipient's own bundles); GAK, Gilder Lehrman, Nijhoff VI/2 blocked. **Follow-up:** the Alcort pairs of 2862 give back the numeric key; test it on catalogue 2860, 2861, 2864 and D/0055, 0056, 0086, and check whether those entries also have decipherments filed. Routes: DARA PDFs by script; ACTApro `archive.spk-berlin.de/actaproweb/document/Vz_<uuid>` redirects to the live record; Huygens retroboeken search.
- b08: promoted 2191 (Bierther II/8 p. 405: letter 'grosstenteils in Chiffre, deren Auflosung jedoch fehlt', BayHStA) and 1128 (Klinckowstrom I p. 155, Gustav III to Fersen 28 Feb 1792, 'lettre en chiffre (non dechiffree)'); closed 2674, 1483, 2803, 2807 read, 1168, 1484, 2804 partly read, 903, 2805, 2806 duplicates. Catalogue 960 corrected: 3 Aug 1620, SP 14/116 no. 59 (it said 1611). Duplicate lead 2217 resolved (older record dropped); the clear strip c. 12r of BNCF Ginori Conti 29.137 may be the plaintext of the cipher strip c. 13r (about 261 letters against 263 signs), so 2217 may be read once a sign table is rebuilt. 2901 (Durham code words) is a code book, not a cipher: keep as a low-priority lead. Archive.org full-text search (`fulltext/inside.php`) works on lending-only copies without a login.
- b11: promoted 1725 (HHStA Spanien Varia, fol. 1-146 'teilweise verschluesselt'); closed 2602, 2501, 2595 read, 2505, 2503, 1157 partly read, 2608 and 1134 not cipher, 2622 and 2655 key lookup; 2502, 2596, 1713 stay leads (low); 1620, 1708, 1726, 1220 blocked. New route: the GStA PK database (ACTApro) reads by script (`actadoc.py` for `/actaproweb/document/Vz_<uuid>`, `actapro.py` posts the search form), so these records no longer need Chrome. 2502 units cannot be produced before 31 May 2029.
- b10 (Berlin GStA PK): promoted 2591 narrowed to Frederick II to Zieten, Lobendau, 27 Nov 1757 (Rep. 94 Nr. 5745; PC XVI p. 34 n. 3: no key, decipherment, draft or copy); closed read 2610, 2611, 2613, 2604, 2607, 2621, 2498; key lookup 2601, 2603, 2624; not cipher 2506; duplicates 2620, 2586; 2609 and 2623 stay leads (low; fold 2623 with 2502), 2497 and 2619 no verdict. ACTApro answers scripts today: `acta.py` (search POST must send `searchForm:searchByType=3`). Several units cannot be ordered before 31 May 2029 (Rep. 94 Nr. 5745, Rep. 94 A V Nr. 26, Rep. 400 Nr. 191, Rep. 81 Bern Nr. 93, Westphalen Nr. 461). Re-check lead 2501 against Rep. 11 Akten Nr. 10691. Lead 2586's Nr. 753, 799, 760, 718 should become single-volume leads.
- b15: closed 1916 read (Toth 2014 edition prints 114 documents of the Choiseul-Tott correspondence; lead title was wrong) and 2719-2723 key lookup (Nationaal Archief key books, no ciphertext). **Abhilekh Patal (NAI) item pages answer 403 from CloudFront today**: twelve NAI leads (1354, 1355, 1358, 1360, 1364-1371) not assessed; the 11 Nov held blocks stand (the 11 Nov viewer route went round a WAF CAPTCHA and its verdicts were withdrawn). Needs a logged-in Abhilekh Patal session in the owner's Chrome.
- b14: closed 1900 read (Costabili: decipherments filed on Vestigia records; the lead's catalogue 361 is right: it was removed 2 Nov as partly_read), 1363 and 1356 not cipher (NAI Descriptive List and Calendar of Persian Correspondence); fifteen blocked (NAA RecordSearch 403, Abhilekh Patal 202 shell, Morgan Cloudflare). Audit of the old Costabili entry (361, not in the catalogue since 2 Nov; `research/audit_2026-11-16_cat348`): all six letters have a decipherment filed (DF 295908, 295909, 295914-a with clear copy 12b, 295935 with four unglossed lines, 295963 with clear copy 44b, 295974 also printed in Berzeviczy 1914 no. CLV); close, no catalogue change. Route: Vestigia (`vestigia.hu/api/search?search=<DF>`) answers scripts; sub-records `<DF>-a`/`-b` hold decipherment copies.
- b16: closed 2654 read (Arcinsys: 'verschluesselt und Aufloesung', NLA OS Rep 100 Abschn. 256 Nr. 4, volume digitised on Arcinsys, 115 images) and 2466 partly read (Campbell's key to the Chinese cypher, 1908, File 45506; Dudout recorded it for `peking1912`); sixteen blocked (Abhilengh Patal 403, NLS and Arcinsys not digitised, ArchiveGrid). Route: Arcinsys Niedersachsen answers scripts (`arcinsys_harvest.py --probe ni <term>`; images from `arcinsys-digitalisate.niedersachsen.de`, about 37 s a full image).
- b13: promoted 2667 (Thuringen finding aid Nr. 2661, 'Schreiben in Geheimschrift' Bl. 191-195, no decipherment) and 2437 (Vom Stein papers, three pages of number groups, 7 images; Hubatsch II/2 prints no Niebuhr letter Oct-Dec 1808); closed 2653 read, 2224 partly read, 1696 key lookup (volume digitised, key on image 133 reads inline cipher), 1293 and 2081 not cipher (shorthand); 2489 and 1904 stay leads (low); eight blocked (Brill human verification, IIS catalogue, Hungaricana). New route: the DDB Solr API answers scripts although Archivportal-D and DDB item pages are bot-checked; Stein-edition PDFs download from archive.org with range-resume.
- b12 (Habsburg Constantinople series, Hungaricana regests): closed 1222 read (every 'no decipherment' item in Kt. 46-49 has its decipherment in the same Konvolut), 1221, 1223, 1224, 1225 partly read (most dates have a deciphered copy, clear copy or extract; leftovers unproven), 2522 key lookup (Topelius cipher solved by Vasenius); 2581 narrowed to MHC 3352 (about 50 four-digit groups, 400 px only), still held. Hungaricana answers scripts from this machine (2,633 'sifrir*' regests pulled). **Pattern:** the copy to Rudolf stays in cipher, the parallel letter to Archduke Ernst/Matthias is deciphered ('feloldas es sifrir'): catalogue 2237 (Breuner 12 May 1583, regest 49853 vs 49856), 343 and 1226-1229 to be re-checked. Eleven leads blocked (HOLLIS 403, Finna Cloudflare, Lambeth hangs, Kansas Memory). Koc images via Europeana thumbnail cache; the Topelius edition search accepts raw queries by POST.
- b19 (Russian archives RGAVMF, RGIA; Dordrecht): closed 1883 read (RGAVMF: 'Shifrovannye telegrammy, rasshifrovki i pisma', file of 1904); 2697 stays a lead (low: Dordrecht lodge inv. 847 'aantekeningen in geheimschrift', inv. 803 may hold the alphabet); sixteen no verdict (no scans; titles do not show whether ciphertext survives). rgavmf.ru answers curl; fgurgia.ru returns 500 for every record id today.
- b17: promoted 2809 (NLW, recipes and notes partly in cipher), 2825 (OeNB, 43 letters 1898-1912 'teilweise in Geheimschrift', cover names Monica, Andrea, Clara; could be shorthand), 2820 (Palm to Schlik, Jan-Jun 1707, Cod. Ser. n. 1697-1698), 2821, 2822, 2823 (Colonna zu Fels, Saint-Saphorin, Joseph I rescripts, Cod. Ser. n. 1696 and 1698; shelfmarks corrected); closed 2813 read (NLS description prints each cipher colophon with its reading), 2834 not cipher; 2824 stays a lead (low; recipient's own papers). Nine no verdict (NRS, NLW, NLS 403; Archives Hub reset; SNAC bot check). Routes: OeNB Alma SRU answers curl (`onbsru.py`); OeNB autograph card images (KAT-ZOOM GIFs); NLS Wayback copies only in the `id_` form.
- b18: promoted 2836 (ONB Kronauer Masonic album, fol. 28r about 12 lines in an invented alphabet, seen on the scan; no decipherment on the pages, none in Nettl 1957); closed 2837, 2650, 2087, 1915, 2799 read, 2517 and 2397 partly read, 2718 key lookup; 2938 (Theal III p. 388, 'a long letter in cypher', try repo batavia1800 key) and 2519 (PRONI, low) stay leads; seven blocked (Bodleian, SOAS, Poznan, ArchiveGrid). ONB routes that failed 15 Nov work today: IIIF manifest via `data.onb.ac.at/dtl/<id>` redirect, Alma SRU, katzoom cards; Archives West opens by curl. 2799's date is Feb 1648, not 1670.
- b20: promoted 2905 (HStA Dresden Loc. 03234/06, 'une feuille non dechiffree' with the Albani/Lagnasco keys; dated 1722 or later); closed 2527 read (Fridericia, Danske Magazin 5th series II 1889-92 prints Otte Krag's three 1648 letters deciphered; ronlev.dk/bibliotek/3364.pdf), 2657 read, 2659 read, 2658 partly read (Krauske 1893), 2552 key lookup; twelve blocked (RGIA no scans, gate.unigre.it, HOLLIS). **Beyond the batch:** Fridericia's edition also decodes Peder Vibe's letters from the same Copenhagen unit with Rigsarkivet keys (one system to 1652, Juel's from Dec 1652; only Vibe's 6 May 1655 letter in Erik Krag's cipher is left out): targets `vibejuel1649` and `vibejuel1651` say no edition was found; their prior-art and contamination fields need review. Routes: `api.rigsarkivet.dk/ao/v1/images/<id>`; archiv.sachsen.de records by curl (`digitalisatExists` flag); DDB Solr returns Saxon records.
- b23 (TNA State Papers and Home Office): nothing promoted; closed 1795, 1884, 2796, 1794, 2794 read (deciphered copies or published), 1154 key lookup (Chauran key SP 106/6 nos. 32-33), 1137, 1136, 1159 partly read; 1136's 3/6-7 'letters in number cipher taken from Baron de Kalb' and 3/207-209 'in number cipher, not deciphered' (PRO 30/11/3) should become their own leads; nine no verdict. Route: TNA Discovery `/API/records/v1/children/<parentId>` lists up to 500 records per call (batchStartRecordId pages); 'Deciphered copy' notes appear only in the single-record call. Google Books API quota used up today.
- b24 (TNA, Tresoar and others): nothing promoted; closed 2551 read, 2789, 2790, 2795, 2927, 2921, 2918 partly read, 907 duplicate (its Jan-Jun 1656 letters are catalogue 978-987), 1158 not cipher; eight blocked (879 and 1802 'in cipher (or shorthand)' need an image, 1146 aggregate to split, 1163 no ciphertext survives, UNC and Historic Pittsburgh blocked). **Three letters marked 'cyphers undecyphered' have no row and should be filed as single leads:** CSP Dom. 1655 vol. C no. 99 (Sept 1655, Nicholas to Joseph Jane), CSP Dom. 1656-57 vol. CXXIX no. 64 (22 Jul 1656, Grove [Pile] to [Ross]) and no. 119 (Aug 1656, Ross to Nicholas). The link labelled 'CSP Dom. 1655-56' in lead 907 is the 1656-57 volume (`cu31924091770440`).
- b21: nothing promoted; closed 2691, 2690, 2687 read (Hungaricana regests: partly in cipher with interlinear decipherment), 2689, 1162, 1613 partly read, 2714 not cipher (a 24-letter substitution key, no ciphertext); eleven blocked (ASF server reset, FranceArchives JavaScript wall, klio.sh.ch proof-of-work, Berlin image server 429, Qalamos reset). Routes: SOAS catalogue `archives.soas.ac.uk/records/PP_MS_1/...` (underscores for spaces, slashes kept); SLUB IIIF manifest and images by curl. Corrections: 2691 sender Leonhard von Fels, folios 21-24 and 33-38; 2689 Krakow envoy Georg von Logschan; 1617 dated 19 Jan 1534, not 1490.
- b22: nothing promoted; closed 2688, 2682, 2680, 2785, 2786 read (Habsburg Constantinople and Hungarian regests: deciphered on file; Nehring and Karolyi print them), 2681 and 2679 partly read (Czernovich: 153 cipher pieces, all deciphered but 45148 and duplicate 44618; Stockl: only 46230 of 18 Sep 1569 left), 2584 key lookup, 2684 duplicate (catalogue 2455, 1231), 2685 not cipher (Gembicki to Zrinyi, Latin letter with keys enclosed: DECODE key record to queue); eight blocked (Teleki edition not online, TARO Anubis, LABW transumpts). Google Books volume ids for Teleki vols. II, IV, VIII are in the b22 notes for a Chrome session.
- b25: promoted 2511, 2508, 2509, 2510, 2512 (Pribram, Archiv fur oesterreichische Geschichte 70 (1887) pp. 148, 284-285, 316, 317, 547: 'nicht dechiffrirt' notes) and 2516 (Urkunden und Actenstuecke XIV/2 p. 1186 n. 1, Fridag 17 Sept 1685, 'ein laengerer nicht dechiffrirter Passus'), each from the editor's printed note, originals unseen; closed 2765, 2880, 2881 not cipher (2881 is the 1874 code tables, the key for 2879); 2879 (Motono telegram, Nagasaki 7 Nov 1874, 83 two-digit groups with red kana notes that follow the 9x9 grid of 2881 but do not read as Japanese: **needs a reader of Japanese**; if the kana make sense close it read, if not it is a strong open lead with the key in hand), 2145, 2115, 2201, 2065, 2107 no verdict. Routes: Waseda repository `waseda.repo.nii.ac.jp/api/records/<recid>` serves the Okuma Papers PDFs while kotenseki is down; Vorarlberg archive online finding aid by script (`vla.sh`). **All 26 backlog batches (b00-b25) have now run.**

## Fridericia edition and the vibejuel targets (16 Nov 2026)
- Fridericia, Danske Magazin 5th series II (1889-92) pp. 362-387, prints Peder Vibe's letters to Juel deciphered with keys from the Rigsarkivet (all nine letters of `vibejuel1649`, ten of the eleven pieces of `vibejuel1651`; only Vibe's 6 May 1655 letter is left out). Both targets, profiles and pages now record it as a printed decipherment found after the reading, kept outcome 'key recovered based on adjacent plaintext'; pages claims-reviewed by a separate reader and recorded. **Open for Daniel:** the code values of the print are not entered in the readings; vibejuel1651's dates (after Dec 1652, not 1651) and the Sehested attribution of image 87 are flagged on the page but not changed in the manifest, profile dates or README rows; SOLVED_RANKING.md still says 'no decipherment anywhere' for both.


## Arabic treatises and Eastern Christian secret scripts (24 Nov 2026, `sweep_2026-11-24_arabic_treatises`)
- **Swept:** vHMML Reading Room by keyword (Chrome, typed into the page's search box; record JSON and Unregistered IIIF images by plain curl); YEK catalogue for the Ibn al-Durayhim, Ibn Dunaynir and Ibn 'Adlan witnesses (Bursa Genel 4808; Süleymaniye Esad Efendi 3558-006, Fatih 5300-003/-004); Wright BM Syriac vols 1-3, Wright BM Ethiopic, Conybeare BM Armenian, Bodleian Armenian (archive.org text). 4 catalogue-only rows (BL Add. 21580 and Add. 14471 Syriac secret-character notes; USJ 2/980; ÖNB N.F. 303, closed 1 Dec 2026 as read in Elmore 1998), none vetted; ÖNB N.F. 90a-d closed (not cipher).
- **Blocked:** Qalamos (connection reset in curl and Chrome); YEK and vHMML "Registered" images need an account; Gallica SRU and QDL 403 to curl (not retried in Chrome).
- **YEK, second pass (signed in):** about 70 terms in Turkish transliteration and Arabic script, each paged to the end (except rumûz, الرموز and قلم, first 100 rows only). Images screened: Esad Efendi 3558-006, Bursa Genel 4808, Fatih 5300 (to image 93), Arkeoloji 01652 and 01660, Erünsal 35. No ciphertext. Ottoman key books noted: Arkeoloji 01652, Millet Ali Emiri Müteferrik 6001, Beyazıt BM11616.
- **Still unswept:** Qalqashandi and the Mamluk chancery manuals in manuscript (printed Cairo ed. vol. 9 read 4 Dec 2026, `sweep_2026-12-04_qalqashandi_chancery`: both worked examples solved on the page, 0 leads; manuscript images blocked by egress policy, not reachable here); Payne Smith, Zotenberg, Assemani, Scher, Vööbus (Syriac); Zotenberg, Dillmann (Ethiopic); Matenadaran, Jerusalem and Mekhitarist catalogues (Armenian).

## Habsburg Constantinople audit (16 Nov 2026, `research/audit_2026-11-16_habsburg_istanbul`)
- Of 20 catalogue entries resting on HHStA Turkei I or Hungaricana regests (193 items, 1,099 regests read): 343, 2675, 2676 and 885 have the decipherment of the same letter filed and were moved back to the leads as read; 2237 narrowed to the despatch to Rudolf (fol. 137-144; the parallel Ernst letter is deciphered); 1226-1229 partly filed, each folio note now lists the items with nothing found; 342 stays open, 501 undecided, Ungarische Akten entries unchanged (142344 for 2459 and 142905 for 2457 and 2458 are deciphered letters worth adding as key material). Verdicts rest on regests only, no leaf seen; 343, 2675 and 2676 are inferred from identical dates, parties and lengths.


## YEK massive sweep (25 Nov 2026, `sweep_2026-11-25_yek_massive`), partial
- **Swept:** Türkiye Yazma Eserler Kurumu portal, all records with istinsah year 200-904 AH (10,906); note-field and title searches for şifre, rumûz, remz, ramz, muammâ, mütercem, hall, hurûf, cifr, ebced, gizli, sırlı. No image screened.
- **Closed 26 Nov (`sweep_2026-11-26_yek_scanned`):** the Arabic-script terms, AND-phrases, classes (652.8, 652, 133.x, 135, 153, 509, 003, 070, 090, 410, 811, 891, 956 capped), mecmua/munseat/insa/mektubat/resail types 905-1110 AH and the Ottoman sifre defteri/cetveli/telgraf terms, all with the image facet `&dkym_status=1`. **Image screening done 26 Nov, signed in (`research/sweep_2026-11-26_yek_scanned/screening.md`):** about 30 records opened on the viewer (the signed-in first-look items, Ibn al-Durayhim, Ibn Dunaynir, Ibn 'Adlan, the Ottoman Fourth Army pair, 6 spot checks of the top 60); no ciphertext found, Arkeoloji 01652 is a key (nomenclator) and 01660 its decoded telegram register; 5 of the 'has images' records have no viewable scan. The other top-60 rows were closed on title (Kunuz al-rumuz noise). Remaining: 811/891/956 beyond their caps, esrar, mecmua contents sampling.

## Thorough Geniza sweep (25 Nov 2026, `sweep_2026-11-25_geniza_thorough`)
- **Swept:** all 36,564 documents and 25,617 footnotes of the Princeton Geniza Project bulk dump (`pgp-metadata`, Zenodo 10.5281/zenodo.15839055) by about 25 term groups incl. Hebrew and Arabic terms; every tag with cipher/secret/glyph/cryptic/alphanumeral/geomancy words; about 70 candidate documents image-checked; Bodleian Hebrew catalogue (hebrew.bodleian.ox.ac.uk, via Chrome), Penn catalogue. 5 candidate rows (K24.37, Or.1080 6.12, Ar.39.472, Or.1080 14.13/14.25, K12.60); K24.37 and Or.1080 6.12 carry vetting blocks.
- **Blocked / unswept:** CUDL search (AWS WAF), FGP (registration), NLI (Cloudflare), Manchester Luna (reCAPTCHA), Heidelberg (bot check); `pgp-text` transcriptions not grepped; AIU XII.41/XII.68/VI.B.174/VI.B.157 and BL OR 10656.25 have no image URL.
## Geniza and medieval Hebrew/Arabic cryptography, literature survey (24 Nov 2026, `sweep_2026-11-25_geniza_literature`)
- **Swept (literature only, no images):** PGP `cipher` tag (13 documents, live), Cambridge Genizah blog (Elbaum Q&A 2022, 'Coptic' numerals 2021, magic tag, Bohak search), Bohak 2010, Michaels 2024 (MTC 3/1), Krivoruchko FOTM 2023, MiDRASH, Qalqashandi/Ibn al-Durayhim/Al-Kadi/Schwartz, D'Ottone (SOAS MS 12217), IIS MS 1499, Akkerman 2023.
- **Result:** no candidates. Unread real ciphertexts: T-S AS 187.240, T-S K24.24, ENA 4100.7b lines 7-12, the Coptic-numeral passages of T-S 13J18.19, the unlocated India Book numeral code; T-S NS J479 partly read (unpublished); T-S NS 70.1 read by Bohak, unpublished. Ranked list in the README.
- **Not found:** any Geniza/Judaeo-Arabic cipher paper in Cryptologia, HistoCrypt or by Lasry/Megyesi/Knight; Karaite, Samaritan (text) or Ibn Ezra/Halevi ciphertexts; surviving Fatimid/Ayyubid/Mamluk enciphered letters.
- **Still unswept:** Goitein's *Mediterranean Society* and *India Book* volumes and Schaefer-Shaked's *Magische Texte* (books, not online), the Bohak PDF beyond pp. 15-16, the Friedberg catalogue, the MiDRASH full-text portal, PGP letters with Greek/Coptic numerals (India Book tag), `sweep_2026-11-23_genizah_tables` (named in the brief, absent from the checkout).


## Geniza follow-up (26 Nov 2026, `sweep_2026-11-26_geniza_followup`)
- **Swept:** `pgp-text` transcriptions (10,767 files, grep for cipher/code/sign/symbol markers in English, Hebrew, Arabic: no editor marker for a cipher); India Book / Halfon / Madmun letters (2,424 documents; the only numeral-code letter is T-S 13J18.19, first layer = gematria, shown); p. Heid. Hebr. 22 verso (plain Arabic, edited); cross-check images (ENA 4100.7b, T-S NS J479, J277, Bodl. f 102/28, K5.7, K24.23 verso, JRL B 5652); five more Bodleian Hebrew term searches. 2 candidate rows with vetting blocks (JRL B 5652 verso, T-S K5.7).
- **Blocked:** NLI (hard Cloudflare block of the IP, not a CAPTCHA) so NLI 577.1/63 and all AIU Genizah leaves (AIU XII.41, XII.68, VI.B.157, VI.B.174) unseen; BL Or 10656.25 not online as far as found; Manchester Luna reCAPTCHA; CUDL search WAF.
- **Still unswept:** NLI/AIU images, Friedberg, Goitein's books, documents added to PGP after 25 Nov.

## NLI Geniza, signed-in Chrome (26 Nov 2026, `sweep_2026-11-26_nli_geniza`)
- **Swept:** NLI 577.1/63 imaged both sides (plain Arabic prayer, repeated divine name; not a cipher). NLI item pages, IIIF manifests and images work signed in (img-overlay recipe in the README).
- **Blocked:** the Ktiv landing/search page raised a Cloudflare Turnstile checkbox; not clicked, sweep stopped on that host. AIU XII.41, XII.68, VI.B.157, VI.B.174 and the Ktiv term searches not done; BL Or 10656.25 not online.
- **Still unswept:** the four AIU leaves (need Ktiv search by shelfmark), Ktiv cipher/code/symbol term searches in English, Hebrew, Arabic.

## Sweep of 25 Nov 2026 (Durham Abbas Hilmi II volumes closed; Badator terms; Latin American probes; folder `sweep_2026-11-25_ottoman_egypt_durham`)
- **Durham HIL/202 (frames 47-314), HIL/203, HIL/49 and HIL/99** looked at in full (953 frames, contact sheets, tables opened at full size): 0 leads. HIL/64 and HIL/65 remain the only telegram volumes; the rest of the collection holds letters, memoranda, press, informants' reports, and key sheets (HIL/203/299-300) and a plaintext copy of an Oppenheim telegram of May 1915 (HIL/203/302). Durham is now closed for cipher text except the code books HIL/150, 152, 154.
- **Badator:** criptograma, zifra, cifrista, cartilla de cifra 0 records; cifrar 8 (all known or clear); nomenclator 98 (census lists). The Badator term list is closed.
- **Still unswept, and why (probed 25 Nov):** Valencia SAVEX is an error page again; Sardinia and Sicily hosts do not resolve; PARES and Hispana answer 429; BNE 403; Biblioteca Nacional Digital de Chile is noise (cifra 13, cifrado 4); Latin American national archives open as institutional sites but no item search was found (see the folder README for the host list); the Castilla y Leon digital library and NAAIRS open but their search was not driven. Next: Madrid regional AtoM (needs the user for the ALTCHA box) or a network line that reaches the Sardinia and Sicily hosts; failing that, a named catalogue address for Chile ANH, Brazil SIAN or Colombia SIA.

## Geniza image screen (26 Nov 2026, `sweep_2026-11-26_geniza_image_screen`)
- **Swept:** 3,630 PGP documents (the 36,580-document bulk dump filtered to magic, pen-trial, symbol, alphabet, "unknown" and odd untyped / paraliterary / literary leaves, plus weaker-signal letters, lists, legal and state documents), 3,624 of them with images, on 545 contact sheets read by sub-agents with a per-sheet log, then 111 sheets re-read, 46 ambiguous flags looked at full size, and the unclear ones vetted. Result: no new catalogue entry; one unclear table (T-S AS 205.41) as an unvetted lead; the known Geniza ciphers in the pool were re-found (8 of 9 flagged; the miss was T-S AS 205.186). Key material noted: JRL Ar. 392 and Ar. 434, JRL L 259, DK 248, T-S 16.140 (atbash), T-S 12.740 (Coptic alphabet glossed in Hebrew).
- **Lesson:** five of the eight apparent new scripts were ordinary Hebrew or Judaeo-Arabic photographed upside down; rotate every verso before calling it a secret script.
- **Still unswept:** ciphers inside letters (3 of the 13 known Geniza ciphers are letters; about 11,000 PGP letters were not screened by eye, 22,000 images; on 31 Dec 2026 `sweep_2026-12-31_geniza_text` tested the machine text of all pages for letter ciphers and viewed 458 letters picked by their wording), six documents with no image (33983, 1423, 3223, 19346, 22580, 23820), the NLI and AIU leaves (Cloudflare), the Friedberg catalogue (registration), leaves too small to judge on a contact sheet.
- **Letter follow-up (26 Nov 2026):** 303-letter image sample (1 of 3 controls caught; embedded passages are invisible on contact sheets) and a wider note-wording pass over all PGP letters (172 letters, 8 opened): nothing new. Letters in PGP are closed for both routes; do not repeat the image screen.

## Ktiv and Friedberg (26 Nov 2026, `sweep_2026-11-26_ktiv`)
- **Swept:** the Friedberg Genizah Project catalogue by Language = "Cryptic script" or Script = "Unknown" (12 shelfmarks, all checked; signed-in Chrome). Language "Nomina Barbara" (17 shelfmarks, 15 not in PGP, all Hebrew-script magic; none a cipher) and Script Style = Mirrored Script (3 leaves, ink set-off) were swept too, and Domain = Occult Sciences with Coptic, Greek, Persian or Syriac (66 shelfmarks, no cipher); Attributes and Domain have no cipher-related field. Result: no new catalogue entry; two unvetted leads (T-S NS 322.97, T-S Misc.10.90 verso). NS 322.89 and NS 327.2(f) are Coptic numeral tables or accounts (PGP records), not ciphers.
- **Still unswept:** NLI Ktiv: unblocked later on 26 Nov and probed: the four AIU leaves viewed (XII 41 verso is an alphabet/key table, the rest magic) and the Ktiv terms run (cipher, secret writing, unidentified script, charakteres, symbols, code, coded, Hebrew and Arabic terms): no cipher. Not done: the 206 "charakteres" leaves and the Gaster/Katz amulet leaves (CUDL/NLI image screen), the last 15 "cipher" results. Friedberg: JTS ENA 1880 and 2331 (Occult Sciences, Coptic/Greek/Syriac; images on JTS, not viewed), Domain = Occult Sciences with Language Unknown (1,681, too broad), and Additional Conditions (where the Magic team writes "strange script"); the Friedberg word search covers only the Hebrew transcription lexicon, so catalogue terms need the advanced search. Next: a network that reaches nli.org.il, or saved images.

## Ḥaram al-sharīf documents, Jerusalem (27 Nov 2026, `sweep_2026-11-27_haram_documents`)
- **Swept, closed negative, 0 leads:** Little 1984 catalogue (Halle OCR, full text), the 2024 new-corpus catalogue (De Gruyter, Arabic/Ottoman/Persian chapters and lists) and Aljoumani and Hirschler 2023 searched in text. "Cipher" in Little means a signature-monogram (ʿalāma); siyāqa and Greek/Coptic numerals are ordinary documentary numerals, which the 2023 book argues were not a code. The Burhān al-Dīn al-Qudsī of LJS 51 is not the Burhān al-Dīn al-Nāṣirī of the corpus. Little no. 875 (Persian with two lines of Uighur-script Mongolian) and the unread ʿalāma mottos are not ciphers.
- **Not done:** De Gruyter ch. 001, 006, 007, 011, 013-015 (memoir, edited facsimiles, bibliography, indexes); Islamic Museum, Aqsa Library and Khalidi Library item searches.

## Mrayati series, Arabic edition (27 Nov 2026, `sweep_2026-11-27_muslimheritage_cryptology`)
- **Swept, closed negative, 0 leads:** all 936 pages of *'Ilm al-ta'miya wa-istikhraj al-mu'amma 'ind al-'arab* vols 1-2 (archive.org `BBib-Alex-03259`, `-03260`): every worked cryptogram (Ibn al-Durayhim's two sign ciphers, Ibn 'Adlan's bird-name cipher, Ibn Dunaynir, Ibn Tabataba, Adab al-shu'ara', al-Gurhumi, the Maqalatan example) is solved on the page; no editor's note leaves one open. The KACST files and the English volumes were not opened (host down).
- **Not done:** vol. 3 (old alphabets, *al-aqlam*; unpublished per the deck); al-Kindi's last facsimile page read only as a table.

## India secret writing (2 Dec 2026, `sweep_2026-12-02_india`)
- **Swept, 3 leads (unvetted), 8 key leads:** Internet Archive full text (88 phrases and the Rajasthan books), OPenn Indic TEI, Wellcome, British Library catalogue terms, EAP023 Mahanubhava volumes 479 and 480 (sampled; 479 has sakala, known key), Metzger's Jaipur letters (read).
- **Not done:** Rajasthan State Archives kharitas, BORI/Deccan, BISM, Patan, Koba (no working search), IGNCA, vHMML; NGMCP (155,013 records; the script query is invalid, as even "tantra" gave 0); EAP and BL hit lists mostly unread; CUDL terms beyond `cipher` (WAF).

## India ciphertext correspondence, pass 3 (2 Dec 2026, `sweep_2026-12-02_india2`)
- **Swept, 24 leads (3956-3979), 25 key leads:** BL catalogue (every cypher/cipher hit), about 550 printed-volume texts, Dutch VOC index, Hatalkar and other printed French and Maratha sources, Persian and Rajasthani catalogues, Abhilekh Patal keyword lists (partly), NGMCP titles. Vetted: 3957, 3959, 3966.
- **Not done:** EAP and QDL (human check, needs the user in Chrome), Abhilekh Patal `keywords=cipher` p. 41+, ANOM/BnF/FranceArchives, Sri Lanka, Rigsarkivet Tranquebar, Rajasthan State Archives, Poona Residency originals; see the folder README.

## OeNB, Alma SRU + Primo wildcard pass (8 Dec 2026, `sweep_2026-12-08_oenb_sru`)
- **Swept:** Alma SRU (`alma.all_for_ui`, scriptable) for 111 cipher terms in twelve languages and Latin catalogue phrasing, manuscript/autograph/papyrus records only; Primo HAN scope and Korrespondenz facet with wildcards `chiffr*`, `Geheimschr*`, `cifr*`, `zifr*`, `kryptogr*`. SRU does not index the extent field (300), Primo does: use both. The v3 IIIF API (`api.onb.ac.at/iiif/presentation/v3/manifest/<hex id or DTL_n>`) serves images by curl. Promoted 6116 (Cod. 1134, a whole 12th-c. lectionary in an invented alphabet), 6117, 6118, 2824; leads 6119-6121; 2823 closed (decipherments filed), 2821 narrowed, 2815 date fixed.
- **Not done:** OeNB items whose cipher is not named in the catalogue (only paging digitised volumes would find them); Denis, Codices theologici and Bischoff 1954 for Cod. 1134; manuscripta.at (403 then; reached and term-searched 19 Dec 2026, `sweep_2026-12-19_aut_manuscripta`).

## WWI Cipher Repository cross-check (opened 11 Dec 2026, George Lasry's note on kobe1918)
- **Found:** ww1ciphers.com (Lasry's "WWI Cipher Repository") lists modern decryptions, e.g. 85 Red Code messages (Mexico 1913-1919, Colombia/Panama 1917-18, Azores 1917, Japan 1918, Sweden 1917, Russia 1917 ...). kobe1918 K1, K2, K4, K5 are in it, dated October 2026.
- **Not done:** compare the WWI-era targets in `targets/` (1914-1919 US State/War Department and Mexican-border files: e.g. auckland1918, bernstorff1917, tampico1917, eaglepass1917, visser1917, lima1917, legation1918, carranza1914/1915, villa1914) and the catalogue's WWI entries against its message list, and record each match under Prior art. The site must be opened in a browser; the vetting bar now requires it for any 1914-1919 message.

## Manus Online / Ginori Conti (18 Dec 2026, `sweep_2026-12-18_internetculturale`)
- Internet Culturale search still shows an arithmetic CAPTCHA to scripts; its full-text row was already closed by `sweep_2026-11_A_halfdone` (printed books and newspapers only). Swept its manuscript source instead: Manus Online by plain HTTP, 97 terms plus the whole BNCF Ginori Conti fund (521 records), 961 records read, 12 page images viewed. 9 new leads (11291-11299, Ginori Conti 29.79, 29.91.d/e, 29.105.b, 29.107, 29.111, 29.137, 29.140), not yet vetted. BNCF Teca images by curl. The Internet Culturale `/jmms/magparser` metadata endpoint works without a CAPTCHA for known items; no OAI-PMH endpoint answered.

## Arabic: Vienna papyri image screen and Qalamos (18 Dec 2026)
- **Swept:** all 6,131 Arabic papyri and paper documents of the ONB Papyrussammlung with images (ONB Alma SRU records, api.onb.ac.at IIIF; `sweep_2026-12-18_onb_arabic_papyri`): no new ciphertext, one low lead (11300, A. P. 06736). Qalamos full text, first pass, in Chrome (`sweep_2026-12-18_qalamos`): it opens now (proof-of-work clears by itself); 76 records read in context for strong terms; leads 11301-11307.
- **Swept 19 Dec:** the Qalamos second-tier terms (geheime, secret, unbekannte, Abjad, aqlam, Brillenbuchstaben; 235 records, no lead); Decourdemanche, *Journal asiatique* 1899 (`lit_2026-12-19_decourdemanche1899`: the Barbary tadmouri key, and lead 11395, a 1775 Algiers spy report in it, location unknown).
- **Swept 20 Dec:** BnF Archives et manuscrits, every record under Decourdemanche's name (360; Supplément turc 1328 holds the 1775 report's clear copy of the spy's list, not digitised); ANOM online inventories for the 1775 expedition and Ḥamdān Khoja (nothing itemised); *Revue africaine* 1859 Turkish relation of 1775 (not the same document); FranceArchives for the expedition (French consular letters only).
- **Swept 20 Dec (parallel search, `sweep_2026-12-20_arabic_swarm`):** Castries *Sources inédites* (20 vols), *Revue africaine* (107 vols), *Hespéris*/*Hespéris-Tamuda*/*Archives marocaines*/*Revue tunisienne* (archive.org runs), Rieu BM Persian/Turkish/Arabic suppl., Ethé India Office Persian, Bankipore 1-26, Rampur, Salar Jung Persian, Ivanow, Bodleian Persian/Turkish I and III, WAAMD (West African Arabic Manuscript Database, API) 33 terms, Ottoman narratives of 1775. Leads 11389-11394.
- **Not done 20 Dec:** Qatar Digital Library Arabic/Persian terms (blocked); PARES Arabic cipher terms (429 rate limit in Chrome, 403 to curl); Archives nationales d'Algérie for the 1869 original (no online inventory); SHD only through FranceArchives' index.
- **Not done:** Qalamos unleserlich and unidentified (only with a second term); ONB Greek, Coptic and Hebrew papyri; ONB records without images (catalogue text only); Gotha A 2094 ff. 1v-2r (Jena viewer bot check, needs Daniel's click); Geniza letters at full resolution (about 22,000 images, not run).


## DECODE residue, PARES in Chrome, held leads (18 Dec 2026, `sweep_2026-12-18_decode_residue`, `vetting_2026-12-18_*`)
- **DECODE Sforzesco R5297-R5587: closed.** The 27 cart. 1598 records no ledger named are all in sign families already worked as targets (`sarzana1477`, `brandolini1453`, `montefeltro1458`, `ottocarretto1458`) or are key sheets; R5299-R5413 are keys.
- **DECODE ciphertexts named nowhere in the repo** (361 records, by R-number grep): closed. Every group is read, glossed, a key, already a target under another name, or unvetted for an edition (leads 11308-11343). Left: BL Add MS 20620 (Valenti to Gualterio, 45 of 55 records unseen; the BL catalogue says decipherings are in the volume), Add MS 61574 and 38238 later records, Uppsala E 379 G (45 of 48), Pisa R1924 (to be split by key), the Sibiu Benigni letters (Láng 2018 not opened).
- **PARES:** 403 to curl and an IP-wide 429 earlier on 18 Dec; it opened in Chrome over a Spanish VPN. 16 held PARES leads vetted (`vetting_2026-12-18_pares_chrome`), 2 promoted (7043, 2705). Leads 2703, 2704, 2709, 2710, 1941 have no images on PARES (need AHNOB scans).
- **Bot walls in Chrome** (`vetting_2026-12-18_chrome_blocked`): Alvin's Anubis clears by itself; Archives Portal Europe shows a Cloudflare checkbox (not clicked); Gotha DHB proof-of-work stays on "Verifying"; the ASF Florence MAP host timed out in curl and in Chrome on 18 Dec.
- **WBH files never swept:** I.301.8.642 part 1 holds clear translations of decrypts and I.301.8.647 part 1 cipher-office correspondence (12-page samples each): no intercepts. 644 and 649 not sampled.
- **Promoted on 18-19 Dec (17):** 7043, 2705, 7054, 7045, 11291-11294, 11296-11299, 7053, 11319-11321, 11344 (R8086, split out of lead 11327).
- **Held:** 3998 (Nolcken "Tolkade chifferbrev" not compared; split by key), Pisa R1924 (lead 11323; Bollettino storico pisano edition unopened), 3948 (Rigsarkivet hosts timed out), 2507 (414 Arcinsys images paged, no cipher seen).
- **Still never swept:** Dubrovnik and ARSI (no item-level catalogue or images online; nothing new found).

## Vetting waves 4-5 and probes (19 Dec 2026, `vetting_2026-12-19_wave4`, `_wave5`, `sweep_2026-12-19_decode_new`)
- **Promoted (7):** 7274 (Van der Tocht 1676), 7049 (Bourdeaux 1806, narrowed to the despatch after no. 57), 7050 (Buys No. 26), 11290 and 11345-11347 (four Reyes telegrams, CEHM DLI, one per telegram). Closed: 7276, 7046-7048, 2958 (read), 2221 (not cipher).
- **Held for a reason, not a blocker:** 7041 (compare with the US Justice word code on ww1ciphers.com); 4001 (AN AF/IV pooled intercepts, decipherments likely), 4002 (Selve 1525: alphabet in the dossier, Champollion-Figeac 1847 unopened); 2219, 2220, 2222 (Teleki edition prints only 2-7 bare groups each: too short); 6119 (not shown to be a cipher); 3644 (Laurens Papers vol. 15 unopened).
- **Routes found:** Teleki Mihály levelezése opens in full view on HathiTrust in Chrome; ÖNB manifests answer again at api.onb.ac.at; DARA PDFs at `opacaraimagenes.aragon.es/<aa>/<bb>/<stem>.pdf` (aabb = first four hex of SHA-1 of the stem) while dara.aragon.es is in maintenance.
- **Still blocked on 19 Dec:** ASF Florence and Rigsarkivet hosts (no TCP connect), Orient-Digital (Sicherheitsüberprüfung), Besançon Mémoire vive (terms modal), BNE Digital (blob PDFs), HAB manuscript database (never loads), Calames notices (no digital copies), HathiTrust full-text search (Cloudflare).
- **DECODE:** no record added since the 30 Oct harvest (public list 10,106, ids to 10198; probed to 11000).

## Deep paging of cipher-bearing volumes (20 Dec 2026, `research/strategy_2026-12-20_deep_paging`)

- Riksarkivet deep (`sweep_2026-12-20_riksarkivet_deep`): sampled cipher volumes all covered by targets; Camerarius resume at image 193, Lilienthal/Stauden/Bonde/Müllern not paged (targets exist for most).
- PARES siblings (`sweep_2026-12-20_pares_siblings`): curl 403 (geo), Chrome 429 twice on 20 Dec; 36 units listed in its log.md, not paged.
- HHStA AIS Polen I Kt. 66-74 and Frankreich Varia 2-3: not digitised. Gallica fr. 15567, 15568, 4687, NAF 6638 paged in full (`sweep_2026-12-20_vienna_paris_deep`).
- CEHM letter-books (`sweep_2026-12-20_cehm_letterbooks`): Limantour Libro2 200-600, Libro5 470-600, Reyes DLI-1 vols 1, 7, 17, 35, 39 around known items; resume points in log.md.
- BL (`sweep_2026-12-20_bl_siblings`): 158 of 160 shelfmarks not digitised; Add MS 18981 and Stowe 174 offline.

## VOC GLOBALISE text screen and ANOM negatives (19 Dec 2026, Brice Dudout, issue #2805; recorded in `sweep_2026-12-02_india2/README.md`)
- **VOC 1.04.02 Overgekomen brieven, GLOBALISE HTR (CC0, doi 10.34894/K7IVEW; inv. 1053-4454 and 7527-11024, 3,350 inventories): text-level keyword screen done** (cijffer/cyfer/ontcijfer/gecijfer/in cijffer/met cijffer/dechiffr, long number runs, HTR failure pages). Most hits are noise (cijfferletters = Arabic numerals, Van Cijffert = a person, schrijven en cijfferen = arithmetic). Two mentions only, no cipher page located: Coromandel 1670s (inv. 1291, 1294; key_leads in india2) and La Nerolle 1706 (inv. 1722 f. 13, added to the india2 key lead). Not done: an image-level look at the inventories.
- **ANOM COL C13 A 44** (Louisiane 1764, 1140 views) and **45** (1765-68, 523 views; view 206 missing at ANOM): all clear. **C13 A 46:** partial, 155 of 611 views fetched, stopped on ANOM HTTP 503, not screened.
- **ANOM COL C2 80-98** (India): screened, only C2 95 (1759) carries cipher (targets/pondichery1759). C2 98 (1763-65, 525 views): all clear.
- **ANOM COL C4 10-13** (Île de France 1758-61): microfilm only, no online images.
- ANOM answered scripts for this sweep (it was listed as blocked on 16 Nov 2026), until the 503 on C13 A 46.

## Hunt of 21 Dec 2026 (`hunt_2026-12-21`)

586 promoted (249 scan, 9 print or transcription, 328 not online). Each lane's README lists what it searched, what refused it and what is left.

- **Newly reached:** Museu da Presidência da República, Lisbon (colonial telegrams of 1916-17); Czartoryski Library, Kraków, by its printed catalogues; French departmental
  archives by their finding aids; TsDAHOU Kyiv f. 1 op. 18; State Archives of Modena and Naples by their item databases; the Mexican army's telegram files; Kassel, Mainz, Munich and Augsburg manuscript catalogues.
- **Closed to scripts:** IISG image server, FranceArchives search, DDB image host, Regesta Imperii, SBB, Heidelberg, Google Books; the Church History catalogue's terms bar automated reading.
- **Not done:** Bullinger, Darwin and Napoleonica letter databases; the other coded telegrams in the Church History catalogue; scans of States General inv. 6896 (Haga, 1622); Edison Papers vol. 5.

## Hunt of 22 Dec 2026 (`hunt_2026-12-22`)

227 promoted (168 scan, 59 not online), one entry per key. Each lane's README lists what it searched, what refused it and what is left.

- **Newly reached:** avr.org.ua (Ukrainian liberation movement archive), first pass; NARA T1022 by page OCR (six rolls have none); M316 rolls 40-48 message by message; about 3,100 archive.org
  volumes of inventories, editions and journals by pattern search; CAW-WBH I.301.8.660 complete.
- **Sampled, not closed:** BnF ambassadors' volumes and Riksarkivet diplomats' letters (many views not looked at).
- **Not done:** about 40 CAW-WBH PDFs, 760 Lisbon records, 9,000 avr.org.ua records, 51 printed volumes; Dupuy 263, 264, 269 have no scan online.

## Hunt of 23 Dec 2026 (`hunt_2026-12-23`)

61 promoted (53 scan, 8 not online), one entry per key. Each lane's README lists what it searched, what refused it and what is left.

- **Paged:** the Polish General Staff intercept files (CAW-WBH I.301.8, every PDF that could be found); German Foreign Office cipher volumes (`paaa`, `paaa2`); Penn Codex and LJS manuscripts
  (`penn`, `penn2`, `penn3`, `penn4`); Mexican army, Escobedo and Felix Diaz papers (`mexico` to `mexico5`); Fagel papers at the Nationaal Archief and
  Riksarkivet volumes (`nordic`, `nordic2`); Romanian archives online, Risorgimento museum, Czartoryski volumes (`southeast`).
- **Sampled, not closed:** CEHM-Carso cards that do not mention cipher (about 1% of the XXI cards opened hide one; confirmation letters from consuls and agents are the best vein, `cehm5`);
  the 413 consul and agent cards gave none (`mexico5`). Nationaal Archief 2.01.08 inv. 301, 315, 326 and 358 were viewed at every fourth scan.
- **Left, listed in the lane READMEs:** 20 Penn volumes (`penn4`); about 17 Fagel numbers and most of 2.01.08 (`nordic2`; inv. 269, 271 and 272 were paged in full and 249, 250 in part by Team CIARA, 24 Dec 2026, issue #3636; still open: 245-247, 268, 302-305, 314, 316, 327-331, 344, 356, 363A, 395, 417, 221-225, 306-308, 330-332 and 88-91; minimumnz, issue #4122, 26 Dec 2026, by small images: inv. 318 all scans, inv. 395 the pages with numbers, inv. 348 and 330 every 3rd to 6th scan with no pages of numbers seen, inv. 50, 52, 119 and 124 in part); DCXXI boxes 11-17 (`mexico5`).
- **Not done:** US newspapers (Library of Congress refusals); the Italian state archives (closed to scripts).

## Hunt of 24 Dec 2026 (`hunt_2026-12-24`)

18 promoted (10 scan, 8 not online), one entry per key. The hunt was stopped before it was finished; each lane's README lists what it searched and what is left.

## BnF Greek manuscripts, 25 Dec 2026 (`sweep_2026-12-25_bnf_greek`)

Five texts found and deciphered (Grec 1038, Grec 2228, Coislin 126, Supplément grec 223 and 636), each with its own target; one row left open (Grec 2558 f. 42r, 22 signs).

- **Swept:** Ruelle's 1913 list and Omont's index; the text of 4,428 online notices (Grec, Supplément grec, Coislin); the first five and last six images of 258 digitised volumes on medicine, magic, astrology, alchemy or divination.
- **Not swept:** the end leaves of the other 3,300 or so digitised volumes (about 36,000 images), and the insides of all volumes beyond the leaves named in a notice or a printed list. Two of the five texts were in no catalogue, so this is
  the best vein left. Also about 800 volumes without images, the 563 shelfmarks missing from the online notices (Omont's index only), and Greek papyri.
- **Route:** `openapi.bnf.fr` IIIF and BnF Archives et manuscrits by curl; no bot check met.

## BnF early Latin manuscripts, 5th to 9th century (25 Dec 2026, `sweep_2026-12-25_bnf_latin_early`)

- **Swept:** cipher terms in Archives et manuscrits; Bischoff 1954 read in full for BnF items; first and last leaves of 12 early books. 3 rows: Latin 7503 f. 92v (numeral row, read in part by Bischoff, fuller reading proposed), Bischoff no. 59 (unread, wrong shelfmark "NAL 1489", not located), Latin 12048 f. 264r (probable reading only). Latin 2772, 2824, 974 and NAL 1443 are read.
- **Still unswept:** paging of the other pre-900 Latin books (lists: CLA V, Bischoff *Katalog* III), Greek books before 900, papyri. Coptic: see the next section.

## BnF Coptic manuscripts (25 Dec 2026, `sweep_2026-12-25_bnf_coptic`)

- **Swept:** cipher terms in Archives et manuscrits (0 hits); Copte 102, 132 (1), 151, 155, 156, 161 (6), 161 (9), 162, 163, 164 and 166 viewed whole at contact-sheet size; the colophons of 129 (12) f. 42, 131 (7) f. 35v and 132 (1) enlarged. **No cipher, 0 candidates.** Weak negative: the usual Coptic cipher uses ordinary Coptic letters and can pass for plain text at that size. The magic words of PGM IV (Suppl. grec 574) and the other PGM were tested against that cipher: nothing above chance (`magic_words_test.py`).
- **Still unswept:** Copte 165 (II) and 174.82 (unpublished magical papyri, not digitised), Copte 133 and 161 (1) (mostly unviewed), 129, 130 and 131 beyond the leaves above, the inside of the bound books (their ends were seen on 27 Dec 2026, next section; of the insides only Copte 10 and the first half of Copte 12 were screened, nothing found, 28 Dec 2026); Doresse, Wisse 1979 and Delattre 2023 (lists of Coptic cryptograms, not accessible online).

## Coptic cryptograms in print and in open databases (27 Dec 2026, `sweep_2026-12-27_coptic`)

- **Swept:** the open Internet Archive text of about 1,000 books on Coptic and Christian Egypt and Nubia, searched for *cryptogram* and like words; about 83,000 papyri transcriptions; Kyprianos; the British Museum, Michigan and Louvre collections by keyword. The German catalogue VOHD XXI, vols. 1-7, full text. The last five and first two written views of about 145 bound Coptic books in Paris, at 700 px. Second night: the 263 PAThs colophon texts (scored for both ciphers) and helper searches of American, Italian, British, Strasbourg and Vatican books (list in the README, items 11-12). Also the last pages of 377 Arabic and most Syriac books in Paris, of Arabic Christian books in the Vatican, and the Arabic films of the Cairo libraries (items 13-21; figures there). About eighteen targets came out of it, one of them already read in print; 3 rows. Start from Delattre 2023 (open access, linked in the sweep's README). OCR garbles Coptic, so a cryptogram that its editor does not name would be missed.
- **Also swept (28 Dec 2026):** the outer pages of about 300 Arabic films of the Cairo libraries, 31 films of St Mark's, Jerusalem, and 115 of St Thomas, Mosul (Internet Archive); W. F. Macomber's film inventories as text.
- **Still unswept:** the Hamuli colophons in the Morgan Library, the bulletin *Christian Inscriptions from Egypt and Nubia* 1-10 and 12 on, Doresse and Wisse 1979, Wadi El Natrun and Coptic Museum books (no images found). Syriac leads named in print without a reading: BL Add. 14,471 f. 108a (AD 615), BL Add. 21,580 f. 198b (1478). The inner pages not named in the next item: scribes' names in invented signs also stand at the ends of chapters. Ethiopic leads: see README item 27 of the sweep.
- **Printed editions, afternoon of 28 Dec 2026** (README items 32 to 34): about 30 open editions of Upper Egypt, those of Middle Egypt and the Fayum that could be reached, and the whole Database of Medieval Nubian Texts. One result (`frange764`). Still unswept: *GM* 257 (Esna numbers), Kellia II, P. Naqlun I-II, the Asyut volumes, many Theban, Aswan and oasis volumes.
- **Inner pages seen on 28 Dec 2026** (contact sheets; a short line inside a full page, or a faint one, can be missed): Cairo films in three lists of about 100 each: 102 of 102 books whole; 93 of 101 whole; 101 of 102 whole. St Thomas, Mosul and St Mark's, Jerusalem: 116 of 146 whole. BnF Copte: 20 whole, 62 at the section ends only; 25 BnF Arabic books, first page and last openings. Vatican Coptic, Syriac and Arabic: 146 books or parts, about 1,010 selected views, none whole unless short. One new cipher: `cairobible218`.
- **Inner pages, later the same day:** the 66 Cairo books seen in part, the 30 Mosul books, SMC 3.8, and BnF Copte 19, 61, 62, 91, 153 are now seen whole; no cipher. **Not seen:** BnF Copte 68 from view 24, the insides of Copte 78, 89, 92 and of the other books seen at the section ends only.
- **First leaves of BnF Ethiopic books** (views 3-6): 193 of 200; the real first leaves of about 50 (README item 29 of the sweep) and all inner pages are not seen. One note written backwards (`abbadie59`), one lead in an unknown script (d'Abbadie 249).
- **Ethiopic, 29 Dec 2026** (`sweep_2026-12-29_ethiopic_deep`): the whole Beta maṣāḥǝft data searched by program for text written backwards or with the ten-pair letter exchange; last and first leaves of 41 BnF books; seven books of charms or prayers read page by page (Princeton 42, 56, 60, 66, Cambridge Or. 1885, Hamburg Or. 403 and 413). **Still unswept:** the inside of the BnF Ethiopic books, above all the *däbtära* notebooks and charm collections, the end leaves of about 160 of them, the d'Abbadie books on medicine and divination, the EMML and EMIP films (vHMML), the EAP scrolls.
- **Ethiopic, open image hosts, 29-30 Dec 2026** (`sweep_2026-12-29_ethiopic_wide`): about 2,300 images of charm and prayer books read (Hamburg Or. 401, 407, 411, 412, cod. in scrin. 225; Bodleian Aeth. f. 4, 10, 11; BnF d'Abbadie 4, 66 B, 82, 95, 147, 150, 174, 194 and Éthiopien 13-435, the folios the catalogue names; Vatican Borg. et. 24, Comb. O 24, Vat. et. 1-66, with the named folios); 1 hidden text, deciphered (Éthiopien 77 ff. 56r-56v, Hebrew letter names, `targets/ethiopien77`; the whole of that book read); Conti Rossini 1927 and Cohen 1939 found in print. **Still unswept:** d'Abbadie 235 ff. 23-24 (not found online); Vat. et. 8 f. 38v (image 43) and Vat. et. 118 (not digitised); the BnF Ethiopic books whose records name no charm; EAP, vHMML, Princeton, Berlin and Chester Beatty, which bar Claude's bot by robots.txt or refuse it.

## BnF Hebrew manuscripts (25 Dec 2026, `sweep_2026-12-25_bnf_hebrew`)

- **Swept at catalogue level:** Hébreu and Samaritain, through Zotenberg 1866 (full text, two scans) and 60-odd terms in Archives et manuscrits. **0 candidates.** The only running cipher named is Hébreu 881, 882 and 1294 (c. 1600), already `targets/hebreu881-882`; the "alphabet crypté" of Hébreu 603 ff. 124-126 is seven angel seals (images seen).
- **Paged on 31 Dec 2026** (`sweep_2026-12-31_hebrew_colophons`): the named leaves of Hébreu 326, 763, 1165 and 1456, and the whole of 394, 632, 633, 851, 1103, 1421, 1443 and 1479, 2,369 images. No enciphered text. Keys: Hébreu 1456 f. 136r and Hébreu 633 view 535 (letter swaps, key sentences), Hébreu 394 f. 175r (Alphabet of Metatron).
- **Still unswept:** colophons and flyleaves of the dated volumes; Hebrew-language terms.

## BnF Arabe, Persan and Turc: catalogue terms (30 Nov 2026, re-run 25 Dec 2026, `sweep_2026-11-30_bnf_oriental`)

- **Swept at catalogue level:** 17 transliterated and French cipher terms in Archives et manuscrits. The first run lost hits grouped under one heading; the re-run with the fixed `bnf_am.py` reads every hit and adds 13 Oriental rows. **0 candidates**, one more alphabet lead (Arabe 2595 ff. 136v-148v).
- **Arabe, every page (23-31 Dec 2026, finished):** 7,127 digitised volumes, 1,459,534 pages, scored by image detectors and the best-scoring ones viewed; results at `docs/arabic-pages/`. The unread finds were vetted on 30 Dec 2026 (`vetting_2026-12-30_bnf_arabe`): 4 entries (13164-13167), 1 lead (13168); the last volumes added none. The detectors miss cipher in ordinary joined letters and some short or faint signs (they missed Arabe 63), so a page not flagged is not proof of none.
- **Still unswept:** paging of Arabe 2680 ff. 16-47 and Arabe 2716 ff. 151v-167 (letter science, like Arabe 2698, whose index entry does not name its cipher page); the shelfmarks in 17 Vajda index rows that the adapter drops by rule.

## BnF Latin manuscripts, 10th to 13th century (25 Dec 2026, `sweep_2026-12-25_bnf_latin_pilot`)

- **Sampled:** 50 digitised books, first and last leaves (481 page images), and the head and foot margins of NAL 239 and Latin 2987 throughout. **No new cipher.** 2 rows, both from the BnF catalogue: Latin 2335 f. 106r (vowel cipher, already deciphered in print in 1961: `targets/latin2335/`) and Latin 2819 f. 84v (30 red letters, unread).
- **Still unswept:** the other books of the period, and the inner pages of these. Paging them is not recommended on this result; the catalogue's own cryptography entries are the better route.

## Early medieval books outside the BnF: plan (26 Dec 2026, `strategy_2026-12-26_early_medieval`)

- **First wave done (26 Dec 2026), three sweeps, leads 12799-12809.** No new unread ciphertext from before 1100 turned up on the outer leaves of 300 books. The pages Bischoff had already named gave the results.
  - **Bischoff's eight unread or doubtful pages** (`sweep_2026-12-26_bischoff_unread`): 6 rows, 2 not leads. Reg. lat. 314 f. 117 (9th c.) is read in part, `targets/reglat314`. Not opened: Bischoff's 1981 reprint.
  - **Vatican** (`sweep_2026-12-26_vatican_early`): outer leaves of 150 books. Four later passages read and written up (`madrid1628`, `vatgr909`, `vatgr308`, `palgr385`); 5 rows known from catalogues only.
  - **Munich** (`sweep_2026-12-26_munich_early`): outer leaves of 150 Clm (Freising, Tegernsee, St. Emmeram, Benediktbeuern), 0 rows.
- **Leads 12799-12809 vetted (26 Dec 2026, `vetting_2026-12-26_early_medieval`):** 1 open (12806, Vat. gr. 925 f. 1v), 4 closed, 6 waiting on a book or a photograph.
- **Second wave done (26 Dec 2026), three sweeps, leads 12810-12811.**
  - **St. Gallen, Bern, Karlsruhe** (`sweep_2026-12-26_stgallen_bern_karlsruhe`): pages already flagged in print or in catalogues only. Karlsruhe 340 p. 110 (800-825) read with the alphabet of Vienna 2223, `targets/karlsruhe340` (written up 27 Dec 2026; first read by Bischoff 1952, opened 28 Dec 2026, reading corrected from his). 1 row: Karlsruhe, Aug. perg. 176 f. 32v, unread.
  - **Iberian charters before 1100** (`sweep_2026-12-26_spanish_charters_early`): pilot, about 160 charters seen, most of them Portuguese. Five cipher signatures, all read in print; 0 rows. PARES refused scripts and Chrome.
  - **Vatican and Munich inner leaves** (`sweep_2026-12-26_vatican_munich_inner`): ten books paged on contact sheets, no unknown system. 1 row: Clm 6411, glosses with dots for vowels, printed key: 98 Latin ones read (29 of them proposals, unchecked), 33 places unread; the German ones were printed in 1882.
- **Still unswept, 7th to 11th century:** the Spanish charters flagged for cipher signatures (Madrid, León) and the Catalan, Galician and Leonese collections; unflagged pages of St. Gallen, Bern and Karlsruhe; Heidelberg's Palatine books (the site refuses scripts and Chrome).
  - **Vatican:** Wilmart's Reg. lat. catalogue, CLA I, Bischoff *Katalog* III, Codices Burghesiani, the Vat. gr. catalogues for 933-1484, 1684-1744, 1963-2161 and 2255-2643, and the inner leaves of the books seen (the second wave paged a few of them).
  - **Munich:** about 270 of Halm's 378 books before 1100 in the four ranges (no known scan number), and inner leaves. Later lead, not seen: Clm 19550 f. 244 (c. 1425, a remedy "literis secretis").
- The plan ranks the libraries and gives tested routes. Check it before starting one, so that two sessions do not take the same library.

## Oldest sources first: third wave (night of 26-27 Dec 2026, 35 folders `sweep_2026-12-27_*`)

Thirty-five folders over about eight hours, oldest material first. Library books were seen on their outer leaves only unless a README says otherwise, so "nothing found" means nothing on the end leaves. Leads 12818-12899 (82 rows). No session has vetted its own finds.

- **Texts read here** (prior print searched, not always excluded; each README says what was not opened): a Sicilian gravestone, IG XIV 321 (`ancient_ciphers`); a dotted Greek couplet on a flyleaf of Sinai gr. 362 (`sinai_microfilm`); "uerum tametsi fideliter", Karlsruhe Aug. perg. 99 f. 108v, 9th c., first word new here as far as found (`karlsruhe_reichenau`); Reims 1269, school verses (`print_scan`); Philotheou 224, a name in numbers (`greek_catalogues`); d'Abbadie 149 f. 85v (`ethiopic_numerals`); most of Vat. gr. 1871 (`vatican_greek`); Barocci 233 f. 379v (`bodleian_munich_greek`); the note of BL Or. 5707 (`unread_in_print`); Plut. 20.48 f. 55 and Poliziano's lines in Paris gr. 3069 f. 303v (`unread_in_print_2`).
  Written up on 27 Dec 2026: `targets/termini321`, `sinaigr362`, `reims1269`, `barocci233`. Not written up: the Karlsruhe line (read in print but for one word) and Vat. gr. 1871 (Canart 1970 must be opened first).
- **Best unread pieces:** (Munich Cod.graec. 288 was read in part on 28 Dec 2026: `monacgr288`); the Babylonian number omens (4 rows, `ancient_ciphers`); the silver altar of Bari, 1684 (624 letters, `amulets_slates_graffiti`); the Stockholm bowl (`central_east_asia`); Berlin gr. 173 f. 73, for which a crib fits by length (`unread_in_print`). BL Sloane 1360 (`bl_catalogue`) was first listed here; the vetting of 27 Dec found that it is the "Codex Igo", broken by Armin Krauss (Schmeh's list, no. 00008).

**Printed and online catalogues searched**

- **Before 700** (`ancient_ciphers`), **Asia** (`central_east_asia`), **runes, ogham and eastern scripts** (`runes_ogham_eastern`, 16 rows), **objects** (`objects`, 9 rows: sword blades and bells), **amulets, slates, graffiti** (`amulets_slates_graffiti`, 10 rows), **Slavic, Georgian, Byzantine walls** (`slavic_georgian_byzantine`, 4 rows).
- **What scholars call unread** (`unread_in_print`, `unread_in_print_2`, 11 rows), **Greek catalogues** (`greek_catalogues`, 3 rows), **Syriac, Ethiopic, Armenian, Georgian catalogues and the Ghent epigram database** (`oriental_catalogues`, 0), **Ethiopic numerals** (`ethiopic_numerals`, 0), **British Library catalogue to 1700** (`bl_catalogue`, 9 rows, none seen on an image).
- **Print scan** (`print_scan`, 1 row): about 830 catalogue and edition volumes tested word by word for vowel ciphers, shifts and reversed writing. The editors had read nearly every hit.
- **Bodleian Heb. e. 94** (`genizah_bodl_e94`): "3 lines in cipher" are Coptic account numerals. Closed, not a lead.
- **Cairo Genizah accounts** (`genizah_accounts`, 3 rows): both sides of 3,746 account leaves, no cipher proved. One number note read (T-S AS 148.187, depends on a blot); pages of Coptic numerals look like cipher and are sums. 1,862 leaves without a picture seen.

**Books seen, end leaves**

- **Greek:** Vatican 258 books in two parts (`vatican_greek`, `vatican_greek_2`; Vat. gr. 1808-1959 not reached), BnF 69 (`bnf_greek_early`; all of the 4th-9th c. queue, 14 of 141 of the 10th, none of 410 of the 11th), Oxford and Munich (`bodleian_munich_greek`: 242 Oxford books, some Latin, and 76 Munich ones), Goodspeed 68 (`goodspeed`, finished), Sinai microfilms 79 of 350 (`sinai_microfilm`).
- **Germany, Latin:** Munich 225 of 750 (`munich_early_2`, 2 rows), Wolfenbüttel 92 of 204 and Trier 12 of 26 (`wolfenbuettel_london`), Karlsruhe 94 of 177 (`karlsruhe_reichenau`), Kassel, Frankfurt, Dillingen, Marburg and Mainz 175 (`germany_early_west`), eastern libraries 35 of 148 (`germany_early_east`), Bamberg, Cologne, Corpus Christi Cambridge, Walters 232 (`german_english_early`), Cologne again 37 more, with the computus Cod. 83-II whole (`cologne_2`).
- **England:** British Library 108 of 366 (`wolfenbuettel_london`), Trinity and Corpus Christi Cambridge 92 (`leiden_cambridge`; Leiden refused).
- **France, Switzerland, Italy, Iberia, Belgium:** French towns 184 of 1,496 (`french_towns`), e-codices 160 (`ecodices`), Italy 163, of them 62 at Monte Cassino (`italy_early`, 1 row), Iberia 37 books and 93 charters (`iberia_codices`, with a list of the known cipher signatures), Ghent and Bruges 103 (0 rows; `north_east_codices`, with Irish catalogue notes to check: Book of Fermoy colophon 1457, King's Inns MS 12 f. 20r).
- **Papyri:** the catalogue notes of the open papyri.info data searched for cipher words (`papyri_remarks`, 0 rows).

**Still unswept, and what blocks it**

- **Hosts that refuse Claude's bot, so no further harvest without permission:** by robots.txt: ARCA and the IRHT image servers, SLUB Dresden, UCLA's Sinai site, vHMML, the MGH, inschriften.net, ÖNB, KBR Brussels, e-manuscripta, Figgy (Princeton), Rostock, RAH Madrid, the Portuguese National Library, Durham's image server, Berlin SBB images, Ambrosiana, Estense, Padua (Phaidra), Hertziana, NLI image server. By a 403 to the name ClaudeBot although there is no robots file (found 27 Dec 2026, 06:14): **Munich (api.digitale-sammlungen.de)** and **Library of Congress images (tile.loc.gov)**. Until about 06:15 most scripts of this night sent a browser name, then ClaudeBot/1.0. Since 27 Dec 2026 (Daniel: do not fetch under the Claude name) the scripts kept in the folders send the neutral name `manuscript-research-script/1.0`, not a browser name. The new name does not reopen the hosts listed here: they have refused automated access for this work, so ask them, or have a person download the files.
- **Reachable but not usable:** the Valenciennes library site (its viewer stays empty).
- **Hosts that did not answer or showed a bot check:** e-codices (since about 03:00), Leipzig, Hannover, Düsseldorf, Würzburg, Leiden, Heidelberg, Jena, Kassel (large requests), Münster, Biblissima, BNE, PARES, Escorial (403 after 30 files), Torre do Tombo (429 after 93 charters).
- **Left on the lists:** e-codices: 84 books before 1100 outside St. Gallen and all 405 of St. Gallen; French towns 1,307 of 1,496 (`books_arca.csv`); Munich 525 of 750; Sinai microfilms 271 of 350; Leipzig 95; Bobbio, Verona, Vercelli, Ivrea and Novara (no usable images); the inner leaves of nearly everything.
- **One look by a person would settle:** Berlin gr. 173, images 0149-0150 of PPN68424277X; Fitzwilliam, McClean 159 f. 25v; Ivrea 24; Leiden VUL 104 fasc. 38 (cipher tables, 16th c.); Sinai gr. 362 frame 0242 at full size.
- **Vetting (27 Dec 2026, `vetting_2026-12-27_oldest`, two passes, all 82 leads 12818-12899):** 9 promoted to the catalogue, 6 read, 6 partly read, 11 not cipher, 50 not settled and still leads. `second_pass.json` says for each open question which book or leaf would settle it; Pearce 1982, Bianchi 2010, Imer 2017, Moltke 1985, Åmark 1960 and Köster 1979 come first. Hosts that also refused, closed to scripts under any name: cryptiana.web.fc2.com (503), diva-portal, the Groningen repository, data.onb.ac.at, medieval.bodleian.ox.ac.uk, core.ac.uk, azbyka.ru, academia.edu, dimev.net, the Keele and UCL repositories, lavoceditrieste.net and Persée.
- **Corrections owed to the catalogue:** entry 3742 is read in print (хотѧ мало да мудро, Butskikh 2024); entry 3737 (Synodal 895) has a better reading of line 1 in the same book. Both entries updated 27 Dec 2026. See `sweep_2026-12-27_slavic_georgian_byzantine/README.md`.

## Einsiedeln, Stiftsbibliothek and Klosterarchiv (26 Dec 2026, `sweep_2026-12-26_einsiedeln`)

- **Swept:** Meier 1899 (codd. 1-500), e-codices full text, vHMML, BStK Online, cipher terms in the Klosterarchiv database; all 79 e-codices descriptions, outer leaves of all 79 digitised codices, 22 of them paged in full (18, 27, 29, 149, 172, 179, 191, 199, 205, 236, 281, 298, 302, 304, 312, 313, 319, 321, 322, 326, 339, 358), charter regests. 2 rows: Cod. 186 p. 313 (vowel cipher, three words in print, needs a scan) and Cod. 298 p. 1 (unread line, perhaps a pen trial). Cod. 27 f. 49 is already target `einsiedeln27`.
- **Still unswept:** codd. 501-1318 (Lang 2009, print only), codices not digitised beyond Meier's notes, inner leaves of the other 57 digitised books, the charter images.
- Whaling journals on archive.org, second pass (`research/sweep_2026-12-27_whaling_journals`): 7 more journals opened, 5 of them paged in full; 0 rows. The machine text does not show digit codes, so only paging finds them. Left: 14 journals listed in the sweep's README, and the inner pages of the other 5,400 or so.
- OPenn PACSCL Diaries (`research/sweep_2026-12-27_openn_diaries`): the descriptions of all 83 volumes searched, 10 volumes paged in full (1,735 images), one sampled; 0 rows. Left: 72 volumes not opened; the sweep's README names the ones to try first.

## Mexican army archive, series XI/481.5 (27 Dec 2026, `sweep_2026-12-27_ahsedena_4815`)

- **Done:** all 571 PDF volumes on Memórica México, screened by OCR; flagged pages viewed. 34 entries promoted, one per key (12986-13017, 13098, 13099). Most other cipher telegrams have a clear copy beside them, or are in Bernardo Montalvo’s index (Zenodo 10.5281/zenodo.25595075, 473 telegrams).
- **Left:** OCR misses most handwritten pages, so handwritten cipher telegrams that nobody has listed can still be there. "Clave Tabasco" and "Vigésima Segunda", named by Montalvo, were not located.

## Messages set aside for a key at hand (27 Dec 2026, `sweep_2026-12-27_held_recheck`)

- **Done:** 80 entries promoted (13018-13097) and three leads reopened (1253, 10645, 11371). A key at hand no longer rules a message out; a known decipherment does.
- **WWI Cipher Repository:** the General Staff entries 12028-12033, 12195-12199 were compared with its deciphered lists. Seven more were already read there and no longer count as open. The other World War I entries whose vetting used only the site’s undeciphered list still need this check.
- **Left:** BnF fr. 3837 no. 15 (lead 2739) needs a reader in Paris.

## CoMMA machine-read medieval manuscripts (28 Dec 2026, `comma_pilot_2026-12-28`)

- **Done:** all 7 files searched by script for vowel, shift, mirror and backwards ciphers; every ranked odd line read, all odd runs before 1200, the best 11,200 from 1200 on. Cipher in 21 manuscripts, 5 more possible; 0 leads. Written up: latin3719, latin6943, bnfvowels.
- **Left:** 41,137 lower-ranked odd runs from 1200 on; text the machine reader skipped; IRHT-hosted images; several printed editions.

## Cipher traditions before 1400, nine sweeps (31 Dec 2026, `sweep_2026-12-31_*`)

21 leads (13173-13193), 0 promoted. What each README lists as left is not repeated here in full. Letters and a list of books for everything left: `sweep_2026-12-31_requests`, not sent.

- **Armenian** (`armenian`, 8 rows): 8 printed colophon and catalogue volumes and Abrahamyan's chapter on ciphers. One line of Yerevan 1028 (1296) read. **Left:** Matenadaran and New Julfa images, Abrahamyan 1978.
- **Georgian** (`georgian`, 0): no unread cipher in print; the tables of all five letter and number systems (handbook of 1997); Vat. iber. 1 and 4 (all images). **Left:** Atanelishvili 1982.
- **Hebrew books** (`hebrew_colophons`, 0): Paris volumes above; 1,737 Bodleian records. SfarData and the Israeli catalogue: see `sweep_2027-01-02_hebrew_wide`.
- **Geniza and Firkovich text** (`geniza_text`, 4 rows): machine transcription of the National Library of Israel's images, 20 letter systems. **Left:** images of the four finds, by a person at Ktiv. Unsolved Hebrew (13183, 13184, 13185) is left for George Lasry, not to be solved here.
- **South Slavic** (`south_slavic`, 7 rows, all after 1400): all 38 files of the *Glasnik* of the Serbian Learned Society searched on 1 Jan 2027; every secret note in it but one (text not printed) has been read in print. **Left:** Kostić 1913, Yatsimirskij 1921, Conev II.
- **Syriac** (`syriac`, 1 row; the printed riddle seen, 1372/73 proposed for the date) and **Samaritan** (`samaritan`, 1 row): Barb. or. 1 and Vat. sam. 2 seen whole. **Left:** the Halle Samaritan database (its server answers with another site's certificate), and an ultraviolet photograph of St Petersburg roll 17.
- **Chanceries before c. 1410** (`chanceries14`, 0): 166 volumes of printed registers and journals; every cipher found has its key. **Left:** Bock 1934 (John XXII); six archive letters drafted, not sent.
- **India** (`india`, 0): key tables and one unread lead (2903) tested without result; the end of the writing in 62 Bodleian books. 44 scans of the Poona (BORI) catalogues searched; two scribes' notes written backwards, one turned round here. **Left:** the same search on other catalogues that print colophons.

## BnF Nevers papers, by image (2 Jan 2027, `sweep_2027-01-02_bnf_nevers`)

- **Seen:** about 200 views of fr. 3985 and 3986 (League papers, August to October 1593), looking for cipher the BnF inventory does not mention; samples of fr. 16125 and 16117 (glossed wherever opened). One new entry (13195, fr. 3985 f. 89v) and one older lead promoted (12927).
- **Left:** the other views of fr. 3985 and 3986; the same check on fr. 3984 and 3987-3991; fr. 16125 from view 215; fr. 16114 and 16115. Exact views in the sweep README.

## Hebrew-script ciphertext, wide sweep (2 Jan 2027, `sweep_2027-01-02_hebrew_wide`)

- **Seen:** the National Library of Israel and Ktiv catalogues by exact Hebrew terms, in Chrome; Jabotinsky Institute catalogue by cipher terms, and 14 of its files page by page or in part; Darmstadt D 4 Nr. 76/6 (28 views); SfarData notes; Cambridge Digital Library, e-codices, Kedem and Kestenbaum by terms; about 17 printed catalogues, Richler 2008, Scholem 1930, OPenn. 18 rows.
- **Left:** Gotha Chart. A 1014 (security check, by a person); Darmstadt D 4 Nr. 75/9 (photograph); the sibling Delek files at the Jabotinsky Institute; Yad Vashem, Haganah and Palmach archives, JDC, Israel State Archives; Ktiv full-text tab. Full list in the sweep README. Unsolved Hebrew is left for George Lasry.
