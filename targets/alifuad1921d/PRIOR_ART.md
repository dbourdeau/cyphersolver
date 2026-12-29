# Prior-Art Search for Key D (`alifuad1921d`, Catalogue 6913 and 6912)

Search date: 28 December 2026 (`prior_solution.exists = "unknown"` because offline Turkish archives, physical correspondence editions, and TNA HW 12 could not be checked online).

## 1. Cryptologic Catalogues, Repositories, and Polish Archival Literature

- **Cyphersolver catalogue and repository (`6913`, `6912`, `I.301.8.658`):** Both `6913` (CAW-WBH I.301.8.658/1 pp. 11-12, Trebizond no. 434 of 5 July 1921; misprinted in the catalogue as `nr 484` and `968/w`) and `6912` (p. 9, Angora no. 12427/2729 of 2/3 July 1921) are open entries with no key or decipherment in the repository. Sibling targets `alifuad1921` (Key B, Feb-Mar 1921, PR #1978) and `alifuad1921a` (Key A, Mar-Apr 1921) use distinct three-digit tables over digits 1-9.
- **Full 456-page inspection of CAW-WBH `I.301.8.658` parts 1-3 (`658_1.pdf` 140 pp., `658_2.pdf` 140 pp., `658_3.pdf` 176 pp.):** Every page was visually checked on contact sheets. No Polish Cipher Bureau worksheet, decipherment, second reception, or third Key D intercept exists in file 658.
- **Independent blind Key D fit on PR #1978 (`yrasool`, 28 Dec 2026, 17:43Z):** Before our Key D table was posted, GitHub contributor `yrasool` posted an 18-group blind machine fit of Key D on #1978; **12 of 18** compared groups agree with our settled 28-group table (vs 20,000 random shuffles of those 18 values: mean 1.443, max 7, `0/20,000` reaching 12). Credited in `NOTES.md` and `profile.json`.
- **DECODE database (`https://cl.lingfil.uu.se/decode/database/record/search`, 6 queries):** positive control `Ramanacoil` returned record `1564`; queries for `I.301.8.658`, `Trabzon`, `Trebizond`, `Ali Fuad`, and `Tuapse` returned **0 records**.
- **DataCite / Zenodo (`https://api.datacite.org/dois`, 4 queries):** queries for `alifuad1921`, `I.301.8.658`, `Turkish cipher 1921 Moscow`, and `6913 Trabzon cipher` returned **0** Turkish cipher deposits.
- **Cryptiana (Satoshi Tomokiyo), George Lasry's lists, and Polish print index (Nowik 2004/2010, Pepłoński):** checked for Turkish 1921 / Ankara / Trabzon / CAW 658 (`6913`, `6912`, `961/w`, `962/w`, `434`, `12427`); **0 hits**.

## 2. Google Books Public Atom Feed (`https://www.google.com/books/feeds/volumes`, 14 sequential queries)

1. Positive control: `"Moskova Hatıraları" Cebesoy` -> HTTP 200, 5 hits (confirms live index, incl. Cebesoy 1982 `hjTWAAAAMAAJ`, 2002 `oxlM0AEACAAJ`).
2. `"Doktor Raik" Tuapse` -> 5 unrelated hits.
3. `"Raik Efendi" Trabzon` -> 5 hits (19th-century *Trabzon Vilayeti Salnamesi* and Ahmed Lütfi, unrelated).
4. `"3. Kafkas" Raik` -> 1 unrelated hit.
5. `"Tuapse" konsolosluğu 1921` -> 5 hits (incl. *Türk İstiklâl Harbi* `H047-rhUV6sC`, *Dışişleri Bakanlığı Yıllığı* `TTQ5AQAAIAAJ`, *Atatürk'ün Bütün Eserleri* `90lpAAAAMAAJ` noting Tuapse Consul Sabri Bey; no verbatim text of 6913).
6. `"Tuapse" şehbenderliği 1921` -> 5 hits (incl. *Osmanlı İmparatorluğunda İnkılâp Hareketleri* `TXI6AQAAIAAJ` citing Yusuf Kemal telegram of 10 July 1921, *Akademik Araştırmalar Dergisi* `BV4MAQAAMAAJ` citing ATASE Kls. 993 / Tuapse Consul Sabri Bey; no text of 6913).
7. `Cebesoy "Temmuz 1921" Tuapse` -> 5 hits (incl. *Milli Mücadele Yıllarında Ankara-Moskova İlişkileri* `hj5pAAAAMAAJ` discussing Halil Pasha and Tuapse in July 1921; no text of 6913).
8. `"Muhasebe-i Umumiye" Moskova 1921` -> 5 unrelated hits.
9. `"Maliye Vekaleti" "Ali Fuat" 1921` -> 5 hits (TBMM debates and biography, no text of 6912).
10. `ATASE "1167" Tuapse` -> 1 hit: *The Young Turk International* (`8JrTEQAAQBAJ`, Dec 2026), citing **ATASE İSH 1167-120** ("Intelligence Report (Tuapse) to the General Staff (Ankara), July 9, 1921") and Tuapse Consul Sabri Bey — same ATASE box 1167 and week as 6913, not the 5 July Trabzon text.
11. `"Şevket Seyfi" Trabzon 1921` -> 5 hits (incl. *Millî Mücadelede Trabzon* `qzhpAAAAMAAJ` naming Seyfi Bey in Trabzon, 1921; no text of 6913).
12. `"I.301.8.658" turecki` -> 0 hits.
13. `Nowik "szyfry tureckie" OR "tureckich"` -> 5 unrelated hits.
14. `"Moskova Büyükelçiliği Dönemi Yazışmaları" Tuapse` -> 3 unrelated hits.

## 3. Secondary Historical Parallels Checked Online (No Verbatim Plaintext of 6913 or 6912)

- **Yunus Yılmaz (31 Dec 2019, `https://www.utkugazetesi.net/?Mkl=1115440&Syf=22`, checked directly via read-only HTTP 200 fetch on 28 Dec 2026):**
  - Note 16 cites Enver Pasha's letter from Moscow to Naciye Sultan dated **27 July 1921**, published in Murat Bardakçı (ed.), *Naciyem, Ruhum, Efendim…* (İstanbul: Türkiye İş Bankası Kültür Yayınları, April 2016, p. 247), stating that Raik Bey arrived from Tuapse as a fugitive (*firari olarak*) alongside İsmail Hakkı Bey.
  - Note 18 cites **ATASE, Kutu No: 1167, Gömlek No: 122, Belge No: 2-3** (telegrams dated 27 June 1921 and 3 July 1921) reporting that Captain Raik Efendi (*Yüzbaşı Raik Efendi*) in Trabzon fled (*firar edip*) and crossed to Tuapse, where he met frequently with Halil Pasha and Enver Pasha's associates; note 22 identifies the same officer from Ali Fuat Cebesoy's *Millî Mücadele Hâtıraları* as *Trabzonlu Doktor Yüzbaşı Raik*.
  - **Limits of this parallel:** Both the 27 July 1921 letter and ATASE 1167-122-2/3 are known here at second hand through Yılmaz (2019); neither *Naciyem, Ruhum, Efendim…* nor the offline ATASE folder was inspected directly, Yılmaz does not name the 11th or 7th Regiment or print the 5 July 1921 telegram no. 434 (`6913`), and external history was not used to unbracket any damaged cipher group (`[?Captain] [?Doctor] Rai[-]k Efendi` remains bracketed).
- **3rd Caucasian Division (7th and 11th Regiments) and Col. Şevket Seyfi (Düzgören):** Coşkun Topal (*Millî Mücadele'de Türk-Rus İlişkileri*, pp. 32-34) and TÜBA (*Millî Mücadele Döneminde Trabzon*, p. 113) document the 3rd Caucasian Division (including its 7th and 11th Regiments) moving west from Trabzon in spring 1921 and Col. Şevket Seyfi (Düzgören) holding command at Trabzon (`commandant de division de trebizonde seifi`).
- **Ankara Ministry of Finance (`6912`):** No online archive or edition prints telegram no. 12427/2729 of 2/3 July 1921.

## 4. Unchecked Offline Sources (`prior_solution.exists: "unknown"`)

- Turkish Military History Archive (**ATASE İSH**, especially box 1167, folders 120, 122, and 130) — offline only; likely holds contemporary Ottoman clear copies or Ankara decrypts of Trabzon-Tuapse-Moscow traffic of July 1921.
- Turkish Presidential / Ministry of Finance archives and **TİTE** archive, plus physical editions of **Aslan & Toker (2015)** (*Ali Fuat Paşa'nın Moskova Büyükelçiliği Dönemi Yazışmaları*, 2 vols.), **Bardakçı (ed., 2016)** (*Naciyem, Ruhum, Efendim…*), and **Cebesoy** (*Moskova Hâtıraları*, 1955/1982/2002).
- UK National Archives (**TNA HW 12**, GC&CS diplomatic decrypts of 1921) — offline only.
- Other CAW-WBH files outside `I.301.8.658` parts 1-3 (all 456 pages of 658/1-3 were inspected).

**Lists of the WWI Cipher Repository, 28 December 2026 (after the readings were finished).** The pages for [CAW-WBH I.301.8.658](https://www.ww1ciphers.com/messages/non-german-unidentified/x-soviet-radiograms-in-polish-military-files-i-301-8-658) and for the [Turkish delegation in Moscow, 1921](https://www.ww1ciphers.com/messages/turkish-moscow-delegation-1921/x-turkish-radiograms-moscow-angora-1921) do not list the telegrams read here.
