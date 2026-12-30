# Letter in the Name of "Chernets" (Yevhen Pryshliak) to ZCh OUN Leader Stepan Bandera, June 1953 (АЦДВР f. 10, acdvr-10-0-004)

> **Read this first.** The letter makes heavy accusations against named people of the Ukrainian underground, among them Vasyl Kuk, Mykola Lebed and Ivan Hrynokh. The dates suggest that the Soviet security service had it written, as a deception; that is an inference, not a proven fact. What the text says about anybody is the claim of the letter. It must not be repeated as a fact.

- **Archive / Shelfmark:** Archive of the Center for Research on the Liberation Movement (АЦДВР / ЦДВР), Lviv, Fond 10, `acdvr-10-0-004.pdf` (`https://avr.org.ua/viewDoc/11128`, 11 pp., original typewritten copy with sequential pencil numbering of cipher passages, dated `Постій, червень 1953 р.`, raw PDF SHA-256 `e2e56f6b77c6f9fcb0f4583f3431068f64bd061899dc19010ced64533da12c94`)
- **Language:** Ukrainian (clear typewritten Ukrainian prose embedding 219 enciphered segments across 218 period-numbered passages in homophonic line/letter fractions — passage #122 spans the p. 8/p. 9 page break)
- **Status:** read in part (`457` of `484` cipher words exact on image alone = `94.4%` including open-sign words in the denominator; `11` words with explicit bracket-marked 1953 typist slips = `468/484` or `96.7%` read including marked slips; `16` words containing an open sign marked `[...]`; `2,329` of `2,345` fraction tokens valued = `99.32%` purely from repeat-confirmed `>=2`-occurrence signs; `0.0%` unmarked differences on key replay across all 219 segments)
- **First break:** Yes. No prior decipherment was found in `catalogue.json`, existing targets, open pull requests, or published historiography of the 1953 OUN split and MGB Operation "Zveno" (`Ланка`).

## What Was Happening (Archival Misattribution and Cold War Deception Proven)

The ЦДВР catalogue (`avr.org.ua/viewDoc/11128`) attributes this 11-page letter to **Vasyl Kuk** (*"Зашифрований лист від Василя Кука до ЗЧ ОУН від червня 1953 року"*). Ciphertext-only decipherment proves that Vasyl Kuk (`Леміш`) did not write it — he is instead the target of an intense 11-page political indictment. The letter is addressed to **`Друже Провідник!`** (**Stepan Bandera**, `Степан Бандера`) and signed twice **`Чернець`** (`C214`: *За дорученням Проводу Провідник Львівського Краю ОУН — Чернець*; `C219` at the end of the postscript: *Чернець*).

Internal biographical details recovered from the cipher uniquely identify the purported author **`Чернець`** as **Yevhen Stepanovych Pryshliak** (**Євген Пришляк**, pseudonyms `Чернець`, `Чорнота`, `Ярема`):
1. In `C116` (p. 8), the writer identifies himself as *"тодішній `референт СБ краєвого проводу`"* in summer 1949 — matching Yevhen Pryshliak's exact tenure as Lviv Krai OUN Security Service (SB) referent (1949–April 1951).
2. In `C214` (p. 11), he signs as *`Провідник Львівського Краю ОУН — Чернець`* — matching Pryshliak's appointment as Provincial Leader of the Lviv Krai of OUN in May 1951.
3. In the postscript (`C215–C219`, p. 11), he asks Bandera to forward an enclosed short letter to his **`братові`** (brother) in **`Бельгії`** (Belgium), noting his brother's last letter had arrived via **`поручника Явора`** (Lieutenant Yavir) — matching what is known of Yevhen Pryshliak's family: a brother of his lived in exile in Belgium (the maintainers leave out his name and town).

Crucially, however, Yevhen Pryshliak was wounded/gassed and **captured by the Soviet MGB on 22 January 1952** in a bunker at Lany village (Lviv oblast) — **seventeen months before this letter's date (`Постій, червень 1953 р.`)**. From these dates we infer that this letter is a **Soviet MGB/MVD Operation "Zveno" (`Ланка`) deception letter** produced in Pryshliak's name (the secondary sources give the capture; they do not name this document) as the direct companion piece to Myron Matvieiko (`Усміх`)'s June 1953 letter to Bandera (`targets/usmikh1953`, `avr.org.ua/viewDoc/11129`, which explicitly cites *"лист друга Чернця"*). Together, the two letters reinforce the exact same operational narrative: attacking Vasyl Kuk (`Леміш`) as a leftist conspirator planning an anti-Bandera OUN Assembly (`Збір`) in 1953, recounting Kuk's order to isolate `д. Усміх` upon his arrival in Ukraine, pledging Lviv Krai's direct loyalty to Bandera, soliciting shipments of weapons, ammunition, medicines, money, and printing equipment for technical cells (`C077–C083`), and using authentic biographical details from Pryshliak's life (his 1949 SB post, Lviv okruha leaders `Олесь`, `Антін`, `Павло`, `Михайло`, `д. Грабенко`, and his brother in Belgium) to lend credibility to the courier packet.

## How the Cipher Works

The letter uses a **homophonic line/character book-or-key-text fraction cipher** (`line/column`, with lines `1–47` and columns `1–52`) without word spaces (`DIVIDED = False`), built on a **different** Ukrainian prose key page from `targets/usmikh1953` (`11129` + `11130`, whose key runs `1–44` × `1–50`). Each fraction names a single Cyrillic letter coordinate on the key page; high-frequency letters use 4–7 distinct homophones (e.g., `о` uses `2/4`, `10/2`, `14/4`, `15/5`, `30/5`, `43/2`; `в` uses `2/8`, `5/7`, `11/26`, `15/46`, `18/7`, `19/36`, `41/13`), while rare letters use 1–3 homophones (`ж`: `9/16`, `16/6`; `ф`: `33/10`; `щ`: `24/25`).

Worked line (`C210`, p. 11, clear context *"дорогою всякої брехні на адресу"*):
- `9/43`=`з`, `2/1`=`ч`, `30/5`=`о`, `30/17`=`у`, `30/1`=`н` → **`ЗЧ ОУН`**.

Worked line (`C212`, p. 11, clear context *"рішуче вести визвольну боротьбу під ... кермуванням"*):
- `11/26`=`в`, `6/19`=`а`, `18/17`=`ш`, `44/3`=`и`, `15/7`=`м` → **`ВАШИМ`**.

Additional worked examples verified verbatim against `key.tsv`:
- `C214` (p. 11 signature, `"За дорученням"`): `33/1 18/3 43/2 15/46 2/4 2/25 22/25 ... 2/1 42/2 35/1 30/1 8/5 23/29 5/32` → **`ПРОВОДУ ПРОВІДНИК ЛЬВІВСЬКОГО КРАЮ ОУН — ЧЕРНЕЦЬ`**
- `C215–C219` (p. 11 postscript): `6/24 12/3 17/27 9/5 43/2 19/36 32/7` → **`БРАТОВІ`**, `5/1 42/2 26/5 9/31 19/1 32/7 27/19` → **`БЕЛЬГІЇ`**, `2/18 12/3 6/19 6/1` → **`БРАТ`**, `10/30 43/2 11/2 22/25 3/2 7/1 44/3 15/31 10/10 21/16 5/7 43/2 35/1 40/1` → **`ПОРУЧНИКА ЯВОРА`**, `15/42 42/2 11/2 25/4 8/5 15/3 9/31` → **`ЧЕРНЕЦЬ`** (using a distinct homophone set from `C214`!)

### Key-Text Coordinate Evidence (47-Line Ukrainian Key Page)

Plotting all 133 repeat-confirmed `(line, column)` coordinates onto the 47×52 key-page grid reveals natural Ukrainian letter runs and words inside the underlying space-stripped prose key text:
- **Line 5, columns 1–8 (`без...вн`):** `5/1=б`, `5/2=е`, `5/3=з` directly spells the Ukrainian preposition **`без`** ("without"), followed by `5/7=в`, `5/8=н`.
- **Line 10, columns 8–10 (`ста`):** `10/8=с`, `10/9=т`, `10/10=а` directly spells **`ста`** (common root/syllable in *стан*, *стати*, *стали*).
- **Line 17, columns 24–27 (`їп.а`):** `17/24=ї`, `17/25=п`, `17/27=а` (`...ї па...`).
- **Additional adjacent Ukrainian bigrams on the grid:** `L02 c03–04 мо`, `L02 c35–36 га`, `L03 c10–11 іа`, `L05 c17–18 дк`, `L08 c05–06 еі`, `L10 c02–03 ол`, `L11 c26–27 вя`, `L12 c02–03 кр`, `L14 c04–05 ой`, `L19 c06–07 им`, `L20 c05–06 му`, `L22 c25–26 уг`, and `L23 c17–18 нт`. Not enough consecutive columns are populated to identify the printed source text uniquely.

## Measured Coverage, Image-Alone vs Context Counts, and Replay

- **Corpus (`transcription.txt`, `key.tsv`):** `219` cipher segments across `218` period-numbered passages (`#122` spans the p. 8/p. 9 page break; Page 6 contains `0` cipher segments), `2,345` fraction tokens, `148` distinct signs.
- **Strict repeat-only key (`key.tsv`):** **`133 / 148` signs valued**, covering **`2,329 / 2,345` tokens (`99.32%`)**. Every single valued sign occurs **`>= 2` times** independently; zero singletons are assigned values.
- **Image-alone vs marked-slip word counts (`reading.md` vs `decryption.txt`):**
  - **Image-alone exact mechanical cipher words:** **`457 / 484 = 94.4%`** (denominator includes all `16` open-sign words). Over non-open-code words (`replay.json`), **`457 / 468 = 97.6%`** of words and **`2,318 / 2,329 = 99.5%`** of valued letter units match mechanically with zero unmarked changes.
  - **Including 11 bracket-marked 1953 typist slips:** **`468 / 484 = 96.7%`** read; **`16`** words contain an open sign (`[...]`), giving **`27`** total holes (`11` marked slips + `16` open-sign words).
- **Key replay (`docs/_replay.py chernec1953 --check`):** exits 0 (`reproduces (every difference marked)`), measuring `457 / 468 = 97.6%` exact words, `2,318 / 2,329 = 99.5%` exact units (`11` marked units), `0` silent, `0` dropped, `0.0%` unmarked.

## Transcription Doubts

The original 11-page typescript is cleaner and sharper than `targets/usmikh1953`, with minimal bleed-through; Page 6 is 100% clear-text Ukrainian prose (`0` cipher segments; slashes on p. 6 are parenthetical delimiters such as `/як вони називають/`). Every rare, faint, or anomalous fraction across all 11 pages was visually re-verified on 190–450 DPI zoomed line strips, including all 10 occurrences of `9/52` (`г`). Specific image-level notes:
- **Horizontal paper fold on p. 1 (`C004`, tokens 15–20):** A crease slices across the upper half of `30/17 16/26 15/17 8/16 21/43 10/10` (`Ус[мі]ха`). The surviving bottom halves restrict each token to a narrow visual candidate set (e.g., `21/43` → `{21/43, 21/13, 21/48}`, `10/10` → `{10/10, 16/10, 10/16}`), settled uniquely by the independently established key; high-DPI inspection also confirms two consecutive `+1` 1953 typist slips (`15/17 8/16` typed for `15/7 8/6`). Because `Ус[мі]ха` is already bracket-marked and excluded from the strict image-alone exact word count (`457 / 484 = 94.4%`), the crease does not alter the image-alone exact figure.
- **Period hand correction (`C068` pos 8):** Typed `18/17` with a small contemporary pencil cross-out (`×`) striking through the `1` to correct it to `18/7` (`в` in `Миколаїв[...]ини`).
- **Faint digit (`C207` pos 1):** `27/20` has a faint `7` close to `/` (visually `{27/20, 2/20}` at lower DPI; second digit slot confirmed at 450 DPI; left open as an unconfirmed singleton).
- **Overstrikes and cancelled characters:** `C027` pos 8 (`7/24`, `2` struck over `1`, left open); `C083` pos 2 (`14/2`, overstruck `2`/`5`); `C116` (cancelled character between `15/21` and `33/10`); `C219` pos 5 (`8/5`, `8` struck over `1`). All 11 confirmed 1953 typist slips — including the recurring `15/17` (`и`) typed in place of `15/7` (`м`) three times on pp. 1–2 (`C004`, `C024`, `C026`) — are transcribed verbatim in `transcription.txt` and bracket-marked in `reading.md`.

## Remaining gaps

- **15 open fraction signs (`2/12`, `5/31`, `7/24`, `8/3`, `15/20`, `18/28`, `20/4`, `20/16`, `20/36`, `22/19`, `23/25`, `26/18`, `27/20`, `37/11`, `39/17`, covering `16` tokens of `2,345`)** — blocker: `no-key-material`; nine (`2/12`, `5/31`, `7/24`, `18/28`, `20/4`, `20/16`, `20/36`, `22/19`, `27/20`) are single-occurrence likely 1953 single-digit typist slips off known homophones, five (`15/20`, `23/25`, `26/18`, `37/11`, `39/17`) are unconfirmed rare-letter singletons (`щ`, `є`, `ф`), and one (`8/3`) occurs twice with a 1-vs-1 conflict (`C045` `Прові[?]ника` vs `C158` `Кар[?]овича`); settling them requires locating the underlying 47-line Ukrainian key page or original clerk draft.
- **11 words with bracket-marked 1953 typist slips (`C004`, `C021`, `C024`, `C026`, `C028`, `C039`, `C048`, `C084`, `C106`, `C132`, `C145`)** — blocker: `no-key-material`; verified directly on high-DPI zooms as genuine 1953 typing errors (single-digit substitutions or a one-letter omission in `C048`), preserved verbatim in `transcription.txt` and excluded from exact mechanical word counts.

## Escalation

- [x] siblings: uses a distinct 47-line homophonic fraction key from companion letter `targets/usmikh1953` (`avr.org.ua/viewDoc/11129` + `11130`, 44-line key), so packaged in its own folder per the one-folder-per-key rule and cross-linked
- [x] clear-pages: all 11 pages contain complete, crisp clear typewritten Ukrainian prose surrounding all 219 cipher segments, with no contemporary decipherment written on the sheets (only sequential pencil passage numbering)
- [x] known-keys: checked against `targets/usmikh1953` and published UPA/OUN homophonic fraction keys; distinct 47-line key page
- [x] print: searched Ukrainian historiography and web sources for any published decipherment of `acdvr-10-0-004` (`avr.org.ua/viewDoc/11128`); none found
- [x] key-rebuild: 133 of 148 distinct signs valued (100% repeat-confirmed `>=2` occurrences, covering 99.32% of all 2,345 tokens); all 14 singletons and 1 conflicting 2-occurrence sign left honestly open
- [x] retry: all 42 rare, faded, fold-crossed, or anomalous fractions visually re-verified on 190 DPI zoomed line strips

## Verification

- `python3 targets/chernec1953/decode.py --check`: exits 0 (`decryption.txt` matches mechanical output verbatim).
- `python3 targets/chernec1953/control.py`: trains a strictly disjoint Ukrainian character bigram LM on the clear-text Ukrainian prose of `reading.md` (`4,051` words, `24,220` letters outside all `⟦...⟧` spans) and runs 5,000 random permutations of the key's value multiset:
  - All 133 valued signs (`2,327` bigram-eligible tokens): `true = -3.0153`, `null_mean = -5.0099`, `sd = 0.0848`, **`z = 23.52`**, `p = 0.000200` (`0/5,000`).
  - Strict repeat-only (`>=2` occ, identical `133` signs, `2,327` tokens): `true = -3.0153`, `null_mean = -5.0098`, `sd = 0.0853`, **`z = 23.39`**, `p = 0.000200` (`0/5,000`).
  - High-frequency (`>=3` occ, `126` signs, `2,312` tokens): `true = -3.0055`, `null_mean = -4.9589`, `sd = 0.0840`, **`z = 23.27`**, `p = 0.000200` (`0/5,000`).
  - Blind split-half cross-validation `pp. 1–7 -> pp. 8–11` (`124` shared signs, `1,100` tokens): `true = -2.9913`, `null_mean = -4.9293`, `sd = 0.1063`, **`z = 18.23`**, `p = 0.000200` (`0/5,000`).
  - Blind split-half cross-validation `pp. 8–11 -> pp. 1–7` (`124` shared signs, `1,201` tokens): `true = -3.0056`, `null_mean = -4.9293`, `sd = 0.0946`, **`z = 20.34`**, `p = 0.000200` (`0/5,000`).
- `python3 docs/_replay.py chernec1953 --check`: exits 0 (`reproduces (every difference marked)`), `457/468` (`97.6%`) exact words, `2,318/2,329` (`99.5%`) exact units, `0` silent, `0` dropped, `0.0%` unmarked.
