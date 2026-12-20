import json
D="2026-12-19"; BY="dbourdeau with Claude (wave 5 vetting)"
HT="HathiTrust full view in Chrome (babel.hathitrust.org, public domain in the US), OCR layer read through the page's own /cgi/imgsrv/ocr endpoint"
def pa(dec,tom,las,ed,lit,who="",place=""):
    return {"decode":"DECODE Teleki key records R647-R651 and R665-R673 (NAH P 1238) are keys of other years; nothing for "+who+" ("+place+"); earlier lead checks of 4 and 6 Nov 2026, not re-searched today.",
    "tomokiyo":"cryptiana pages (unsolved, GL, crypto lists) have nothing on "+who+" or this "+place+" letter (checked 6 Nov 2026, not re-run today).",
    "lasry":"No Lasry paper or GL.htm row on "+who+" or the "+place+" letter (checked 6 Nov 2026, not re-run today).",
    "edition":ed,"literature":lit}
TEL_DEC="DECODE Teleki key records R647-R651 and R665-R673 (NAH P 1238) are key records of other years; no DECODE record for this letter (earlier lead checks of 4 Nov and 6 Nov 2026; not re-searched on DECODE today)."
TEL_TOM="cryptiana pages (unsolved, GL, crypto lists) carry no Teleki or Hungarian item (checked 6 Nov 2026, not re-run today)."
TEL_LAS="No Lasry paper or GL.htm row on Transylvanian ciphers of Teleki's circle (checked 6 Nov 2026, not re-run today)."
V={}
V["2222"]={"date":D,"by":BY,
 "seen":{"kind":"transcription","where":"Teleki Mihaly levelezese I (Gergely 1905), no. 191, pp. 220-221, HathiTrust full view cub.u183039593226 seq. 254-255 (OCR layer read for the whole letter)",
  "extent":"the whole printed letter, pp. 220-221 (about 45 lines of clear Hungarian)",
  "cipher":"Only four bare groups, '020, 550207, 4y04, 9100', printed on p. 221 inside Kata's clear sentence saying these are the ones she could not read in Teleki's script; footnote 1 reads 'Megfejtetlen titkos irasjelek' (undeciphered secret signs). Her own enciphered words (Lang says one or two) are not marked in the print."},
 "prior_art":pa(TEL_DEC,TEL_TOM,TEL_LAS,
  "Edition opened at the item: HathiTrust full view of Teleki I, pp. 220-221; the editor leaves the four groups undeciphered (footnote 1) and prints no key.",
  "Lang 2015 (thesis, real-d.mtak.hu/922) repertory p. 272 C.Bor.01 'megfejtetlen, reszleges'; p. 95 and p. 145 n. 68 quote the groups (read on 6 Nov 2026). No decipherment found.",who='Kata Bornemissza',place='6 Jul 1658'),
 "key_check":"No key tried. The four groups are in Teleki's own 1658 script, which Kata did not hold; the Teleki key records on DECODE are of other years.",
 "key_held":"DECODE Teleki key records R647-R651 and R665-R673 (NAH P 1238), years not matched to 1658; not tested.",
 "duplicates":"catalogue 2218 (Teleki's 13 number-cipher letters of Jan-Mar 1678) and targets/teleki1678 are other documents; no other entry for Kata Bornemissza in catalogue.json or research/leads.json.",
 "searches":[
  {"query":"HathiTrust catalog 'Teleki Mihaly levelezese' (record 001966355)","result":"found the edition in full view, volumes 1-8 digitised at Colorado Boulder, Michigan and Indiana, so the printed pages can be read in Chrome"},
  {"query":"HathiTrust cub.u183039593226 full-text search 'Bornemisza Kata' and OCR of seq. 254-255","result":"157 hits in vol. 1; letter 191 opens at the foot of p. 220 and the four groups and footnote 1 are on p. 221"},
  {"query":"OCR text of p. 221 for 'Megfejtetlen'","result":"footnote 1 'Megfejtetlen titkos irasjelek' after the four groups, so the edition itself says they are undeciphered"},
  {"query":"known.py / catalogue.json / leads.json on 'Bornemis'","result":"only this lead; no catalogue entry or target"}],
 "note":"Very short: four quoted groups and perhaps one or two words, no running ciphertext. The coordinator may prefer to fold it into a Teleki cluster.",
 "verdict":"open"}
V["2220"]={"date":D,"by":BY,
 "seen":{"kind":"transcription","where":"Teleki Mihaly levelezese II (Gergely 1906), no. 417, pp. 614-615, HathiTrust full view cub.u183039593713 seq. 640-641 (OCR layer read)",
  "extent":"the whole letter (it starts at the foot of p. 614 and ends on p. 615, not three pages), about 60 lines of clear Hungarian",
  "cipher":"Two bare groups on p. 615, '02gba4bc gng4g6fn1' (17 characters, mixed letters and figures), inserted in a clear sentence about the princess; the footnote reads 'Megfejtetlen titkos iras' (undeciphered secret writing). The name 'Zuza' on p. 614 has footnote 'Igy e helyett: Souches', a clear pseudonym."},
 "prior_art":pa(TEL_DEC,TEL_TOM,TEL_LAS,
  "Edition opened at the item: HathiTrust full view of Teleki II, pp. 614-615; the groups carry the editor's note 'Megfejtetlen titkos iras' and no key is given.",
  "Lang 2015 repertory p. 278 C.Tel.81 'megfejtetlen' (read 4 Nov 2026); no decipherment found anywhere.",who='Kaszoni',place='24 Sep 1663'),
 "key_check":"No key tried: two groups cannot test a key. The groups are mixed letter-figure strings, unlike the pure number groups of the 1678 letters (catalogue 2218), so another clavis of 1663 is likely.",
 "key_held":"DECODE Teleki key records R647-R651 and R665-R673 (NAH P 1238), years not matched to 1663; not tested.",
 "duplicates":"catalogue 2218 (Teleki 1678 letters) is another document; no other entry for Kaszoni in catalogue.json or research/leads.json (searched 19 Dec 2026).",
 "searches":[
  {"query":"HathiTrust catalog record 001966355, vol. 2 full view cub.u183039593713, OCR of seq. 640-644","result":"pp. 614-618 read; letter 417 spans p. 614 (foot) and p. 615 only, and the next letter begins on p. 616"},
  {"query":"digit and 'megfejt' scan of pp. 614-618 of Teleki II","result":"one cipher passage only, '02gba4bc gng4g6fn1' on p. 615 with footnote 'Megfejtetlen titkos iras'"},
  {"query":"known.py / catalogue.json / leads.json on 'Kaszoni'","result":"only this lead"}],
 "note":"Two groups only, so the lead's '3 printed pages, partly cipher' overstates it; too short to stand alone and best folded into a Teleki cluster.",
 "verdict":"open"}
V["2221"]={"date":D,"by":BY,
 "seen":{"kind":"transcription","where":"Teleki Mihaly levelezese IV (Gergely 1908), no. 309, pp. 422-424 and the following pp. 425-426, HathiTrust full view cub.u183039593470 seq. 460-464 (OCR layer read for the letter and a digit scan of all five pages)",
  "extent":"the whole of letter 309 (Cseke, 2 Feb 1669, Kende Gabor to Teleki), pp. 422-424, plus the editor's attached reply draft on pp. 424-426",
  "cipher":"None in the letter: it prints entirely as clear Hungarian (the surname Zuza = Souches appears as a pseudonym only). The only figures on these pages are an endorsement on p. 426 under the reply draft, '1669 17. Februarii 27. 4. 72. 31. 5., 17. 85. 12. 98. 27.' with footnote 1 'Megfejtetlen titkos iras', which belongs to the 17 Feb 1669 document, not to Kende's letter."},
 "prior_art":pa(TEL_DEC,TEL_TOM,TEL_LAS,
  "Edition opened at the item: HathiTrust full view of Teleki IV, pp. 422-426; letter 309 is printed in clear with no cipher passage; the 11-number endorsement on p. 426 is flagged undeciphered by the editor.",
  "Lang 2015 repertory p. 281 C.Ken.01 'megfejtetlen' (read 4 Nov 2026) calls it partly in cipher; the print does not show where, and the original manuscript was not checked.",who='Gabor Kende',place='2 Feb 1669'),
 "key_check":"No key tried; there is no ciphertext in the letter as printed.",
 "duplicates":"catalogue 2218 (Teleki 1678 letters) is another document; no other entry for Kende Gabor in catalogue.json or research/leads.json (searched 19 Dec 2026).",
 "searches":[
  {"query":"HathiTrust cub.u183039593470 seq. 459-466 OCR and digit scan","result":"letter 309 occupies pp. 422-424 and is clear Hungarian throughout; p. 425-426 are the reply draft and the next letter 310 begins on p. 426"},
  {"query":"OCR of p. 426 for 'Megfejtetlen' and digit groups","result":"a single endorsement of 11 numbers with footnote 'Megfejtetlen titkos iras' under the 17 Feb draft; not part of the 2 Feb letter"},
  {"query":"known.py / catalogue.json / leads.json on 'Kende G'","result":"only this lead; no catalogue entry or target"}],
 "verdict":"not_cipher",
 "closed":"The edition prints letter 309 (pp. 422-424) wholly in clear Hungarian; Lang's 'partly cipher' is not visible in the print, and the only undeciphered figures on the pages (p. 426) belong to a different document. If the manuscript at the Teleki archive carries cipher that the editor resolved silently, that is not shown here."}
V["2219"]={"date":D,"by":BY,
 "seen":{"kind":"transcription","where":"Teleki Mihaly levelezese VIII (Gergely 1926), no. 266 p. 290 and no. 283 p. 307, HathiTrust full view cub.u183039593608 seq. 344-346 and 360-361 (OCR layer read)",
  "extent":"letter 266 pp. 290-292 and letter 283 pp. 306-307, read for cipher passages",
  "cipher":"Teleki's letter (p. 290) has three bare numbers '73. 124. 139.' in a clear sentence on his enemies; Rhedey's reply (p. 307) has four numbers in brackets '[140 131 124 123]' with footnote 1 'Meg nem fejtett chiffre-ek, megfejtetlen nevek titkos irassal' (undeciphered ciphers, undeciphered names in secret writing). Both letters are otherwise clear Hungarian; 124 occurs in both."},
 "prior_art":pa(TEL_DEC,TEL_TOM,TEL_LAS,
  "Edition opened at the items: HathiTrust full view of Teleki VIII, pp. 290 and 307; the numbers are undeciphered in the print, and no key is printed there.",
  "Lang 2015 repertory p. 292 C.Tel.30, C.Rhed.01 marks them undeciphered (read 4 Nov 2026); Thokoly's replies of 14 and 20 Oct 1678 (C.Thok.06-07) are printed with the cipher resolved and are the nearest source for the same numbers.",who='Rhedey and Teleki',place='10-23 Oct 1678'),
 "key_check":"No key tried. The numbers 73, 124, 139, 140, 131, 123 are of the three-figure kind of the Jan-Mar 1678 group (catalogue 2218); whether the Hegedus key (Lang C.Tel.15) covers them was not tested: seven numbers cannot confirm a key.",
 "key_held":"Hegedus key (Lang C.Tel.15) and DECODE Teleki key records R647-R651, R665-R673 (NAH P 1238), not tested here.",
 "duplicates":"catalogue 2218 / targets/teleki1678 (13 Teleki letters of Jan-Mar 1678) are different documents, though the same system; no other entry for Rhedey in catalogue.json or research/leads.json.",
 "searches":[
  {"query":"HathiTrust cub.u183039593608 seq. 343-347 and 360-362 OCR scan","result":"letter 266 is pp. 290-292 and letter 283 pp. 306-307; figures only at p. 290 and p. 307, with the editor's undeciphered note"},
  {"query":"OCR of p. 307 footnote","result":"footnote 1 states the chiffres and names are undeciphered"},
  {"query":"known.py / catalogue.json on 'Rhedey' and 'Teleki'","result":"catalogue 2218 (Jan-Mar 1678 letters, not this pair) only"}],
 "note":"Two letters, seven numbers in all (Rhedey's are in brackets as names); the lead's 'partly resolved' for Rhedey is not visible in the print. Better folded into 2218's key work than promoted alone.",
 "verdict":"open"}
V["3644"]={"date":D,"by":BY,
 "seen":{"kind":"scan","where":"USC image 2204 (digital.tcl.sc.edu/iiif/2/amerrevsc:2204/full/1800,/0/default.jpg) opened in Chrome 19 Dec 2026: page 2 of Laurens to Bourdieu, 10 Aug 1782",
  "extent":"page 2 (the numbered passage), legible at about 1,000 px on screen",
  "cipher":"Clear English with bare numbers in the lines about 'my affair' (21, 55, 57, 68, 36, 23, 56 or 19, 67, 20 legible); no decipherment on the leaf. Pages 1 and 3 not re-opened today."},
 "prior_art":pa("Not on DECODE (keyword 'Bourdieu': 0 records, 20 Nov 2026; not re-run today).",
  "cryptiana code/frankli2.htm cites the edition pp. 526-528 only for the Laurens-Bourdieu number code; nothing on this letter (20 Nov 2026).",
  "Not searched today; the lead's note says Lasry, HistoCrypt and Cryptologia were not searched.",
  "Papers of Henry Laurens vol. 15 (Dec 1778-Aug 1782), Google Books id x2CevkQ720gC, preview opened in Chrome: search for 'Mr Bourdieu' Nantes August 1782 gives snippets at pp. 545 (a letter of 3 Aug docketed to Bourdieu) and 552 (7 Aug to Franklin, source note 'Nantes Aug. 7th 1782'), none for the 10 Aug letter; only 161 pages are in preview, so absence is not proved. HMC Fifth Report p. 256 lists Shelburne vol. 35 no. 55 'written partly in Cypher'.",
  "Edition's own note (per earlier snippet reading on 20 Nov 2026): the numbers are not fixed to persons and the key is not known."),
 "key_check":"No key tried; the contributor's partial referents (68 Bourdieu, 36 American independence, 54 Shelburne, 23 French interest) rest on parallels in the postscript to Franklin and are not a key.",
 "key_in_volume":"The Franklin Papers vol. 37 pp. 708-710 print the 7 Aug letter with clear names alongside the numbers (parallel text, not a key).",
 "duplicates":"lead 1435 is a different Laurens letter of 1778; catalogue.json has no other entry for the Laurens-Bourdieu letters of 1782 (searched 19 Dec 2026).",
 "searches":[
  {"query":"USC IIIF image 2204 in Chrome","result":"leaf loads and is legible; page 2 shows the numbers inside clear English"},
  {"query":"Google Books x2CevkQ720gC search inside: 'Mr Bourdieu' Nantes August 1782","result":"six hits including p. 545 and p. 552, none a 10 Aug letter to Bourdieu in the preview pages"},
  {"query":"Google Books x2CevkQ720gC search inside 'Bourdieu' '10th'","result":"no results panel, so no snippet for the 10 Aug letter in the preview pages"},
  {"query":"HathiTrust catalog 'Papers of Henry Laurens'","result":"the edition is not listed at all (only Galloway and Ramsay items); no full-text route there"}],
 "note":"Edition not opened at the item: the preview is partial, so whether vol. 15 prints or abstracts this letter is still unanswered.",
 "verdict":"open"}
V["1441"]={"unvetted":"Harvard, 19 Dec 2026: the manifest (nrs.harvard.edu/urn-3:HUL.ARCH:10870313:MANIFEST, 64 canvases, 2,030 x 2,415 px, images at mps.lib.harvard.edu/assets/images/drs:<id>/full/<w>,/0/default.jpg) opens in Chrome and is legible. I looked at 7 of 64 views (Aug 1796, Aug-Sep 1796, 14 Nov 1797, 31 May 1798, Nov 1798, 7 Feb 1799, Mar 1799): the woman is not in a cipher script there but written as a short nickname-like word that reads like 'Regea' or 'Regia' ('a letter from my Regea', 'found my Regea in bed') and as 'Miss S--' with a dash, plus initials; so it looks like a pseudonym or abbreviation, not a cipher, but my reading of the hand is uncertain and 57 views were not seen. Needs the remaining views looked at before a verdict (not_cipher is the likely one).",
 "date":D,"by":BY}
V["11323"]={"unvetted":"HathiTrust 19 Dec 2026 (Chrome; Cloudflare wait cleared by itself): full-text search for 'Simone Griffo Anziani Pisa' gives 0 results, 'Griffo Anziani Pisa 1495' gives only a Muratori volume, and 'Carlo VIII Anziani ambasciatori Roma 1495' only Lorenzo de' Medici, Lettere vol. 7 (search only); the Bollettino storico pisano records (002707570, v.28 onward and a 1932 volume) do not list a 1940 volume in full view, so the 1940 article could not be opened or shown to print the 1495 envoys' letters. Not established whether it prints them or deciphers anything; the fol. 80 and fol. 249 rows of vetting_2026-12-18_wave3/rows_C.json stay unvetted (rows_I.json is empty). Needs the 1940 volume (anno IX) of the Bollettino at a library or its exact title.","date":D,"by":BY}
json.dump(V,open('vetting_I.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
json.dump([],open('rows_I.json','w'))
