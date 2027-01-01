# Berzin to Berlin, 7 October 1921 (`M316-046-0258b`, Catalogue 12056)

Status: read in part (22 of 30 words strict; 25 of 30 with the sender's own abbreviations; no person has checked the reading yet, 30 December 2026).

**Read in part. Key recovered from ciphertext-only.**

One four-figure Soviet radiogram from Moscow to the Soviet mission in Berlin (`Nr 8399/S`, intercepted and dated 7 October 1921 on NARA M316 Roll 46, Frame 0258, lower telegram) was solved from the figures alone. On 5 October 1921, Jan Berzin—signing as Chief of the 2nd Department of Red Army Intelligence (*Razvedupr*)—asks the Soviet mission in Berlin at what exchange rate and into what currencies the two and a half million Nikolai roubles issued to (or by) `Rakovs[...]` were exchanged (outgoing no. 263).

The other two radiograms grouped under catalogue 12056—`M316-046-1164b` (2 November 1921, `Nr 1225`, Berlin to Moscow) and `M316-047-0161c` (11 November 1921, `Nr 9305/S`, Moscow to Berlin)—do not open with this table, remain unread, and are not counted in this folder.

## Source and archive image

- **Archive:** U.S. National Archives and Records Administration (NARA), Record Group 59, Central Decimal File 861.00, Microfilm Publication M316 (*Records of the Department of State Relating to Internal Affairs of Russia and the Soviet Union, 1910–1929*), Roll 46, Frame 0258, lower telegram (`OCTOBER 7-th 1921`, `FROM MOSCOW TO BERLIN`, `POLPRED BERLIN.`, `7 OKTOBER 1921`, `Nr 8399/S.`).
- **Scan address:** [M316-046-0258.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-046/M316-046-0258.jpg) (NARA Catalog NAID `530216169`, [catalog.archives.gov/id/530216169](https://catalog.archives.gov/id/530216169)).
- **Rights and inclusion practice:** NARA records NAID `530216169` with `accessRestriction: Unrestricted` and `useRestriction: Unrestricted`. As a U.S. federal government microfilm reproduction of Department of State records, the scan is in the public domain in the United States under 17 U.S.C. § 105 and may legally be copied. Following the practice of the merged M316 folders in this repository, the 2.9 MB JPEG is linked here rather than copied into the folder.

## Key and cipher mechanism

Each four-figure payload group carries two two-digit letter codes from a 29-letter Russian telegraph alphabet (standard order omitting `ё`, `й` folded to `и`, `ъ` folded to `ь`, and `э`), arranged by the six-letter keyword **`ПЕРВЫМ`** at codes `00` to `28`:

```text
     _0  _1  _2  _3  _4  _5  _6  _7  _8  _9
0_ |  п   е   р   в   ы   м   а   б   г   д
1_ |  ж   з   и   к   л   н   о   с   т   у
2_ |  ф   х   ц   ч   ш   щ   ь   ю   я   .
```

Superencipherment adds two four-figure numbers in turn without carrying (digitwise addition modulo 10; *gammirovanie bez perenosa*):
- **Even payload slots (`00, 02, 04, ...`):** add `3759` digit by digit modulo 10 (`37` to pair 1, `59` to pair 2).
- **Odd payload slots (`01, 03, 05, ...`):** add `1391` digit by digit modulo 10 (`13` to pair 1, `91` to pair 2).
- **Decipherment:** subtract `3759` (even slots) or `1391` (odd slots) digit by digit modulo 10 without borrowing (`plain_digit = (cipher_digit - key_digit) mod 10`).

**Framing and pad:** The indicator `0120` appears before the 8-group header (`slots 00–07`), between the header and the body (`slots 08–74`), and after the body before the closing groups `7533 9933`. The closing pair concatenates the exact two-digit payload group count (`75` = `8` header + `47` pre-gap + `2` gap slots + `18` post-gap) with the closing marker `339933`. The final two digits `11` of slot 74 (`4011`) are an unenciphered odd-length pad, leaving `149` payload cells (`144` intact decoded letters + `5` damaged or lost cells, `0` out-of-table misses).

**Non-carrying proof:** In channel 0 (`even slot, pair 1`, key `37`), ciphertext `38 → 01 (е)`, `39 → 02 (р)`, `30 → 03 (в)`, and `40 → 13 (к)`, proving mod-10 wrap without carrying into the tens digit. Carrying subtraction modulo 100 cannot keep all intact pairs inside `00..28` for any key on channels 2 and 3 (`controls.py`: `min_misses_sub100 = [0, 0, 1, 1]` vs `min_misses_sub10 = [0, 0, 0, 0]`).

**Unattested cells and row numbering:** Twenty-five of the 29 cells occur in `M316-046-0258b` (`key.tsv`). Four rare letters (`10:ж`, `20:ф`, `21:х`, `22:ц`) never occur and are fixed alphabetically between attested neighbours (`09:д`–`11:з` and `19:у`–`23:ч`). On a single telegram, shifting every tens row by a constant (`00..28` with `3759 / 1391` vs `10..38` with `2749 / 0381`) is equivalent; ones-digit alignment is uniquely fixed at offset 0.

**Table novelty (checked at upstream commit `42efac12a9`):** Comparing `первымабгджзиклностуфхцчшщьюя` against `2,134` directly read upstream key files at commit `42efac12a9` (`2,947` targets, `6,280` key-like blobs listed), the full `42efac12a9` site key index (`1,770` key entries), SOLNZE `C1`–`C5`, and `204` Polish Cipher Bureau (`CAW-WBH I.301.8.631`) two-digit tables (`753` Cyrillic sequences across 62 transforms and `750` two-digit maps across 600 transforms) finds zero mentions of `первым`, a maximum sequence overlap of `12/29` (natural alphabetical tail), and a maximum two-digit map overlap of `11/29` (`10/29` vs SOLNZE `C1`–`C5`; see [PRIOR_ART.md](PRIOR_ART.md)).

## Reading, translation, and strict word count

- **Unedited mechanical output (`decryption.txt`, `decode.tsv`):**
  `москвапятьоктябрядваодингодасообщите?акомукурсукакиевалютыобмененыдвасполовиноимиллионаникрублеивыданныераковсс???т?кначвтородаберзинордвашестьтритчк`
- **Strict Russian reading (`reading.md`):**
  > Москва, пять октября два один года. Сообщите, [к]акому курсу, какие валюты обменены два с половинои миллиона ник[олаевских] рублеи, выданные Раковс[...] т[ч]к Нач[альник] втор[ого] о[т]д[ел]а Берзин, [н]р два шесть три тчк
- **English translation (`translation.md`):**
  > Moscow, 5 October [19]21. Report [at] what exchange rate [and into] what currencies the two and a half million Nik[olai] roubles issued to [or by] Rakovs[...] were exchanged. [Stop.] Chief of the Second Dep[artment] Berzin, [No.] 263. [Stop.]

**Word count (`words.tsv`, `gaps.tsv`):**
- **22 of 30 words strict** (`73.33%`, 8 holes; denominator 30, upper bound 31 if the lost group at slot 56 held a separate short token): exact in raw output with no brackets (`Москва`, `пять`, `октября`, `два`, `один`, `года`, `Сообщите`, `курсу`, `какие`, `валюты`, `обменены`, `два`, `с`, `половинои`, `миллиона`, `рублеи`, `выданные`, `Берзин`, `два`, `шесть`, `три`, `тчк`). `половинои` and `рублеи` use `и` for `й` because the 29-letter cipher alphabet has no `й`.
- **25 of 30** (`83.33%`) if the sender's three undamaged abbreviations (`ник.`, `нач.`, `втор.`) are counted unexpanded.
- **Eight open words (`gaps.tsv`):**
  1. `[к]акому` (slots `18:1–20:2`, `L2 g7 = ?055`): group typed over (heavy ink overstrike on digit 1 on the single surviving copy).
  2. `ник[олаевских]` (slots `43:2–44:2`, `L4 g4–g5 = 1906 4962`): sender's own abbreviation `ник.` on a single copy (bracketed under strict 22/30; counted in 25/30).
  3. `Раковс[...]` (slots `52:1–56:2`, `L4 g13–L5 g4 = 3955 2607 3066 206 ..........`): lost group and radio fade on a single copy; slot 55 is truncated to three digits `206` whose third digit `6` gives out-of-table tens `(6 - 9) mod 10 = 7` in channel 3, followed by ten periods where closing check `7533` proves one four-figure group was lost; kept incomplete as `Раковс[...]`.
  4. `т[ч]к` (slots `57:1–58:1`, `L5 g5–g6 = 21?4 4064`): group typed over (digit 3 is bold `2` struck over `1` on the single copy; `2114` matches slot 73 `2114`).
  5. `Нач[альник]` (slots `58:2–59:2`, `L5 g6–g7 = 4064 1914`): sender's own abbreviation `нач.` on a single copy (bracketed under strict 22/30; counted in 25/30).
  6. `втор[ого]` (slots `60:1–61:2`, `L5 g8–g9 = 3067 2993`): sender's own abbreviation `втор.` on a single copy (bracketed under strict 22/30; counted in 25/30).
  7. `о[т]д[ел]а` (slots `62:1–63:1`, `L5 g10–g11 = 4358 1998`): single copy; clearly typed `4358 1998` decodes literal `ода`, omitting `т` and `ел` (never counted).
  8. `[н]р` (slots `66:2–67:1`, `L5 g14–L6 g1 = 4265 1590`): single copy; clearly typed `4265` gives `65 - 59 = 16 = о` instead of `64 - 59 = 15 = н`, yielding literal `ор` for `нр` (never counted).

## Historical context

- **Red Army Intelligence (*Razvedupr*) and Arvid Zeibot:** On 4 April 1921, Order No. 785/141 of the Revolutionary Military Council of the Republic (RVSR) replaced the Registration Directorate (*Registraupr*) of the Field Staff with the Intelligence Directorate of the RKKA Staff (*Razvedyvatel'noe upravlenie Shtaba RKKA*, *Razvedupr*). From April 1921 until spring 1924, *Razvedupr* was headed by Arvid Yanovich Zeibot (1894–1934). Sources: V. M. Lurie and V. Ya. Kochik, *GRU: Dela i lyudi* (St. Petersburg: Neva; Moscow: OLMA-Press, 2002; ISBN 5-7654-1499-0); M. A. Alekseev, A. I. Kolpakidi, and V. Ya. Kochik, *Entsiklopediya voennoi razvedki, 1918–1945 gg.* (Moscow: Kuchkovo pole, 2012).
- **Jan Berzin's October 1921 post:** Jan Karlovich Berzin (born Pēteris Ķuzis, 1889–1938) moved to Red Army intelligence in December 1920 and served from December 1920 to December 1921 as Chief of the 2nd (*Agentura* / clandestine foreign intelligence) Department inside *Razvedupr*. His literal signature on 5 October 1921 (`Нач[альник] втор[ого] о[т]д[ел]а Берзин`) matches that departmental post. On 27 December 1921 he became Deputy Chief of *Razvedupr* under Zeibot, and in March 1924 he succeeded Zeibot as Chief of *Razvedupr*. Sources: Lurie and Kochik (2002); Alekseev, Kolpakidi, and Kochik (2012).
- **`ник.` = Nikolai roubles:** In 1920–1921 Soviet financial usage, *nikolaevskie rubli* (`ник. руб.`) denoted pre-1917 Imperial state credit notes (*gosudarstvennye kreditnye bilety*, notably the 1905–1912 issues bearing Nicholas II's regime emblems), which traded separately on foreign exchanges such as Berlin and Reval from 1917 Provisional Government notes (*dumskie*, *kerenki*) and depreciating Soviet *sovznaki*. Sources: L. N. Yurovsky, *Denezhnaya politika Sovetskoi vlasti (1917–1927)* (Moscow: Finansovoe izdatel'stvo NKF SSSR, 1928); 1921 Soviet foreign-trade decrees on 1912-series credit notes in the Russian Historical Society digital library ([docs.historyrussia.org](https://docs.historyrussia.org)).

## Controls and verification

- **Standalone 200-control suite (`controls.py`, `controls.json`, seed `20261230`, DVP SSSR 4-gram model `dvp_ru4.u32.gz`):**
  - Observed full score (`144` intact letters, `0` misses): **`-2.4743`**.
  - 200 whole-group shuffles (fixed keys): mean `-8.4407 ± 0.5155`, max `-6.7248`, `z = +11.57`, **`0/200`**.
  - 200 whole-group shuffles (exact `100^4` 4-cycle DP shift refit): mean `-7.9802 ± 0.3810`, max `-6.7248`, `z = +14.45`, **`0/200`**.
  - 200 within-parity shuffles (fixed keys and exact `100^4` DP shift refit): mean `-4.3257 ± 0.1739`, max `-3.8512`, `z = +10.65`, **`0/200`**.
  - 200 random 29-letter tables (fixed shifts): mean `-6.5546 ± 0.3441`, max `-5.7605`, `z = +11.86`, **`0/200`**.
  - 200 random 29-letter tables (exact `100^4` DP shift refit): mean `-5.8671 ± 0.2494`, max `-5.0854`, `z = +13.61`, **`0/200`**.
  - Held-out post-gap tail (`slots 57..74`, `34` intact letters, `0` free parameters from pre-gap `slots 00..54` DP recovery of `37 59 13 91`): observed `-3.1158` vs 200 within-parity shuffles mean `-4.9020 ± 0.4378`, max `-3.6038`, `z = +4.08`, **`0/200`**.
- **Whole-text Russian 4-gram validation (`ru_validate.py` via `docs/_validate.py`):** **`pass`** on all `144` intact table tokens (`25` types, `score = -2.474`, `z = +10.1` vs 200 random keys max `-4.697`, `z = +16.3` vs 6 shuffled refits max `-3.740`, `power = -3.880`). Negative `--control` scored `-3.842` (`weak`, did not pass).
- **Key replay (`replay.py --check`, `docs/_replay.py berzin1921 --check`):** 30 words (`22` exact, `7` marked, `1` unread, `0` unmarked, `0` dropped; `0` polyphonic signs).

## Transcription doubts

- `d1 of ?055` (`046-0258b`, L2 g7, slot 18) - read: `?`; checked: image, decode, transcription; 5x crop shows a solid black overstrike of multiple figures on digit 1, kept masked as `?055` (`[к]акому`).
- `d3 of 3966` (`046-0258b`, L2 g11, slot 22) - read: `6`; checked: image, decode, transcription; 5x zoom confirms curved left spine and closed lower bowl matching digit 4 (`6`), not flat-top `5` (`курсу`).
- `d1 of 2596` (`046-0258b`, L3 g14, slot 39) - read: `2`; checked: image, decode, transcription; light ribbon impression confirmed by arch and flat base matching `2592` directly above (`половинои миллиона`).
- `d3 of 4962` (`046-0258b`, L4 g5, slot 44) - read: `6`; checked: image, decode, transcription; faint ribbon impression resolved under contrast stretch as curved spine and lower bowl of `6` (`ник[олаевских]`).
- `206 ..........` (`046-0258b`, L5 g2–g4, slots 55–56) - read: `206` plus 10 periods (`206? ????`); checked: image, decode, transcription; 3 clear figures `206` (`d3 = 6` gives out-of-table tens `7_` in channel 3) followed by 10 typed periods where closing check `7533` proves 1 lost group (`Раковс[...]`).
- `d3 of 21?4` (`046-0258b`, L5 g5, slot 57) - read: `?`; checked: image, decode, transcription; 5x dark-core crop shows bold `2` struck over underlying `1`, kept masked as `21?4` (`т[ч]к`).
- `4358 1998` (`046-0258b`, L5 g10–g11, slots 62–63) - read: `4358 1998`; checked: image, decode, transcription; all eight figures are crisp and unambiguous on the scan (`ода` for `о[т]д[ел]а`).
- `d4 of 4265` (`046-0258b`, L5 g14, slot 66) - read: `5`; checked: image, decode, transcription; dark vertical upper-left stem and flat top flag confirm `5`, not `4` (`ор` for `[н]р`).

## Remaining gaps

- `046-0258b overstruck groups (?055 at slot 18, 21?4 at slot 57)` - blocker: illegible; physically typed over on the sole surviving NARA M316 sheet (`[к]акому`, `т[ч]к`).
- `046-0258b radio fade and lost group (206 .......... at slots 55-56)` - blocker: illegible; truncated 3-digit group with out-of-table third figure and one lost four-figure group leave `Раковс[...]` incomplete on the sole surviving copy.
- `046-0258b single-copy sender abbreviations (ник., нач., втор.), garbled contraction (ода), and one-digit slip (ор)` - blocker: needs-physical-access; cleanly typed on the unique NARA copy with no second intercept found in NARA M316 or Polish CAW holdings.
- `Four unattested rare letters in the ПЕРВЫМ table (10:ж, 20:ф, 21:х, 22:ц)` - blocker: no-key-material; never occur in `046-0258b` and await a second message on the same table.
- `Other two catalogue 12056 wires (M316-046-1164b and M316-047-0161c)` - blocker: too-short; neither November wire opens with the `ПЕРВЫМ` table or tested Russian keyword tables, and at 63 and 89 payload symbols both sit below unicity for a non-keyword table without additional siblings.
- `Offline archival originals and period decrypts` - blocker: needs-physical-access; TNA HW 12, NARA RG 457, non-digitised CAW files, and Russian archives (AVPRF, RGVA, RGASPI) remain offline.

## Escalation

- [x] siblings — Screened 12,057 NARA M316 OCR frames (rolls 40–48) and 7,559 local Polish/Soviet intercepts for shared framing, indicators, and the `ПЕРВЫМ` table; located one fragmented December wire (`M316-047-0777a`, 6 December 1921, `6033 9933`, 1 body group `9244`), and confirmed `046-1164b` and `047-0161c` do not use the `ПЕРВЫМ` table.
- [x] clear-pages — Checked neighbouring frames of M316 Roll 46 (`046-0257`–`0260`), CAW OCR (12,352 pages), and CAW dossiers (4,094 rows); no clear copy or contemporary translation was found.
- [x] known-keys — Screened 375 known Russian pair tables (including SOLNZE C1–C5 and CAW I.301.8.631 solved-cipher books), Bureau 631 rules, and 13 German tables under exact `100^4` shifts; all negative, confirming the `ПЕРВЫМ` table is new.
- [x] print — Searched DVP SSSR, `docs.historyrussia.org`, Polish and Russian diplomatic/intelligence publications, DECODE, Cryptiana, and Zenodo; no prior reading was found.
- [x] key-rebuild — Recovered the `ПЕРВЫМ` table and `3759 / 1391` keys from ciphertext only, verified zero-parameter transfer from pre-gap slots `00..54` to post-gap slots `57..74`, and tested 49,400 Russian keyword/phrase/route tables plus arbitrary keyword SA on unread siblings `046-1164b` and `047-0161c` (negative).
- [x] retry — Re-examined every open word, overstrike, faint digit, and slip on 5x native scan crops with a second internal blind transcription pass (0 digit disagreements across 313 legible digits).

## Credit and disclosure

Craig Vander Galien directed the ciphertext-only recovery, transcription, reading, controls, and packaging. Daniel Bourdeau catalogued the three NARA M316 four-figure radiograms under catalogue 12056. Thanks to NARA for digitising Microfilm Publication M316 and to the editors of *Dokumenty vneshnei politiki SSSR*.

AI disclosure: Claude and Google Gemini assisted with blind transcription, ciphertext-only key recovery, statistical controls, internal review, and packaging. All model checks are internal. No person has checked the reading yet.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Berzin, Moscow, to Polpred, Berlin, 7 October 1921](https://www.ww1ciphers.com/m/9814) (his count: 76 of 76 (deciphered)). 76% of his words stand without brackets; our key on our transcription gives 70% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
