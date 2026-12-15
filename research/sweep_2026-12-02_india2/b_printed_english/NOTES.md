# b_printed_english: printed English calendars, series and reports on Indian records (Internet Archive full text), 2 Dec 2026

Result: 7 candidate rows (`candidates.json`), 4 key leads (`key_leads.json`). No browser used.

## Method (what was actually run)
- Volume list: about 100 `advancedsearch.php` title queries on archive.org (many returned 0 because of quote nesting), giving 1,080 identifiers;
  filtered by title to 863, de-duplicated to 705 (329 in the priority tier), plus 60 IHRC/Proceedings volumes found by a second title query,
  plus 481 titles from a third query (Hodgson/Nepal, Punjab, Mutiny, Wellesley, Cornwallis, Hastings, Malcolm, Metcalfe, Kaye, Delhi, state archives,
  Journal of Indian History, Calendar of ..., Peshwa/Maratha, press lists). Lists are in `raw/volumes.json`, `raw/vol_sel.json`, `raw/order.json`, `raw/extra_sel2.json`.
- Searching: instead of one `identifier:`-filtered FTS query per book I downloaded each book's `_djvu.txt` (1 request a second to the host,
  three downloaders at times, each volume is a single file of 0.5-2 MB) and grepped it locally. This reads every hit in context and does not depend
  on the FTS stemming. 549 volume texts above 50 KB were obtained and grepped (tier 0 all 329 titles; IHRC 59 of 60; third list 138 of 481 before I stopped).
  Volume list with sizes and raw hit counts: `raw/volumes_scanned.tsv` (418 rows, written before the IHRC and third-list runs); per-hit contexts in `raw/ctx_*.jsonl`, `raw/ihrc_scan.txt`, `raw/scan3_*.txt`.
- Search terms (regex, case-insensitive): cypher, cipher, cyphered, ciphered, decypher, decipher, "in code", "code language", "secret language",
  "secret writing", "secret character", "unintelligible", "in figures", "undeciphered", "not deciphered", "could not be deciphered", "in numerals".
  Then filtered for editorial phrasing (rest of / part of / omitted / not decoded / untranslated / letter in cypher). A separate pass looked for
  long runs of printed numbers near the word cypher/cipher/code (`nums.py`): one hit only (the Bentinck specimen).
- FTS (page_production, fts backend): 55 queries, first one or two pages each (`fts_b.py`, `raw/fts_b.jsonl`, 1,326 hits). Totals are inflated by stemming
  and `[bracket]` highlights; used only to find volumes not on my list (found: IHRC volumes, Select Committee proceedings, Madec's memoir volume).
  Queries with small totals: "letter in cypher" Nana Farnavis 4; "in cipher" Peshwa letter 3; "cypher" Scindia letter 10; "not deciphered" letter India 5;
  "cypher" Nepal Hodgson 1; "cipher" Lahore durbar vakil 8; "in cipher" mutiny Delhi letter 3; "in cypher" Dutch Ceylon 11; "cypher" Tanjore 1; "cypher" Travancore 22;
  "cypher" Baroda 33; "cypher" Jodhpur/Jaipur 2; "code language" "national register of private records" 1; "cypher" "national register of private records" 7.
- Web searches (3): Bentinck/Grenville cipher (twice), Madec/Chevalier, Elphinstone/Haliburton. No published reading found for any kept row.
- Dedupe: `known.py` on Bentinck, Mostyn, Haliburton, Mercer, Madec, Chevalier, Purandhar, Bhatnagar, Nagpur Residency, Colebrooke (no India hit except the Elphinstone 1796 lead for the Supreme Govt and the c_persianate note on Haliburton).

## Volumes searched (series; counts are volumes with text obtained)
Calendar of Persian Correspondence (vols I-VII and a supplement, several copies); Fort William-India House Correspondence (about 20 vols, many copies; 37 files);
Poona Residency Correspondence (vols 1, 2, 3, 5, 6, 8, 9, 13, 14, Poona Affairs 1801-10 and Nagpur Affairs II); Selections from the Satara Raja's and the Peshwa's Diaries (9);
Records of Fort St George (Diary and Consultation Books 68; Letters to Fort St George and Despatches from England about 70);
Descriptive List of Secret Department Records (vols II, VI, VIII, one more) and Press Lists; IHRC Proceedings (59 of 60, vols III-XXXVII);
Bengal Past and Present (6 volumes only, 1907-1943); Journal of Indian History (7 volumes only); Punjab Past and Present (about 15 volumes, in the third list);
National Register of Private Records (No. 1 parts II and III, nos. 7 and 8: the only parts on IA); Selections from the Records of the Government of India/Bombay/Madras/Bengal (tier 0 and tier 1 subset);
Kirkpatrick's Select Letters of Tippoo Sultan; Lives of Munro (Gleig), Elphinstone (Colebrooke), Metcalfe (Kaye), Kaye and Malleson's Indian Mutiny; Warren Hastings letters; Imperial Record Department Hand-Book; Nagpur Residency Records vols I and II; Madec in Bengal Past and Present 1938.

## What was found
Kept (rows): see `candidates.json`. In order of weight:
1. **Bentinck to Grenville, 1 Dec 1806, numerical code.** IHRC Proceedings XVIII, O. P. Bhatnagar, p. 114ff; a 40-group specimen is printed with clear words between groups (the clear words give a partial crib). At least half a dozen of twelve letters are coded. Imperial Library, Calcutta. Possibly linked to Barlow 1807 (targets/barlow1807). Correction of 7 Dec 2026 (sharky03-blip, #1451): the third group of the closing run is 35, not 85 (OCR); under the Barlow key the closing block then reads vnfortuna(te), while the first block does not decode cleanly, so the same table is unproven. Catalogue 3966 carries the corrected digits.
2. Elphinstone to Haliburton, 11 Dec 1804 (PRC vol. 5 no. 74): "Rest of the letter is in cypher" (c_persianate_regional also noted it).
3. Mercer to Governor-General, 4 Jul 1806 (Nagpur Residency Records I, no. 21): part "in code figures and cannot be understood".
4. Mercer to Minto, 11 Dec 1807 (Nagpur Residency Records II): "(in figures)" gaps, plus one at p. 63.
5. Chevalier to Madec, 12 Feb 1773, cipher letter omitted ("[Omitted.]") in Sarkar's translation of Madec's Memoire (Bengal Past and Present 55, 1938).
6. Elphinstone 1803 (Colebrooke's Life, vol. I p. 106-107): 13 number groups, too short.
7. Mostyn, 20 May 1777: "Letter is mostly in cypher" (Descriptive List of Secret Dept Records II).

## Excluded: read (editor printed a decipherment or the text is clear) or not a ciphertext
- Jai Singh II to Kumar Ram Singh, "a letter in cypher" (IHRC XII, Jaipur records f. 195): printed in translation.
- Mir Jumla to Aurangzeb (Sarkar, Life of Mir Jumla): the biography says Aurangzeb replied 'to Mir Jumla's letter in cypher'; no ciphertext is printed and I did not check whether the contents are given (pass 1 noted Adab-i-Alamgiri examples).
- Tipu Sultan: Kirkpatrick's letters on the abjad cipher and the couplet cypher (letter LXVII, Appendix F with Stewart's reading). Letter LXVIII and others say the cypher "does not appear"; no ciphertext printed.
- FW-IHC vol. XV: Secret Committee's cipher instruction of 11 Jul 1782 with the clear text interleaved (key lead 2).
- Poona Residency Correspondence vols 2 and 3 (Malet, Cornwallis-Tejwant): the editor says confidential items were "found written in cypher, but decoded afterwards"; the printed text is the decoded one. Cipher mentions are about key custody ("cipher No. 11", "cipher No. 80 fell in the hands of Tippoo").
- Calendar of Persian Correspondence vol. VII: letters to Nana Farnavis and Madhoji Sindhia written "in cypher in the English language" and sent through Malet (nos. 727-728, 1061-1062): the calendar gives only the cover letter.
- FW-IHC (all vols): the Court's orders about the 1755 cipher lost at Calcutta in 1756, "cypher code" notes, "engrossed in cypher" treaty with Mir Jafar (Watts, 1757): administration of ciphers, no ciphertext.
- Munro (Gleig): Elphinstone's and Malcolm's letters to Munro in cipher, "the Madras Government neglected to supply a key"; Munro's 25 Jan 1818 letter says much of Elphinstone's was in cipher but he got the sense. No ciphertext printed.
- Select Committee proceedings / Warren Hastings: "letter to be written in cypher" (1775, 1757 Chandernagore), Pocock via Pattamar "in cypher": decoded in the text.
- Fort St George Diary and Consultation Books and Letters to Fort St George (140 volumes): about 30 mentions of letters sent "in cypher", the Company's cyphers sent out, a "Captain Dalton's Cypher" (1762); no ciphertext and no undeciphered passage found by the regexes.
- English Factories in India (Foster): letter of 1619 partly in cipher, "the disguise is very thin", longhand copy in BL Egerton MS.
- Descriptive List of Secret Dept Records II (1776-80) and VI (1785-86): about 12 entries "part(s) of this letter is/are in cypher" or "Letter is mostly in cypher" (Mostyn 20 May 1777; a Fort St George letter to the Board of Aug 1778; Leslie's report of 4 Sep 1778; a Board letter of June 1779; letters of 1779; Malet's letters and a Peshwa Madhavrao Narayan letter in 1785-86; footnote attachment to the right entry is uncertain in the OCR), most of which will have decoded copies with them. Only the Mostyn item is a row; the others are weak. One compilers' note, "The Original Consultation also contains a draft [in cypher] of the same letter", suggests the clear text is the one in the proceedings (an inference, not checked).
- National Register of Private Records: No. 1 part III item 1203 (Rao Raja Lachhman Singh to Purohit Ram Chandra, Chaitra Sudi 13 1873 VS: "a portion of the letter is in code language which could not be deciphered", Sikar) is the item of lead 3953; parts II, III, 7 and 8 grepped for code/cipher/cypher/secret: no second code item. Other items say "contents not deciphered" for ordinary Persian, Modi or Oriya documents (Orissa, 19th century: about 20 items): not ciphers. Other parts (No. 1 part I, Nos. 2-6, 9 on) are not on IA as far as the title queries went.
- Punjab Past and Present vol. 20 part 2, p. 292 (note 52): Ghadr Party letters from Harjap Singh "sometimes in Gurmukhi and sometimes in code" with a numerical code described, from Home Dept Political file 44/36 of 1934. Description only, the file's letters not seen. Not written up as a row (the code is described, the letters probably in police hands); for the e_modern_frontier part.
- The Mutiny: Kaye/Malleson and Forrest: no cipher letter found in the volumes that were grepped. A passage in Innes, Lucknow and Oudh in the Mutiny (and Mutiny Papers), says the early conspiracy correspondence was 'mainly Mahomedan, very cautious and in cipher'; no instance given.

## Not searched, and why
- 343 titles of the third list (Hodgson/Nepal, Punjab Records, Wellesley's Despatches, Cornwallis, Malcolm, Hyderabad/Mysore/Travancore reports, Journal of Indian History beyond 7 volumes, Press Lists) were not downloaded: stopped after 138 for time. Their IDs are in `raw/extra_sel2.json`; run `scan3.py` for shards 0-2.
- Bengal Past and Present: only 6 of about 70 volumes were on my list; the 1938 volume gave the Madec item. Complete runs would need a sharper title query.
- Calendar of Home Miscellaneous, Calendar of Madras Despatches, Press Lists of Ancient Documents: the title queries returned few or no IA copies.
- Reports of Regional Records Survey Committees and the Rajasthan History Congress: no title hit on IA.
- Lahore Political Diaries, Punjab Government Records: 0-2 title hits.
- Nepal (Hodgson) correspondence: only the biography and bird papers on IA.
- FTS (not downloads) was not run for Hyderabad/Baroda/Mysore archive reports.
- Digitised IHRC volume 37 (1966, aclcpl00000519a1348) and the Gazette volumes: skipped.

## Blockers and routes
- IA download endpoint resets connections now and then (WinError 10054, HTTP 500); 8 identifiers in tier 0 failed and were not retried (`raw/grab_err.txt`; one is a duplicate of CPC vol. VII). `_djvu.txt` names differ for some items; the fetch falls back to the `/metadata/<id>/files` list.
- The djvu OCR is poor for the Nagpur and Madras records (digits and "in figures" survive; "cypher" is sometimes "cyphor"), so a miss in these volumes is weaker than a hit.
- Route that worked: `https://archive.org/advancedsearch.php?q=title:(...)&fl[]=identifier&output=json` for volume lists and `https://archive.org/download/<id>/<id>_djvu.txt` for the text.
- Scripts (`collect.py`, `grab.py`, `scan2.py`, `scan3.py`, `view*.py`, `fetch1.py`, `nums.py`) are in this folder; downloaded texts are in the scratchpad `dl2/b_printed_english/` (not committed).
