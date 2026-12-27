# Reading — Catalogue #9170 (SWET Funkspruch Nr. 544, 8 June 1921)

**Source:** CAW-WBH, NDWP Division II, I.301.8.660 part 1, PDF p. 93 (forwarding docket `L 328`)  
**Route:** Yuri Lutovinov (Berlin, via Nauen) → Georgy Chicherin / Andrei Lezhava / copy Ignaty Yakubovich (Moscow)  
**System:** Soviet 1921 SWET (Russian 90-cell dinome table `targets/swet1921/key.tsv` + 21-column transposition **Order `076`**, absent from `pool.tsv`/`orders.tsv` and matching merged sibling targets `targets/kopp1921no313` and `targets/lutovinov1921no191`)  
**Payload:** 556 digits (278 dinomes; **273 / 278 = 98.20%** mapped; 5 `?` strictly from short scan token `L03g10 = 6106 -> 6?106` and counter-proved missing group `?????` at `00075+15`)  
**Verbatim word share:** **61 / 71** Russian cipher words stand whole verbatim (**85.92%**, `read_share = 0.859`, 10 holes).

---

## 1. Clear-text header and closing (as typed on `660_1_p093.jpg`)

- **Polish intercept relay header:** `Naeun [pencil arrow -> Nauen] do Moskwy dnia 21/6 godź 09.00` | right margin `L 328` | `nr. 223 Berlin w 137`
- **German service heading:** `Tshtscherin Moskau funkspruch nr. 544 08 juni 1921 (swet) :-`
- **Closing signature (after `00000`):** `luti inoff .-` (garbled signature of **Yuri Lutovinov**, Berlin Soviet mission/trade delegation)

---

## 2. Mechanical decryption (frozen `targets/swet1921/key.tsv`, Order `076`, zero sense edits)

```
лежавы"копия"якубовичу"нашедвачетыремаяномердевятьнольдевятьишифдовкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепивокимыотказалимеховщикампоездк?"москву"указа?чтомехабудут?родаватьсязаграниц?инааукциона?ичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввгарамеховваикисамиотказалисьпоездки.продслед
```

---

## 3. Segmented Russian reading

*(Markup: `⟨...⟩` marks editorial reconstruction of missing/corrupted characters; SWET folds `й -> и`, `ё -> е`, `ъ -> ь`; quote marks `"` are native SWET cell `84` used to bracket proper names and header tags; periods `.` are native cell `90`.)*

> Лежав⟨е⟩ [scan: `лежавы`] "копия" Якубовичу".
>
> Наше два четыре мая номер девять ноль девять и шиф⟨ро⟩вка [scan: `шифдовка`] два шесть мая нр. сто семнадцать тире А.
>
> На основании переговоров с "Красиным" в "Берлине" и последующей перепи⟨с⟩ки [scan: `перепивоки`] мы отказали меховщикам поездк⟨е в⟩ [scan: `поездк?`] "Москву", указа⟨в⟩ [scan: `указа?`], что меха будут ⟨п⟩родаваться [scan: `?родаваться`] за границ⟨ей⟩ [scan: `границ?`] и на аукциона⟨х⟩ [scan: `аукциона?`] и что предварительный осмотр в России излишен, ибо пробные партии наших мехов уже прибывают ⟨в⟩ Германию.
>
> После долгих переговоров в⟨че⟩ра [scan: `вгара`] мехов⟨щ⟩ики [scan: `меховваики`] сами отказались ⟨от⟩ поездки. Прод⟨олжение⟩ след⟨ует⟩.

---

## 4. Word-by-word hole inventory (10 holes out of 71 words; 61 / 71 = 85.92% verbatim)

| # | Mechanical decode | Restored Russian | Cause (verified directly on `660_1_p093.jpg`) |
|---|---|---|---|
| 1 | `лежавы` | `Лежаве` (or gen. `Лежавы`) | Pair 4 = `05` (`вы`) instead of `96` (`ве`), or telegraphic genitive `[для] Лежавы`; counted conservatively as a hole. |
| 2 | `шифдовка` | `шифровка` | 1-digit transmission/cipher slip: pair 47 = `39` (`до`) vs `38` (`ро`) (`L09g1 = 62921` crisp on scan). |
| 3 | `перепивоки` | `переписки` | 1-digit transmission/cipher slip: `22` (`во`) vs `12` (`с`) (cleanly typed on scan). |
| 4 | `поездк?` | `поездке` | Pair 131 = `4?` (missing group `INS[1]`). |
| 5 | `указа?` | `указав` | Pair 142 = `?7` (missing group `INS[2]`; `7` from `87300` matches `47 = в`). |
| 6 | `?родаваться` | `продаваться` | Pair 152 = `??` (`L03g10 = 6?106` + `INS[3]`). |
| 7 | `границ?` | `границей` | Pair 163 = `?0` (missing group `INS[4]`). |
| 8 | `аукциона?` | `аукционах` | Pair 173 = `0?` (missing group `INS[5]`). |
| 9 | `вгара` | `вчера` | 1-digit transmission/cipher slip: pair 251 = `83` (`га`) vs `63` (`че`) (`L03g6 = 57478` crisp on scan). |
| 10 | `меховваики` | `меховщики` | 1-digit transmission/cipher slip: pair 256 = `58` (`ва`) vs `68` (`щ`) (`L02g12 = 19058` crisp on scan). |

---

## 5. Historical notes

- **Addressees:** **Andrei Matveevich Lezhava** (Deputy People's Commissar for Foreign Trade — NKVT) and **Ignaty Semyonovich Yakubovich** (NKID / Berlin mission affairs), routed via **Georgy Chicherin** (People's Commissar for Foreign Affairs).
- **Negotiator cited:** **Leonid Borisovich Krasin** (People's Commissar for Foreign Trade and head of the Soviet trade delegation in London/Berlin).
- **Subject:** Refusal of Moscow entry visas to foreign/German fur merchants (`меховщики`) in May–June 1921, explaining that Soviet state fur exports would be sold abroad and at international auctions (the reopening of Soviet fur sales at the Leipzig auctions in autumn 1921), making on-site inspection in Russia unnecessary since trial shipments were already arriving in Germany.
- **Sender:** `luti inoff` = **Yuri Khrisanfovich Lutovinov**, acting head of the Berlin trade/diplomatic representation after Viktor Kopp's temporary departure.
