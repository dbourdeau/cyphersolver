# a_british_library: BL catalogue sweep, 2 Dec 2026

Route: `https://searcharchives.bl.uk/?search_field=all_fields&q=<q>&per_page=100&page=<n>` by urllib (`harvest.py`), HTML parsed into
`raw/*.jsonl` (one file per query), merged in `raw/merged_all.json` (2,777 distinct records). Full records at `/catalog/<id>`
(`fetchrec.py`, saved in `raw/records/`). No browser used. About 1 request/second; one connection reset when two scripts ran at once.

## Facts about the catalogue
- The collection facet parameter is `f[collection_area_ssi][]` (not `ssim`; the `ssim` form is silently ignored). I did not need it:
  I ran every query unfaceted and sorted by the `collection_area_tsi` field.
- True count for "cypher": **458 hits in all collections** (135 India Office Records and Private Papers, 316 Western Manuscripts,
  1 Oriental, 6 Visual Arts). The earlier "1,873" is not reproducible. "cipher" gives 765 (a different set, the catalogue does not stem
  cypher to cipher), so both spellings are needed.
- **The search stops at 700 results** (page 8 returns nothing). Only "figures" (7,219 hits) hit this cap; I kept the first 700 only
  (noise: Mongolian pagination, sculpture figures). Every other query was harvested to the last page.
- The list view carries the full scope and content text, so the record fetch was needed only for the Mss Eur/IOR items I checked.
- Hits come from the full text of the description, not only title; many IOR/H and Mss Eur hits carry "cypher" far down a long note.
- "Digitised Content" is empty on all candidate records except the QDL ones (IOR/L/PS/9/76/*, IOR/R/15/1/*), which link to QDL.

## Queries run (hits = all collections, all pages harvested)
cypher 458; cipher 765; "in cypher" 181; "in cipher" 292; "partly in cypher" 76; "partly in cipher" 122; decypher 21; decipher 86;
deciphered 135; undeciphered 50; "cypher key" 9; "cipher key" 13; "key to the cypher" 5; "key to the cipher" 5; "secret characters" 1;
"secret writing" 4; "secret cypher" 11; "secret cipher" 3; "secret code" 1; "secret language" 6; "secret alphabet" 0; "in secret characters" 0;
"in code" 62; "code language" 2; figures 7,219 (700 read); "in figures" 54; "numerical cypher" 2; "numerical cipher" 7; cyphers 195; ciphers 197;
"cypher and" 25; "cypher letter" 1; "cipher letter" 3; "cypher telegram" 8; "with key" 90; cryptogram 9; cryptographic 10; unintelligible 51;
"unknown characters" 6; "illegible and in cypher" 0. Transliterations: ramz 10, mu'amma 10, kuta 63, kut 256, bijak 3, murmuz 0, sanket 0, sanketik 0.
That is 42 queries. Bare "code" and "decipher*" variants beyond these were not run (too broad).

## Classification (scripted in `classify.py`, then read by hand)
1. Administration (custody, distribution, certificates, staff, "cypher codes", telegraphic arrangements, IOR/R/20/A and B, IOR/Z/L/PS/15 registers,
   IOR/L/MIL/7 cipher-code files, IOR/L/WS Admiralty cypher publications, IOR/Z/E/4 index entries on telegraph vocabularies 1855-57): dropped, about 150 records.
2. Clear copies or "decoded" noted: excluded read (below).
3. Western Manuscripts hits (934) are overwhelmingly European diplomacy (Gualterio, Dodington, Walpole, Canning, Trumbull ...) and Cotton/Harley/Sloane;
   only the India-concerned ones were kept (Clive, Wellesley, Anderson, Harford Jones, Orme).
4. Oriental Manuscripts and EAP: no cipher letters. EAP683/1/1/63 dates a Marathi text in a chronogram (not a cipher). `IO Islamic 4003/4004/4042`
   "Ramz va isharaha-yi 'Alamgiri" (Persian, 42 and 7 ff.): title only; key lead, content not known.

## Rows (candidates.json: 12) and key leads (key_leads.json: 10)
Rows: IOR/H/332 pp. 665-7 (1768, mostly in cypher); Mss Eur F128/31 + /68 (Ellis, Patna, with key); Mss Eur C221 (Hornby/Mostyn/Lewis);
Mss Eur D623 (Mornington despatches mainly in cipher, key at /41); Mss Eur G37/23/3 ff.71-72; G37/25/2 f.67 + G37/26/6 ff.34-35; G37/9/2 (photostat,
cipher or shorthand); Add MS 41767-68 (Harford Jones); IOR/L/PS/9/76/134 (Malcolm, Aug 1800; QDL images, needs browser); Mss Eur C124/14 and /37
(1857); IOR/Z/E/4/24/S416 and S235 (Herat papers in cipher, 1853-54, index only); Add MS 37274-75 (Dundas to Wellesley, "some few in cypher").
All rows: seen = catalogue description only. Web search was run for the F128, C221 and D623 rows only (nothing found); other rows say so in `prior_art`.
DECODE, Tomokiyo's list and Lasry's list were not searched for any row.

## Anderson Papers (question from the brief)
Only three Anderson volumes carry a cipher word in the catalogue:
- **Add MS 45417** (lead 3954): Wheler ff. 21-218 passim (English and Persian, "Partly cipher"); Macpherson ff. 85-249 passim ("Partly cypher");
  Macartney ff. 102, 103; Morgan Williams ff. 102, 103; Alexander Davidson ff. 102, 175; Anthony Sadleir ff. 102-105 (all 1782, "Partly cipher").
- **Add MS 45435** (Vol. XIX, ff. 268, 1782-83): only **Macpherson, ff. 62, 92, 1782-84, "Partly cypher"**. The volume's other correspondents (Muir, Henderson,
  Alexander and Colvin, Malet and others) carry no cipher note in the record.
- **Add MS 45425** (Vol. IX): Chapman ff. 1-50 "partly in cypher (deciphered)": excluded read (key lead for the Anderson/Macpherson hand).
No other Anderson volume matched any of the 42 queries. Which cipher the Madras and Bengal councillors used is not stated.

## Excluded: read, or clear copy filed
IOR/L/PS/9/76/49 (decoded copy at /51); Mss Eur F126/86 ff.33-34 (telegram with decoded copy); Mss Eur D623/10 and /11 (noted as decoded or partly decoded; kept inside the D623 row only for the rest);
Mss Eur F228/65 (despatch with decypher); Add MS 45425; IOR/L/PS/9/76/212, /217 (target jones1802); IOR/L/PS/9/67/18-21 (cat. 2649 solved);
IOR/L/PS/9/71/128, 9/69/164 (translations of cipher letters, no ciphertext); IOR/R/15/1/10 ff.66-70 (translation of a cipher letter);
IOR/R/15/1/134 f.32 (not a cipher); Mss Eur G37/27/1 f.60 (translation filed with it); G37/4/1 ff.40-41 (cypher not copied, translation only);
G37/5/9 ff.1-2 (translation, code does not survive); Mss Eur Orme OV.26 item 18 (translation of cypher extracts); Mss Eur D703/23-24, E238/63, E240/13, F125/158, IOR/L/PO/10/31-33
(clear copies of cypher telegrams, 1924-45); IOR/L/PS/12/* WWII files (decyphered telegrams in file); IOR/G/17/5, /6 (Ainslie cipher letters from Constantinople, 1779 and 1787: Levant,
outside South Asia); IOR/H/166 (cypher duplicate of Weymouth to Vernon 1778, a clear copy filed); Add MS 20318 etc. (European, with decipherings).
Already in the repo: Mss Eur G37/8/4 (catalogue 1608, lead 1939), G37/9/1 (1609), Add MS 45417 (3954), Mss Eur C307/2, Mss Eur F265/13 (research/sweep_2026-12-02_india2/e_modern_frontier),
IOR/H/168, Mss Eur C149.

## Weak hits worth a second look, not rows
- IOR/L/PS/10/405/1 (Turco-Persian Frontier Commission 1913-16, A. T. Wilson): "A secret cipher is used to transmit a number of telegraphs (e.g. folio 375 and 376)": probably decoded copies in the file; not opened.
- IOR/L/PJ/6/1531 file 1918 (Patiala, cipher telegrams sanctioned, 1918): a sanction file, probably no ciphertext.
- IOR/L/PS/11/97 (Lu Hsing Chi, Chinese Resident in Tibet, code telegrams allowed, 1913-17): administration.
- Mss Eur E361/41 ('V Force' cypher telegrams, 1942, Lungleh-Aijal): probably decoded.
- IOR/H/142, /145 (1773-80: Weymouth approving cypher orders to Madras; "Cypher Intelligence"): mention only.
- Mss Eur F699/1/1/1/14/19 (Elphinstone wishes to correspond in cipher with Canning, 1856), F699/1/4/6/10 (Brodie "cipher he has invented", 1843), Mss Eur F324/4 (1810, "Rule for the Multiplication of a Cipher", arithmetic).
- Mss Eur C72(566) photograph caption: letters in a character no one could read (Bangalore, 1857); photograph only.
- Mss Eur C5 (c1816 shorthand with key): shorthand, outside scope.
- Add MS 52295-97 (Scott papers 1866-1904, "draft despatches, cyphers"): European diplomacy.
- IOR/Z/E/4/35/D136 "Cypher to be used in matters of consequence" (1768-83) is an index entry: points to the 1768 EIC cypher, relevant to the IOR/H/332 row.

## Not searched
Words with no hits in the catalogue (murmuz, sanket, sanketik) may be spelt differently in Persian or Hindi records ("rumuz", "mu'ammā", "kūṭ-lipi", "gūḍha"); I did not try variants.
Bare "code", "coded", "decoded", "secret hand", "private mark" and "symbols" were not harvested. EAP item pages (browser only) were not opened. QDL images (Cloudflare) not opened:
`needs browser: https://www.qdl.qa/en/archive/81055/vdc_100109378775.0x000001 (IOR/L/PS/9/76/134, to read the cipher folios)`.
`needs browser: EAP683/1/1/63 (chronogram only, low value)`.

## For the next pass
- The BL list view is enough; the 700-result cap matters only for very broad words.
- IOR/H (Home Miscellaneous) item notes are long and carry "Cypher" deep inside; a query for `cypher IOR/H` would not narrow, but searching "Mostly in Cypher" and "Key to the Cypher" did.
- Sub-file descriptions of Mss Eur C221 (7 files) and F128 were not opened; do that first when ordering.
