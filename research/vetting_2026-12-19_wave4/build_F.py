import json
BY="dbourdeau with Claude (wave 4 vetting)"; D="2026-12-19"
def blk(seen_where,extent,cipher,pa,keycheck,dups,searches,verdict,closed=None,kiv=None,kh=None,lu=None,kind="scan"):
    b={"date":D,"by":BY,"seen":{"kind":kind,"where":seen_where,"extent":extent,"cipher":cipher},
       "prior_art":pa,"key_check":keycheck,"duplicates":dups,"searches":[{"query":q,"result":r} for q,r in searches],"verdict":verdict}
    if closed: b["closed"]=closed
    if kiv: b["key_in_volume"]=kiv
    if kh: b["key_held"]=kh
    if lu: b["lead_updates"]=lu
    return b
V={}
KNOWN="research/archive_sweep_2026-10/known.py"
V["7274"]=blk("Nationaal Archief 3.01.18 inv. 270, scans 0048-0049, IIIF full image 1800 px wide, fetched 19 Dec 2026 (zvt clevels API, service.archief.nl/iip)",
 "Double-page spreads 0048 (right page) and 0049 (left page): Dutch letter from Wittstock, 17/27 and 19/29 June 1676, signed by Van der Tocht; cipher passages inside clear Dutch lines.",
 "Runs of dotted three-digit numbers (e.g. 317.37.77.67, 424.206.302.390) mixed with letters, and initials R.J., B.B., F., Q. in clear. No interlinear or marginal decipherment on either page; the clear letter has no key table attached on these scans.",
 {"decode":"decode_search.py on Tocht and Wittstock: 0 records; no DECODE record for 3.01.18 inv. 270.","tomokiyo":"Cryptiana Dutch pages mention Fagel codebooks in general; nothing for Van der Tocht 1676.","lasry":"Not in GL.htm key list; no Lasry paper on Van der Tocht found.","edition":"No printed edition of these two scans located by web search on 19 Dec 2026.","literature":"Web search for Van der Tocht and Fagel cipher turned up only general HistoCrypt papers on Dutch ciphers, none on this letter."},
 "A table of about 30 to 130 codes from the glossed sibling letters (scans 0087, 0108, 0158) exists in this repository and was not tested by me.",
 "Not a duplicate: catalogue 4424 and targets/tocht1676 cover the August letter (scan 0107-0108) of the same volume and key; scans 0048-0049 are in no catalogue entry, lead or target (known.py on inv. 270 and Tocht, 19 Dec 2026).",
 [("known.py shelfmark 'inv. 270' with correspondent Tocht","Only catalogue 4424 and targets/tocht1676 (scan 0108 of the same volume) turned up; no entry for scans 0048-0049."),
  ("decode_search.py Tocht and Wittstock","Zero DECODE records under either name, so no DECODE citation for this letter."),
  ("web search Jacob van der Tocht Wittstock 1676 Fagel cijfer ontcijferd","No source on a decipherment of this letter; only unrelated HistoCrypt papers on Dutch seventeenth-century ciphers.")],
 "open",kh="targets/tocht1676/vandergalien/key.json (130 values from the glossed sibling letter, scan 0087) and the 30-code table of the contributor; neither is applied to scans 0048-0049 here.")
V["7276"]=blk("Nationaal Archief 1.02.20 inv. 690, scans 0110-0111, IIIF image fetched 19 Dec 2026",
 "Loose sheet inserted in the register: Bleiswijk to the Dutch legation at Constantinople, The Hague 8 March 1774, received at Pera 8 April, on both scans.",
 "About 200 groups of one to three digits with superscript marks (+ ring, tilde, angle); every line of figures has the plaintext Dutch written above it in a contemporary hand ('de bewuste offerte welke de Porte voornemens zoude zijn aan Engeland ...').",
 {"decode":"decode_search.py on Bleiswijk and Weiler: only R1036 (another archive, 3.01.25 inv. 610) and no record for 1.02.20 inv. 690.","tomokiyo":"No Cryptiana page on the Dutch legation at Constantinople found.","lasry":"Van der Tocht 1676 not in GL.htm key list.","edition":"The decipherment is on the leaf itself; no edition needed.","literature":"No literature search beyond the leaf: the contemporary gloss settles the verdict."},
 "The leaf carries its own decipherment; the 1775 De Weiler code book (inv. 686) was tested by the finder and does not fit.",
 "Candidate in research/dudout_leads_2026-12-09_tamis only; no catalogue entry or target for inv. 690 (known.py, 19 Dec 2026).",
 [("known.py shelfmark 'inv. 690' with correspondent Bleiswijk","Only the lead row itself, the TAMIS candidate file and targets/deswart1782 (another archive); no catalogue entry for inv. 690."),
  ("decode_search.py Weiler and Bleiswijk","One DECODE record, R1036, from 3.01.25 inv. 610; nothing for the legation volume."),
  ("opened scans 0110 and 0111 at 1800 px","Plaintext Dutch written above every line of cipher groups on both scans, so a decipherment of the time is filed with the letter.")],
 "read",closed="Both scans show the plaintext Dutch written in the clerk's hand above each line of groups (seen on 0110 and 0111, 19 Dec 2026), so the letter was deciphered at the time; a modern reading would only re-derive the code, which is the lead's own purpose (a glossed sample for the Dedel 1764 book).")
V["7049"]=blk("Nationaal Archief 2.01.08 inv. 260, scan 0041 right-hand page, IIIF image 1800 px wide, fetched 19 Dec 2026",
 "One page of a Berlin despatch by Bourdeaux whose cover carries the Dutch receipt note of 28 July 1806; narrowed to this page, not the whole 78 pages.",
 "Eleven lines of dotted three-digit numbers with small marks above each group (tilde, ring, grave-like stroke, cross); no words between them and nothing written above the lines. The left page of the same scan is the end of dispatch 57, which has a French clear copy on 0038R-0039R; this right page is the next, separate despatch.",
 {"decode":"decode_search.py on Bourdeaux: three records, all inv. 257 of 1801; none for inv. 260.","tomokiyo":"No Cryptiana page on Bourdeaux at Berlin in 1806-07 found.","lasry":"Bleiswijk and De Weiler 1774 not in GL.htm key list.","edition":"The ministry inventory 2.01.08 lists the volume only as 'Missiven van de chargé d'affaires Bourdeaux'; no printed edition of the cipher pages located.","literature":"Web search for the 1806 Berlin despatches found only the inventory and an unrelated Tartu paper on the Six van Oterleek code book."},
 "Berlin table of 1796-1800 (targets/bourdeaux1799) does not read these pages; applied key of dispatches 57 and 94 in targets/bourdeaux1806 not tested on this page by me.",
 "targets/bourdeaux1806 reads only dispatches 57 and 94 (0037R-0042L, 0540R-0543R); 0041R belongs to neither. Catalogue 228 is a different volume (inv. 257, 1801).",
 [("known.py shelfmark 'inv. 260' with correspondent Bourdeaux","Only the lead row, targets/bourdeaux1799 and targets/bourdeaux1806 (dispatches 57 and 94); nothing on the page at 0041R."),
  ("decode_search.py Bourdeaux","Three DECODE records, all of 1801 in inv. 257; none for the 1806-07 volume."),
  ("web search Bourdeaux chargé d'affaires Berlin 1806 cipher dispatches decipherment","Nothing on these despatches; only the 2.01.08 inventory PDF and a Tartu paper on another Dutch code book.")],
 "open",kh="targets/bourdeaux1806/applied_key.tsv (from dispatches 57 and 94) and targets/bourdeaux1799 Berlin table; the page was not tested with either.",
 lu={"title":"Bourdeaux at Berlin, despatch after no. 57 (cover note 28 July 1806): bare dotted three-digit code (narrowed to NL-HaNA 2.01.08 inv. 260 scan 0041R; dispatches 57 and 94 are targets/bourdeaux1806)","shelfmark":"Nationaal Archief, 2.01.08 inv. 260, scan 0041 (right page)","folio_note":"Narrowed to the bare despatch beginning on scan 0041R; the other pages of the 78 are not individually vetted."})
V["7050"]=blk("Nationaal Archief 2.01.08 inv. 313, scan 0450 (right page), IIIF image 1800 px wide, fetched 19 Dec 2026; scan 0479 also viewed",
 "Despatch no. 26, Wilhelmsberg near Norrkoping, 29 March 1800, with a note 'secreet in cyffer'; narrowed to this despatch. Scan 0479 is clear Dutch text of another despatch.",
 "Nine lines of dotted two- and three-digit groups with a bar or ring over many of them, ending above the signature W. Buys; no gloss between the lines and no clear copy beside it on the scan.",
 {"decode":"decode_search.py on Buys: two records from the Fagel family archive of 1713 and 1724, none for 2.01.08.","tomokiyo":"No Cryptiana page on Buys at Stockholm in 1800 found.","lasry":"Bourdeaux Berlin 1806 not in GL.htm key list.","edition":"No printed edition of the despatch located; the inventory 2.01.08 lists the volume without text.","literature":"Web search found a Tartu paper on a different Dutch code book and the 1.02.07 inventory only."},
 "Measured table TABLE-BUYS-v5 of targets/buys1800 (574 values, passed on dispatch no. 46); not applied to no. 26 by me.",
 "targets/buys1800 covers the same volume: its 16 dispatches are read from clear copies and its NOTES name No. 26 as the open cipher text with no clear copy; narrowed here to No. 26.",
 [("known.py shelfmark 'inv. 313' with correspondent Buys","targets/buys1800 and the lead row, plus toulon1803 (inv. 317-318); the target names No. 26 as unread."),
  ("decode_search.py Buys","Two DECODE records of 1713 and 1724 in the Fagel family archive, unrelated to the 1800 despatches."),
  ("web search Willem Buys Stockholm 1800 Batavian cipher despatch","No source on the 1800 cipher despatches or their reading; only inventories and a paper on another envoy.")],
 "open",kh="targets/buys1800/key/TABLE-BUYS-v5-mesure.tsv (574 values), a table that does not read No. 26 yet.",
 lu={"title":"W. Buys (Stockholm) to the Agent of Foreign Affairs, no. 26 of 29 March 1800: bare dotted-number cipher, no clear copy (narrowed from 71 pages; the other dispatches are in targets/buys1800)","shelfmark":"Nationaal Archief, 2.01.08 inv. 313, scan 0450 (right page)","folio_note":"Narrowed to despatch no. 26 on scan 0450R; the dispatches with clear copies are read in targets/buys1800."})
GAL="Gallica openapi.bnf.fr IIIF image at 1500 px, fetched 19 Dec 2026, "
V["7046"]=blk(GAL+"BnF Francais 15956 (ark btv1b9061293m), views 415 and 432",
 "View 415 (f. 410, 23 Sept 1615) and view 432 (f. 427, Du Maurier to Puysieulx).",
 "Letter-like signs and numbers amid French text; on view 432 the plaintext is written above the lines of signs in a contemporary hand ('marquis', 'les Estats', 'prince Maurice' written over the signs).",
 {"decode":"decode_search.py Aubery and Maurier: 0 records.","tomokiyo":"Cryptiana louisxiii has Du Maurier 1616 (Clairambault 369) only.","lasry":"Buys Stockholm 1800 not in GL.htm key list.","edition":"The gloss on the leaf is the decipherment of the time.","literature":"targets/dumaurier1615 already works the volume."},
 "The key of system A is partly rebuilt in targets/dumaurier1615 from the interlinear glosses.",
 "Same item as targets/dumaurier1615 (lead 7046 is its source).",
 [("known.py shelfmark 'Francais 15956' with correspondent Maurier","targets/dumaurier1615 names this volume and lead 7046 as its source."),
  ("decode_search.py Aubery and Maurier","Zero DECODE records for the ambassador."),
  ("opened view 432 (f. 427) at 1500 px","Interlinear plaintext written above the signs; the cipher was read at the time.")],
 "read",closed="Interlinear decipherment of the time on the leaf (view 432, f. 427, 19 Dec 2026); the volume is already the target targets/dumaurier1615, which rebuilds the key from the pairs. Nothing bare was seen in the lead's ranges.")
V["7047"]=blk(GAL+"BnF Francais 15954 (ark btv1b90612214), views 64 (1609) and 648 (1623)",
 "View 64 (Russy to Henri IV, 1609) and view 648 (Du Maurier to Puysieulx, 3 April 1623).",
 "Both pages carry signs and numbers in the lines with the plaintext written between the lines in a contemporary hand ('Roy', 'l'Empereur', 'Mons. le Prince', 'les Imperialistes' above the signs).",
 {"decode":"decode_search.py Russy and Maurier: 0 records.","tomokiyo":"Cryptiana louisxiii: Du Maurier 1616 (Clairambault 369) only.","lasry":"Du Maurier 1615 not in GL.htm key list.","edition":"No edition needed: the glosses are on the leaf.","literature":"None needed for the verdict."},
 "Table rebuilt for the 1623 system lives in targets/dumaurier1615 as the frozen input of its test B.",
 "No catalogue entry or target covers fr. 15954 views 62-95 or 647-657 (known.py shelfmark 15954, 19 Dec 2026), but the 1623 table is cited by targets/dumaurier1615.",
 [("known.py shelfmark 'Francais 15954'","No catalogue entry; only the lead row and a mention in targets/dumaurier1615 of the 1623 table."),
  ("decode_search.py Russy","Zero DECODE records for Russy at The Hague."),
  ("opened views 64 and 648 at 1500 px","Plaintext written above the cipher on both: 1609 Russy and 1623 Du Maurier were deciphered at the time.")],
 "read",closed="Both seen pages (views 64 and 648, 19 Dec 2026) carry the contemporary interlinear plaintext; the lead's other ranges were not opened. A rebuilt key is a research task, not an unread cipher.")
V["7048"]=blk(GAL+"BnF Francais 15952 (ark btv1b90609143), views 396 and 60",
 "View 396 (f. 196, Buzanval-period letter with letters and numbers) and view 60.",
 "View 396 is a page of mixed signs and numbers with plaintext French written between the lines in a contemporary hand ('Archiducz', 'Roy d'Espagne', 'Zelande' over the signs); view 60 is clear French.",
 {"decode":"decode_search.py Buzanval: 0 records.","tomokiyo":"Cryptiana has Buzanval 1601; the 1603 table is not compared.","lasry":"Russy and Du Maurier 1609-1623 not in GL.htm key list.","edition":"No edition needed; glosses on leaf.","literature":"The Aerssen 1607 letters of this volume are targets/aerssens1607."},
 "Aerssen 1607 key in targets/aerssens1607 is from views 112-118 of the same volume.",
 "Volume partly used by targets/aerssens1607 (views 112-118); other ranges in no entry.",
 [("known.py shelfmark 'Francais 15952' with Buzanval","targets/aerssens1607 for views 112-118 and the lead row; nothing for view 396."),
  ("decode_search.py Buzanval and Jeannin","Zero DECODE records."),
  ("opened view 396 at 1500 px","Interlinear plaintext above the cipher on f. 196: the correspondence was read at the time.")],
 "read",closed="Interlinear contemporary decipherment on the seen leaf (view 396, 19 Dec 2026); the lead's other ranges were not all opened, so this closes only the pages of that kind.")
V["6119"]={"unvetted":"OeNB manifest and images not reachable by curl on 19 Dec 2026: api.onb.ac.at manifest and digital.onb.ac.at reset the connection (curl code 000), iiif.onb.ac.at REPO gives 404 for 131F8C5C; the lead is also 'not established as cipher', so it needs the leaf opened in the viewer."}
V["7041"]=blk("NARA catalog.archives.gov media host, M1085 roll 302 frame 0442 (M1085-302-0442.jpg, 1552 px wide), fetched 19 Dec 2026",
 "One Postal Telegraph cablegram, San Juan PR to Attorney General Gregory, 17 April 1917, signed Martin United States Attorney.",
 "Eight lines of dictionary words (intercession gutturalize diffusively clicker perpetuities scribe ...) with a few letter strings (yepdtpovias, iasmidas); no decipherment on the frame.",
 {"decode":"decode_search.py on Martin San Juan: 0 records.","tomokiyo":"Cryptiana WWI pages have no DoJ Puerto Rico telegram.","lasry":"Buzanval 1603 not in GL.htm key list.","edition":"FRUS 1916-17 search found only a plain Gregory cable about the Porto Rico attorney, not this one.","literature":"Web search found no study of the DoJ telegraphic code used in 1917."},
 "No code book held; replies in clear on frames 0433, 0443 and 0445 per the lead are possible cribs.",
 "Catalogue 698 is frames 39 and 42 of roll 302, a different message; frame 0442 is in no entry (known.py, 19 Dec 2026).",
 [("known.py 'M1085' roll 302 with Gregory","Catalogue 698 (other frames of roll 302); nothing for frame 0442."),
  ("decode_search.py Martin San Juan","Zero DECODE records."),
  ("web search Gregory 1917 San Juan coded telegram Department of Justice telegraphic code","No decipherment and no code book; only FRUS and Bureau of Investigation background pages.")],
 "open")
V["11290"]=blk("Centro de Estudios de Historia de Mexico (CEHM-Carso) visor, DLI.25.4925.1 page 0001 (2004 px wide), fetched 19 Dec 2026",
 "One page, Telegrafo Federal form 4925, Mexico to Monterrey, 9 Sept 1896, urgent, to the General Jefe 3a Zona; 62 words. Narrowed to this telegram; the other three (5406, 6603, 6727) were downloaded but not read for this verdict.",
 "Twelve lines of two-figure groups (10, 51, 58 and others, with some written like 44 or 46 with a hooked stroke) and a few Spanish words in clear (Coahuila, segun, Cuartel Gral, no nos); no plaintext written on the form.",
 {"decode":"decode_search.py on Reyes, Berriozabal and Escontria: 0 records.","tomokiyo":"Not checked beyond this search of his Mexican pages.","lasry":"Not in GL.htm; no Lasry paper on Reyes telegrams located.","edition":"CEHM records the telegram as 'Sin traduccion'; no edition found.","literature":"Web search on Reyes and Diaz cipher telegrams found general studies and no reading of these."},
 "Clave del Sr. Presidente (targets/diaz1886) uses groups 150-6300 and so cannot be applied; this telegram uses 3-62.",
 "Split from catalogue 1460 by the one-key rule; the four are in targets/diaz1886/agp1p7_extension_1889_1909 as transcriptions only.",
 [("known.py 'DLI.25.4925.1' with Berriozabal","Only targets/diaz1886 extension files (transcription and statistics), no reading."),
  ("decode_search.py Reyes, Berriozabal, Escontria","Zero DECODE records for these senders."),
  ("web search Bernardo Reyes Porfirio Diaz telegramas cifrados clave Fondo DLI","No decipherment of the 1896-1902 telegrams; only studies of the Reyes archive.")],
 "open",kh="targets/diaz1886 Clave del Sr. Presidente (range 150-6300), which does not fit the 3-62 groups.",
 lu={"title":"Gen. Felipe Berriozabal to the General Jefe 3a Zona, 9 Sept 1896 (DLI.25.4925.1): two-figure cipher groups, bare (narrowed from four telegrams)","shelfmark":"CEHM-Carso, Fondo DLI (Archivo del General Bernardo Reyes), DLI.25.4925.1","folio_note":"Narrowed to telegram 4925 (125 two-figure groups); 5406, 6603 and 6727 are not vetted here."})
json.dump(V,open("vetting_F.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
