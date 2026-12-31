# Lane pilsudski: Jozef Pilsudski Institute of America, New York (24 Dec 2026)

## Finds
- **Ready (1):** 701/4/4, p. 127. Col. Matuszewski, attaché in Rome, to the General Staff, no. 728, 12-13 May 1926: 14 five-figure groups, sent twice. The file's own list (p. 2, item 48)
  calls it "depesza nieodszyfrowana". Tests in `matuszewski/test.py`.
- **Read here, held:** 701/2/1, pp. 128-135. Stanisław Grabski, Warsaw, to the Polish National Committee, no. 12, 22 Dec 1918, about 3,630 letters. French in simple substitution, recovered from the
  ciphertext alone (`grabski/ct.txt`, `mono.py`, `decode.py`, `reading_raw.txt`). The reading is raw: one sheet is handwritten and has doubtful letters. Prior print not settled:
  Polskie Dokumenty Dyplomatyczne 1918 (PISM) was not opened. It may help catalogue 1890 (dispatches of the Committee's cipher section); that was not tested.
- The other ciphertexts lie beside their clear text (`held.json`). The Paderewski systems of 1919 (2/56) may help 1892 and 2195; not tested.

- **Solved here before the vet-only rule arrived (24 Dec 2026, about 20:26):** only the Grabski dispatch above. The structure tests on the Matuszewski telegram (`matuszewski/test.py`) also predate it;
  they recovered no key and no text. No solver was run after the rule.

## Why most of fonds 2 gives nothing
From mid-1919 the Cipher Bureau's copies carry "Deszyfrował, oryginał zniszczył" (deciphered, original destroyed), for example 2/17 pp. 251, 294, 303, 356, 357 and 2/46 p. 222. "Telegram szyfrowy" in the
titles then means a clear copy on a printed form. Raw ciphertext survives mainly from Dec 1918 to spring 1919.

## Terms and robots.txt (read before the first image)
- archiwa.pilsudski.org/robots.txt: 404 (none). www.pilsudski.org/robots.txt: only Joomla system folders disallowed.
- Copyright statement (www.pilsudski.org/pl/120-zbiory/archiwum-online/209-deklaracja-praw-autorskich): material online is open to all for personal and
  scholarly research and teaching; one copy (printed or electronic) may be made without prior permission, with attribution. No commercial use, republication or
  installation on another server without written permission. Nothing on automated access or AI. Reading-room terms (using-the-archive) concern on-site use.
- So: lane open. Images stay in the scratchpad, none may be put on our site without written permission. Citation form: "[title and date], courtesy of the
  Jozef Pilsudski Institute of America, obtained from www.pilsudski.org".

## Route
- `inwentarz.php?nonav=0&nrar=701&nrzesp=<fonds>` lists folders; `teczka.php?nonav=0&nrar=701&nrzesp=<fonds>&sygn=<folder>` lists every document with title and page numbers;
  `skan.php?nrar=701&fondpath=701-002&folderpath=701-002-003&pic=701-002-003-107.jpg` is the page (about 1600 px high).
- One downloader, 3.1 s between requests, generic User-Agent. Some pages return an empty file (0 bytes).

## Keys: cipher filed with its decipherment (for other targets)
All in fonds 2 (Adiutantura Generalna Naczelnego Wodza):
- 2/2 p. 74: **a key sheet without ciphertext**, "Klucz 1 Ł", Capt. Łapiński, Poznań region, late December 1918 (filed among his reports of 26-31 Dec). The alphabet stands round a square, clockwise
  a k m s r ą c u l b e f n t ł g ę o d h z ó p w i j y; each letter is replaced by the third one after it (a = s, l = f), and nulls are added to short words. His example, Kościanki = rzcbasgra + nulls mos, follows the rule. No message in this key was seen in the pages paged here.
- 2/2 pp. 260-262: Capt. Zwislocki, Budapest, 10 Jan 1919, French, two digits + letter; clear text on p. 262.
- 2/2 pp. 267 (Zwislocki, Budapest, 6 Jan 1919, Polish) and 271 (French mission, Budapest, to Pilsudski, 10 Jan 1919, 'chiffre polonais'): two-digit homophonic, letters written between the lines.
- 11/7 p. 214: Warsaw to Rio, 22 Nov 1931, Mosse commercial code, each word glossed: the legation used Mosse's code.
- 2/3 pp. 107-109: Gen. Rozwadowski, Lwow, 1 Feb 1919, two-digit homophonic; clear text on p. 108.
- 2/3 pp. 111-115: Gen. Romer, Rawa Ruska, 3-5 Feb 1919, two-digit homophonic, letters above the groups, typed clear text p. 111; 2/3 pp. 187-189: Gen. Rozwadowski, Lwow, 25 Dec 1918, two-digit, clear text on p. 190.
- 2/15 pp. 203-208: Lwow, 23 Feb 1919, two-digit, letters written between the lines.
- 2/15 pp. 326-328: Gen. Szeptycki, Wolkowysk, 8 Apr 1919, four-digit code; clear text on p. 326.
- 2/54 pp. 6-20, 48, 153-158 (letters written between the lines, pp. 7-9): Sokolnicki and Wieniawa, Paris, Jan 1919, fraction cipher; clear text beside it.
- 2/56 pp. 76-86, 148 ff.: Paderewski, Paris, April 1919, numbers to 910; clear text beside it.
- 2/56 pp. 194-197, 470-477 (four-digit, letters beside groups), 204-205 (Rozwadowski, Paris, four-digit code); 2/58 pp. 21-22 (Mission militaire, four-digit, 13 Jan 1920): each with its clear text.

## Cribs: translations without ciphertext
- 2/29 pp. 343-382: "complete translations of deciphered correspondence of Russian (anti-Bolshevik) activists", Polish Cipher Bureau (Kowalewski), 16 Sept 1920, 51 pages:
  White Russian diplomatic telegrams Warsaw, Paris, Constantinople, Sevastopol, Taganrog, Belgrade, Bucharest, Nov 1919-Aug 1920, dated and signed.
- 3/1 pp. 28-31 (South-West Front order, 24 July 1920), 3/3 pp. 445-448 (16th Army orders 510/op, 13 Aug 1920), 2/30 pp. 337-339 (Prague to Chicherin, 20 Sept 1920, Russian and Polish),
  2/35 p. 155 (Sevastopol no. 1426, 26 Jan 1921), 2/39 p. 103 (6th Army to Frunze and Chicherin, 25 Jan 1921), 2/38 pp. 159-161 (Riga to Chicherin, 19 Nov 1920).

## Pages seen on contact sheets, no unread ciphertext unless listed under Finds
- Fonds 111 (ESTEZET, intelligence post, New York 1941-45): 111/1 pp. 9, 44, 136, 164-168, 196, 202, 211, 212; 111/2 pp. 127-131; 111/4 pp. 164-169, 182, 189, 246, 255-259, 310-314;
  111/18 pp. 125-127, 133, 140, 141, 153, 164, 169-175, 184-188. Clear copies and paraphrases only.
- Fonds 2 (Adiutantura Generalna Naczelnego Wodza), pages chosen by document title unless a long range shows otherwise:
  - 2/1 pp. 2-6, 125-155, 160-162, 166-179, 181-294, 296-304, 311-328, 330-333; 2/3 pp. 413-419;
  - 2/4 pp. 12-14, 23-25, 33-35, 38-40, 309-316, 348-350, 371-416, 487-488; 2/5 pp. 10, 115, 154-155, 228-232, 277-279, 298-305, 435, 460-462, 482-493, 496-497, 543-544;
  - 2/13 p. 307; 2/14 pp. 4-7, 11-15, 17-49, 56-58, 106-112, 125-128, 157-160, 165, 169, 172-174, 177-182; 2/15 pp. 40, 61-68, 97-99, 104, 128-133, 188, 241-243, 270-273, 282-283;
  - 2/16 pp. 67, 117-118, 121, 123-124, 130-132, 154, 232-239, 248, 250; 2/17 pp. 18-25, 57-62, 251-263, 294, 303, 355-357; 2/22 pp. 14-16, 54-55, 58-59; 2/24 pp. 34-45, 130, 299-301;
  - 2/27 pp. 7-8, 16, 35-36, 61-63, 84-85, 118-119, 164, 194-198; 2/29 pp. 343-394; 2/30 p. 254; 2/33 p. 9; 2/34 pp. 452-453; 2/35 pp. 6-7, 30-31, 72-73, 273-274; 2/36 pp. 36, 237-242;
  - 2/37 pp. 25-26; 2/44 pp. 98, 136-139, 142, 204-206, 524-526; 2/46 pp. 222, 232-233, 255; 2/54 pp. 5, 31-47, 52-53, 62-66, 92, 102-104, 116, 174, 325-326; 2/55 p. 27; 2/105 p. 256.
- Fonds 3: 3/1 pp. 297-300; 3/2 pp. 7-11, 58-71, 169-231 (Riga delegation, Nov 1920-Jan 1921: Cipher Bureau decrypts, originals destroyed), 745-784; 3/3 pp. 5-13.
- Fonds 4: 4/3 pp. 51-52, 80-102 (not 81, 86), 218-261; 4/4 pp. 1-349 (whole); 4/5 pp. 5-23, 27-32, 34-48, 58-89; 4/12 pp. 20-77.
- Fonds 7: 7/1 pp. 106, 281, 320; 7/3 p. 255. Fonds 111 also: 111/19 pp. 44-46; 111/22 pp. 20-23, 74.
- Fonds 11 (Legation in Rio de Janeiro): 11/3 pp. 1-45, 55, 95-384 (not 156, 216, 337); 11/6 pp. 5-24. Telegrams in clear Polish, French, Spanish and Portuguese.
- Paged whole afterwards, on contact sheets with full-size views of anything in figures: 2/2 pp. 1-379, 2/3 pp. 1-412, 2/54 pp. 1-362, 2/56 pp. 1-553, 2/15 pp. 134-215; also 4/12 pp. 78-79, 11/6 pp. 25, 27-30, 11/7 p. 214. No unread ciphertext seen; the ciphertexts are in `held.json`.
  Served empty (0 bytes): 2/2 pp. 97, 135-136, 205, 292, 315-319; 2/3 p. 263.

## Requests and errors
- No 403, 429 or bot check. Three isolated "connection closed by the remote host" errors (2/1 p. 288, 4/4 pp. 223 and 319), each followed by normal answers; 2/1 p. 288 and 4/4 p. 319 came on a later request.

## What is left, in order of promise
1. 2/15 pp. 216-373 outside the pages listed above, and 2/4, 2/5, 2/14 paged whole: Dec 1918 to spring 1919, when raw ciphertext was still filed. Titles alone miss some: 2/3 pp. 111-115 and 186-190 are not titled as cipher.
2. 67/2 pp. 203-464 (Lipski papers, telegrams of 1933) and the rest of 4/5 and 4/11: not seen.
3. Other titled telegrams in 2/8-2/13, 2/21-2/45, 2/48-2/53 and 2/58-2/98: low promise, clear copies after mid-1919.
4. Document lists of fonds 1, 5, 15, 28, 74 and 84, and powstania.pilsudski.org (terms not read): not seen.
5. The London institute and the Polish Underground Movement Study Trust: not opened, since the New York site was open.

## Not checked
- The two-digit keys of Dec 1918 to Feb 1919 were not compared with each other, nor tried on catalogue 1890, 1892 and 2195.
- For the 2/3 items added last, no ww1ciphers.com search or comparison with `ww1.json` was run; the site's deciphered lists were not consulted.

## Second reader (24 Dec 2026)
Record 1 (no. 728) checked against 701/4/4 pp. 1-4, 125-130 at 1,600 px (one request every 3 s, generic client, no errors). Groups, number, heading and item 48 confirmed; no reading, reply or clear copy on those pages or in the list of contents. Corrected: date and received time, the 21-word count, the file's transfer chain (p. 1), and the Pepłoński-Kołakowski document 32 marked unconfirmed. Not re-paged: pp. 5-124 and 131-349, and item 114 (three undated dispatches). Images deleted. Verdicts in `verified.json`.
