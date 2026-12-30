# OUN/UPA "Orko" Biographical Report (`orko1948`, post-1947)

## Summary

Two archival leaves in the Center for Research on the Liberation Movement (ЦДВР, Lviv), Fond 7, Opys 1, preserve the same short OUN/UPA underground biographical note headed **"Орко"** (*"уч. 7 кл."*, reporting on a 7th-grade pupil, born 1935 in Stavky, Yaniv raion, deported to Siberia with his family in 1939, and returned in 1947 to Rokytno near Lviv):

- **Bare ciphertext (`acdvr-7-1-022.pdf`, `avr.org.ua/viewDoc/8459`):** 1 handwritten leaf containing `28` enciphered Ukrainian words (`116` vertical `line/column` fraction tokens across `27` distinct signs) interspersed with clear dates (`1935 р.`, `1939 р`, `1947 р`).
- **Companion glossed copy (`acdvr-7-1-023.pdf`, `avr.org.ua/viewDoc/8460`):** 1 handwritten leaf carrying the full period interlinear Ukrainian decipherment above every cipher word plus a clear closing sentence (*"В школі найбільш цікавиться такими предметами як фізика і хімія."*).

**Status: `already solved`** (`first_break: false`, `method: "key recovered based on adjacent plaintext"`). The message was deciphered in its own time on companion copy `8460`. What this package adds is the ink-first transcription of both copies, recovery of the `27`-sign key table, reconstruction of Line 1 of the underlying Ukrainian key text (**`...не визволення Українського [народу]`**), documentation of six 1948 clerk-slip tokens across four words and the copyist's `+1` column drift (`2/28 → 2/29` for `д`) in `8460`, mechanical replay, and 5,000-trial statistical controls.

- **Measured counts (`8459` primary bare ciphertext, measuring the recovered key):** **`24 / 28` exact words (`85.7%`)** and **`110 / 116` exact fraction units (`94.8%`)** straight from `key.tsv`; all **`28 / 28` words (`100.0%`)** are read once the four words carrying six ink-confirmed 1948 clerk-slip tokens (`р-[н]`, `род[и]ною`, `в[и]ве[з]ений`, `повер[ну]в`) are bracket-marked (`0` silent, `0` dropped, `0.0%` unmarked in `docs/_replay.py`). Under strict exact-word counting without repairing those four slip-bearing words (`4` holes), the text entry stays `read in part` while the target class is `already solved`.

## Source and archival custody

- **Repository:** Center for Research on the Liberation Movement (ЦДВР / CDVR, Lviv), Fond 7, Opys 1:
  - `acdvr-7-1-022.pdf` — `https://avr.org.ua/viewDoc/8459` (bare ciphertext, 1 leaf, open public archive).
  - `acdvr-7-1-023.pdf` — `https://avr.org.ua/viewDoc/8460` (companion copy with period interlinear decipherment, 1 leaf, open public archive).
- Both raw archival PDFs are stored locally with SHA-256 checksums; no images or PDFs are committed to the repository.

## How the cipher works

Unlike homophonic OUN book ciphers that cycle across multiple coordinates for frequent letters, the `"Orko"` clerk built a **fixed first-occurrence coordinate table (`line/column`)** from a printed or typed Ukrainian nationalist text: almost every Cyrillic letter is assigned to its **earliest appearance** starting at Line 1, Column 1, and reused identically throughout the message.

Placing the 15 recovered Line-1 coordinates back into column order visibly reconstructs the opening phrase of Line 1:

| Col | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attested | **н** | **е** | **в** | **и** | **з** | · | **о** | **л** | · | · | · | **я** | **у** | **к** | **р** | **а** | · | · | **с** | **ь** | · | · | **г** | · |
| Reconstruction | н | е | в | и | з | [в] | о | л | [е] | [н] | [н] | я | У | к | р | а | [ї] | [н] | с | ь | [к] | [о] | г | [о] |

Letters absent from Line 1 take their earliest appearance on lower lines: Line 2 supplies `т` (`2/2`), `і` (`2/5`, plus singleton `2/3` in `звідки`), and `д` (`2/28`); Line 3 supplies `ж` (`3/3`), `б` (`3/6`), `м` (`3/16`), `х` (`3/19`), and `п` (`3/36`); Line 4 supplies `ш` (`4/5`); Line 5 supplies `й` (`5/13`); and Line 9 supplies `ю` (`9/32`).

**Worked words (`L7W2` and `L7W4`, token by token):**

- `3/19 1/7 2/28 1/4 2/2 1/20` → `х` `о` `д` `и` `т` `ь` → **`ходить`**
- `4/5 1/14 1/7 1/8 1/4` → `ш` `к` `о` `л` `и` → **`школи`**

**The name.** The pupil may still be living, so the surname and forename (`L1W1`, `L1W2`) are given by their initials in every file of this folder (maintainers, 30 Dec 2026). The cipher signs are kept as they stand on the leaf; both words were exact before they were masked and are counted so.

### Two-copy comparison (`8459` vs `8460`) and 1948 clerk slips

High-resolution (400-DPI) inspection of both leaves establishes two paleographic findings:

1. **Copyist column drift in `8460`:** In bare copy `8459`, the letter `д` is written `2/28` in all **7 of 7** occurrences (the forename, `родиною`, `звідки`, `до`, `де`, `ходить`, `до`). In glossed copy `8460`, the copyist writes `2/28` in the forename (Line 1) and then drifts to `2/29` in all **6 remaining occurrences** on Lines 4–7. Thus `8459` preserves the cleaner underlying key coordinate.
2. **Six shared 1948 clerk-slip tokens across four words (present in ink in both copies):**
   - `L3W3` (`р-[н]`): `1/4` (`и`) written for `1/1` (`н`) — likely visual confusion of handwritten Cyrillic `н`/`и` or `1`/`4`.
   - `L4W2` (`род[и]ною`): `1/14` (`к`) written for `1/4` (`и`).
   - `L4W4` (`в[и]ве[з]ений`): `1/14` (`к`) written for `1/4` (`и`) and `3/3` (`ж`) written for `1/5` (`з`).
   - `L5W3` (`повер[ну]в`): `1/7 1/4` (`о и`) written for `1/1 1/13` (`н у`).

## What was happening

The note records basic biographical vetting data collected by the post-war OUN underground in **Yaniv (now Ivano-Frankove) raion**, northwest of Lviv (Stavky and Rokytno are neighbouring villages in today's Yavoriv/Lviv area), shortly after 1947 (ca. 1948–1950, when a boy born in 1935 was in 7th grade). Following the Soviet annexation of Eastern Galicia in September 1939, thousands of Galician families were deported to Siberia; the family of the pupil was deported in 1939 and returned in 1947 to Rokytno, where the local underground reporter `"Orko"` logged his schooling and aptitude for physics and chemistry for potential youth recruitment or contact.

## Verification and controls

- **Mechanical decode (`decode.py --check`):** Reproduces `decryption.txt` identically (`28` words, `116` tokens).
- **Key replay (`docs/_replay.py orko1948 --check`):** `24 / 28` exact words (`85.7%`), `110 / 116` exact units (`94.8%`), `4` bracket-marked words (`28 / 28 = 100.0%` read incl. marked slips), `0` silent, `0` dropped, `0.0%` unmarked.
- **Null controls (`control.py`, 5,000 random value permutations each on a strictly disjoint 40,391-letter external Ukrainian character bigram LM):**
  - `all_valued` (`27` signs from `key.tsv`, `109` bigram-eligible tokens): `true = -2.6903`, `null = -4.3811 ± 0.2264`, **`z = 7.47`**, **`0 / 5,000`**.
  - `repeat_only_ge2` (`20` signs from `key.tsv`, `100` tokens): `true = -2.7062`, `null = -4.1869 ± 0.2335`, **`z = 6.34`**, **`0 / 5,000`**.
  - `split_L1_L4_to_L5_L7` (true held-out split: `23` signs learned strictly by majority vote from the `L1–L4` period glosses alone, with no access to `key.tsv` or `L5–L7` — note that `3/3` is honestly mislearned as `з` from the `L4W4` clerk slip; covers `49/54 = 90.7%` of `L5–L7` tokens with `46/49 = 93.9%` exact match against the `L5–L7` gloss; `16` shared signs, `47` bigram-eligible tokens): `true = -2.7794`, `null = -4.0614 ± 0.3057`, **`z = 4.19`**, **`0 / 5,000`**.
  - `split_L5_L7_to_L1_L4` (true held-out split: `20` signs learned strictly by majority vote from the `L5–L7` period glosses alone, with no access to `key.tsv` or `L1–L4`; covers `48/62 = 77.4%` of `L1–L4` tokens with `44/48 = 91.7%` exact match against the `L1–L4` gloss; `16` shared signs, `33` bigram-eligible tokens): `true = -2.6940`, `null = -4.0991 ± 0.3388`, **`z = 4.15`**, **`0 / 5,000`**.
- **AI verification note:** All transcriptions, key recovery, replay, and controls were produced and checked by AI agents; no human reader outside the project has audited this transcription.

## Transcription doubts

- `1/4` (`L3W3`, `р-[н]`) - read: `1/4` in ink (clerk slip for `1/1` = `н`); checked: image, decode; 400-DPI zooms of both bare copy `8459` and glossed copy `8460` show a clear `4` in the denominator despite the period gloss `р-н`.
- `1/14` (`L4W2` `род[и]ною` and `L4W4` `в[и]ве[з]ений`) - read: `1/14` in ink (clerk slip for `1/4` = `и`); checked: image, decode; 400-DPI zooms of both copies show two digits (`14`) in the denominator in both words.
- `3/3` (`L4W4`, `в[и]ве[з]ений`) - read: `3/3` in ink (clerk slip for `1/5` = `з`); checked: image, decode; 400-DPI zooms of both copies show `3/3` (which decodes to `ж` in `L6W6` `живе`).
- `1/7 1/4` (`L5W3`, `повер[ну]в`) - read: `1/7 1/4` in ink (clerk slip for `1/1 1/13` = `ну`); checked: image, decode; 400-DPI zooms of both copies clearly show denominators `7` and `4`.
- `2/28` vs `2/29` (`L1W2`, `L4W2`, `L5W2`, `L6W1`, `L6W4`, `L7W2`, `L7W3`) - read: `2/28` in primary bare copy `8459` (7/7 occurrences); checked: image, decode; 400-DPI zooms confirm bare copy `8459` writes `28` throughout whereas companion copy `8460` writes `28` once (the forename) and drifts to `29` in the remaining six places.
- `1/15` (`L5W1`, `Сибір`, 5th token) - read: `1/15` (`р`); checked: image, decode; in bare copy `8459` the lower loop of `5` in the denominator is slightly closed, while companion copy `8460` writes an unambiguously open `1/15`.
- `1/4` (`L5W2`, `звідки`, 6th token in companion copy `8460`) - read: `1/4` (`и`); checked: image, decode; `8459` writes a clean `1/4`, whereas `8460` visibly scratches out an initial `1/14` and corrects it to `1/4`, directly corroborating the clerk's `1/14`-for-`1/4` slip habit left uncorrected in `L4W2` and `L4W4`.

## Remaining gaps

- Four words with original 1948 clerk encoding slips (`р-[н]`, `род[и]ною`, `в[и]ве[з]ений`, `повер[ну]в`) - blocker: no-key-material; confirmed on 400-DPI zooms of both archival copies (`8459` and `8460`) to be encoding slips in the original ink rather than transcription errors, so they stay bracket-marked under strict replay.
- Exact printed/typed key page (`...не визволення Українського [народу]`) - blocker: no-key-material; locating the original Ukrainian key sheet would confirm the Line-2 coordinate of singleton `2/3` (`і`) in `звідки` alongside `2/5` (`і`).

## Escalation

- [x] siblings: checked neighbouring archival leaves in CDVR Fond 7 Opys 1; companion copy `8460` (`acdvr-7-1-023`) is the period decipherment of `8459`, and no further leaves in this key were found in the series.
- [x] clear-pages: inspected all clear text on `8459` and `8460` (headings `Орко`, `уч. 7 кл.`, dates `1935 р.`, `1939 р`, `1947 р`, and the clear closing sentence on `8460`); no key sheet survives alongside the leaves.
- [x] known-keys: tested against existing OUN/UPA fraction ciphers and candidate archival oaths in the fond; this 27-sign first-occurrence coordinate table is distinct from all previously catalogued keys.
- [x] print: searched for published readings or archival editions of the "Orko" ciphergram; no earlier reading or key publication was found outside companion archival copy `8460`.
- [x] key-rebuild: rebuilt the full 27-sign coordinate table directly from the 400-DPI ink-first transcriptions of both copies and reconstructed Line 1 (`...не визволення Українського...`).
- [x] retry: re-checked all six slip-bearing fraction tokens across four words (`L3W3`, `L4W2`, `L4W4`, `L5W3`) and all seven `д` coordinates (`2/28` vs `2/29`) on 400-DPI zoomed crops of both copies; no transcription error remains.
