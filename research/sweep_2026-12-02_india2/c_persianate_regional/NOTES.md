# c_persianate_regional (pass 3, 2 Dec 2026): Persianate and Indic-language courts before about 1850

Written as I go. Tools: IA full text and djvu, curl on mathias-metzger.de, WebSearch/WebFetch. No browser.

## Done so far
- Metzger's Jaipur site (https://www.mathias-metzger.de/rajasthani/katalog.htm, 42 KB catalogue of Rajasthan State Archives
  Arzdashts and Vakil Reports 1691-1720): "code" appears once, in a catalogue note on Vakil Report 57 ("last page of the document
  is in code-language"). Metzger's scripts.pdf (https://www.mathias-metzger.de/rajasthani/scripts.pdf, section E) reads three kinds:
  VR 147 (27 Feb 1712, line-block transposition, read), Arzdasht 347 (11 Mar 1712, paired-letter swap, read) and Arzdasht 3
  (22 Nov 1641, letters to numbers 1-33, read in the sample). Excluded: read. His INDOLOGY post of 21-22 Dec 2000 says "lots of
  documents" of the 17th-18th c. are encoded, "varying degrees of sophistication"; no item list. Collection-level lead only.
- Calendar of Persian Correspondence vols 1, 2, 4, 5, 6, 7 and the 1938 vol (IA djvu text, grepped for cipher|cypher|in code):
  no ciphered letter. Only vol 7 no. 727-728 (Governor-General to Peshwa and Nana Fadnavis, 1786-7: wrote "in cypher in the
  English language", sent via Malet) and index entries "asked to correspond in cypher" 727, 1061, 1062. These are
  references to cipher letters whose Persian calendar entry carries no text; the cipher letters would be in Poona Residency records.

## Result: 0 candidate rows, 3 key leads (key_leads.json). Every item found with a text is read; the rest are collection-level leads.

## Queries and reads (counts)
- WebSearch, 17 queries (Tipu cipher; Mughal murmuz; Peshwa sanket; Metzger Jaipur; Cryptologia/HistoCrypt India; Nepal Hodgson; Kandy; Sikh
  Lahore; Jain gudhalipi; Burma/Ava; Hyderabad/Telangana archives; Columbia/Lilly princely-state collections; Marathi and Hindi phrasing;
  Tipu vakils 1792). Search engine returned mostly catalogue noise; no page that prints an unread cipher letter. Not one gave a shelfmark.
- IA full-text search (fuzzy: it ignores phrase quotes, so useless for exact "in cipher"): about 22 queries, 0 useful. Replaced by
  downloading djvu text and grepping (`grepbook.py`, `ia_find.py` in this folder):
  * Calendar of Persian Correspondence vols 1, 2, 4, 5, 6, 7 and the 1938 vol: no ciphered letter (see above for vol 7 no. 727-728).
  * Rieu, Catalogue of Persian MSS in the British Museum vols 1-3 + Supplement, Ethe/Ivanow India Office Persian catalogue vols 1-2, Sprenger's
    Oudh catalogue: 0 ciphered letters. Hits are treatises (Ramz u Isharat, Kanz ur-Rumuz, mu'amma riddle works), none a cipher document.
  * Bahura, Catalogue of Historical Documents in Kapad Dwara Jaipur (two scans, 48-50k lines): 0 hits for cipher, code, coded, sanket, secret
    script, undeciphered. National Register of Private Records no. 1 pt II, 7, 8: only "not deciphered" about illegible sanads; pt III has the
    Sikar 1816 item already a lead (pass 2).
  * Kirkpatrick, Select Letters of Tippoo Sultan (1811): 19 hits, see key_leads.json. No cipher letter text printed.
  * Haidr Ali & Tipu Sultan (Seringapatam correspondence chapter): the Madras 1792 vakils' cipher and its key (see key_leads.json).
  * Rajput-Maratha Relations 1707-1760 vol. 1 (Sarkar/Sardesai? edition): one line, "Some of the Kharitas are undated and some are in code
    language" (Jaipur kharitas, collection-level, no item named). Not a row.
  * Poona Residency Correspondence vols 1(?), 5, 6, 8: Company cipher mentions only. Vol 5 no. 74 (Elphinstone to Col. Haliburton, Nagpur, 11 Dec 1804:
    "Rest of the letter is in cypher" and the calendar prints no text) is the one item with a date and addressee; Company (English) cipher, not
    kept as a row because the Poona Residency cipher was worked in wave20 (vetting_2026-11-16_w20_b15) and the printed summary may come from the
    deciphered copy. Next pass: if a row is wanted, cite it as Maharashtra State Archives, Poona Residency Records, Nagpur.
  * French Records relating to the history of the Marathas vols V-VI: letters mention a shared cipher with de Boigne/Nana Fadnavis and "(in cipher)"
    passages replaced by dots in the translation (lines ~3503, 4072). Not item-specific; French part of the sweep should look.
  * NAI Descriptive List of Secret Department Records vols II (1776-80), III (1781-82), VI (1785-86): several entries "part of this letter is
    written in cypher" (Company servants, some to Nana Fadnavis/Mahadji Sindhia/Raghunathrao). Summary is made from the deciphered text, so
    excluded as read (not examined further). Vols IV, V, VII, VIII: 0 hits in IA text (some volumes not on IA).
  * Hodgson Papers (Cambridge, 75 chunkhtml volumes of the catalogue): 0 cipher hits.
- Mathias Metzger, Jaipur vakil reports (all 72 transcription pages fetched, 1 s apart): code marked in four items, all transcribed with a decode:
  Arzdasht 347 (11 Mar 1712, coded passage plus decode), Arzdasht 359 (24 Aug 1712, "Fragment in code language"), Vakil Report 42 (1 Mar 1711,
  "code language:" then text) and VR 55 (26 Apr 1711, last page coded, "(uncoded text:)" follows). Arzdasht 3 (1641, numbers) is in scripts.pdf, read.
  Excluded: read. Metzger's 2000 INDOLOGY post says "lots" of 17th-18th c. Rajasthan diplomatic letters are encoded: the Rajasthan State
  Archives volumes (Rajasthan State Archives 1992, Arzdasht catalogue p. 113, p. 2 cited by Metzger) are the only place a list could exist; not online.

## Excluded: read
Metzger's four items above; Tipu's cipher (key printed, no text); CPC vol 7 no. 727-728 (cipher text not in the calendar).

## Collection-level leads (no row)
- Rajasthan State Archives, Bikaner: Jaipur kharitas (2,708 per Sarkar/Rajput-Maratha Relations) "some in code language"; Arzdasht and Vakil Report
  series beyond the 72 transcribed by Metzger; Metzger's thesis catalogue.
- Maharashtra State Archives / Peshwa Daftar (Pune): cipher letters in Poona Residency records (Malet, Elphinstone, Close), key books at the
  Residency; not digitised as far as found.
- Seringapatam papers: Tipu's vakils' Madras 1792 cipher letters and the Fort St George description "written throughout in cypher" (found 1799):
  present location not found (probably BL Mackenzie or Wellesley papers; the BL part of this sweep may see it).
- CPC vol 7 no. 727-728: Governor-General to Peshwa and Nana Fadnavis, 1786-7, English-language cipher letter sent via Malet; asked to correspond in
  cypher (nos 727, 1061, 1062 index). Texts would be in the Poona Residency or Secret Department consultations (NAI).

## NOT searched, and why
- BL: part a_british_library harvests "cipher|cypher|in code" wholesale.
- Fihrist (UK Persian MS union catalogue): Anubis bot check on curl ("Making sure you're not a bot"), needs browser: https://www.fihrist.org.uk/ query
  cipher / ramz / mu'amma / murmuz.
- Not reached by any route: Khuda Bakhsh, Rampur Raza, Salar Jung, Asiatic Society Mumbai, Aligarh, Bankipore catalogues (not on IA as searched),
  Hyderabad/Telangana State Archives, Punjab State Archives Patiala, Lahore Durbar records, NGMCP (search broken), Pune Archives index, BISM,
  Satara Museum Macartney papers, Travancore, Kandy/Sinhala (Dutch Ceylon is for the Dutch part; one HistoCrypt paper, Ramanacoil 1674, is a
  VOC cipher already deciphered), Assam buranji, Odisha, Burma frontier (only a 1838 Benson to Prinsep cipher file mentioned in a search snippet,
  not opened), Peshwa Daftar Marathi volumes (Devanagari OCR too poor to grep), Jain Patan/Koba (no working catalogue search), lead 2903 (CUL Add. 2255,
  CUDL WAF; needs browser).
- Cryptologia, Indian Historical Review, Studies in History, Modern Asian Studies: searched only through WebSearch; paywalls; no article found that prints a
  cipher letter and calls it undeciphered. Sarkar's Mughal Administration scan tried (mughaladministra00sarkuoft) gave 0 hits for cipher|code
  (OCR edition may differ from the passage pass 1 cited).

## Routes
- Worked: IA metadata + djvu text by curl; mathias-metzger.de by curl (old HTML, no block); hodgson.socanth.cam.ac.uk chunkhtml by curl.
- Failed: fihrist.org.uk (bot check); IA FTS phrase search (not exact); WebSearch rarely returns catalogues.
