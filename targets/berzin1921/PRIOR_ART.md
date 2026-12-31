# Prior art and table novelty: Berzin to Berlin, 7 October 1921 (Catalogue 12056)

Checked: 2026-12-29 to 2026-12-30.

## 1. Cyphersolver catalogue, repository (`42efac12a9`), and research notes

| Source checked | Scope / query | Result |
|---|---|---|
| Cyphersolver catalogue (29 December 2026) | Entry `#12056` and parent `#669` | `#12056` is listed as **open** (`Soviet four-figure radiograms not read with the SOLNZE tables: 3 intercepted radiograms, 7 October 1921 to 11 November 1921 (NARA M316)`). None of the three frames (`046-0258b`, `046-1164b`, `047-0161c`) is linked to a solved target. |
| Upstream repository (`42efac12a9`) | `ls-tree -r --name-only` across all `2,947` targets for `12056`, `046-0258`, `046-1164`, `047-0161`, `fourfig`, `berzin1921`; plus site key index (`1,770` key entries, `126` unlinked, `513` tried) and open-PR snapshot (`30` entries) at `42efac12a9` | 0 matching files, targets, key entries, or snapshotted open PRs. (`berzin1921no515` is a different July 1921 message read under SOLNZE C3.) |
| Upstream research hunt notes (`800` files, incl. all `held.json` and `nara_other`, 22 December 2026) and David Oranchak's SWET index | Group `FOURFIG` (`046-0258b`, `046-1164b`, `047-0161c`), `8399/S`, `Berzin`, October 1921 | `nara_other` (Daniel Bourdeau) explicitly records that all three `FOURFIG` wires remain unread (at or below shuffles under SOLNZE tables, and plain-Cyrillic period-4 additive tried without result) and that no decipherment appears on neighbouring frames. 0 matches in any other `held.json` file or in Oranchak's SWET index. |

## 2. Table novelty comparison (`upstream/main` commit `42efac12a9` and 1920–1921 Soviet key banks)

We compared the recovered 29-letter table (`00..28 = первымабгджзиклностуфхцчшщьюя`, keyword `ПЕРВЫМ`) against `upstream/main` commit `42efac12a9` (`2,947` targets, `6,280` key-like blobs listed by `ls-tree -r --name-only`) and known 1920–1921 Soviet tables:
- `2,134` key files from `42efac12a9` read directly (`2,103` exact-SHA1 matched locally plus `31` loaded via offline `git show`),
- The full site key index at `42efac12a9` (`1,770` key entries, `126` unlinked, `513` tried; `60` Russian/Soviet/Cyrillic entries),
- All five SOLNZE tables (`C1`–`C5`), the local 1920–1921 Soviet key bank, and all `204` two-digit tables from the Polish Cipher Bureau solved-cipher books (`CAW-WBH I.301.8.631/1–5`).

Of `103` key-like blobs added or changed on `upstream/main` between `6d4110ae16` and `42efac12a9`, `3` were read directly and `100` (across `78` targets) are unfetched sparse-promisor blobs under the offline no-fetch rule; checking all `78` target names against the `42efac12a9` key index confirms zero 1920–1921 Soviet targets among them (only two 1945–1950 Ukrainian UPA date/running-shift targets, one 1907 Socialist-Revolutionary slips folder, and non-Soviet European/Mexican/newspaper targets). Among `71` Slavic/Soviet priority paths queried via offline `git show`, `31` loaded and `40` remain unfetched promisor blobs (primarily 17th–19th century, 1945–1950 UPA, `spartak1920` recorded in the key index as Polish cipher section table `k-spartak20`, and nine single-dispatch 1920–1921 `chicherin1920no*`/`kopp1920no*`/`kopp1921no*` folders).

From all loaded files and banks we extracted **`753` Cyrillic sequences** and **`750` two-digit Cyrillic maps**. Every sequence was compared under all `62` sequence transforms (exact, 28 cyclic shifts, reversed and 28 cyclic shifts, 3×10 row/column/180° mirrors, 10×3 transpose, and inverse permutation), and every two-digit map was compared under all `600` transforms (100 mod-100 shifts, 100 negated mod-100 shifts, and 400 non-carrying digitwise mod-10 shifts and digit-swapped transforms):
- **Literal mentions of `первым` / `pervym`:** `0` across all `2,134` read key files, the `42efac12a9` site key index, and local banks.
- **Maximum sequence overlap:** `12/29` (natural alphabetical tail shared with `novoselov1920dec09` and `solnze1921c5`).
- **Maximum two-digit map overlap:** `11/29` (`CAW-WBH I.301.8.631` table `T085`; `10/29` against SOLNZE `C1`–`C5`).

## 3. Polish Cipher Bureau archives (CAW-WBH) and NARA M316 rolls 40–48

| Source checked | Scope / query | Result |
|---|---|---|
| NARA M316 rolls 40–48 OCR and scans | 12,057 OCR frames; visual check of `046-0257`–`0260`, `046-1164`–`1166`, `047-0161`–`0163`, `047-0776`–`0778` | No clear copy, second reception of `046-0258b`, or decipherment found. Located one fragmented December 1921 wire sharing the closing format (`M316-047-0777a`, duplicate `047-0778a`, 6 December 1921, `Nr 79/S`, `......9244 0135 6033 9933`, preserving only 1 body group). |
| CAW-WBH OCR corpus | 12,352 OCR pages searched for adjacent 8-digit cipher runs of `046-0258b` and multilingual terms (`berzin`/`berzyn`/`bersin`/`берзин`, `rakowsk`/`rakovsk`/`раковск`, `8399`, `263`/`два шесть три`, `nikolajewsk`/`romanowsk`/`николаевск`, `2,5 milion`/`два с половинои`, `kurs`/`курс`, `walut`/`валют`, `oktober 1921`) | 0 prior readings, translations, or worksheets for `046-0258b`. One chance 8-digit collision (`42641792` inside a 5-digit July 1920 SWET message on `660/3` p. 47) was inspected and ruled out; all `berzin`/`rakowski` hits are unrelated 1919–1920 items. |
| CAW-WBH dossier index | 4,094 dossier rows | 0 matching October 1921 Berzin / Berlin / currency entries. |

## 4. Printed editions and public cipher databases

| Source / database | Queries run | Result |
|---|---|---|
| *Dokumenty vneshnei politiki SSSR* (DVP SSSR, Vol. IV) & Russian print | `"Чичерин" "полпреду" Берлин "7 октября 1921"`; `"Берзин" "Раковскому" OR "Раковский" "миллиона" "рублей" 1921`; `"два с половиной миллиона" "николаевских" OR "романовских" "рублей" 1921`; `"Берзин" "263" "октября 1921"`; `"выданные Раковскому" OR "обменены два с половиной миллиона"` | 0 matches for Berzin's 5 October 1921 No. 263 telegram. |
| `docs.historyrussia.org` (Russian Historical Society digital library) | `"Берзин" "1921" "Берлин" OR "Раковскому" OR "валюты"`; `"николаевских рублей" OR "романовских рублей" "1921"`; `"Зейбот" "Берзин" 1921` | 0 matches for this telegram (confirms separate 1921 decrees on 1912-series credit notes and Razvedupr documents of Zeibot and Berzin). |
| Polish and German print / archival indices | `"Berzin" OR "Berzyn" "Rakowskiemu" OR "Rakowski" "nikołajewskich" OR "romanowskich" 1921`; `"8399/S" OR "Nr 8399" "Polpred Berlin" OR "7 Oktober 1921"` | 0 matches. |
| DECODE (`de-crypt.org`) | `site:de-crypt.org "1921" "Berzin" OR "M316" OR "8399" OR "pervym" OR "первым" OR "SOLNZE"` | 0 relevant matches (`R8399` is an unrelated 1655 Condé–Barriere letter). |
| Cryptiana (`cryptiana.web.fc2.com`) | `site:cryptiana.web.fc2.com "M316" OR "Berzin" OR "1921" OR "SOLNZE" OR "8399"` | 0 matches for Berzin, M316, or `8399/S`. |
| Zenodo (`zenodo.org`) | `site:zenodo.org "M316-046-0258" OR "8399/S" OR "12056" "Berzin" OR "pervym" OR "первым" "1921"` | 0 matches. |
| GitHub (`github.com`) | `site:github.com "046-0258" OR "8399/S" OR "первымабгджз" OR "pervym" "3759" "1391"` | 0 relevant matches (only unrelated child-language CSV containing the word `pervym`). |

The WWI Cipher Repository lists this frame among its unidentified Moscow to Berlin radiograms of 1921 (https://ww1ciphers.com/m/9814): four-figure groups, "Not deciphered" (looked at on 30 December 2026, after the reading was finished).

## 5. Unchecked offline sources

Because the following archives are offline and have not been searched, `conditions.prior_solution.exists` is set to `"unknown"` in `profile.json`:
- British GC&CS decrypts of 1921 Soviet traffic (The National Archives, Kew, `HW 12/20–30`),
- U.S. War Department / MI-8 records (NARA `RG 457`),
- Non-digitised Polish Cipher Bureau files in Warsaw (CAW-WBH),
- Russian diplomatic, military intelligence, and party archives (AVPRF, RGVA, RGASPI).
