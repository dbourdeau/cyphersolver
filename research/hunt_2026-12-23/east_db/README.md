# Lane east_db, 23 Dec 2026

Hungarian, Estonian and Latvian databases, and the leftovers of avr.org.ua.

**Result:** 3 ready, 29 held, 9 attached. The ready records rest on archive descriptions: no leaf was seen.

**Best finds**
1. Gáspár Beniczky to Rákóczi, Warsaw, 24 April 1712, with Latin in cipher (MNL G 15, Caps. H, Fasc. 241, fol. 67-69). The draft of the next letter, with its cipher written above it, is in the same fascicle.
2. Two files of letters to Voldemārs Lambergs, 1949-1951, partly in cipher (Latvian State Archives 2179-4-71 and 2179-4-95).
3. Key material: the three ciphers of the Ukrainian Military Organization with the keys of 1925, and its code book (avr.org.ua 26601, 26606, 26608). In `held.json`.
4. Six new groups of enciphered papers on avr.org.ua. Five were solved here from the ciphertext, a crib or the arithmetic, so they are held, not ready; the sixth (record 6579) is unread.

## Seen

| Source | Extent | Route |
|---|---|---|
| MNL G 15 | 825 cached cipher records of 11 Nov 2026; all 100 marked undeciphered placed in the catalogue, `ready`, `attach` or `held` | `research/sweep_2026-11-11_southeast/mnl_g15_cipher_hits.json` |
| Estonia, AIS, records to 1950 | šifreeritud 78, šifreeri* 83, шифров* 22, зашифр* 3, dešifreerimata 46, šifr* 2,717, all read by script; about 243 cipher rows read by eye; also radio, code, secret-writing and unknown-script terms | ais.ra.ee search pages by script |
| Latvia, files | šifr 559 and шифр 3; terms for secret writing, radiograms, radio stations, intercepts and undeciphered; fonds 5335 and 2179 title by title | pakalpojumi-api.arhivi.gov.lv by script |
| avr.org.ua | 1,800 first-page previews of 36,880 records, 998 of them in spr. 376 (7,196 records). Seen on contact sheets at about 245 px; spr. 376 vols 47-57 (183 previews) again at about 495 px. Titles and summaries of all records searched for "шифр" | first-page previews by script |

## MNL G 15, the letters marked undeciphered

- Already in the catalogue: 2475-2483, 2485, 2488, 2928, 2929, 3907-3910, 10713, 11400, 11401.
- Beniczky 1712: ready. The letter of 26 April is held, since its plaintext is filed with it.
- Horváth 1710 (Fasc. 233), the two anonymous items of A1 Fasc. 11, and Thököly 1704: attached.
- Pápai and Horváth from Constantinople, Károlyi, Nedeczky, Kray, Klement, Gáspár Pápai, the two pieces of Fasc. 39/a: held, with reasons.
- 123 records say "részben megfejtett" (partly deciphered). That may mean that only part of the letter is in cipher. Read by script for wording, not one by one.
- No other G or P fonds could be searched, because the site closed.

## Estonia

The "Šifrkirjad" (cipher letters) files of the Russia Bureau for 1922-1924, 1924 (two), 1926, 1927 and 1928 are attached to the entries of the nearest year (4816, 4817). They could be entered file by file instead. ERAF.25.1.109-113 hold decipherments for 1919-1924 and ERAF.25.1.106 holds keys: these come first.

## avr.org.ua, keys found

The letter ciphers use one alphabet, `абвгдеєжзиіїйклмнопрстуфхцчшщюяь`; cipher letter = plain letter moved forward by the key digit. Try these on any new OUN or UPA paper:

| Records | Key |
|---|---|
| 6490, 6494, 6495, 6497 | 0-1-9-4-8 |
| 6487 | 2-7-11-17 |
| 6796 | 2-1-8-1-9-4-5, the date of the paper |
| 24959 | 2-5-1-5-1-2 |
| 28227, 28228 (figures) | first three digits are nulls |

Method papers without ciphertext: 7418 (6x5 letter square, first of three pages read) and 7415 (9x9 homophonic square, known from earlier lanes).

## Blocks and breaches

- **MNL (adatbazisokonline.mnl.gov.hu):** the first request, for robots.txt, met a Cloudflare challenge. A search was chained behind it and also went out; it got a 403. That second request broke the stop rule. Nothing was sent after it.
- **archives.hungaricana.hu:** not contacted. Lane backlog_b had a 403 there on 21 December.
- **ais.ra.ee:** robots.txt disallows everything. It was read under the standing decision that robots.txt alone does not stop a lane. Scans (SAAGA) ask for a sign-in and were not opened.
- The Latvian API and avr.org.ua have no robots.txt. avr.org.ua files come from Google Drive.

## Left

- MNL: other G and P fonds, and the 123 partly deciphered records, once the site opens.
- Estonia: SAAGA scans of the attached and held files, with an account.
- Latvia: 700 hits for "kods" were fetched and 412 for "kodu" counted; not read. File 5335-1-20 holds foreign radiograms received in 1920; the inventory does not say whether they are in cipher.
- avr.org.ua: 35,080 records have no preview seen by this lane, 6,198 of them in spr. 376; other lanes saw some (`../../hunt_2026-12-22/avr2/left_ids.json`). Later pages of multi-page files were not seen, apart from the files opened in full.
- avr.org.ua, resolution limit: at 245 px a block of cipher shows, but a few enciphered names in a typed page do not. Five records were first passed over or only noted as odd that way. All sheets except vols 47-57 may hide more.
- avr.org.ua, hits for "шифр" not opened: 1178, 2375, 3387, 9292, 21797, 22099, 22447, 22762, 23201, 23267, 23269, 23531, 23533, 23537, 23538, 23575, 24339, 27417, 27436. Not checked whether earlier lanes saw them. Downloaded but not read: 6486, 6488, 6493. Not opened: 24961.
- Unread cipher: record 6579 (about 42 letters), in `held.json`.
