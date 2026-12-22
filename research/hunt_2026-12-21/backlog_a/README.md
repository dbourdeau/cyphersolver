# Lane backlog_a, 21 December 2026

Source: the 403 leads in `research/leads.json` with no vetting verdict, sorted by id. This lane took the first 202
(ids 591 to 2469); the other agent has the rest.

| Outcome | Count |
|---|---|
| Ready, scan seen | 0 |
| Ready, not online | 15 |
| Held | 186 |
| Closed | 1 |

## Second pass
The coordinator moved 1408, 1610, 2090, 2113 and 2154 from ready to held, then asked for the 170 held leads not yet rechecked
to be tried again. With those five, 175 leads:

| Result | Count |
|---|---|
| Archive record or named edition reopened, still held | 69 |
| Closed | 1 |
| Tried, but the record was not reached | 75 |
| Skipped (login, CAPTCHA, user decision, or an archive already known to refuse) | 30 |

No lead moved to ready. `second_pass` in `held.json` says which group each lead is in, and `earlier_reason` keeps the old blocker.

- 1776 closed (`closed.json`): the archive marks the document "missing.".
- 1146: the Kendall letter of 1600 (SP 77/6/229) is read in print, CSP Domestic 1598-1601 p. 491 no. 122. Lead 875 is the same item.
- 1576: ten of the fifteen letters have a decipherment in the volume; narrow it to five.
- 2147: the 1858 dispatches are quoted in clear in a county history; probably read.
- 1977 (one file, Nr. 2225) and 1966 (Dupleix, 30 May 1752) are nearest to ready.
- 1610 and 2113: the archive records do say "cipher", but shorthand is not ruled out, so they were not restored.

## Rule used
"Nobody has seen the page" does not block an item that is not online, if the archive's own words say it is in cipher and
the item is precise. These blockers were kept: hedged wording ("possibly", "cipher or shorthand"), a bare "Chiffren" that may
be a key, a whole series or bundle, a content summary that points to a decipherment, a likely edition still unopened, and
office files titled "cipher telegrams". All 202 blocker notes were read. About 30 leads were checked again in the first pass; the second pass is above.

## Ready
1196, 1215, 1217, 1241, 1242, 1257, 1262, 1573, 1941, 1990, 2089, 2172, 2173, 2398, 2454.

Four were narrowed, so title and shelfmark differ from the lead and must replace it on promotion:
- 1242: COD. 4417 pp. 33-37 only (COD. 1750 dropped).
- 1257: Wich's letter at Rawl. A. 286 fol. 60 only (the Whitworth copies are in print).
- 1262: Forrester's letter GD112/39/132/1 only.
- 2454: the two Fischer letters of February 1815 only.

New evidence that moved a lead:
- 2454: Dubler's 1940 article, the blocker, was read as OCR text on e-periodica. It does not mention the letters.
- 1990: the Lambeth record, which had hung before, opened and gives the full wording.
- 1242: the record dates the letters 1740-1742; the deciphered COD. 4419 is another envoy's, dated 1713.
- 2173: the full description adds a 1934 note calling the script undeciphered and not oriental.

## Weakest of the ready records
- 2173: may be an unknown script; undated, so its year is a filing value.
- 1217: the key of Forster's 1644 letter (`targets/forster`) may read it.
- 2089: private papers of small weight.

## Decisions for the coordinator
- 1355, 1360, 1364, 1367, 1368, 1371 (National Archives of India): the withdrawn blocks in `vetting_held` say 1355 is read and the
  other five hold no cipher. The route used went round a bot check, so they stay held until Daniel decides.
- 1872, 1874, 1875 (RGIA): sets of cipher telegrams seized in 1917. The titles suggest original forms, but decrypts may be filed.
- 1904: the scans are probably on eleveltar.hu, which answers only from Hungary (issue #1100).

## Routes
- By script: Calames, Burgerbibliothek Bern, Handschriftenportal API (`/api/tei/<HSP id>`), Yale finding-aid PDF, MSU, Wayback, e-periodica
  (`/download/<pid>/ocr-fulltext`).
- Scripts refused, page opened normally in the browser pane: BnF Archives et manuscrits, PARES. FranceArchives, Bodleian and
  Archivportal-D ran their own automatic check and then opened.
- Browser pane only: Manuscriptorium, NRS, Lambeth, Cambridge ArchiveSearch.
- Blocked: Morgan and ArchiveGrid (security check, left alone), Archives Portal Europe and Archives Hub (403), Hungaricana (403 to scripts, opens in the browser pane), the BNP catalogue (503),
  szukajwarchiwach search (down), SNAC (no answer).

## Limits
No page image was opened. DECODE, Tomokiyo and Lasry were searched only in the copies stored in the repository, by shelfmark or name;
the stored Tomokiyo copy is the unsolved page, not the whole site. Most records had one web search each.
`check.py backlog_a` reports only duplicates against each lead's own row.
