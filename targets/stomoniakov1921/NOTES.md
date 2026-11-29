# Letter traffic to Stomoniakov and Kopp, April–June 1921: ciphertext-only keys and partial readings (`m0505`, `m0516`, `m0616`, `m0426`)

Status: no write-up

Four Moscow-to-Berlin Soviet diplomatic and foreign-trade radiograms in 5-letter Latin groups from NARA RG 59, Central Decimal File 861.00, microfilm M316 rolls 42–43 (digitised as RG 64 copies; intercepted at the US High Commission, Constantinople, and forwarded by Admiral Mark L. Bristol). Each radiogram uses its own columnar transposition key over Latin-transliterated Russian (`Q` = `ь/ъ`, `J` = `ж`, `Z` = `з/ц`, `CH/KH/X` = `х`, `CH` = `ч`, `SH` = `ш`, `SCH/SZ` = `щ`, `IU` = `ю`, `IA` = `я`, telegraphic separator `X`, and spelled-out punctuation `zpt`, `tchk`, `stop`, `dvoetochie`). Two sibling radiograms from the same file were split off earlier into [`targets/lejava1921/`](../lejava1921/NOTES.md) and [`targets/voikov1921/`](../voikov1921/NOTES.md); [`targets/voikov1921b/`](../voikov1921b/NOTES.md) is the continuation of `voikov1921` on the same 24-column key; the figure traffic is [`targets/kopp1921/`](../kopp1921/NOTES.md) and [`targets/krassin1921/`](../krassin1921/NOTES.md).

**Provenance of discovery vs clean Wikipedia-only corroboration (28 Nov 2026):**
- **Stage 1 (initial exploratory discovery):** An exploratory solver run built an order-1..5 LLR table from Russian Wikipedia extracts combined with the repository's three published sibling readings (`krassin1921`, `lejava1921`, `voikov1921` repeated `15×`) and manually added 1921 telegraphic phrases repeated `80×` (including phrases from `voikov1921b`'s Nov 2 partial decode). That run located the column keys of `m0505` (`W = 23`), `m0516` (`W = 19`), and `m0616` (`W = 20, tail_lost = 34`) and the two surviving column blocks of `m0426`.
- **Stage 2 (frozen Wikipedia-only rerun and statistical controls, `verify_stomoniakov.py`):** To verify that no sibling reading or boilerplate phrase is needed, `ru_wiki_corpus.txt.gz` (`80,615` bytes, `168,537` Russian characters, SHA-256 `6eb50ffca5338956...`, CC BY-SA 4.0) freezes the pure Wikipedia article extracts alone (zero 1921 telegram texts, zero boilerplate) and splits them into a 60% Stage-2 solver half (`90,516` Latin letters) and a disjoint 40% Stage-2 evaluation half (`56,647` Latin letters; note that those Wikipedia articles were part of Stage 1's broad Wikipedia pull, so the 40% split is disjoint from the Stage-2 solver half rather than unseen in Stage 1). At the stated geometries, the Stage-2 Wikipedia-only solver (`verify_stomoniakov.py --full-shuf`) independently recovers the **exact** posted permutations of `m0505` (`z = 16.01`), `m0516` (`z = 9.49`), and `m0616` (`z = 35.98` with `LOZQKA` masked / `z = 42.27` reframed).
- **Prior-art search:** Checked this repository, its issues/PRs, `pangoleen/cipher-readings`, Cryptiana, Tiltman's *Experiences 1920–1939*, Chernoperov on Kopp, online OCR of *Dokumenty vneshnei politiki SSSR* vol. IV (`militera.lib.ru`) and *Sovetsko-germanskie otnosheniya* vol. 2 (`docs.historyrussia.org`), and Russian/English web searches; no matching plaintext or decipherment was found (`TNA HW 12` and `NARA RG 457 6707N` remain unchecked, so `first_break` is left omitted per `profile.schema.json`).

**Outcome (28 Nov 2026): key recovered from ciphertext-only (`class: read in part`, `key: partial`).**
- **Three complete column permutations recovered and read in part (`66 / 130 = 0.508` across the three messages under the strict 16 Nov 2026 cipher-word rule, reproduced identically by `v10_relabel.measure_detail`):**
  1. **`voikov-5may` (`m0505.txt`, frame `042-0614`, 5 May 1921, intercepted 12 May):** Voikov to Stomoniakov via Kopp (`01009/32084`, `RAYON`, `NR 1533 VOIKOV NR 2161/C`). Complete columnar transposition, **W = 23**, `208` letters (`23 × 9 + 1`), read-out order `[4, 17, 5, 20, 0, 2, 9, 1, 7, 12, 11, 22, 6, 18, 19, 21, 3, 10, 15, 16, 14, 13, 8]`. Stage-2 100-shuffle full-solver control **`z = 16.01`** (`+2.0581` vs mean `+0.8334`, max `+1.0369`); 40% Wikipedia 4-gram score vs `2,000` random keys **`z = 16.0`** (`-3.1373` vs mean `-5.1473`, max `-4.7026`). Strict cipher-word share **`18 / 33 = 0.545`** (`18` exact words, `15` holes).
  2. **`krasin-16may` (`m0516.txt`, frame `042-0627`, 16 May 1921, intercepted 17 May):** Leonid Krasin to Stomoniakov via Kopp (`00602/21574`, `R A Y O N`, `Nr 1707/894/S KRASSIN`). Complete columnar transposition, **W = 19**, `157` letters (`19 × 8 + 5`; 1 LLM scan misread `PINOS -> PDNOS` on cipher line 3 group 6 corrected from `042-0627`), read-out order `[8, 6, 11, 13, 15, 2, 9, 10, 12, 16, 18, 0, 14, 1, 5, 3, 4, 7, 17]`. Stage-2 100-shuffle full-solver control **`z = 9.49`** (`+1.7802` vs mean `+1.0863`, max `+1.2874`); 40% Wikipedia 4-gram **`z = 10.2`** (`-3.4021` vs mean `-4.9581`, max `-4.3945`). Strict cipher-word share **`19 / 26 = 0.731`** (`19` exact words, `7` holes).
  3. **`voikov-16jun` (`m0616.txt`, frame `043-0436`, 16 June 1921, intercepted 17 June):** Voikov to Stomoniakov via Lutovinov (`RAYON`, `00908/24898 16 JUNE 1921 2218 VOIKOV`). Columnar transposition, **W = 20**, `tail_lost = 34` (`489 = 20 × 24 + 9` cells after reframing group 2's 6-letter `LOZQKA -> LZQKA` per `m0616.key.json`; sign-accounted `490`-cell replay with `LOZQKA` retained is preserved in `decryption_m0616_raw490.txt`; group 73 at line 7 group 8 is `.....` = `?????`, and `...........` precedes `00908/24898` where column 2 [25 chars] and the bottom 9 rows of column 12 were lost), read-out order `[14, 7, 13, 5, 16, 18, 8, 4, 10, 1, 0, 15, 3, 17, 6, 11, 19, 9, 12, 2]`. Stage-2 100-shuffle full-solver control **`z = 35.98`** masked / **`z = 42.27`** reframed; 40% Wikipedia 4-gram **`z = 18.5`** masked / **`z = 19.2`** reframed (`-2.6149` vs mean `-4.9825`, max `-4.5668`). Strict cipher-word share **`29 / 71 = 0.408`** (`29` exact words, `42` holes).
  - *Note for maintainer review (`reading_review`):* Because `docs/_check_reading.py` skips Cyrillic (`shape: "other script"`) and every sentence contains at least one bracketed radio slip, supplied preposition, or missing column-2 letter, these three messages are filed as `read in part` following the precedent of [`lejava1921`](../lejava1921/NOTES.md) (`0.429`, `grade B`) and [`voikov1921`](../voikov1921/NOTES.md) (`0.600`, `grade B`), with `reading_review` left empty per `CONTRIBUTING.md` for the reviewer to grade or reclassify (`m0616` in particular carries missing column 2 in every row).
- **Fourth message (`lejava-26apr`, `m0426.txt`, frame `042-0250`, 26 April 1921, intercepted 27 April — `decoded, not read`, `key: partial`):** Lejava to Kopp (`LUETZOWUFER 1`, `......ICACD ... 26 APRIL 000 26 NR 1428 LEJAVA NR 1876/S`). The `226` surviving letters (`44` five-letter groups + 6-letter final `ETKOLV`) form `2` trailing letters (`ic`) plus `8` columns of height `25` and `1` column of height `24` (`s[52:76]`). `m0426.key.json` records the tentative Stage-1 two-block alignment (`yvpo??altru??`, `LLR5 = +0.8576`, 40% Wikipedia 4-gram `LP4 = -3.2293` over `76` intact windows, `z = 4.7` vs `2,000` random keys); it is **not** independently confirmed by the Stage-2 pure-Wikipedia solver at `W = 13, pre = 96`, which instead finds a competing abutted alignment `[1, 0, 11, 12, 6, 7, 10, 5, 4, 8, 3, 9, 2]` (`??yvopaltru??`, swapping two columns of the 4-column block to `yvop` and placing it directly beside `altru`, `LLR5 = +0.8351`, `z = 6.23` vs `100` shuffles, `LP4 = -3.9287` over `149` windows). Moreover, $\ge 1$ missing internal column can separate the two blocks (e.g. `W = 12, pre = 71` yields `yvpo?altru??` with a single internal `?`), and total width and horizontal wrap remain open; `lejava-26apr` therefore stays a tentative partial block alignment (`decoded, not read`).

---

## 1. Why Earlier Runs Missed These Radiograms, and Linguistic Selection of `m0616`'s Grid

1. **Transliteration conventions:** Earlier runs (`joint.py`) mapped `ж -> zh`, `х -> h`, `ц -> c`, `щ -> shch` and stripped punctuation, whereas the 1921 Moscow–Berlin clerks wrote `ж -> j`, `х -> ch/kh/x`, `ц -> z`, `щ -> sch/sz`, word-separator `x`, Western spellings (`deutsche zeitung`, `helsingfors`, `stockhol[m]`), and spelled-out punctuation (`zpt`, `tchk`, `stop`, `dvoetochie`).
2. **Linguistic resolution of `(W = 20, tail_lost = 34)` on `m0616.txt`:** Appending additional completely lost (`?`) columns at the end of the read-out order — e.g. `(21, 59)` or `(22, 84)`, i.e. `(20 + k, 34 + 25k)` — preserves all `331` intact 4-gram windows and therefore ties on window-only n-gram score. `(W = 20, tail_lost = 34)` is uniquely selected by the Russian text itself: across all 25 rows, column 2 supplies **exactly one missing letter** per word (`va[s]ha`, `raz[r]eshaem`, `tolqk[o]`, `[n]ariady`, `b[e]z`, `podtverjden[i]ia`, `peres[m]atrivaetsia`, `v[s]nx`, `sokra[s]zaiutsia` [forming `sz = щ`], `z[a]iavki`, `p[o]`, `torm[o]zitsia`, `[o]t`, `poslan[n]oi`, `[n]evypolnennych`, `nar[i]adov`, `zak[a]zov`, `proizveden[n]ych`, `po[l]ucheniia`, `p[o]dtverditq`, `s[m]ojem`, `neskolqkic[h]`, `iasnyc[h]`, `kotory[c]h`, `[s]to`), while every right-edge row wrap (`r|az[r]eshaem`, `tol|qk[o]`, `per|es[m]atrivaetsia`, `sok|ra[s]zaiutsia`, `to|rm[o]zitsia`, `nomer|ov`, `koto|ry[c]h`) is direct with `0` missing columns.

---

## 2. Full Decipherments, Readings, and Bracket-Mirrored Translations

### 2.1 `voikov-5may` (`m0505.txt`, frame `042-0614`, W = 23, 208 letters)
- **Heading in clear:** `MAY 12th 1921 FROM MOSCOW TO BERLIN / KOPP BERLIN MAASENSTRASSE NEUN FUER STOMONIAKOV / 01009/32084---RAYON-- ... 01009/32084 5 MAIA NR 1533 VOIKOV NR 2161/C--`
- **Read-out order (0–22):** `[4, 17, 5, 20, 0, 2, 9, 1, 7, 12, 11, 22, 6, 18, 19, 21, 3, 10, 15, 16, 14, 13, 8]`

**Unedited decryption (`decryption_m0505.txt`):**
```text
vasharaeionomtrpervyixd
vasemqaprbliadvoetochie
soobszrniiieitschezeitu
ngxdenejmykhvoprosakhnb
medlennodaitevgazetures
koekategoricheskoeoprov
erjeneestopvpredqxjodob
nykhsluchaiakhdeistvuit
exbezvsiakogozamedlenii
a
```

| Decrypted (`x` = separator) | Russian (`reading_m0505.txt`) | English (`translation_m0505.md`) |
|---|---|---|
| `vasha raeio nomtr pervyi x dva semq aprblia dvoetochie` | Ваша ра[д]ио ном[е]р первый [от] два семь апр[е]ля двоеточие: | Your [radio] [number] one [of] twenty-seven [April], colon: |
| `soobszrnii ieitsche zeitung x denejmykh voprosakh` | [по] [поводу] сообщ[е]ний «[?Deu]tsche Zeitung» [о] денеж[н]ых вопросах | [regarding] the [reports] of «[?Deu]tsche Zeitung» [on] [monetary] questions, |
| `nbmedlenno daite v gazetu reskoe kategoricheskoe oproverjenee stop` | н[е]медленно дайте в газету ре[з]кое категорическое опровержен[и]е стоп. | [immediately] place in the newspaper a [sharp], categorical [refutation], stop. |
| `vpredq x jodobnykh sluchaiakh deistvuite x bez vsiakogo zamedleniia` | Впредь [в] [п]одобных случаях действуйте без всякого замедления. | Henceforth [in] [similar] cases act without any delay. |

- **Strict cipher-word share (`16 Nov 2026` rule, matched by `v10_relabel.measure_detail`):** `18 / 33 = 0.545` (`18` exact words; `15` holes = `10` words with single-letter radio/phonetic slips `raeio, nomtr, aprblia, soobszrnii, ieitsche, denejmykh, nbmedlenno, reskoe, oproverjenee, jodobnykh` + `5` supplied Russian words `[от], [по], [поводу], [о], [в]`).

---

### 2.2 `krasin-16may` (`m0516.txt`, frame `042-0627`, W = 19, 157 letters)
- **Heading in clear:** `MAY 17th 1921 FROM MOSCOW TO BERLIN / BERLIN KOPP FUER STOMONIAKOV.----00602/21574--R A Y O N-- ... 00602/21574 16 MAI Nr 1707/894/S---KRASSIN.`
- **Read-out order (0–18):** `[8, 6, 11, 13, 15, 2, 9, 10, 12, 16, 18, 0, 14, 1, 5, 3, 4, 7, 17]`

**Unedited decryption (`decryption_m0516.txt`):**
```text
vasheradioshesmogom
aiaxodinshestqsemqs
hestqstoptakaiakonz
essianaskraineinter
esuetstopnacninaite
peregovorysegodniav
yezjaiuberlincnerez
helsingforsstockhol
tstop
```

| Decrypted (`x` = separator) | Russian (`reading_m0516.txt`) | English (`translation_m0516.md`) |
|---|---|---|
| `vashe radio shesmogo maia x odin shestq semq shestq stop` | Ваше радио шес[т]ого мая [номер] один шесть семь шесть стоп. | Your radio of the [sixth] of May, [number] one six seven six, stop. |
| `takaia konzessia nas kraine interesuet stop` | Такая концесс[и]я нас крайне интересует стоп. | Such a [concession] interests us extremely, stop. |
| `nacninaite peregovory segodnia vyezjaiu berlin cnerez helsingfors stockholt stop` | На[ч]инайте переговоры, сегодня выезжаю [в] Берлин [ч]ерез Helsingfors Stockhol[m] стоп. | [Begin] negotiations; today I am departing [for] Berlin [via] Helsingfors (Helsinki) and Stockhol[m], stop. |

- **Historical consistency:** Foreign Trade Commissar Leonid Krasin travelled from Moscow via Helsinki (*Helsingfors*) and Stockholm to Berlin and London in May 1921; compare Nr 451 sent by Krasin from Berlin on 30 May 1921 (`targets/krassin1921/`).
- **Strict cipher-word share:** `19 / 26 = 0.731` (`19` exact words; `7` holes = `5` slipped/orthographic words `shesmogo, konzessia, nacninaite, cnerez, stockholt` + `2` supplied words `[номер], [в]`).

---

### 2.3 `voikov-16jun` (`m0616.txt`, frame `043-0436`, W = 20, `tail_lost = 34`, N = 489)
- **Heading in clear:** `[J]UNE 17th 1921 FROM MOSCOW TO BERLIN / LUTOVINOV FOR STOMONIAKOV BERLIN.--- / RAYON ... ...........00908/24898 16 JUNE 1921 2218 VOIKOV----`
- **Read-out order (0–19):** `[14, 7, 13, 5, 16, 18, 8, 4, 10, 1, 0, 15, 3, 17, 6, 11, 19, 9, 12, 2]`
- **Framing of group 2 (`LOZQKA`), group 73 (`.....`), and lost tail (`34` chars):** The scan `043-0436` confirms that group 2 was typed as 6-letter `LOZQKA` on the Constantinople sheet (`m0616.txt` preserves `LOZQKA` verbatim, and `decryption_m0616_raw490.txt` preserves the sign-accounted `490`-cell replay without deletion, where all columns after index 6 shift by one cell). Every other intact group has 5 letters (group 73 at line 7 group 8 is `.....` = `?????`, and `...........` precedes `00908/24898`). From the decipherment — not from the scan — `O` is inferred to be an extraneous character (`LOZQKA -> LZQKA`, `drop_typist_insertion` in `m0616.key.json`, scoring best of the 6 single-character deletions): that reframing restores `91 × 5 = 455` positions and slots `l-z-q-k-a` into rows 6–10 of column 14 (`p[l]an`, `[z]aiavki`, `znachit[elq]no`, `n[ark]omzema`, `izme[niaiut]sia`, all five conservatively counted as holes). Column 2 (`25` chars) and the bottom `9` rows of column 12 (`25 + 9 = 34` chars) were lost at the truncated tail.

**Reframed decryption (`decryption_m0616.txt`, applying `LOZQKA -> LZQKA` from `m0616.key.json`; unreframed 490-cell replay in `decryption_m0616_raw490.txt`):**
```text
va?havosqwogziiuniar
az?eshaempokupatqtol
qk?bumagustolostalqn
ye?ariadynevypolniat
eb?znashegooodtverjd
en?iastopvesqplanper
es?atrivaetsuazaiavk
iv?nxznachitilqnosok
ra?zaiutsianerkomzem
az?iavkiizmeaiaiuasi
ap?suszestvurabotato
rm?zitsianepolucheni
em?tvasotchetapoposl
an?oiformetakjenomer
cv?evypolnenycdeszen
ar?adovsummy?annyehz
ak?zovisummy?roizven
ei?ych?latej?istopdo
po?uch?niiav?egoetog
op?dtv?rditq?ariadyn
es?oje?krome?eskolqk
ic?dli?nasvp?lneiasn
yc?obutverjd?niikoto
ry?hjdempost?novleno
ia?tostop
```

**Russian reading (`reading_m0616.txt`, `29 / 71 = 0.408`):**
> Ва[ш]а вось[мого] июня: раз[р]ешаем покупать тольк[о] бумагу сто[п].
Остальные [н]аряды не выполня[й]те б[е]з нашего [подтверждени]я стоп.
Весь п[л]ан перес[матривается], [з]аявки В[С]НХ значит[ель]но сокра[щ]аются, Н[арк]омзема з[а]явки изме[няют]ся п[о] существу; работа торм[о]зится неполучением [о]т вас отчета по послан[н]ой форме, также номер[о]в [невыполненных] еще нар[я]дов, суммы [данных] зак[а]зов и суммы [произведенн]ых [платеже]й стоп.
До по[луче]ния в[с]его этого п[одтве]рдить [н]аряды не с[можем], кроме [нескольких] дл[я] нас вп[о]лне ясны[х], об утвержд[е]нии которы[х] ждем пост[ановлени]я [С]ТО стоп.

**Bracket-mirrored English translation (`translation_m0616.md`):**
> [Your] (telegram) of the [eighth] of June: [we authorize] buying [only] paper, [stop].
Do not [fulfill] the remaining [purchase orders] [without] our [confirmation], stop.
The entire [plan] [is being revised], the [requisitions] of V[S]NKh (Supreme Council of the National Economy) are being [significantly] [reduced], [Narkomzem's] (People's Commissariat of Agriculture's) [requisitions] [are being altered] [in] substance; the work [is being held up] by non-receipt [from] you of a report in the [sent] form, as well as the [numbers] of the [purchase orders] [not] yet [fulfilled], the amount of [placed] [orders] and the amount of [completed] [payments], stop.
Until [receipt] of [all] this [we shall] not [be able] [to confirm] [purchase orders], except for [several] that are [completely] [clear] [for] us, concerning the [approval] [of which] we await a [resolution] of [S]TO (Council of Labor and Defense), stop.

---

### 2.4 `lejava-26apr` (`m0426.txt`, frame `042-0250`, tentative 4+5 column blocks — `decoded, not read`)
- **Heading in clear:** `FROM MOSCOW TO BERLIN APRIL 27th 1921 / KOPP BERLIN LUETZOWUFER 1----- / ......ICACD ... RKSRK ETKOLV 26 APRIL 000 26 NR 1428 LEJAVA NR 1876/S---`
- **Tentative partial block alignment (`decryption_m0426.txt`):** The `226` surviving letters (`44` five-letter groups + 6-letter `ETKOLV`) form `2` trailing letters (`ic`) plus `8` columns of height `25` and `1` column of height `24` (`s[52:76]`), arranged in `m0426.key.json` (Stage-1 alignment, not independently confirmed by the Stage-2 solver) into a 4-column block (`yvpo / zpso / nsat / srot / oogr ...`) and a 5-column block (`altru / ctzro / dzato / sitel / otdel ...`). While n-gram scoring cannot fix the exact gap width ($\ge 1$ missing column; `W = 12, pre = 71` separates the blocks by `1` column, and `W = 13, pre = 96` by `2` columns) or the horizontal wrap, a tentative 2-column internal gap suggests several candidate bridges (with slips noted explicitly):
  - Row 3: `nsat [..] dzato` -> `(n->p?)[i]at[na]dzato[go]` or `...at[na]dzato[go]`
  - Rows 4–5: `srot [..] sitel` / `oogr [..] otdel` -> `sr ot[no]sitel[qno] [p]ogr[an]otdel` (or `(p->o)ogr[am...] otdel`)
  - Row 7: `lael [..] koman` -> `koman[dirov...]`
  - Row 10: `zate [..] wziav` -> `zate[m x] wziav`
  - Row 11: `oebo [..] novui` -> `novui[u]`
  - Row 12: `iiup [..] itgra` -> `p[ro]it gra[nizu]`
  - Row 13: `tesi [..] trukz` -> `(t->b)e(s->z) i[ns]trukz[ii]`
  - Rows 16, 17, 22: `...z [..] ...` -> `z[pt]` (`3×`)
  - Row 18: `rogr [..] otdtl` -> `[p]rogr[am...] otd(t->e)l`
  - Row 19: `kpdr [..] noinf` -> `k [p]odr[ob]no inf[orm...]` (noting `kpdr` lacks `o`)
  - Row 20: `ertc [..] hodez` -> `tc[hk]`

---

## Transcription doubts

- `PDNOS` (`m0516.txt`, frame `042-0627`, cipher line 3 group 6) - read: `PDNOS`; checked: image, decode, transcription; the Nov 2 transcription had `PINOS`, whereas the enlarged NARA scan shows `D` (`PDNOS`), giving `vashe radio` directly at row 1, zero-based column 7.
- `LOZQKA` (`m0616.txt`, frame `043-0436`, cipher line 1 group 2) - read: typed `LOZQKA` on the Constantinople sheet (`m0616.txt` kept verbatim; sign-accounted 490-cell replay preserved in `decryption_m0616_raw490.txt`, and reframed 489-cell grid `LOZQKA -> LZQKA` generated via `drop_typist_insertion` in `m0616.key.json` as `decryption_m0616.txt`); checked: image, decode, transcription; the scan confirms `LOZQKA` was typed, whereas the inference that `O` was extraneous comes from the decipherment (sole 6-letter group among ninety 5-letter groups, best of the 6 single-character deletions, and column alignment across all 25 rows), with all five words touching `LZQKA` bracketed as holes.
- `ZTOEA` (`m0616.txt`, frame `043-0436`, cipher line 6 group 8) - read: `ZTOEA`; checked: image, decode, transcription; fourth glyph overstruck (`E` plausible and supported by `nevypolnenych` at row 15, zero-based column 3).
- `RYXEP`, `ARENE`, `EMEEH` (`m0505.txt`, frame `042-0614`, lines 2–4) - read: `RYXEP`, `ARENE`, `EMEEH`; checked: image, decode, transcription; heavily inked carbon groups kept unchanged (`raeio` and `soobszrnii` bracketed as holes).
- `ETKOLV` (`m0426.txt`, frame `042-0250`, line 5 group 2) - read: `ETKOLV` (6-letter final group after 44 five-letter groups); checked: image, decode, transcription; crisp on the typescript.

## Remaining gaps

- Lost prefix before `......ICACD` in `lejava-26apr` (`m0426.txt`, leaving total width, horizontal placement, and missing internal column count $\ge 1$ between the tentative 4-column and 5-column blocks undetermined, and allowing a competing Stage-2 abutted alignment) - blocker: too-short; start of transmission missed at Constantinople, so `m0426.txt` stays `decoded, not read`
- Truncated tail (`34` lost letters before `...........00908/24898`, covering column 2 and the bottom 9 rows of column 12) and group 73 `.....` (`L7G8`) in `voikov-16jun` (`m0616.txt`), plus single-letter radio/copying slips and omitted telegraphic prepositions across `m0505.txt`, `m0516.txt`, and `m0616.txt` - blocker: too-short; each radiogram uses a one-off transposition key with no duplicate copy on M316 rolls 40–48
- Unchecked SIGINT / archival holdings (`TNA HW 12`, `NARA RG 457 6707N`) - blocker: needs-physical-access; not digitized online

## Escalation

- [x] siblings: all 1921 Moscow–Berlin 5-letter transposition intercepts in M316 rolls 41–43 checked (`lejava1921`, `voikov1921`, `voikov1921b`, `kopp1921`); each radiogram here carries a distinct indicator pair (`01009/32084`, `00602/21574`, `00908/24898`, `00026`) and its own width and column key
- [x] clear-pages: clear headings, serials, dates, and Bristol's covering despatches in M316 rolls 41–43 checked; no decipherment of these four radiograms exists in the file
- [x] known-keys: `lejava1921` (`W=11`) and `voikov1921` (`keyA3`, `W=24`) tested and ruled out (`m0505` is `W=23`, `m0516` is `W=19`, `m0616` is `W=20`, `m0426` has column height `25/24`)
- [x] print: checked this ledger, GitHub, `pangoleen/cipher-readings`, Cryptiana, Tiltman's *Experiences 1920–1939*, Chernoperov on Kopp, online OCR of *DVP SSSR* IV (`militera.lib.ru`) and *Sovetsko-germanskie otnosheniya* vol. 2 (`docs.historyrussia.org`), and Russian/English web searches; `TNA HW 12` and `NARA RG 457 6707N` remain offline
- [x] key-rebuild: Stage-1 exploratory annealing followed by Stage-2 frozen pure-Wikipedia rerun (`soviet_col_solver.c`, `ru_wiki_corpus.txt.gz`, `verify_stomoniakov.py --full-shuf`), independently recovering `m0505`, `m0516`, and `m0616` (`100`-shuffle `z = 16.01, 9.49, 35.98/42.27`; `2,000`-random-key `z = 16.0, 10.2, 18.5/19.2`) while leaving `m0426` tentative (`z = 4.7` for Stage-1 two-block alignment vs competing Stage-2 abutted alignment at `z = 6.23`)
- [x] retry: all 210 ciphertext groups across the four frames re-checked on the enlarged NARA scans (`042-0614`, `042-0627`, `043-0436`, `042-0250`), correcting `PINOS -> PDNOS` (`m0516.txt`) from the scan and modeling `LOZQKA -> LZQKA` (`m0616.key.json`, with raw 490-cell replay preserved in `decryption_m0616_raw490.txt`) from the decipherment while marking every remaining slip or missing letter in both the Russian readings and English translations
