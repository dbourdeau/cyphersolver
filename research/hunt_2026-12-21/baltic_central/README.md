# Lane baltic_central, 21 December 2026

Staged: 21 records in `ready.json` (2 with the scan read, 19 not online), 27 entries in `held.json`. No image is stored here.
Nothing was sent to an archive, no login was used and no CAPTCHA was met.

## Routes and terms

| Source | Route | Terms and hits | Result |
|---|---|---|---|
| Estonia, AIS | `GET ais.ra.ee/et/description-unit/search?q=&size=100&page=&until=1950` | šifreeritud 78, šifr* 600+, shifr* 14, шифр* 600+, шифров* 22, зашифр* 3, šiffer* 600+, sifr* 600+, dešifr* 191, dešifreerimata 46, радиограмм* 61, krüpto* 17, krüptogr* 3, chiff* 4, условн* 53, leppemärk* 59, кодир* 6, koodiga 600+, loetamatu* 115. None: šifferkir*, šifftelegramm*, šifferteleg*, kryptogr*, salatelegr*, koodtelegr*, Chiffretelegr*, тайнопис*, salakood*. A count of 600+ means only the first pages were read. | 4 ready, 7 held, all from ERAF.6495 except one |
| Latvia | `pakalpojumi-api.arhivi.gov.lv/api/archive?top=600&levels=L&title=` | šifr 559, шифр 3, Ziffer 1, slepenrakst 1, slepen rakst 104, kodu 411, koda 47, cifr 1, цифр 1, telegrammas 371, radiogramm 23, Geheim 2. None: chiffr, Chiffer, Geheimschrift, kodēt, kriptogr, тайнопис, depeš, депеш, условн | Nothing beyond what the catalogue has |
| Norway, Arkivportalen | `www.arkivportalen.no/api/search?text=&from=&size=100`, `/api/entity/<urn>`; scans as PDF on the S3 host given by the asset; Danske Kanselli skapsaker on `media.digitalarkivet.no/en/view/<id>` with page images at `urn.digitalarkivet.no` | chif* 931, "i kode" 46, kodet 299, kodede 14, kodete 13, sifret* 73, uløst* 43, "hemmelig skrift" 39, dechif* 7, ciffer* 7, "i chiffer" 6, kryptert* 5, kodetelegram* 3, kodemelding* 3, "kodede telegrammer" 2, "i siffer" 2, "cipher" 2, udechif* 1, "usynlig skrift" 1, "usynlig blekk" 1, talkode 51, "hemmelige brev" 8, "hemmelig språk" 1. None: "i chiffre", kryptogram*, kodebrev, kodeskrift, chifferbrev*, chiffrert*, sifferbrev*, "i sifre", "hemmelige tegn", lønnskrift, sympatetisk | 3 ready, 5 held |
| Romania, Descoperă | public ajax `action=get_text_search` on descopera.arhivelenationale.ro; detail `/cota/?cid=` | cifrat 321, cifru 49, scriere secretă 14, criptogramă 3, codificat 165, descifrat 53, nedescifrat 10, radiogramă 24, cerneală simpatică 4, Geheimschrift 1. None: necifrat, chiffre, limbaj convențional, rejtjeles, chiffriert, шифр, titkosírás | 13 ready, 15 held |
| Czechia, ARON (Brno, Plzeň, Zámrsk, Praha) | `POST <host>/api/aron/apu/listview` | šifr* 60, 11, 22, 23 (repeat of November). New: nerozlušt* 2, "tajné písmo" 5, kryptogr* 5. None: zašifr*, nedešifr*, "tajným písmem", tajnopis*, chiffr*, kódovan*, "číselný kód", Geheimschrift*, ciffr* | 1 ready |
| Denmark, Rigsarkivet API | `soeg.rigsarkivet.dk/api/v1/Search/arkivalier` | first request for udechiffreret, "ikke dechiffreret", "i chiffer", chiffer, chiffre, chifferbrev returned no rows (chiffer counts 33); "i kode" 4,353 and kodet 936 are modern registers on the first row | Nothing new; paging not repeated because two earlier sweeps cover it |
| Poland | stored Szukaj w Archiwach export of the November pass, 1,883 records | szyfr, cyfrow, chiffr, шифр, geheimschr, tajnopis, kryptogr re-read | Nothing new |

## Finds
- **Brock, Hindsgavl, January 1814** (RA-EA-5938 L0219/0009): three reports the archive calls undeciphered. The all-cipher page of
  10 January uses the 200-359 key kept in the same file; line 2 gives "har i dag bragt depecher fra". The other two use a 4000-4600
  code with no key in the file.
- **Bánffy to Alvinczi, 1692-1701**: cipher letter with its codes in the same item.
- **Foriș's notes, March 1944**: 24 leaves mostly in cipher.

## Looked at and excluded
- Johan Vibe's cipher reports of 1709 (RA-EA-4061 L0088/0007/0004, L0089/0003/0003 and 0004): opened on Digitalarkivet, view 65996
  images 441-468 and view 65997 images 444-462. The reading is written between the lines.
- Tscherning 1814 (RA-EA-5938 L0220/0029): opened, read between the lines with clear copies.
- Files described as deciphered: ERA.962.1.60, Latvian F293_1_728, ERAF.6495.5.27, 5.29, 5.33, 5.34, RA-EA-4029 G/Ga/L0009A/0003.
- Romanian items 634-635 of fond 741, Zissu's telegrams and the Siguranța-read "Krâmski" letter: contents known.
- Czech governorship telegrams of 1869-1891: contents summarised, so decoded. The Leslie-Saponara letters are already in the catalogue.
- Greece: the Venizelos telegram series was closed on 13 December; not repeated.

## Limits of the vetting
DECODE, Tomokiyo and Lasry were checked in the copies held in the repository, not on the live sites. For the 19 records not online no
page was seen. Party items kept as "original and copy" may have a decipherment in the copy; each record says so.

## Blocked
- SAAGA (Estonian scans) needs a sign-in. Not opened.
- archives.hungaricana.hu answers 403 and szukajwarchiwach.gov.pl a bot stub; both stopped at once.
- searchculture.gr redirects; not followed.

## Left to do
- Compare ERAF.6495.5 with the decipherments ERAF.25.1.106-113 and with cat. 4816-4821 on SAAGA: it decides 7 holds.
- About 220 Romanian detail pages of low-value hits were not opened (prefecture files with contents in the title). The Maurer letter
  1944-173 and the seven Pătrășcanu letters of 1934 are among them.
- Open the 1811-1814 codebooks in RA-EA-5938 L0221/0003 and G/L0230/0005 for the four-digit Hindsgavl code.
- Not reached: Polona, AGAD, Czartoryski, Slovakia, Lithuania, Croatia, Slovenia, Serbia, Bulgaria, Iceland, Finland and Greek GAK. Earlier
  sweeps cover several of them; no new term was run there.

## Coordinator review, 21 Dec 2026
5 Romanian "telegramă cifrată" records moved from ready to held: the wording does not show whether the file has ciphertext or a decoded copy. 16 stay ready.
