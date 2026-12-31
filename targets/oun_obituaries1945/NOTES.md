# Obituaries of Fallen OUN and UPA Members (Two Rolls, 1944–1945)

- **Status**: in progress
- **Catalogue ID**: `#13067`
- **Shelfmark**: Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 47, ff. 232–235 (record `6269`, Obituaries No. 11, 55 entries) and ff. 238–240 (record `6271`, 56 entries)
- **Online scans**: Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records `6269` and `6271`
- **Date**: 1944–1945
- **Plaintext language**: Ukrainian (Brody, Busk, and Zolochiv areas of Lviv Oblast)

> **The names.** The rolls name 111 private people who died in 1944 and 1945, and whose families may be living. Their
> surnames and forenames are given by initials in every file of this folder (maintainers, 31 December 2026). Cover names,
> years of birth and villages are kept. The cipher letters are kept as transcribed. The 20 names that count as read were
> exact outputs of the key before they were masked and are counted as before; the other 91 stay unread, and their raw
> outputs, many of them close to a name, are no longer shown. The key and the cipher signs are published as before, so a determined reader could still work the masked words out.

## Prior Work

`catalogue.json` `#13067` (`vetting.key_held`) records that **Daniel Bourdeau** (with Claude Opus 5.6) recovered the period-7 key on **22 December 2026** and held an unpublished draft reading of sample names and villages (villages "Ожидів, Кути, Соколівка" and two personal names; the rest was not transcribed). The present folder is an independent re-solution and transcription of all 111 entries across both rolls; it is not a first break.

**A decipherment of the time exists for the first roll.** Record `6270` (https://avr.org.ua/viewDoc/6270) is the list of names and villages for all 55 entries of record `6269`, with the key `1271789` pencilled on its second page. The hunt note of 22 December 2026 (`research/hunt_2026-12-22/ukraine_russia/held.json`) names it. The work in this folder was done without it. For record `6271` no list is known to us.

## Cipher System

Both rolls use the exact same period-7 additive shift cipher over a 32-letter Ukrainian alphabet:

- **Alphabet** (32 letters; no `ґ`; **`й` placed immediately after `и` and before `і, ї`**; soft sign `ь` at index 31; typewriter `э` = `є`, `ъ` = `ь`):
  `а б в г д е є ж з и й і ї к л м н о п р с т у ф х ц ч ш щ ю я ь` (indices 0–31).
- **Key**: Repeating 7-step shift **`1 - 2 - 7 - 1 - 7 - 8 - 9`** (`C = (P + K[i mod 7]) mod 32`), resetting to position 0 at the start of each enciphered personal name block (surname + given name run together without space) and each enciphered home village block.

The non-standard placement of `й` before `і, ї` and `ь` at the end is uniquely established by multiple independent pairs across both rolls: e.g., `кути → лхщй` (`и + 1 = й`), `ожидів → пинепй` (`в + 8 = й`, `і + 7 = п`), `соколівка → трсптрілв` (`і + 8 = р`, `в + 9 = і`), `попівці → ррцїибс` (`і + 9 = с`), and two personal names (entries 6269-16, `й + 7 = о`, `у + 7 = ю`, and 6269-02, `ф + 7 = я`).

## Summary of Contents

The two rolls record **111 fallen OUN/UPA members and local self-defense ("bush") fighters** from the Brody, Busk, and Zolochiv regions of Lviv Oblast in 1944–1945, giving each member's pseudonym, enciphered real name, birth year, enciphered home village, social background, education, organizational role, and date/circumstances of death.

- **Record `6269` (ff. 232–235, 55 entries)**: Exact villages include Накваша (Nakvasha), Попівці (Popivtsi), Нем'яч (Nemiach), Тетільківці (Tetilkivtsi), Стиборівка (Styborivka), Ходорів (Khodoriv), Літовищі (Litovyshchi), Пеняки (Peniaky), Чепелі (Chepeli), Гаї Дітковецькі (Hai Ditkovetski), Суховоля (Sukhovolia), and Черниця (Chernytsia).
- **Record `6271` (ff. 238–240, 56 entries)**: Exact villages include Ожидів (Ozhydiv), Кути (Kuty), Соколівка (Sokolivka), Сасів (Sasiv), Побіч (Pobich), Бужок (Buzhok), and Брахівка (Brakhivka).

Following PR #4716 review, **35 genuinely mismatched or transcription-corrupted blocks** (such as `6269-11` `фіеундпюдпїй`, `6269-55` `ойжчняюа`, `6271-20`/`21` `пйюоичг`, and `6271-30`/`31`/`32`) have been replaced with `[...]` in `reading.txt` and `translation.txt`.

Maintainer note, 28 December 2026: 63 more personal names are now `[...]`. A person's name stands only when the key gives every letter, and for record `6269` only when record `6270` does not contradict it (entry 17 was exact against the transcription, but the list has another first letter). Village names with one or more supplied letters stay in brackets.

## Verification

- **Statistical control** (`control.py`): Out-of-sample Ukrainian character bigram model trained strictly on the clear biographical prose of the same two rolls scores the recovered key `[1, 2, 7, 1, 7, 8, 9]` against 2,000 random period-7 keys on all 221 cipher blocks (2,359 letters).
- **Key replay** (`replay.py` / `replay.json`): `92` of `221` cipher blocks (`41.6%`) match the key output exactly (`3` additional `i/y` blocks = `43.0%`, `28` bracket-marked blocks, `98` unread `[...]` holes; `129` holes total; **0.0% unmarked differences**).

## Remaining gaps

- **129 non-exact cipher blocks across records `6269` and `6271` (98 unread `[...]` blocks + 31 bracket-marked / `i/y` blocks)** (`blocker: workable`): While the 92 exact blocks confirm the period-7 shift key `1-2-7-1-7-8-9`, typewriter/scan transcription errors—including misread Cyrillic glyphs (`и`/`й`, `в`/`б`, `к`/`с`, `п`/`н`) and dropped letters that shift the period-7 phase mid-block (e.g., `6269-11` `фіеундпюдпїй` and `6271-39/53/56` `гусисекошкеотфлй`)—corrupt 129 of 221 enciphered name and village blocks. Re-checking the transcription letter-by-letter against high-resolution crops of all 7 archival scans is workable and required before these real names can be published as read.

Maintainer note, 28 December 2026: record `6270`, the first page of `6269` and the first page of `6271` were compared with the scans; the other pages were not. The errors are in the transcription (the purple type makes `ж`, `п`, `н` and `и` look alike). Read from the scan and decrypted with the same key: `6269-01` `лршйгяутфїхжх`, `6269-04` `нісйщеудтидхшсі`, `6271-07` `свсєщтчгвшйтж` and `6271-08` `(л)рибтжаєєхспп` each give a clean surname and forename (one letter off in `6269-04`). These corrections are not yet in `transcription.txt`.

## Escalation

1. Re-transcribe every non-exact cipher block on ff. 232–235 (`avr.org.ua` record `6269`) and ff. 238–240 (record `6271`) from high-resolution image crops, paying particular attention to dropped letters that break the period-7 key phase in the middle of surname+given-name runs.
2. Check whether any repeated typewriter slips (e.g., `гаїстхробрідсфкі`, `зокомара`, `переволоцна`, `ужня`, `хватід`) are original typist errors on the archival typescript or scan misreadings.
3. Re-run `replay.py`, `docs/_replay.py`, and `control.py` after scan re-verification; keep every unresolved name or village marked `[...]` until exact key replay reaches the read bar.
