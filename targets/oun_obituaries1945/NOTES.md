# Obituaries of Fallen OUN and UPA Members (Two Rolls, 1944–1945)

- **Catalogue ID**: `#13067`
- **Shelfmark**: Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 47, ff. 232–235 (record `6269`, Obituaries No. 11, 55 entries) and ff. 238–240 (record `6271`, 56 entries)
- **Online scans**: Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records `6269` and `6271`
- **Date**: 1944–1945
- **Plaintext language**: Ukrainian (Brody, Busk, and Zolochiv areas of Lviv Oblast)

## Cipher System

Both rolls use the exact same period-7 additive shift cipher over a 32-letter Ukrainian alphabet:

- **Alphabet** (32 letters; no `ґ`; **`й` placed immediately after `и` and before `і, ї`**; soft sign `ь` at index 31; typewriter `э` = `є`, `ъ` = `ь`):
  `а б в г д е є ж з и й і ї к л м н о п р с т у ф х ц ч ш щ ю я ь` (indices 0–31).
- **Key**: Repeating 7-step shift **`1 - 2 - 7 - 1 - 7 - 8 - 9`** (`C = (P + K[i mod 7]) mod 32`), resetting to position 0 at the start of each enciphered personal name block (surname + given name run together without space) and each enciphered home village block.

The non-standard placement of `й` before `і, ї` and `ь` at the end is uniquely established by multiple independent pairs across both rolls: e.g., `кути → лхщй` (`и + 1 = й`), `ожидів → пинепй` (`в + 8 = й`, `і + 7 = п`), `соколівка → трсптрілв` (`і + 8 = р`, `в + 9 = і`), `попівці → ррцїибс` (`і + 9 = с`), `бойцун → врочюх` (`й + 7 = о`, `у + 7 = ю`), and `пасічникстефан → рвшїбхплущєязц` (`ф + 7 = я`).

## Summary of Contents

The two rolls record **111 fallen OUN/UPA members and local self-defense ("bush") fighters** from the Brody, Busk, and Zolochiv regions of Lviv Oblast in 1944–1945, giving each member's pseudonym, enciphered real name, birth year, enciphered home village, social background, education, organizational role, and date/circumstances of death.

- **Record `6269` (ff. 232–235, 55 entries)**: Villages include Накваша (Nakvasha), Попівці (Popivtsi), Нем'яч (Nemiach), Тетільківці (Tetilkivtsi), Гаї Старобрідські (Hai Starobridski), Стиборівка (Styborivka), Ходорів (Khodoriv), Літовищі (Litovyshchi), Пеняки (Peniaky), Чепелі (Chepeli), Бучина (Buchyna), Гаї Дітковецькі (Hai Ditkovetski), Суховоля (Sukhovolia), Черниця (Chernytsia), and Підкамінь (Pidkamin).
- **Record `6271` (ff. 238–240, 56 entries)**: Villages include Ожидів (Ozhydiv), Кути (Kuty), Переволочна (Perevolochna), Ушня (Ushnia), Закомар'я (Zakomaria), Соколівка (Sokolivka), Сасів (Sasiv), Побіч (Pobich), Розваж (Rozvazh), Бужок (Buzhok), Підгірці (Pidhirtsi), Хватів (Khvativ), Юськовичі (Yuskovychi), Боложинів (Bolozhyniv), Гутисько Олеське (Hutysko Oleske), and Брахівка (Brakhivka).

## Verification

- **Statistical control** (`control.py`): Out-of-sample Ukrainian character bigram model trained strictly on the clear biographical prose of the same two rolls scores the recovered key `[1, 2, 7, 1, 7, 8, 9]` against 2,000 random period-7 keys on all 221 cipher blocks (2,359 letters).
- **Key replay** (`replay.py` / `replay.json`): All 221 cipher blocks (2,359 letters) verified 1-to-1 via deterministic Cyrillic→Latin transliteration with **0.0% unmarked differences** (all scribal/typewriter slips explicitly bracketed in `reading.txt`).
