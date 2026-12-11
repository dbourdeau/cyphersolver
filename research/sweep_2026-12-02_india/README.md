# India secret-writing sweep, 2 Dec 2026

Scope: the Kama Sutra ciphers, Mahanubhava scripts, coded Jain colophons, Travancore Mulabhadra, and similar Indian systems.
**Result after pass 2: 3 candidate rows, 8 key leads (`key_leads.json`), 1 existing lead (2903) re-examined.** Pass 1 merged nothing.

## Findings (pass 1; items 3, 4 and 6 are corrected by pass 2 below)
1. **Kama Sutra commentary.** Mysore report 1926-27 (OCR) prints Yasodhara's verses. Kautiliya swaps the first and last 15
   consonants, short and long vowels, and the four bindus with s/sh/s/h. Muladeviya swaps fixed pairs (a-k, kh-g, gh-n, c-t,
   n-n, t-p, n-m, y-s, r-s, l-s, v-h, ks-l, j-d, d-b; diacritics lost in OCR). Gudhalekhya moves 9 syllables in the order
   9 2 8 6 5 4 7 3 1. None has a secret key. The only Muladeviya text found is the report's own example.
2. **Vyakulaksara.** A scrambled tantric verse survives, with its key and solution in print. Not open. Related tantras not searched.
3. **Mahanubhava.** Sakala is solved (Raeside 1970). He says later, more complex ciphers belonged to sub-sects. Raeside 1960
   (OCR grepped, not read whole) names manuscripts in sundari script, quoted or edited by Y. K. Deshpande and Gopiraja,
   so sundari was read too. No unread manuscript and no online scan found. Anka lipi and shunya: no manuscript located.
4. **Mughal.** J. Sarkar, Mughal Administration: some letters in cipher, murmuz (Persian) or anka-pallavi (Hindi); the Adab-i-Alamgiri
   and Haft Anjuman give decoded examples. A cipher was used for Murad and Mir Jumla letters. No ciphertext original located.
5. **Lead 2903, CUL Add. 2255 f. 19v.** Viewed at 2000 px. About 12 signs, no headstroke. The 25 Nov note reads digits; some look like
   digits, some do not (a cross, an inverted T, a hook-ended w shape). Resemblance to Brahmi letters is a guess, not tested. Stays unvetted.
6. **Mulabhadra:** fixed table, no surviving message found. **Sanmukhakalpa** (Asiatic Society): said to be in coded language; not checked.
   **Karbi Anglong:** undecoded Tai-language leaves, no sign of cipher. **Gangga Malayu:** Malay, outside scope (Kern 1908).

## Searched
- Internet Archive full text: 88 phrases (`fts.py`, `fts2.py`), first 15 hits each; one query failed (Peshwa Daftar).
- OPenn Indic TEI (2,792 records, `openn.py`): no real hits. "Cryptography" is template text in every match. Failures were not
  counted for rows before 2,150 (run timed out); rows after that: 0 failed.
- Wellcome API, 7 terms: nothing. Blumhardt 1905 (British Museum): no cipher note in OCR. Abhilekh Patal: earlier sweeps.
- CUDL in the app browser: "cipher" opened; script queries got a WAF challenge (202), so no new terms run.

## Not done after pass 1 (see pass 2)
Fulltext in Devanagari/Gujarati was poor. Not searched: Deccan College, Bharat Itihas Sanshodhak Mandal, Rajasthan State Archives,
Koba and Patan Jain libraries, NGMCP, IGNCA, EAP item search, vHMML. These most likely hold any unread pieces. Raeside 1960 not read whole.
DECODE, Tomokiyo and Lasry were not searched, as there was no new item to check.

## Pass 2 (same day): Pune, Rajasthan, Jain, Nepal, EAP

1. **Sikar 1816** (candidate row): the register calls part of the letter undeciphered. Not online as far as found.
2. **Jaipur coded letters, 1641-1712:** Metzger transcribes and reads them. VR 55 (last page in code) and VR 42 are read too.
   This corrects pass 1: coded Rajasthani court letters survive, but every one found with a text is already read.
   Rajput-Maratha Relations says some of the 2,708 Jaipur kharitas are "in code language" (no item named).
3. **EAP023/1/1/479, "Mahanubhav texts", Pune** (319 images; catalogue calls the script Devanagari). Image 1400 is in sakala:
   with Raeside's table (seen as image) a group read as "ḷocalāṃmi" gives gopaḷāṃsi and "ḷocal" gives gopaḷa, and the volume
   holds Krishna texts. Checked on those words only. Image 1650 looks the same; the other images were not viewed.
   No "gopaḷa" control was run on another key. Known key, known works: not an open cipher. 480 looked like plain Devanagari.
4. **British Library:** Add MS 45417 and Mss Eur C307/2 (candidate rows; descriptions only).
   IOR/R/15/1/134 f. 32 is not a cipher (see research/qdl); IO Islamic 42xx is watermarks.
5. A January 2015 INDOLOGY list post says V. K. Rajwade and others decoded the Mahanubhava codes about a century ago
   (search summary; post not opened).

Not searched: Rajasthan State Archives, BISM, BORI/Deccan, Patan, IGNCA, vHMML (sites down, or opened but their catalogues not
queried); Koba/jainqq (no working search found). NGMCP: the script query is invalid (control "tantra" gave 0 of 155,013 records).
EAP and BL hits for "secret script", "cryptic", "unidentified script" were collected as shelfmarks and mostly not read.
The three rows were merged into leads.json as unvetted leads (2 Dec 2026).

## Vetting (2 Dec 2026)
Leads 3953-3955 checked and left open (vetting blocks in leads.json): no published reading found; none seen on image. The live DECODE
database was not queried. Key leads noted there, none seen: Add MS 45425 ff. 1-50, IOR/H/168, Mss Eur C149, NAI Home Misc. 88.
