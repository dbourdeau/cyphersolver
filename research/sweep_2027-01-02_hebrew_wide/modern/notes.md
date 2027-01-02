# Modern lane (c. 1500-1960), 2 January 2027

Script requests with User-Agent "manuscript-research-script/1.0", 2-3 s apart. Nothing here is solved by us; unsolved Hebrew is for George Lasry.

## Prizmic check (Zenodo 25671125, catalogue 11461)

- PDF and data zip downloaded. Key run with my own decoder (fixed 22-letter alphabet, every 4th letter of a word struck out): all 43 words come out
  exactly as he prints them, including the 9 cipher words of the slip: שרה כהן; פנחס כהן; רח' יפת, בית שבתי מוכתר, נחלת אחים.
- Scan looked at (file PDF, 44 pages, item 111070 on the Jabotinsky site). Page 27: his transcription of the cipher words matches the typed slip letter for letter.
  Page 26: pencil list in clear, under 3241: שרה כהן, פנחס כהן, ר' יפת, בית שבתי; under 3342 יעקב פרוסק; under 3223 נחלת ציון, בית פנחס לוי. Page 14: typed
  cipher words match (קומלב, אדטללג, גשא, דטחזל, שאולקגפ, אישטדצ, ודטס). So the key rests on clear text in the same file, not on guessing.
- Verdict: the key yields coherent Hebrew and the reading holds. Our folder note "about 9 words" and the catalogue's דנעוא should be דנעגא.
- Further enciphered pages he names in the same file: 12, 14, 16, 19, 20 (read, except three or four words on 19 and one or two on 16 and 20), faint or altered
  names on 13, 18, 25; typed word נשרזאס on p. 14 (gives בוכים). Images he used: the PDF on the Jabotinsky site, not the NLI viewer.

## Jabotinsky Institute, www.jabotinsky.org (catalogue search by script: works)

Route: `/ארכיון/חיפוש-מתקדם/?ItemType=2` (files) or `=3` (Jabotinsky's letters), FieldFunc=Word, full parameter list as in the site's own links.
The host has no robots.txt (404). Records give a description and the PDF address. **The PDFs are on www.infocenters.co.il, whose robots.txt bars all
robots ("Disallow: /").** One PDF (111070) was fetched before that file had been read, in the same command; no more were fetched. They need Chrome.
Terms, files: צופן 5, בצופן 17, מוצפן 0, מוצפנים 0, צפנים 0, מוצפנת 1, מוצפנות 0, סתרים 0, סתר 3, כתב סתר 0, קוד 6, בקוד 0, קודים 2, מילות קוד 1, הצופן 1, פענוח 4, מפוענח 0,
פוענח 0, נסתרת 1, סודית 5, מקודד 0, גריפס 0, גריפסים 0. Letters: צופן 6, בצופן 4, סתרים 1, הצופן 3, פוענח 42 (first 10 seen; editors' notes). Photographs: none. Personal cards: none.

### The Delek key, full alphabet (for comparison with file 110360)

Source and credit: Mark Vladimir Prizmic, "Names and address in code: an enciphered Etzel intelligence slip of 28 July 1947, read with its key",
working paper v1, 26 Dec 2026, Zenodo record 25671125 (CC BY 4.0), section 3. Found by him, not by us; we only re-ran it.

| plain  | א | ב | ג | ד | ה | ו | ז | ח | ט | י | כ | ל | מ | נ | ס | ע | פ | צ | ק | ר | ש | ת |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cipher | ל | נ | ח | פ | י | ש | כ | מ | ז | א | ר | ג | ס | ו | ב | צ | ק | ה | ת | ט | ד | ע |

The same key, cipher to plain:

| cipher | א | ב | ג | ד | ה | ו | ז | ח | ט | י | כ | ל | מ | נ | ס | ע | פ | צ | ק | ר | ש | ת |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain  | י | ס | ל | ש | צ | נ | ט | ג | ר | ה | ז | א | ח | ב | מ | ת | ד | ע | פ | כ | ו | ק |

Letters 4, 8, ... of each written word are dummies: strike them out first, then substitute. Final forms are not distinguished.
16 letters are fixed by the clear list on p. 26 of the file; ז ח כ ל ס פ (plain) come from other slips and rest on his word identifications.
Known use: Delek slips of 1947 only. That any other Etzel file uses it is not shown.

Files 110360 (main session, ktiv lane) and 107434 (settled December 2026: cover words in clear Hebrew) were not opened here.

## Jabotinsky Institute candidates (catalogue wording only, no image seen)

Rows are in `candidates.json`. "בצופן" there is weak evidence: file 107434 was opened in December and holds clear Hebrew with cover words.
The PDFs sit on infocenters.co.il, whose robots.txt bars all robots; the National Library of Israel may hold the same files.
Keys and aids seen in the same catalogue: 55528 (פ50-5, Gurion: instructions for hidden writing by cipher, African camps; possible key to the
Gilgil letters), 109801 (כ4-18/20, cipher manual; its alphabet differs from the Delek one), 105916 (כ18-1/7, cover names), 118259 (כ6-3/4, code words
for the ship Astir, 1939), 114343 (א1-4/63, Jabotinsky's code project, 1937), 150538 (כ10-2, code words, 1920).
Excluded: 115793 (כ15-1/17, telegrams to Meridor: meaning stated in the record, open code), 55194 (Aaronsohn 1917: code names),
146643 (Jabotinsky telegram 8.9.1937 "sent in cipher": clear text known), 101131, 101143, 132738 (only mention codes).
Prior art: known.py no hit on any row; no targeted web search was made per file.

## Other sources

| source | route and terms | result |
|---|---|---|
| The National Archives (UK), Discovery | API, about 50 queries: hebrew/yiddish/jewish/zionist/hagana/palestine with cipher, code, secret writing, intercepted, decrypts | HCA 32/385A/2 no. 6A "appears to be in code" is already catalogue 11944 (language not stated). HCA 32/1208 (Smaga letters, Algiers) is already noted as Judaeo-Arabic. HW 12 and HW 92 are decrypts. GD 1/1/1 is the Golden Dawn manuscript, known. Series-filtered KV/HO/SP queries gave 0, but the filter may not have been valid. |
| archive.org full text | FTS service, English/German/Hebrew terms; some queries failed with HTTP 400 and were reworded | No unread text. See "Leads too weak" and "Solved". |
| Kestenbaum auctions | archive index JSON, all 29,475 lot titles, 123 requests | cipher, in code, coded, secret writing, encrypted: 0. Only undeciphered silver marks and signatures. Titles only; the lot descriptions were not searched. |
| Europeana | record API, 11 queries | 3 National Library of Israel records: 000137877 (Job in secret writing = Frankfurt Ms. hebr. oct. 42, handled in the ktiv lane), 004896246 (owner's note in secret writing, solution in the record: Moshe ben Naftali Hertz of Hildesheim), 003362599 (calendar letters with their key). |
| Central Zionist Archives | new site /he/search and old site SearchResults.aspx, צופן and כתב סתרים | No item. Sharett's "cipher telegrams" of July 1937 (S25\5474) are clear Hebrew with cover words, explained on the site. A search snippet says the Palmach card index seized in 1946 was "written in a cipher the British did not manage to decipher"; the page it links no longer carries the sentence, and no card was found online. The old item catalogue (AdvancedSearch.aspx) was not searched. |
| Haganah ciphers, D. Rosenne (amutakesher.org.il PDF, v. 1.06, 53 slides) | text read through; slides 15, 16, 33, 39 viewed | Keys and worked examples, no unread text. Useful to Lasry: 1939 daily alphabets (Haganah Archive 7/14), 1941 transposition with clear text (80/1), the post-1946 20 x 20 square with a 10-letter key (slides 33-34). |
| Project Ben-Yehuda | site search, כתב סתרים, בכתב סתרים (28, all seen), צופן (first page of 377) | Literary or memoir mentions. |
| Schmeh's blog | site search, hebrew, hebräisch, jiddisch, yiddish, israel | Only the 1920s "strange letter" (21 May 2017), known from the November sweep. |
| Yad Tabenkin, Stack Exchange (8 sites), Massuah page, JDC site search | צופן, כתב סתרים, cipher, coded letter | Nothing. Massuah's 10 coded letters of 1943-44 are open code with translations. JDC's "code" results page was returned but not read. |
| Web search | about 15 searches: underground archives, Yiddish, revolutionaries, merchants, Inquisition, Sabbatean, diaries, NILI, 1948, Palmach cards | Nothing new. |

Not reached: bidspirit, Palmach archive search (404), Yad Vashem, Haganah Archive (hagana.co.il is now an unrelated site), Lehi site (0 results).
One script that would have run Kestenbaum's own search engine outside a browser was blocked by the permission check; it was not retried.

### Solved or known, excluded

- Prague letters of 1619, nos. 28-29 (Landau and Wachstein, *Jüdische Privatbriefe*): Hebrew-letter cipher, deciphered 1911.
- CIA-RDP78-03097A000100070054-7, "Interception of Hebrew Cipher", December 1947 (page seen): describes Hebrew five-figure voice traffic, prints no groups.
- The 1948 New York to Tel Aviv telegram on Schmeh's blog: his later post is titled as deciphered (title seen only).

### Leads too weak for a row

- Autobiography of a Lithuanian immigrant "in a Yiddish code" (Library of Congress Bulletin, 7 Oct 1985, Brad Sabin Hill): holder unclear, probably the National Library of Canada; unclear whether it was read.
- Yitshari, *Hayim So'arim*, pp. 171, 193: a Yemenite letter in secret writing; context not obtained.

## Needs Chrome

- infocenters.co.il PDFs in `candidates.json` (robots.txt bars all), or the same files at the National Library of Israel.
- https://www.kestenbaum.net/archive/ : search "cipher", "in code", "coded", "secret writing" (searches descriptions, in-page script).
- https://www.kedem-auctions.com (Cloudflare): צופן, כתב סתרים, cipher, code.
- https://search.archives.jdc.org (403): cipher, code.
- https://catalog.archives.gov.il (403): צופן, מוצפן, כתב סתרים.
- http://old.zionistarchives.org.il/Pages/AdvancedSearch.aspx?ts=archive : צופן, מוצפן.
- Archives Portal Europe (Cloudflare). For a person, because robots.txt bars their search pages: search.cjh.org, lbi.org, dp.la, reddit.

## Files opened in Chrome by the main session, 2 Jan 2027

The PDFs on infocenters.co.il open in Chrome's viewer (Daniel allowed Chrome where robots are barred). Viewed only; nothing copied, nothing solved.

- **116240, Gilgil camp, 5 PDF pages: REAL CIPHERTEXT.** p. 5: a full typed page dated 5.4.48, headed in clear "מכתב זה הוא לפי ההסדר החדש שלך" (this letter is by
  your new arrangement), about 45 lines of enciphered Hebrew words mixed with clear connecting phrases, word divisions kept, signed in cipher. p. 3: slip dated 9.II.47,
  two lines in Latin capitals and digits. p. 2: clear Hebrew note signed אמבסדור that speaks of writing "in the old code" (בקוד הישן). p. 4: clear note on news passed by
  a code through newspaper articles. No decipherment or key in the file.
- **106471, Jewish Brigade letters, 6 pages:** pp. 2, 4, 6 and parts of 3 and 5 viewed: clear Hebrew, at most cover words. Not ciphertext on the parts seen.
- **106003, Etzel headquarters 1947, 71 pages**, cover "התכתבות בצופן": viewed at least in part pp. 2-4, 6-9, 11-12, 15-16, 19, 24, 27, 33, 37, 42, 48, 51, 53, 58-59: clear
  Hebrew with business and family cover language, no enciphered words. On pp. 33 and 37 a reader has underlined single words and drawn slashes between them (p. 37 with the English note
  "to that effect"): either a translator's marks or a message hidden in chosen words. Not settled. The other pages were not viewed, so the catalogue's "three letters in cipher" may still be there.
- **110911, Delek aid lists, 18 pages: REAL CIPHERTEXT, pp. 12-18.** Cover sheet p. 11: "enciphered list of Haganah men who act against Etzel men". Typed, headed 931, lists
  "בלט 1" (addresses checked) and "בלט 2" (not checked), continuing over several sheets. Each numbered entry has an enciphered personal name in quotation marks, and enciphered street names in
  the text; house numbers, ages, jobs and descriptions are in clear. Roughly 70 names (not counted exactly). Pages 12, 15, 17 viewed, 13, 14, 16, 18 only as thumbnails. No key seen.
  Whether the published Delek key (above) fits was not tested.
- **111361, Battalion 5, 21 pages:** pp. 4-5, 8-9, 11, 13, 17, 20 viewed: pay and membership tables; the "names in cipher" are first names set against four-figure serial numbers. Not
  ciphertext on the parts seen. Page 12 still to be looked at (given to the viewing agent).
- **55528, Isaac Gurion personal file, פ 50-5, "instructions for hidden writing by means of a cipher", African camps, 1 Oct 1944 - 31 Dec 1948:** the record has no PDF; it must be ordered from the
  archive. Possible key to 116240, not seen.

## Auction houses and archive portals in Chrome, main session, 2 Jan 2027

| source | terms | result |
|---|---|---|
| Kedem (64,158 lots) | cipher 4, secret code 4, encrypted 2, cryptic 11, צופן 4, כתב סתרים 16: titles of nearly all read. "coded" 51 and "secret script" 63: only about the first ten titles of each read | see below |
| Kestenbaum (29,475 lots) | cipher 2, secret code 2, encoded 1, atbash 2, undeciphered (first title only), "secret writing" and "in code" (first title only), coded / cryptic / cryptogram (first 24 titles; loose matches on "code" and "crypto-Jew") | see below |
| Israel State Archives catalogue | צופן | answers "Forbidden" in Chrome too; not pursued |
| JDC Archives | - | down for maintenance on 2 Jan 2027; retry |
| old.zionistarchives.org.il | - | blocked by the browser (ERR_BLOCKED_BY_CLIENT); not pursued |

- **Joseph Perl, draft for a parody of Bratslav Hasidism, 1816-1818 (Kedem sale 9, lot 464; sold, owner unknown). REAL HEBREW CIPHERTEXT, NOT OPEN.** Image seen: about ten lines of
  enciphered Hebrew and a cipher Star of David; on the facing page two cipher alphabets (pairs and triples of letters, apparently albam and ayak-bakhar), and a clear text with a clear star that
  look like the plaintext. The pairing of the two was not tested. Kedem says it was printed, with changes, from another manuscript, and was examined by Jonathan Meir.
  Image: https://files.kedem-auctions.com/files/Sale9-public/464.jpg . No hit for Perl in the repository.
- **Nes Tzionah (Volozhin) letter to Moshe Mordechai Epstein, Iyar 1889 (Kedem sale 108, lot 149):** "makes use of internal codes of the society". Probably cover words; that letter's image not looked for.
- **Bechinath ha-Olam, Soncino 1484 (Kestenbaum sale 74, lot 25):** "manuscript cipher on f. 5r". The only photo online is another page. Nature, length and script unknown; owner unknown.
- **Montefiore calendar, Ancona 1811 (Kedem sale 25 lot 10, earlier sale 6 lot 523):** unexplained numbers on the twelve month pages; an expert consulted by Kedem thought them "some kind of cipher".
  Month names in Italian. Images not studied. Not Hebrew ciphertext; possibly lottery or calendar numbers (my guess).
- Bacau tailors' notebook, 1832: a signature thought to be a disguised name ("Gilgul Baruch ben Eliezer"). Not a cipher text.
