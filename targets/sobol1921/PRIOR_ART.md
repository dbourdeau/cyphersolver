# Prior-Art Search: `sobol1921` (SOBOL / SOBOLX, Moscow–Stockholm–Berlin, December 1920 – March 1921)

**Dates checked:** 28–29 December 2026
**Result:** No prior decryption, key table, or structural description of the `SOBOL` / `SOBOLX` alternating-group mod-100 decimal-borrow cipher or of any of the 27 radiograms was found in the published repositories, cryptologic databases, archival key collections, or printed Soviet diplomatic and historical editions searched below. The WWI Cipher Repository was looked at only after the readings were fixed: its page of undeciphered [Soviet diplomatic radiograms (I.301.8.660)](https://www.ww1ciphers.com/undeciphered/messages/non-german-unidentified/x-soviet-diplomatic-radiograms-i-301-8-660), saved on 28 December 2026, shows the SOBOL sheets it lists as not deciphered. Open issues and pull requests of Cyphersolver were searched on 29 December 2026: none names SOBOL or these numbers.

---

## 1. Cyphersolver repository, sweeps, and published cryptologic notes

- **Cyphersolver `upstream/main` (`6d4110ae16bc3593f3f428138da44a669f989315`, 29 December 2026):**
  - Searched all 150,632 repository paths (`targets/`, `docs/`, `research/`, `results.json`, `catalogue.json`) by cipher labels (`sobol`, `sobolx`, `subol`, `sssobol`, `sololm`), shelfmarks (`I.301.8.660` parts 5–8), correspondents (`Lomonosov`, `Lezhava`, `Kerzhentsev`, `Iona`, `Sleer`), and all 22 catalogue IDs (`6641`, `6642`, `6643`, `6674`, `6769`–`6777`, `6927`, `6928`, `6930`, `6936`, `6937`, `11227`, `11229`, `11230`, `12097`).
  - Every one of the 22 catalogue entries is open (`verdict: "open"` in `catalogue.json`; the sole `6937` string occurrence in `results.json` is a token count inside the unrelated Chinese target `zhongxun1939`).
  - Checked all 800 files and `held.json` inventories from the December 2026 archival sweeps: only raw scan inventory listings exist, with zero keys or decryptions.
- **David Oranchak's published SWET study (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`, 21 December 2026, section 9):**
  - Explicitly notes that catalogue `6936` (`SOBOL` radiogram `432/s` of 5 March 1921) is unsolved and belongs to a separate Moscow–Stockholm NKID system rather than `SWET` (tentatively conjecturing a syllabary because SWET indicator extraction yields unrelated numbers). Credited in `profile.json` and `NOTES.md`.
- **DECODE (`de-crypt.org`), Satoshi Tomokiyo's Cryptiana (`cryptiana.web.fc2.com`), Zenodo, and GitHub:**
  - Searched for `SOBOL`, `SOBOLX`, `I.301.8.660`, `Lomonosov`, `Rosenbanken`, `Poradukr`, and `CAW 660`; zero prior keys, transcriptions, or solutions found. Catalogue vetting entries on `6641`–`6937` and `11227`–`11230` likewise record zero matches in DECODE, Tomokiyo, and Lasry's index.

---

## 2. Archival volumes and known 1918–1922 cipher tables

- **CAW-WBH `I.301.8.660` parts 5–8:** Inspected all native scan pages of the 27 radiograms and adjacent folios. On `660/5` p. 111 a Polish Biuro Szyfrów cover sheet is titled *OPRACOWANIE Szyfru Sobol Berlin*, but no key sheet, frequency table, or plaintext gloss survives behind it; the intercept sheets carry only Polish radio-station headers, group tallies, and interference notes (`prg`, `przeszkoda`).
- **Comparison against 449 historical two-digit tables (Cyphersolver `targets/` + `CAW I.301.8.631` + Marek Grajek's studies):**
  - Tested all 449 tables under direct indexing (`00..99`), digit transposition, and all 100 cyclic shifts (`0..99`). Maximum direct overlap is `4/100` (`solnze1921c1`) and maximum shifted overlap is `12/100`, consistent with chance.
  - `targets/djim1921` has a similar 1921 Soviet homophone multiplicity distribution (`~86` letter cells + digits + punctuation), but its cell assignments are independent (`1/100` direct match) and it uses columnar transposition rather than SOBOL's alternating-group mod-100 decimal-borrow key digit.

---

## 3. Printed diplomatic editions, monographs, memoirs, and Russian phrase searches

- **Printed diplomatic collections and Polish intercept literature:**
  - Checked `PRINT_INDEX.tsv`, Grzegorz Nowik (*Zanim złamano Enigmę*), Andrzej Pepłoński, *Dokumenty vneshnei politiki SSSR* (*DVP SSSR*) vols. II–VI (full-text searched vols. III and IV for `Ломоносов`, `Лежава`, `Керженцев`, `Ротштейн`, `Иона`, `Соломон`, `Лазерсон`, `Ашберг`, `Слеер`, `Сакк`, `кетмен`, `лигатур`, `Стубс`, `Наган`, `Денлоп`, `Новороссийск`, `Батуми`, `30008`, `648`, `7276`, `7301`), *Sovetsko-germanskie otnosheniia 1919–1922* vol. II, and `docs.historyrussia.org`.
  - Related background documents appear (*DVP SSSR* III doc. 277 of 26 January 1921 on Swedish locomotive orders; IV doc. 340 of 15 March 1921 to Kerzhentsev), **but none of the 27 intercepted SOBOL commercial/diplomatic radiograms appears in print.**
- **Specialist monographs and memoirs:**
  - Checked Anthony Heywood, *Modernising Lenin's Russia: Economic Reconstruction, Foreign Trade and the Railways, 1917–1924* (Cambridge UP, 1999) and Heywood's articles on Soviet gold and the Swedish/German locomotive contracts; M. Ya. Lazerson (M. J. Larsons), *V sovetskom labirinte* (Paris, 1932) / *An Expert in the Service of the Soviet* (London, 1929); and G. A. Solomon, *Sredi krasnykh vozhdei* (Paris, 1930). These corroborate the exact historical details decoded in the wires (`60`-ton gold / Nordiska Handelsbanken agreement of `21 October 1920`, `20% + 80%` payment terms, Reval gold tranches, and Lomonosov's conflict with Aschberg), without printing the cipher telegrams themselves. (Offline holdings in RGAE Moscow and the Yuri Lomonosov Papers at the Leeds Russian Archive / Hoover Institution were not accessible online; even if an archival clear copy of an individual wire exists there, `outcome.method` remains `"key recovered from ciphertext-only"` because the key and readings were recovered from ciphertext alone.)
- **Exact decoded Russian phrase searches:**
  - Queried distinctive decoded phrases (`"в отпущенных мне 648 ящиках"`, `"30008 килограм"`, `"оставленые там мной пятнадцать тон"`, `"барахтаться два месяца"`, `"круглые мотыги специального образца"`, `"цены Слеера вдвое дороже"`, `"концерн сыграл свою историческую роль"`): zero prior hits.
