# e_modern_frontier: India 1850-1950 and its frontiers (2 Dec 2026, pass 3)

Result: 2 candidate rows (both catalogue/print description only, no ciphertext seen), 1 key lead. Honest summary: the modern
period is thin. Nearly every cipher the sources mention (revolutionary, Comintern, Hindu-German) was read by the police or
the prosecution at the time and the plaintext printed.

## Queries and counts
- IA full text (`fts.py`, raw/fts_hits.jsonl): 46 queries in q1.txt/q2.txt. Multi-word queries are ANDed, not phrase-matched:
  about 30 gave 0 hits or noise (Life of Lord Roberts, Durbar, Gilgit Game ...). No useful hit came from FTS itself. Useful
  work was done by downloading named volumes and grepping them (below).
- Volumes grepped for cipher/cypher/cryptic/invisible ink/in code (hits in brackets):
  Sedition Committee Report 1918 (15), Political Trouble in India 1907-17 (8), Bose, Indian Revolutionaries Abroad 1905-22
  (10), Home Dept, Communism in India 1919-24 (9; dli.bengal.10689.12160), India and Communism 1933 (6), Forrest Mutiny
  Selections vol. 1 (0), Descriptive List of Mutiny Papers NAI Bhopal (0), Press Lists of Mutiny Papers Punjab (0), Press List
  of Mutiny Papers 1921 (2: both are the Emperor's monogram 'cipher', not cryptography), Mutiny Records Correspondence Oudh
  (0 in two copies), Indian Mutiny Papers 1 (0), 2 (1: a literary quote), Indian Mutiny 1857-58 vol. 3 (0), Papers relating to
  the mutiny in the Punjab, Gilgit Mission 1885-86 (see raw/gg1.out for the last two; no rows came from them).
- WebSearch: 11 queries (Mandalay 1879, IPI/PJ12, 1857 rebel cipher, Hindu-German trial, Meerut exhibits, Mughal court,
  Duleep Singh, Wahabi trials, Hentig-Niedermayer, Mandalay Shaw). Nothing naming an unread ciphertext.
- BL catalogue: reused part A's harvest (a_british_library/raw, 1,158 records) filtered for 1850-1950 revolutionary, frontier,
  intercept and code terms; 6 extra queries on searcharchives (multi-word queries return nothing useful). Fetched record
  Mss Eur F265/13, F132/19, IOR/L/PJ/12 series description and IOR/R/1/1/62.
- known.py: Pathuriaghata (0), F265 (0), Indian Revolutionary Association (0), Chakravarty (hit: targets/gupta1917).
- Tomokiyo unsolved.htm and Lasry GL.htm fetched once (raw/), grepped for India, Indian, Bengal, Nepal, Tibet, Afghan, Burma,
  Kabul, Delhi, Hyderabad, Mughal, Calcutta, Ghadar, Bose: only 17th c. Portuguese Viceroy of India item (GL) and nothing else.

## Rows (see candidates.json)
1. BL Mss Eur F265/13: photographs of letters in code and an Indian Revolutionary Association letter, Khyber 1928-45.
2. Bengal cipher lists 1916 (Pathuriaghata Street 8 Oct 1916, Comilla), Sedition Committee Report p. 103; originals' location not stated.

## Excluded: read (decipherment printed or filed) or administrative
- Chatto to Bejoy Chandra Chatterji, Paris, figure cipher (Political Trouble in India 1907-17, ~p. 181, deciphered text printed).
- Chandra K. Chakravarty cipher letters 1916 (to Olifers, Sachse, Luxburg; NARA RG 118 'Roll 5'): already in the repo
  (targets/gupta1917, unsolved cat. 694); Hindu-German trial ciphers were broken by the Friedmans in 1917.
- M. N. Roy circle: Usmani's cipher letter to Roy (Oct 1923), R. A. Zakaria ('Hassan') cipher letters from Bushire/Tehran 1923
  to Nalini Gupta ("contained nothing of special interest"), Zakaria's cipher letter to Shaukat Ali (decipher read in the
  Legislative Assembly), Basak's 1932 cipher reports to Nirmal Sen Gupta (purport given): all read by the police (Home Dept,
  Communism in India 1919-24; India and Communism 1933). Meerut exhibits: coded Comintern-Spratt letters mentioned in 1929
  press only (no item named; Meerut Judgement vol. II OCR was not text).
- Mughal-style 'cypher' in 1857 Delhi papers = the Emperor's monogram/seal (Press List of Mutiny Papers; mughallibrary.com
  translations), not cryptography.
- BL: IOR/L/PS/11, L/PJ/6, L/PJ/7, L/PS/12 'cypher telegram' files are administration (staff, custody, use sanctioned);
  Mss Eur F126/86 ff 33-34 (Northbrook to Pelly, Baroda, 12 Mar 1875, cypher telegram with decoded copy): read.
  IOR/L/PS/11/97 (Mr Loo allowed to correspond in code, Tibet) and IOR/R/1/1/62 (Duleep Singh 1887, printed copy only): no ciphertext.

## Series-level leads (no row)
- IOR/L/PJ/12 (Indian Political Intelligence files 1913-1950): catalogue descriptions seldom say 'cipher'; the real hits will
  be inside files (intercepted letters in cipher, with or without decipherment). needs browser: BL viewer search inside
  PJ/12 digitised files, or reading room. Not tractable by catalogue text.
- Bose, Indian Revolutionaries Abroad cites 'cipher letters' collections: US Record Group 118 (San Francisco trial
  exhibits, 'Roll 5') and Home Political Deposit files (H.P. 1920 April 103 Deposit: Dutt wire in cipher to Das Gupta, Stockholm).
  Gale 'Hindu Conspiracy Cases' (2,796 images) and NARA RG 118/RG 60 hold them; needs browser/NARA catalogue.
- Bengal cipher lists, cipher note-books and 'cipher code' exhibits in Political Trouble in India (lines ~18451, 19861 of
  dli.bengal.10689.12832: Dinesh/Sasanka list, cipher note-book, cipher code with names incl. Abad Behari) are likely in
  West Bengal State Archives IB records; needs browser: WBSA catalogue.
- Wassmuss code (1915) and QDL 'File 3443/1914 Pt 5 Persia: German agents' (Herat papers of Niedermayer-Hentig):
  QDL is Cloudflare-blocked; needs browser: https://www.qdl.qa/en/archive/81055/vdc_100072484823.0x000086
- Mandalay 1879: no cipher telegram source found. BL Mss Eur F132/19 (Lyall-Aitchison-Shaw demi-official, Sep 1878-Jun 1879)
  and the Parliamentary Papers 1886 vol. L are where the telegrams are; neither text was checked for cipher.

## Not searched
Princely-state and Congress codes (Hyderabad, Baroda, Gwalior, Congress 1930-42): only FTS queries, no results. INA/Bose/IIL
Japanese traffic, Bletchley/WEC Delhi, FECB: only FTS, no results; Kuka, Wahabi trial exhibits (Qeyamuddin Ahmad 1966 PDF
exists on nvli, not read), Lahore Conspiracy judgement text (no IA copy found), Ghadar Movement Original Documents vols
(IA djvu endpoint 404; PDFs exist, not fetched), Meerut Judgement vol. II (IA page text not usable), DECODE, NARA, Gale.

## Routes
Worked: IA metadata `files` + djvu download of named volumes then local grep; BL catalogue pages `/catalog/<id>`; WebSearch.
Failed: IA FTS for phrases (ANDed words); indiankanoon.org (403 to WebFetch).
