# Lane ukraine_russia, 22 December 2026

3 records ready (`ready.json`) and 20 held items (`held.json`) after the second reading; verdicts on the 11 records first proposed are in `verified.json`. Working copies of images stay in the scratchpad.

## Finds
- One Menshikov-archive letter from the inventory of «Великія описи»: Repnin to Peter I, 10.12.1706 (archive only).
- One entry of four leaves from the Електронний архів визвольного руху (avr.org.ua), a source no earlier sweep had used: notes of the underground in Poland with cipher passages copied unread by the MGB (23540-23543).
- Read by the second reader and held (scripts in `../avr2/readings/`):
  - the roll of thirteen sheets of surnames (10988), line/letter key with several signs a letter, many names read, about a third still garbled;
  - the two sets of casualty cards (28406-28426 and 28502-28510), one key for both: 1-0-2-1-9-4-6, running through the entry, two nulls at the end of each word; this is not the key of the thirteen sheets;
  - the report 28237, a small line/letter key solved from its headings;
  - the digit message 3284: groups outside 19-58 null, the rest letter number + 19 + 7-3-8-4-2-5-0;
  - the letter of Vasyl Kuk to Petro Fedun, 2/50 (3304, 3305, 3313): same key, opening and one later stretch read, the middle out of step.
- One IPN folder, BU 1554/173 (archive only; ciphers photographed in the same folder).
- avr 28346 (952 fallen, birthplaces in cipher) was read here: repeating shift 2-3-4-1-2-3-2-3. Held.
- Second shift key, 1-2-7-1-7-8-9, starting again at each entry (surname and first name run together): recovered from the obituary roll avr 6269 and its reading 6270, where 1271789 is pencilled. It reads 6271, which has no reading on file, and the headings tried in 6305, 6308 and 6310, which do. All held.
- Held as after the limit: Kuk 1/51 (3316), the letters of "101" (3282, 3283, deciphered) and the digit message 3284 (now read).

## Routes
- ARCHIUM archives: JSON API `/api/v1/`, scans at `/file-viewer/<id>`, images under `/static/files/`. Hosts used: e.tsdahou.archives.gov.ua, e-resource.tsdavo.gov.ua, archium.dako.gov.ua, archium.dahmo.gov.ua, archium.tsdial.archives.gov.ua, archium.cv.archives.gov.ua.
- avr.org.ua: 36,880 records harvested; the page is `/viewDoc/<id>`; the site's own PDF links give 404, the PDFs are served from Google Drive through the link in the record. robots.txt: 404 (none).
- «Великія описи»: inventory pages opened through the Wayback Machine, stopped at a 429.
- robots.txt was not checked for the ARCHIUM hosts. inwentarz.ipn.gov.pl disallows `/search/`; it was not searched after that was seen.

## Terms and hits
| Source | Terms (hits) |
|---|---|
| avr.org.ua metadata | cipher terms in Ukrainian, Russian, Polish, German: 372, all read |
| ДАКО | шифр 10, телеграми 302 (267 checked for scans, about a dozen scanned) |
| ДАХмО | шифр 1, телеграми 7 |
| ЦДІАЛ | шифр 9, телеграми 28 |
| ДАЧвО | шифр 1, телеграми 12 |
| ЦДАВО | шифр 23, шифром 23, шифрован 6, шифртелеграми 1, радіограми 5, телеграми 600+ |
| the four regional/central archives above | шифрован, шифром, зашифр, тайнопис, криптограм, цифрован, chiffr, szyfr, cyfr, ciffr, Geheimschrift: 0 |

## Files paged, no unread cipher seen
Contact sheets of 195x275 px a page: telegram forms and digit groups show at this size, a single enciphered line inside a long letter could be missed.
- ЦДАГОУ ф.1 оп.18: files 17, 18, 22, 25-30, 39-43, 45, 47, 49-54, complete. File 54 has a page of Russian in Hebrew letters (held, not a cipher).
- ЦДАВО ф.4 оп.1: 40538, 40541 (images 1-32 of 49), 40597, 41043, 41046, 40531 (viewer ids). 41046 has only deciphered telegrams; two of them (Aussem to Rakovsky, received 24.11.1921, no. 73; Aussem to Yakovlev 28.12.1921, no. 6007) may serve as cribs for catalogue 9205-9207 and 9520-9530.
- ЦДАВО ф.1078 оп.1, viewer id 3126 (telegrams, Eastern front, 27.6-2.7.1919): images 1-175 of 464, all clear.
- ДАКО ф.1787 оп.5 спр.21 (284003), 195 images, complete; ф.1787 оп.3 спр.18 (283956), images 1-32 only.
- avr.org.ua: 697 PDFs downloaded over the lane.
  - Complete: ГДА СБУ ф.13 спр.376 т.87 (3249, 3240, 3275-3332 where PDFs exist; the last 4 pages of 3281 were not viewed); 27706 (163 pages, skimmed); acdvr-63-12 (27713-27725, 54 pages) and acdvr-31-14 with neighbours (28336-28381, 51 pages), all clear.
  - First page only, enlarged: the rolls, orders, lists and protocols of ф.13 спр.376 (about 220 files), beginning with the obituaries and lists of the fallen in т.47.
  - First-page previews only: 660 letters, reports and lists.
  - Limit of the method: enciphered names inside typed prose do not show on small sheets. The rolls of т.47 were found only on enlargement, so files seen only as previews or small sheets, and later pages of files seen by page 1, may hide more.

The two-digit Kyiv table of `targets/elena1919` had nothing to be tested on: no new two-digit Kyiv message turned up.

## Excluded
Fraction-cipher leaves with their reading (avr 8450, 8452, 8459, 8460, 22227 with 22228); key or tableau only (1178, 7408-7416, 11795, 27436); code-name lists (6497, 11866-11876, 23536-23539); strength tables whose headings are column numbers (acdvr-31-11, 31-12); clear French of 1919 (34544-34569); ЦДАВО shorthand called "шифровані стенограми" (1244, 1260, 1261, 1263).

## Blocks
- fisu.gov.ua: 403 on the first page, left alone.
- web.archive.org: closed for this hunt after its 429.
- Google Drive (avr.org.ua PDFs): one HTTP 500, otherwise open, but 15-20 s a file.
- Refused or bot check: prlib.ru, tsdavo.gov.ua (main site), catalog.shm.ru, yandex.ru/archive, archive.gov.ge; web.archive.org 429.
- No connection: goskatalog.ru, e-arhiva.gov.md, e-archive.gov.kz, sovdoc/portal.rusarchives.ru, vn.archives.gov.ua, archive.zt.gov.ua, ssu.gov.ua, sbu-archive.org.ua.
- The hosts closed yesterday were not tried.

## Left
- «Великія описи»: ф.83 оп.1-5 page 2, оп.1-2 page 2 on, оп.2 page 2 on; ф.36 оп.1 after row 1,000; ф.79; К-238; the other archives there.
- ЦДАГОУ ф.1 оп.18: files 55-63, and 1-16 (not in the assignment) (viewer id = 23749 + file number).
- (ф.1078 was left on the coordinator's instruction.)
- ЦДАВО: ф.1078 оп.1 telegrams of the UNR army front, 1919, by viewer id (images): 3126 from image 176 (464), 3125 (662), 3124 (477), 3123 (861), 3122 (369), 3121 (529), 3120 (566), 3119 (463), 3116 intelligence reports (384). About 4,600 images at some 5 s each, so about six hours of downloading; nothing in the 175 seen was in cipher. Also 3198, 3340, 3351, 3359, 3376, 3382, 3385, 3392, 3401, 3638, 3646, 1273 and ф.4 file 40564 (217). No scans behind ids 83, 94, 221, 865, 867, 14482, 14486, 14927-14929, 15034, 15043, 59732, 59749, 41064, 41071, 41080, 41098, 41137, 41163, 41164, 41167. ф.1076 оп.3 was not paged.
- ДАКО scanned telegram files: 283956 from image 33, 283954, 283930, 284002, 284004, 284038, 50832, 50994, 51057, 53131.
- avr.org.ua: continued in lane `avr2`; see its README.
- IPN BU 1554/172 and 1554/184 (cipher material of 1953, after the limit).
- Reachable, not explored: archives.am, arhiva.gov.md, dlib.rsl.ru, statearchive.ru, dahmo.gov.ua, archives.kh.gov.ua, litopysupa.com, uinp.gov.ua, szru.gov.ua.
