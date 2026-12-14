# BOA unread ciphertexts: open-literature lane (2 Dec 2026)

Research only. Output of one Claude Code agent session. PDFs and text extractions are in `raw/`.
Already done elsewhere and not repeated: `../../sweep_2026-11-30_arabic_literature/README.md` (Bingöl SDÜ 56, Vakanüvis 7,
Humanitas 10; Karabacak Yılmaz TTK 2023).

## Log (appended as the work went)

### 1. Bingöl and Pınar, Tarih İncelemeleri Dergisi 36/1 (2021) 1-19, DOI 10.18513/egetid.974589
URL https://dergipark.org.tr/en/download/article-file/1892425 (`raw/dp_1892425.pdf`, 19 pp., English).
Result: **no cipher document, no plate, no decipherment.** The article is on capitulations and courier immunity. Its cipher
content is narrative only (Bailo Girolamo Marcello expelled 1492; the dragoman Colombina teaching Venetian decipherment 1566; a
French ambassador's seized letters), all from printed literature. The BOA (cited as COA) shelfmarks are all on couriers and
road orders, none a cipher document: AE.SMHD I/64, 4159; A.}DVN.DVE 1-43 and 14-34; DH.EUM.SSM 1-51; C.HR 182-9063;
HAT 44-2213, 140-5808, 169-07179; İ.MVL 286-11331. No items for the table.

### 2. Bingöl's two Cryptologia papers: no open copy
- "Methods for encryption in early 19th-century Ottoman diplomatic correspondence", Cryptologia 46/6 (2022; online 20 May 2021) 498-524,
  DOI 10.1080/01611194.2021.1919943.
- "The changes in Ottoman diplomatic cryptography and its methods during the 19th century (1811-1877)", Cryptologia 47/6 (2023; online
  10 Aug 2022) 541-569, DOI 10.1080/01611194.2022.2092916.
Unpaywall: `is_oa: false`, no OA location, for both. Semantic Scholar: abstract only, no PDF. Anadolu repository
(acikerisim.anadolu.edu.tr): connection refused to curl and WebFetch (193.140.22.141:443); the search-engine snippet of the record says
"restrictedAccess". Crossref deposits references as DOIs/unstructured strings (saved `raw/cr_*.json`); no shelfmarks in them.
Abstracts (Semantic Scholar, `raw/s2_*.json`): the 2021 paper covers "early applications of official Ottoman cryptography ... which began
in the year 1797 ... in the light of encrypted archive documents"; the 2022 paper covers 1811-1877, chargés d'affaires after 1811 and the
re-appointed ambassadors after 1834, "in the light of encrypted documents found in Ottoman archives".
Both papers are about systems whose keys Bingöl has (he prints key tables); nothing in the abstracts names an unread document.

### 2b. Bingöl's book (new, not open)
Sedat Bingöl, *Osmanlı Resmî Yazışmalarında Şifreler ve Kodlar (Osmanlı Kriptografisi 1798-1877)*, Türk Tarih Kurumu, Ankara 2025,
232 pp., ISBN 9789751760951. Not online. Contents known from the review by Mustafa Yeni, Alınteri Sosyal Bilimler Dergisi 9/2 (2025)
367-372 (https://dergipark.org.tr/en/download/article-file/4984735, `raw/dp_4984735.pdf`): 104 figures and 34 appendices of cipher
documents ("34 tane ek verilerek, eserde geçen şifreli yazışmaları örneklerle açıklamış"). The review names, without shelfmarks:
- two 18th-century cipher documents, "the first used in the public sphere": one on the corruption of tax collectors (haraçgüzar), one a
  submission (arz) to the Grand Vizierate from Azmi Efendi, envoy to Prussia [Ahmed Azmi, Berlin 1790-92];
- an enciphered notice to Ahmed Paşa, serasker of Erzurum, on Iranian tribes;
- five cipher letters of İbrahim Atıf (Afif) Efendi, ambassador in Vienna, with code words "kamer" and "sertan" identified;
- the numbered cipher keys given to the resident ambassadors 1794-1811 (Vienna, Berlin, Paris); change from 4-digit to 3-digit groups;
- keys of the post-1834 ambassadors; a monoalphabetic cipher sent to Âli Paşa at the 1855 Vienna Conference;
- Vigenère and homophonic systems; 2-digit Latin-alphabet ciphers of the Foreign Ministry;
- code books of the Paris and London embassies, one Paris book of 10,000 words ("oldukça nadir");
- the first internal cipher: Süleyman Efendi, envoy to Iran, 1816, on Said Paşa, governor of Baghdad, "şifreli belgenin transkripti yapılmıştır";
- "XIX. yüzyılın son çeyreğindeki yüzlerce kod defteri" (hundreds of code books of the last quarter of the 19th century).
Everything the review describes is read by Bingöl or by the Ottoman office. The book is the place to look for shelfmarks of key books.

### 3a. BOA fond guide: fonds that hold cipher material
Sources: *Başbakanlık Osmanlı Arşivi Rehberi*, 4th ed., Yayın Nu 147 (İstanbul 2017), https://www.devletarsivleri.gov.tr/cdn?fileId=173
(`raw/boa_cdn173.pdf`, cited "R2017" with printed page) and the earlier ed., Yayın Nu 108 (2010), https://www.devletarsivleri.gov.tr/cdn?fileId=134
(`raw/boa_cdn134.pdf`, "R2010"). Both open by curl, no login. (`cdn?fileId=174` downloads as a damaged 24 MB PDF, not readable.)

| Fond code | Full name | Dates | Size | What it holds | Guide |
|---|---|---|---|---|---|
| DH.ŞFR | Dahiliye Nezâreti Şifre Kalemi Belgeleri | files 39-108: AH 1332-1340 / 1914-1922; files 109-668: Rumi 1293-1335 / 1877-1919 | 73 + 560 files (R2017); "20.640 vesika", 10 catalogue vols., cat. nos. 656-662+ (R2010) | "Umumiyetle Dahiliye Nezâreti'ne 'şifre' ile çekilen telgrafların asıllarını hâvidir" (originals of telegrams sent in cipher). The Şifre Kalemi became a separate office in 1914. The hall (office decipherment) is normally written on the sheet. | R2017 p. 228; R2010 p. 375 |
| A.}d nos. 1049-1058 | Sadâret Defterleri: "Şifre (Miftah, Kullanma Kılavuzu vb.)" | AH 1309-1322 / 1891-1905 (R2017); R2010 gives 1330-1338 / 1911-1920 for the same numbers, labelled A.MKT.UM | 10 registers | cipher keys and instructions for use | R2017 p. 117-118 list; R2010 "ga" |
| A.}d nos. 1059-1575 | Sadâret Defterleri: "Şifre Defterleri" (BEO Sadâret Defterleri Kataloğu no. 592, special nos. 1-517) | AH 1293-1338 / 1876-1920 | **517 registers** | cipher and code books of the Grand Vizierate. Bingöl (Vakanüvis 2022, n. 16) says BOA holds "500'den fazla şifre ve kod defteri" under titles such as "Bâb-ı âli'ye mahsus şifre defteri", "Şifre miftâhının tarifname defteri"; he cites A.d. 1060 (1881 code book, 66 ff., 10,000+ words), 1061, 1071, 1072, 1074, 1084, 1112, 1128, 1129, 1131, 1153, 1154, 1158, 1173, 1178, 1181, 1186, 1187, 1190, 1194, 1200, 1201, 1202, 1520 | R2010 "gb. Şifre Defterleri"; R2017 list p. 117-118 (the row label for 1059-1575 is lost in the PDF text) |
| BEO defters 690-705 | "Sadâret'e Gelen Şifre Telgrafların Kayıt Defterleri" | AH 1322-1329 / 1904-1911 | 16 registers | registers of cipher telegrams received at the Grand Vizierate (register copies, i.e. deciphered text or summaries; not checked) | R2017 BEO defter list |
| MİL.E.d no. 10 (R2010) / no. 11 or 12 (R2017 list, numbering garbled in the text layer) | Millî Emlâk'tan Devralınan Defterler: "Osmanlı Devleti'nin Paris Sefareti'ne Ait Şifre Defteri" | undated in the list | 1 register | code book of the Paris embassy (probably the 10,000-word Paris nomenclator of 1871 that Bingöl calls rare; not confirmed) | R2010 p. 255; R2017 |
| Y.PRK.ŞFR | Yıldız Perakende Evrakı, Şifre Odası | not stated | not stated | listed only in the abbreviation table of R2010 (p. 505); no catalogue description. The Mabeyn had a "Şifre Odası" (R2017 p. 205) | R2010 |
| Y.PRK.PT | Yıldız Perakende, Posta ve Telgraf Nezâreti Maruzâtı | AH 1293-1331 / 1876-1913 | 24 files (3,524 documents in R2010, 1876-1898) | includes papers of the "Hanya Şifre Memurluğu" | R2017 p. 210 |
| Y.EE | Yıldız Esas Evrakı | AH 1250-1337 / 1835-1918 | 180 files | keys and cipher telegrams of special missions (Bingöl: Y.EE 171-43 key; 163-20, 176-75 to 176-81, 176-139, 176-145, 176-146) | R2017 p. 203 |
| Y.EE.d | Yıldız Esas Defterleri | 1215 registers | | Y.EE.d 318 = Bucknam code 1904 (Bingöl) | R2017 |
| Y.EE.KP | Yıldız Esas, Kâmil Paşa Evrakı | | | "şifreleri çözülmüş telgraflar" (deciphered telegrams) of Kâmil Paşa as governor of Aydın | R2017 p. 203 |
| Y.PRK.ASK | Yıldız Perakende, Askerî Maruzât | | | Bingöl: 39-100 is a key grid | R2017 |
| HR.SFR.3 | Hariciye, Londra Sefareti | 1836-1924 | 731 files | embassy papers, incl. cipher telegrams and the 1877 London nomenclator (per Bingöl) | R2017 p. 234 |
| HR.SFR.4 | Hariciye, Paris Sefareti | 1848-1877 | 301 files (Bingöl cites file 984, so the series has since grown) | Bingöl: HR.SFR.4 984-1, 984-2 = Paris 1871 nomenclator | R2017 p. 235 |
| HR.SFR.1 / .04 / .20 | Petersburg / Sofya / Tahran Sefareti | 1851-1897 / 1880-1934 / 1840-1923 | 120 / 929 / 134 files | embassy papers | R2017 p. 234 |
| HR.ŞFR | Hariciye Nezâreti Şifre Kalemi | not in either guide edition | unknown | classified after 2017; Bingöl cites "HR. ŞFR 3. 55-28" ("Chiffre télégraphique primitif", London) | Bingöl, Vakanüvis 2022 n. 7 |
| A.AMD / A.AMD.d | Âmedî Kalemi | | | "elçilerinden gelen raporların şifreleri burada çözülür" (ambassadors' cipher reports were deciphered in this office) | R2010 |
| HAT | Hatt-ı Hümâyûn | | | pre-telegraph cipher despatches with interlinear or attached hall (Bingöl, Humanitas 2022) | |
| DH (general) | Dahiliye Nezâreti defterleri | | | "şifre anahtarlarının yazılı bulunduğu Şifre Defterleri" (R2010 p. 367) | R2010 |

Not found in either guide: BEO.ŞFR, DH.KLM as a cipher fond.

### 3b. Örs 1964: two symbol-cipher scrolls in the Topkapı Palace Archive (best find so far)
Hayrullah Örs, "Topkapı Sarayı Arşivinde Bulunan Şifreli İki Vesika", Belleten 28/109 (1964) 85-87 + 3 plates.
https://belleten.gov.tr/tam-metin-pdf/3408/tur (`raw/belleten3408.pdf`, 8 PDF pages; renders `raw/ors1964_p*.png`).
- Two paper scrolls, 13 x 66.5 cm (no. 1) and 13 x 55 cm (no. 2), found among foreign-language papers in the Topkapı Sarayı library;
  no. 1 endorsed in ta'lik "Hatt-ı acib-i feylesofi". **No shelfmark is printed** ("1 numaralı", "2 numaralı" only); the Topkapı archive
  is now BOA TS.MA.e, number unknown.
- Cipher: monoalphabetic, 27 invented symbols for the Arabic letters, written right to left, with madda and shadda marks kept, the word
  "Beyit" in clear. Örs solved it by frequency (Poe's Gold-Bug method; "Allah" was the entry).
- Document A (Turkish, the well-preserved one): a secret inspection report to the Padishah on falsified figures in the harac registers.
  Plate (PDF p. 5, "Metni verilen gizli denetleme raporu"), full reading printed p. 87. **Read.**
- Document B (Persian, "Padişaha sunulan farsça övgü", plate PDF p. 6, about 33 lines): Örs says it holds only prayers and praise, and
  deliberately does not print the reading: "Farsça vesikanın okunmasını, merak edenlerin kendilerine bırakıyorum; alfabe elde olduktan
  sonra bu, biraz da eğlenceli olur sanırım." **Ciphertext in plate, key printed, no published reading.**
- Key: plate PDF p. 7, "Şifrenin çözümü" (27 signs with Arabic-letter values).
- Date: not given by Örs (he wonders whether the sultan was Mustafa III). Bingöl's 2025 book treats the harac report as one of two
  18th-century cipher documents (review by Yeni 2025); no reading of the Persian piece is reported there.
- Örs: "şimdiye kadar elimize bu iki vesikadan başka geçmedi" (no other document in this cipher had turned up).

### 3c. Other publications checked (all read, or not cipher documents)
- İ. H. Uzunçarşılı, "Âmedî Galib Efendinin Murahhaslığı ve Paris'ten Gönderdiği Şifreli Mektuplar", Belleten 1/2 (1937) 357-448
  (`raw/belleten526.pdf`): Galib Efendi's cipher despatches from Paris 1802-03, digit cipher plus one in "hurûf-ı cifriye"; two plates of
  ciphertext at the end; all deciphered by the Porte at the time ("hükümet merkezinde açılıp yazıya çevrilerek ... Selim III'e arz") and
  printed. BOA copies cited by Karagöz and Bademci, GTTAD 6/11 (2024) 141-160, n. 57: HAT 163/6791, HAT 169/7217. **Read.**
- Keshif 4/1 (2026), Vergili: Y.PRK.ASK. 232-23, Mehmed Zeki Paşa's "Şifre" telegram of 22 Aug 1905; full transcription. **Read.**
- Bozkurt, AAM Dergisi 35/1 (2019): NILI in DH.ŞFR; a 20-part cipher telegram from Jerusalem, Dec 1917, content summarised. **Read.**
- Güllü, Belleten 84/301 (2020) 1175-1218: DH.ŞFR 47/291, 76/87, content quoted. **Read.**
- Kurnaz Şahin, Belleten 89/315 (2025), Beyoğlu censorship: mentions a 117-word cipher telegram to the Papal delegate held up by the
  censor; an administrative episode, no ciphertext and no shelfmark of the telegram itself. Not an item.
- *Arşiv Belgelerine Göre Osmanlı'da İstihbarat*, BOA Yayın Nu 148 (2017), https://www.devletarsivleri.gov.tr/cdn?fileId=174 (62 MB,
  `raw/boa_cdn174.pdf`): 138 documents with facsimiles. Cipher content: no. 131, a circular on grading cipher correspondence ("Gayet
  mahremdir. Bizzat hallolunacaktır", p. 384), and a photo caption "Üzerinde şifreli evrak çıkan Samatyalı meyhaneci Kirkor Ohannes",
  BOA FTG. f 529. No facsimile of an unread ciphertext. The facsimiles were not viewed page by page (text layer searched only).
- İsmailoğlu Kacır, Avrasya İncelemeleri Dergisi 5/1 (2016) 1-84, Hammer in Ottoman documents: mentions an earlier scholar deciphering
  ambassador Rıfat Bey's cipher despatch on Hammer's dismissal, and Hammer asking Istanbul friends for help with cipher texts he could not
  solve (manuscript cipher alphabets, not BOA documents). Not an item.
- Taş, RumeliDE 16 (2019) 328-339, hatt-ı şecerî: manuscripts at Millî Kütüphane, a literary cipher alphabet; no BOA document.
- Karakol Cemiyeti code names (TAD 40/70, 2021; AÜ SBF Dergisi 78/3, 2023): ATASE, not BOA; read.
- Mediterranean Journal of Humanities 7/2 (2017) 183-187: code words of the Tashnak indictment, from a Russian archive file; a code list, not BOA.
- Telegraph-history papers with no cipher document: Çabuk and Yanmaz 2024; Başaran and Demir 2020; Ceran and Kara Pilehvarian 2023;
  Keskin and Sönmez (Çanakkale line); Alaşahan (İTÜ thesis on Lacoine); Altun (Atatürk Üniv. thesis); Şenyurt 2022; Sayın (records not
  transferred to BOA: notes that the Interior Ministry asked provinces for copies of cipher telegrams after a fire; cites DH.ŞFR 665/68, 665/108-113).

### 4. Ben-Bassat, Turcica 46 (2015) 279-299; Ben-Bassat and Halevy, BJMES 45/2 (2018; online 2016) 212-230, DOI 10.1080/13530194.2016.1246240
No open copy. Unpaywall: BJMES `is_oa: false`, no location. Turcica is on Peeters Online Journals (paywalled; DOI not resolved through
Crossref search). Haifa CRIS pages give abstracts only: the Turcica paper "presents and analyzes dozens of enciphered Ottoman telegrams"
on the yishuv (Zionist activity, the Jaffa/Tel Aviv expulsion, the European press, NILI); the BJMES paper analyses "a 17-page enciphered
Ottoman telegram" on the 1917 evacuation of Gaza and Jaffa. Both analyse content, so the telegrams carry their hall. Whether any printed
telegram lacks a decipherment could not be checked. A Hebrew translation of ten telegrams: Zmanim 126 (2014) 52-57.

## Items table (same rows as `items.json`)

| # | Shelfmark | Date | Parties | Cipher | Ciphertext seen | Decipherment | Key | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | unknown; Topkapı archive, Örs "no. 2" (Persian scroll, 13 x 55 cm) | unknown, 18th c.? | anonymous to the Padishah | 27-symbol monoalphabetic, about 33 lines | yes, plate, Örs PDF p. 6 | none published; Örs read it and withheld the text | yes, key plate PDF p. 7 | **unread-ciphertext-seen** |
| 2 | unknown; Topkapı archive, Örs "no. 1" (Turkish scroll) | same | inspector to the Padishah | same cipher | yes, plate PDF p. 5 | printed in full | same | read |
| 3 | A.}d 1059-1575, Şifre Defterleri | 1876-1920 | Grand Vizierate | 517 key and code registers | n/a | n/a | are keys | **key-only** |
| 4 | A.}d 1049-1058 | 1891-1905 (or 1911-1920) | Grand Vizierate | keys and instructions, 10 registers | n/a | n/a | are keys | key-only |
| 5 | MİL.E.d no. 10 | unknown | Paris embassy | code book | n/a | n/a | is a key | key-only |
| 6 | HR.SFR.4 984-1; 984-2 | 1871 | Paris embassy | 10,000-word nomenclator | n/a | n/a | is a key | key-only |
| 7 | HR.ŞFR 3. 55-28 | after 1855 | London embassy | "Chiffre télégraphique primitif", about 100 codes | n/a | n/a | is a key | key-only |
| 8 | Y.MTV. 1-9 | 23 Sept 1877 | Sublime Porte | "Bâb-ı âlinin Miftâh-ı Cedidi", homophonic + 161 codes | n/a | n/a | is a key, printed by Bingöl | key-only |
| 9 | BEO defters 690-705 | 1904-1911 | provinces to Grand Vizierate | registers of incoming cipher telegrams | no | unknown | unknown | not-a-cipher |
| 10 | DH.ŞFR (fond) | 1877-1922 | Interior Ministry | digit-group telegrams, 20,640 docs | fond level | yes in general (hall on the sheet) | A.}d registers | read |
| 11 | HAT 163/6791; HAT 169/7217 | 1802-03 | Galib Efendi, Paris | digit cipher; one in Arabic letters | yes, 2 plates in Uzunçarşılı 1937 | yes, by the Porte; printed | Bingöl, Cryptologia 46 | read |
| 12 | Y.PRK.ASK. 232-23 | 22 Aug 1905 | Mehmed Zeki Paşa to the Mabeyn | "Şifre" telegram | no | yes, transcribed | unknown | read |
| 13 | DH.ŞFR, 20-part telegram from Jerusalem | 24-25 Dec 1917 | mutasarrıf İzzet | cipher telegram | no | yes | unknown | read |
| 14 | DH.ŞFR. 47/291; 76/87 | 1914; 1917 | Interior Ministry circulars | cipher telegrams | no | yes | unknown | read |
| 15 | FTG. f 529 | c. 1915 | Kirkor Ohannes of Samatya | "şifreli evrak" seized on him | no (photo of the man) | unknown | unknown | unread-ciphertext-not-seen |
| 16 | Bingöl 2025 book, 34 appendices (shelfmarks unseen) | 1790s-1877 | Azmi Efendi, İbrahim Atıf Efendi, Süleyman Efendi, Âli Paşa | digit ciphers, codes | no (book offline) | yes | yes | read |
| 17 | ATASE ATAZB K:20 G:206 (not BOA) | 1920 | Karakol Cemiyeti | cipher telegrams, code names | in article | yes | unknown | read |

Carried over from the 30 Nov sweep and still the only *telegraph-era* unread items known from print: DH.ŞFR 114-25 and 114-44
(ciphertext seen; key = A.d. 1060) and the Y.EE Tahkik Heyeti telegrams (ciphertext not seen; key Y.EE 171-43 printed).

## Routes tried

| Query / route | Source | Result |
|---|---|---|
| Bingöl and Pınar 2021 | DergiPark PDF 1892425 by curl | read in full; no cipher document |
| Bingöl Cryptologia 46 and 47 | Unpaywall, Semantic Scholar, Crossref APIs | no OA copy; abstracts and reference lists saved |
| same | acikerisim.anadolu.edu.tr (DSpace) | connection refused (curl exit 000; WebFetch ECONNREFUSED 193.140.22.141:443) |
| Bingöl book 2025 | review on DergiPark (4984735) | contents summarised; book not online |
| DergiPark site search `"şifreli telgraf"` | curl | redirected to `/tr/search/verification` ("Arama Doğrulama", a human-check page). Not attempted further. Use WebSearch or Chrome with the user |
| BOA Rehberi 2017 / 2010 | devletarsivleri.gov.tr `cdn?fileId=173`, `134` by curl | open; fond table above |
| BOA "Osmanlı'da İstihbarat" 2017 | `cdn?fileId=174` | open (first download truncated at 24 MB; second complete, 62 MB); text searched |
| WebSearch: Düzcü 2016; "çözülememiş/halledilememiş" telgraf; "şifre miftahı/anahtarı/defteri" HR.ŞFR DH.ŞFR; Osmanlı kriptoloji tez; Şifre Kalemi; Y.PRK komite şifre; Ottoman cipher telegram undeciphered; elçilik şifre III. Selim; Tepedelenli/1821 şifreli mektup; komitacı şifreli mektup TFR; Eflak/Boğdan/Kırım şifreli TS.MA.e; İstihbarat book; HistoCrypt Ottoman; Teşkilat-ı Mahsusa şifre; Ben-Bassat x2; Çelebioğlu şifre alfabeleri; "şifresi çözülemeyen"; "hall olunamadı" HAT; Abdülhamid istihbarat tezi şifre; Karabacak Yılmaz; "Hatt-ı acib-i feylesofi"; HR.ŞFR/Y.PRK.ŞFR fond | WebSearch (US index) | Örs 1964 and Uzunçarşılı 1937 found; otherwise Bingöl's papers and telegraph history. No publication says a BOA cipher document is "çözülememiş" or "halli yok" |
| Belleten full texts 3408, 526, 2832, 3799, 1471 | belleten.gov.tr `tam-metin-pdf/<id>/tur` by curl | open; old volumes have a garbled OCR layer (Turkish letters as `~`) |
| Keshif (Vienna) issue and article PDFs | journals.univie.ac.at by curl | open; one 1905 cipher telegram edition (read) |
| ISAM article PDF (permanent embassies and cipher correspondence) | makale.isam.org.tr bitstream | HTTP 403 to curl; not read |
| Hacettepe thesis, Gör, "II. Abdülhamid Döneminde Osmanlı İstihbarat Ağı" | openaccess.hacettepe.edu.tr | JS-only DSpace shell to curl; not read |
| Niğde ÖHÜ repository bitstream | acikerisim.ohu.edu.tr | no connection (000) |
| SALT Research hit | archives.saltresearch.org | unrelated personnel record |
| YÖK Tez | web search only | no thesis on Ottoman cryptography surfaced; YÖK's own search not tried (form-based) |
| Komitadji (Bulgarian/Armenian) seized cipher letters, Crimean/Wallachian/Moldavian cipher letters, intercepted Greek/Russian/Venetian/Phanariot cipher letters, Ali Pasha, Mehmed Ali | WebSearch, Turkish and English | nothing found in print that images or cites such a BOA cipher document |

## Not reached

1. Bingöl's 2025 TTK book (34 appendices, 104 figures): the place where shelfmarks of the 18th-century pieces (Azmi Efendi's arz; the
   harac report, i.e. Örs's scroll, with its present TS.MA.e number) should be printed.
2. Both Cryptologia papers and both Ben-Bassat papers: paywalled.
3. Çelebioğlu 1988 ("Kültür ve Edebiyatımızda Şifre Alfabeleri", İÜ seminar volume, pp. 19-33 and plates 239-253): not online.
4. Turan, Belleten 32/126 (1968) 247 and the Tukin/Turan Hammer articles: not opened.
5. The facsimile pages of the BOA İstihbarat volume were not viewed one by one.
6. Gör's Hacettepe thesis and the ISAM article on embassy communications.
