import json
BY="dbourdeau with Claude (wave 5 vetting)"; D="2026-12-19"
def S(q,r): return {"query":q,"result":r}
V={}
V["6119"]={"date":D,"by":BY,
 "seen":{"kind":"scan","where":"OeNB Fragm. 1087 (IDNR AC16137573), IIIF manifest api.onb.ac.at/iiif/presentation/v3/manifest/131F8C5C (63 canvases), image service api.onb.ac.at/iiif/image/v3/131F8C5C, canvases 9 and 10 fetched at 1600 px on 19 Dec 2026",
  "extent":"Canvas 9 (page numbered 89) and the neighbouring spread: two lettered grids per page; 63 canvases not all opened.",
  "cipher":"Each grid has a capitalised key row (IDIENLCAF; IDIENOIAB), eight rows of single letters and signs (oh, ax, 6, a crossed d), column numbers 1-9 above and 9-1 below, a margin motto ('Peggio da ancora'; 'Ibo madide uni renuo') and a Latin or Italian sentence beneath ('Cui uolo anno meum et addo corripio negato amplè'; 'Di cuaria Dio, uuoto ligano con moda di mena faua'). No decipherment, plaintext or key on the leaf."},
 "prior_art":{"decode":"decode_search.py on Fragm. 1087 and OeNB: no DECODE record for this fragment (checked 8 Dec 2026 sweep, not repeated).",
  "tomokiyo":"Cryptiana pages list no OeNB fragment of lettered grids with mottoes; no match found (8 Dec 2026).",
  "lasry":"Fragm. 1087 is not in GL.htm key list or Lasry's papers as far as found.",
  "edition":"OeNB record only: 'Tabellen mit Buchstaben und Zahlen (Geheimschriften?)'; no edition or study of the booklet found.",
  "literature":"Web search for Fragm. 1087 and the grid mottoes found nothing; the booklet may be a sortes game, not a cipher, which this vetting does not decide."},
 "key_check":"No key on the leaf; the columns read in the numbered order were not tested here. Not established as a cipher: the grids may be a word game or transposition exercise whose answers are the mottoes.",
 "duplicates":"known.py 'Fragm. 1087': only the lead itself and the OeNB SRU sweep that found it (research/sweep_2026-12-08_oenb_sru).",
 "searches":[S("known.py shelfmark Fragm. 1087","Only lead 6119 and the OeNB SRU sweep candidates file; no catalogue entry or target."),
  S("decode_search.py OeNB Fragm. 1087 / Neuzeitliche Tabellen","No DECODE record for the OeNB fragment of lettered grids."),
  S("web search 'Neuzeitliche Tabellen (Fragment)' ÖNB Fragm. 1087 Geheimschrift","No study, edition or decipherment of the grid booklet found; only the OeNB catalogue record.")],
 "verdict":"open",
 "lead_updates":{"folio_note":"Leaf seen 19 Dec 2026 (canvas 9, p. 89): two 9-column grids with key rows IDIENLCAF and IDIENOIAB, reading orders 1-9 and 9-1, margin mottoes and Latin/Italian sentences beneath; no key or plaintext. Whether it is a cipher is not established."}}
V["2887"]={"unvetted":"Orient-Digital (orient-digital.staatsbibliothek-berlin.de) answers on 19 Dec 2026 but serves a 'Sicherheitsüberprüfung' check page to receive/DE1Book_manuscript_00022629 and to search (not passed, by rule); content.staatsbibliothek-berlin.de /dc/PPN1982423900/manifest gives 404 and digital.staatsbibliothek-berlin.de werkansicht returns only a JS shell. Cipher passages and f. 103a unseen."}
V["2958"]={"date":D,"by":BY,
 "seen":{"kind":"scan","where":"DARA is in maintenance on 19 Dec 2026, so the PDF was fetched direct: opacaraimagenes.aragon.es/ad/96/FHB_CD_ALCORT_D_0004.pdf (path = first two byte pairs of SHA-1 of the file stem; the same rule reproduces the known paths for D_0041 and D_0045), 5 pages, rendered at 110 dpi",
  "extent":"Pages 2 and 3 viewed in full (page 3 ends 'Del Rey ... 1544', signed Juan de Castillejo); pages 1, 4 and 5 not viewed.",
  "cipher":"Pages 2 and 3: long runs of cipher signs inside the letter lines. In the left margins of both pages a contemporary hand has written the clear Spanish decipherment line by line ('Porq el remedio ...', 'Y tanto sera mayor y mas flaca ...'), next to the cipher lines."},
 "prior_art":{"decode":"Not searched here; the key sheet D/0042 and this letter were tested in issue #779 (Brice Dudout, 18-19 Nov 2026), no DECODE record cited.",
  "tomokiyo":"Not searched; the Alcort fonds is not on the cryptiana pages as far as the earlier sweep found.",
  "lasry":"Not in GL.htm as far as the earlier sweep found.",
  "edition":"No edition needed: the decipherment of the time is on the leaf.",
  "literature":"Issue #779 and PR #801 report three pre-registered tests of the D/0042 key sheet against the marginal decipherment; the key is not claimed."},
 "key_check":"The marginal decipherment is the crib; Dudout's tests of key sheet D/0042 failed at the 0.85 bar (p.2 0.756, p.3 0.812).",
 "duplicates":"This lead is the letter of issue #779 / PR #801; research/dudout_2026-11-19_benasque_d0042 holds its rows; no target folder.",
 "searches":[S("known.py ALCORT/D/0004","Only lead 2958 and research/dudout_2026-11-19_benasque_d0042 candidates; no target."),
  S("opened PDF pages 2 and 3 at 110 dpi","Clear Spanish written in the left margins beside the cipher lines on both pages: the letter was deciphered at the time."),
  S("dara.aragon.es item i=764847 by curl","Returns a 'Pagina en mantenimiento' page on 19 Dec 2026; the PDF host opacaraimagenes.aragon.es answers.")],
 "verdict":"read",
 "closed":"Contemporary marginal decipherment on pages 2 and 3 (seen 19 Dec 2026); pages 1, 4, 5 not viewed, DARA states the letter is deciphered in the margins. The reading is the margin text, not a modern one; the key is not recovered (issue #779)."}
V["2217"]={"unvetted":"Leaf seen again (BNCF Teca idr BNCF0003827870, c. 13r = image 25: strip of four lines of symbol cipher, no gloss, no letters), but the edition is not opened: Lorenzo de' Medici, Lettere VI (1481-82) is only archive.org item bwb_KU-999-229_6, a lending copy (access-restricted, djvu text 302-redirected, inside-search 'Invalid filename'), Google Books API quota exceeded on 19 Dec 2026. Needs the volume's index for Ginori Conti 29, 137 to say whether it prints or deciphers the biglietto."}
V["1553"]={"unvetted":"BNCF Autografi Palatini VI/62: internetculturale.it magparser answers by curl (7 pages: cover, cc. 1r-3v; shelf 'Autografi Palat. 6.62', dated 22 Jan 1490) but its cacheman image store and objdownload return only 404 placeholder images; no Teca idr for this item is known, so c. 3r was not seen. Lettere XVI (Giunti 2011) not online. Needs the Teca idr or Chrome."}
V["3644"]={"date":D,"by":BY,
 "seen":{"kind":"scan","where":"USC Digital Collections, South Caroliniana Library, Henry Laurens Papers, amerrevsc 2203-2205, IIIF full image 1800 px wide, fetched 19 Dec 2026 (digital.tcl.sc.edu/iiif/2/amerrevsc:2204)",
  "extent":"Image 2204 (page 2) viewed in full; 2203 and 2205 downloaded, not re-read here.",
  "cipher":"Clear English with bare numbers standing for names: 'I have at length written to 21 on Your affair', 'the 19 has been abundantly polite', 'communicated to 55 or 57', '68 is a great Stickter for 36', '54 is pleased to think him much too much in the Interest of 23', 'neither 56 nor 19', 'dishonour or prejudice of 67', 'collect from 20'. No key or gloss on the leaf."},
 "prior_art":{"decode":"Keyword search 'Bourdieu' and 'Laurens' (20 Nov 2026 review of PR #827): no DECODE record for these letters.",
  "tomokiyo":"Cryptiana code/frankli2.htm cites Papers of Henry Laurens vol. 15 pp. 526-528: Laurens's cipher survives only in letters to Bourdieu, '45' = peace commission; nothing on this letter's numbers.",
  "lasry":"Not found in Lasry's papers or HistoCrypt; not searched exhaustively.",
  "edition":"Papers of Henry Laurens vol. 15 (1999) is not on archive.org (searched 19 Dec 2026: only vols. 1-4, 7, 8, 10, 12, 13); the 20 Nov review read its Google Books snippets and index: key not known, numbers not fixed to persons, letter not printed in full. Not opened page by page.",
  "literature":"Franklin Papers vol. 37 prints the 7 Aug 1782 letter with the names the numbers replace; HMC Fifth Report p. 256 lists the Shelburne copy 'written partly in Cypher'."},
 "key_check":"No key. Parallels with Laurens to Franklin 7 Aug 1782 suggest 68 = Bourdieu, 36 = American independence, 54 = Shelburne (PR #827 research note); not applied as a decipherment.",
 "key_held":"research/laurens_bourdieu_1782 (partial referents for 6 of 13 positions, from parallel passages).",
 "duplicates":"Same letter as research/laurens_bourdieu_1782 (PR #827); lead 1435 is a different letter of 1778.",
 "searches":[S("archive.org advancedsearch papers of Henry Laurens, identifier papersofhenrylau*","Volumes 1-4, 7, 8, 10, 12 and 13 only; volume 15 (1999) not on archive.org."),
  S("archive.org advancedsearch 'Henry Laurens' 1782 Bourdieu","Zero items: no full text of the edition's 1782 volume is indexed there."),
  S("opened image 2204 at 1800 px","Clear English with numbers 21, 19, 55, 57, 68, 36, 54, 23, 56, 67, 20 in place of names; no key on the page.")],
 "verdict":"open"}
json.dump(V,open('vetting_H.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
