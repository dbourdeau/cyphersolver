# Reading — SWET Radiogram No. 659 (16 July 1921, Bilingual Russian → German)

**Catalogue:** `#6339` (CAW-WBH, NDWP Division II, I.301.8.660, part 2, PDF p. 15, sheet 154, L. 567)  
**Route:** Viktor Kopp (Berlin, relaying Yakov Mirov and Oskar Rusch) → Georgy Chicherin, Maxim Litvinov, and Solomon Lozovsky (Moscow)  
**System:** Bilingual SWET 1921 with 24-column transposition Order `052` (`a = b = 052`, `c = e = 634` digits = `317` dinomes):
- **Pairs 1–245 (0-based `0..244`, 490 digits):** Russian SWET table (`targets/swet1921/key.tsv`, unchanged)
- **Pairs 246–317 (0-based `245..316`, 144 digits):** German SWET-Latin table (`targets/swet1921_latin/key.tsv`, unchanged; `extended_key.tsv` gives the identical string), triggered explicitly by the Russian cue `понемецки` ("in German") at pairs 241–245 (`33=по, 35=не, 10=ме, 21=ц, 80=ки`). As in the other bilingual SWET dispatches (Nos. 604 and 684), the period dinome shifts cleanly from `90` (Russian) to `97` (Latin) at the switch boundary.

## Normalised Bilingual Reading

⟨Msp de Poz dnia 19/7 godzina 0905 / 154 L.567 / nr 201 Berlin 148 18 5 s= Tschitszherin moskau funkspruch mummer 659 16 juli 1921 (swet)⟩

### Part 1 — Russian (Pairs 1–245, `targets/swet1921/key.tsv`)

Чичерину, Литвинову. Самым решительным образом протестую против обращении Пятницкого ко мне по коминтерновским делам. Коминте[р]ном, как [второи] секретарь миссии, ничего общаго не имею. Их поручении исполнять не буду. Пусть адресуют Томасу. А[б]зац. Поляки не визируют без предвар [запроса] Варшавы русских паспортов не по с[л]ужебным делам. Ето тормозит работу. Необходимо принять меры снятию [сего] ограничения. Миров. По немецки:

### Part 2 — German (Pairs 246–317, `targets/swet1921_latin/key.tsv`)

An Losowski. Internationaler Metallar[be]iterkongress [tagt] achten August in Luzern, Schweiz. Delegation senden. Rusch.

⟨Kopp⟩

## Literal Word-by-Word Audit

- **Russian body (pairs 1–245):** `51 / 57` words stand whole verbatim (`89.47%`; `6` holes). Standard SWET orthographic conventions (`й → и` in `обращении`, `поручении`; `э → е` in `ето`, since `targets/swet1921/key.tsv` has no `й` or `э`), authentic pre-reform genitive `общаго`, and telegraphic abbreviation `предвар` (*предварительного*) are counted as literal.
  - **6 Russian holes:**
    1. `коминте[0?]ном` → `Коминте[р]ном` (pair 72 = `0?`, from `L03 g2 40656.2` + `L08 g2 67?51.3` faint/abraded digit; `03 = р`)
    2. `всерои` → `[второи]` (pairs 77–80: `47=в, 87=се, 38=ро, 01=и`; single-digit radio/typing slip `8` for `9` in `L06 g1 32809.3`, where `97 = то` restores `второи`, "Second [Secretary of the Mission]")
    3. `а[?4]зац` → `А[б]зац` (pair 140 = `?4`, from `L07 g11 89?13.3` overstruck `3/8` + `L02 g5 41837.1`; `34 = б`)
    4. `запроти` → `[запроса]` (pair 165 = `29=ти`, from `L05 g5 72531.2` + `L08 g9 69145.2`; single-digit slip `2` for `1` in `72531.2`, where `19 = са` restores `запроса`)
    5. `с[0?]ужебным` → `с[л]ужебным` (pair 186 = `0?`, from `L06 g3 80918.2` + `L07 g7 ?7363.1` overstruck `7/8`; `07 = л`)
    6. `сева` → `[сего]` (pair 229 = `58=ва`, from `L04 g7 91235.5` + `L01 g6 78228.5`; single-digit slip `8` for `5` in `78228.5`, where `55 = го` restores `сего`)
- **German tail (pairs 246–317):** `11 / 13` words stand whole verbatim (`84.62%`; `2` holes). Both `targets/swet1921_latin/key.tsv` (80 cells) and `targets/swet1921_latin/extended_key.tsv` (90 cells) produce the identical 72-pair output (`71 / 72` pairs mapped).
  - **2 German holes:**
    7. `metallar?iterkongress` → `Metallar[be]iterkongress` (pair 270 = `57=?`, from `L06 g4 66352.4` + `L07 g8 46798.3`: single-digit slip `5` for `6` in `66352.4`, where `67 = be` in `targets/swet1921_latin/key.tsv`)
    8. `taggt` → `[tagt]` (pairs 280–283: `95=ta, 29=g, 29=g, 06=t`, doubled `g` in sender/clerk spelling)
- **Combined bilingual dispatch:** **`62 / 70` literal words (`88.57%`, `read_share = 0.886`, `8` holes)** → `read in part`.
- **Unmapped/illegible dinomes:** `3` illegible `?` pairs in Russian (from the 3 genuinely overstruck/abraded sheet digits; `0` unassigned `00`/`61` cells) + `1` unmapped pair (`57`) in German (`4 / 317` total; `313 / 317 = 98.74%` mapped).
