# Notice taken down by "154", Stanislaviv region, 21 August 1945 (Catalogue #13073)

**Status:** read (22 cipher spans, 207 cipher letters; 205/207 exact = 99.03%; 28 of 30 cipher words exact = 93.3%, read by the short-text floor: 30 cipher words, 2 words with a single-letter typist slip; 0 unread holes).

**Not a first break.** Daniel Bourdeau (23 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-23/east_db/held.json`. The work in this folder was done without it.

## Document & Source
- **Archive & shelfmark:** Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 54, doc. 54-013.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [6796](https://avr.org.ua/viewDoc/6796) (1 typewritten leaf).
- **Date & author:** 21 August 1945 (`21.8.1945 р.`), taken down by OUN Security Service agent `"154"` (`Повідомлення приняв : "154"`), case of district leader `V-121 — V`.
- **Language:** Ukrainian (Galician/Western Ukrainian orthography of 1945).

## Cipher System & Key
- **System:** Period-7 numeric Gronsfeld (polyalphabetic Caesar) shift over the standard pre-1990 32-letter Ukrainian alphabet (`а б в г д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`, without `ґ` and with `ь` at position 31). On the typewriter, Russian `э` stands for Ukrainian `є`.
- **Key:** The digits of the document's own date `21.8.1945` -> **`[2, 1, 8, 1, 9, 4, 5]`** (`+k` mod 32 to encrypt, `-k` mod 32 to decrypt).
- **Alignment:** The 7-digit key starts at position 0 for each independent cipher span, runs continuously across word boundaries inside a span (e.g., `Ворона Василь Матвія пс. Ігор` as one 24-letter span), and in paragraph 3 (`в праці в ⟦Терпеляка⟧ в ⟦Залукві⟧`) continues across the intervening clear-text preposition `в` (starting `Залукві` at key offset 2 = `9 mod 7`).

## Historical Summary
An OUN Security Service (SB OUN) vetting/compromise report dated 21 August 1945 concerning **Vasyl Vorona**, son of Matvii, pseudonym **"Ihor"** (born 1914 in Komariv, Halych district, Stanislaviv region), district organizational referent (`V-121 — V`). The report documents his pre-war embezzlement of 700 zlotys from the Komariv cooperative and ties with Polish school director **Cherniak**; his 1939–1940 employment under **Terpeliak** in **Zalukva** and as state-farm secretary in **Komariv** under manager **Tsorevych** from **Serednie** (Voinyliv district), whom Vorona replaced after Tsorevych was jailed for three years; his 1943–1945 embezzlement of UNS supplies and organizational funds despite transfer orders from leader **Vsevolod**; breaches of conspiracy (opening courier mail and leaking leader "R"'s planned visit to the Komariv schoolteacher Kovakivna); and his suspicious dealings with the miller Tytur of Chetverky, identified as a major Soviet informer (*seksot*).

## Transcription doubts
- `Гал[и]чського` (S03, para. 1): enlarged 3x scan clearly shows `д з м и я ц б л ц д ч`; letter 4 (`и`) decodes mechanically to `а` (`галачського`), a single-letter typist slip (unshifted `и` instead of `п`). Checked: image, decode.
- `Цоревич[а]` (S12, para. 4): enlarged 3x scan clearly shows `ш п ш э ї к ь б`; final `б` decodes mechanically to `ь` (`цоревичь`), a 1-step typist slip for `в` (`а` + 2). Checked: image, decode.
- `Комарови` (S17, para. 9): enlarged 3x scan clearly shows `м п ф б щ т ж ї` (final `ї` rather than `й` as in S03/S04/S08/S15/S22), decoding mechanically to `комарови` (dialectal genitive/locative form, preserved unemended). Checked: image, decode.

## Verification
- **Replay:** `docs/_replay.py stanislaviv1945_154 --check` confirms 100% mechanical reproducibility with 0.0% unmarked differences.
- **Statistical control:** `control.py` scores the 207-letter decryption under a character bigram language model trained strictly on the disjoint clear-text Ukrainian paragraphs of the same leaf and tests 5,000 random 7-digit keys (`0..9`) and 5,000 random 7-shift keys (`0..31`), achieving decisive separation (`z >> 5`, `0/5000` exceedances).
