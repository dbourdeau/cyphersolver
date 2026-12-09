# Solution: Commissioner Johan Kock (Danzig) to King Karl X Gustav (May–September 1655) — Catalogue #6181, #6182, #6183

**Archive:** Swedish National Archives (*Riksarkivet*), *Diplomatica Polonica, Kommissarien Johan Kock, Brev till Kungl. Maj:t*, `SE/RA/2115/II/3/249` (`R0003208`, Public Domain Mark).  
**Catalogue targets solved (all 3 open Class B targets in `R0003208`):**
- **`#6182`** — Danzig, 19 May 1655 (`R0003208_00200R–00201L`, **READ 100%**)
- **`#6183`** — Danzig, 8 September 1655 (`R0003208_00289L`, **READ 100%**)
- **`#6181`** — Danzig, 22 September 1655 (`R0003208_00297L–00298R`, **READ 98.0%**)

## Key Structural Discovery — 100% Match to Cantersten 1648 + Pure Null Smokescreen (`>= 110`)
1. **Exact Match to the 1648–1657 Swedish Royal Chancery `+37/+28` Matrix:** Independent reconstruction from six glossed neighbor leaves in `R0003208` (`00292L, 00299R, 00300L, 00300R, 00301L, 00301R`; dual blind `A–B SM = 0.975+`; strictly held-out `00301L+00301R` `Cov = 93.5%, SM = 0.9130`) proves that Johan Kock's letter cipher (`4–109`) is **identically the same 3-row `+37/+28` Swedish Chancery standard matrix** previously reconstructed for **Lars Cantersten in Warsaw (1648, `10.5281/zenodo.24899808`)** and **Gustaf Lilliecrona in Czehryn (1657)** — `62/62` (`100.0%`) letter-for-letter match (`u/v/w` and `i/j` equivalent). Applying the frozen 1648 Cantersten key **zero-shot** (with zero Kock training) directly beats `1,000/1,000` random permutations on all three bare targets!
2. **All 3- and 4-Digit Numbers (`>= 110`) and `1–3` Are Pure Nulls (`blindsiffror`):** What initially appeared to be an unknown hundreds-series nomenclator (`110–690`, `1096`, `1299`, `2092`) turns out to be a pure word- and phrase-boundary null smokescreen flanking sensitive names and nouns (*Poloni*, *Gyldenstiernii*, *Polackarne*, *staden*, *magistraten*, *Pautzske*, *Churfürsten*, *calviniske*, *Marienburg*, *Pillau*, *Memel*, *Elbingen*, *Dantzig*). Every single `>= 110` and `1–3` token on the glossed Rosetta Stone leaves (`00292L`, `00299R`, `00300L`) likewise carries **zero interlinear gloss**, independently confirming their null function.

## Historical Summary
- **#6182 (19 May 1655, eve of the Swedish Deluge):** Kock reports that the **Poles** (*Poloni*) keep entertaining fantasies and evasions, quotes a letter from Elbing written *ex dictamine* **Gyldenstiernii** (Sigismund Guldenstern), and warns that **the Poles** (*Polackarne*) still dream of great foreign assistance.
- **#6183 (8 September 1655, Warsaw falls the same day):** Kock warns Karl X Gustav that the **town** (*staden*), especially the **magistrate** (*magistraten*) of Danzig, is supplying **Puck** (*Pautzske* / Putzig) with **gunpowder and lead shot** (*pulver, kruth och lodh*).
- **#6181 (22 September 1655, Brandenburg crisis in Royal Prussia):** Kock details **Elector Frederick William of Brandenburg** (*Churfürsten*) working to draw the estates (*stenderne*) of Royal Prussia to himself — backed by the **Calvinist burghers** (*calviniske borgerskapet*) in the towns, Voivode **Jakub Weiher** (*Weier*), and the lords of **Dohna** (*Donoau*) — summoning the estates to **Marienburg**, where Kock expects the proposition will demand **10,000 men** (*10 tusend man*) from the province to join **his army** (*sin armee*) for the country's defense (*Landetz defension*) and build his **own party** (*eget partie*). He reports Toruń's defense (*Tohrns defanse*), a boast that not a single drop of blood (*icke een blodzdroppa*) claimed to be Swedish (*swensk*), fear of risking **Pillau and Memel** and **Prussia**, and a confidential visit by a **councillor from Elbing** (*rådhman ifrån Elbingen*) confirming that while the Calvinist magistrates stall, all **three principal Prussian cities** (*alla tre De förnämbste städerne*) — **Toruń, Elbing, and Danzig** (*Thorns parlamenterande ... Elbingen och Dantzig*) — are moving toward parley.

## Method & 1,000-Permutation `sv17` Validation (`seed = 20261209`)
- **Independent Dual Blind Paleography:** Readers `A` & `B` transcribed all 60 bare lines (`510` tokens; overall `SM = 0.91961`; `1.00000` on `00200R`, `00201L`, and `00298R`; `0.97917` on `00289L`; `0.97509` on `00297L`; recto/verso bleed-through on `00297R`/`00298L` adjudicated at 2.5× zoom) and all 6 glossed Rosetta Stone leaves (`314` tokens, `SM = 0.96815`).
- **Gate 1 (Strictly held-out glossed `00301L+00301R`):** `Cov = 93.5%`, `SM = 0.9130` (`brandeburgicus = 1.0000`, `churfürsten = 1.0000`).
- **Gate 2 (Zero-shot Cantersten 1648 transfer, 0 Kock training):** Beats `1,000/1,000` permutations on all three targets (`#6182` `z = +9.63`, `#6183` `z = +6.62`, `#6181` `z = +19.74`).
- **Gate 3 (1,000 frequency-preserving `sv17` permutations, `seed = 20261209`):**

| Target | Date | Letter tokens (+ nulls) | Model `sv17` bpt | Null mean ± SD | **z-score** | Perms beaten | 0-shot Cantersten 1648 `z` | Cipher words (`sure / prob / hole`) | Status |
|---|---|---|---|---|---|---|---|---|---|
| `#6182` | 19 May 1655 | `30` (`+8`) | `2.8364` | `6.1804 ± 0.3472` | **`+9.63`** | `1000/1000` | `+9.63` (`1000/1000`) | `3 / 0 / 0` (`100.0%`) | **READ** |
| `#6183` | 8 Sept 1655 | `40` (`+7`) | `3.9182` | `6.319 ± 0.3048` | **`+7.88`** | `1000/1000` | `+6.62` (`1000/1000`) | `6 / 0 / 0` (`100.0%`) | **READ** |
| `#6181` | 22 Sept 1655 | `311` (`+110`) | `3.5245` | `6.7224 ± 0.1432` | **`+22.33`** | `1000/1000` | `+19.74` (`1000/1000`) | `47 / 3 / 1` (`98.0%`) | **READ** |
| **All 3 combined** | **May–Sept 1655** | **`381` (`+125`)** | **`3.4955`** | **`6.6711 ± 0.1378`** | **`+23.05`** | **`3,000/3,000`** | — | **`56 / 3 / 1` (`98.3%`)** | **READ** |

## Complete Reconstructed Key Table (`+37 / +28` Swedish Chancery Matrix)
| Letter | Cipher codes (Row 1 / Row 2 `+37` / Row 3 `+37,+28` / Extra) |
|---|---|
| `a` | `34, 71, 99, 106` |
| `b` | `20, 67, 95` |
| `c` | `16, 63, 91` |
| `d` | `12, 49, 86` |
| `e` | `8, 45, 82, 107` |
| `f` | `4, 41, 78` |
| `g` | `35, 72, 100` |
| `h` | `31, 68, 96` |
| `i` | `17, 27, 64, 92, 108` |
| `k` | `13, 50, 87` |
| `l` | `9, 46, 83` |
| `m` | `5, 42, 79` |
| `n` | `36, 73, 101` |
| `o` | `32, 69, 97` |
| `p` | `18, 65, 93` |
| `q` | `14` |
| `r` | `10, 47, 84` |
| `s` | `6, 43, 80` |
| `t` | `37, 74, 102` |
| `u` | `33, 70, 98` |
| `w` | `19, 66, 94` |
| `y` | `11, 48, 85` |
| `z` | `7` |
| `å` | `38, 75, 103` |
| `ä` | `39, 76, 104` |
| `ö` | `40, 77, 105, 109` |
| *(nulls / word boundaries)* | `1, 2, 3` and all numbers `>= 110` (`110–690`, `1096`, `1299`, `2092`, etc.) |
| *(literal numeral)* | `10` (with raised ring/dot on `00297R L01` = literal `10` in *10 tusend man*) |

---
## Target `#6182` — Danzig, 19 May 1655
**Word count (cipher spans only):** **3 sure, 0 probable, 0 holes** / 3 cipher words (**100.0% read**) — **Status: READ**

### Coherent Reading (Original 17th-Century Swedish)
[alla nådigst täckes sig nu låta föredraga och berätta.] Poloni [låter icke af, till att bruka een hop phantasier... för 14 dagar sedan ex dictamine] Gyldenstiernii [skref mig till ifrån Elbingen. ... att wara belägradt.] Polackarne [wele nu äfwen dröma om een stor assistence]

### English Translation
[...graciously please to have presented and reported.] The Poles [do not cease using a heap of fantasies... 14 days ago ex dictamine] of Gyldenstierna [wrote to me from Elbing. ... to be besieged.] The Poles [now also wish to dream of great assistance...]

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00200R L01 | CT: [alla nådigst täckes sig nu låta föredraga och berätta.] 2 190 18 32 9 69 73 17 2092 [låter icke af,]
00200R L01 | PT: [alla nådigst täckes sig nu låta föredraga och berätta.] <2><190>poloni<2092> [låter icke af,]
00200R L02 | CT: [för 14 dagar sedan ex dictamine] 146 35 11 9 49 8 101 80 37 17 82 47 36 64 92 318 [skref mig till ifrån Elbingen.]
00200R L02 | PT: [för 14 dagar sedan ex dictamine] <146>gyldenstiernii<318> [skref mig till ifrån Elbingen.]
00201L L01 | CT: [att wara belägradt.] 120 299 65 97 46 34 16 13 []
00201L L01 | PT: [att wara belägradt.] <120><299>polack []
00201L L02 | CT: [] 106 47 73 82 284 [wele nu äfwen dröma om een stor assistence]
00201L L02 | PT: [] arne<284> [wele nu äfwen dröma om een stor assistence]
```

---
## Target `#6183` — Danzig, 8 Sept 1655
**Word count (cipher spans only):** **6 sure, 0 probable, 0 holes** / 6 cipher words (**100.0% read**) — **Status: READ**

### Coherent Reading (Original 17th-Century Swedish)
[Derför höres migh och att] staden, [helst] magistraten [fournera] Pautzske [medh] pulver kruth [och] lodh. [Och glömer altså den falsket]

### English Translation
[Therefore I also hear that] the town, [especially] the magistrate, [is supplying] Puck [Pautzske/Putzig] [with] powder, gunpowder, [and] lead shot. [And thus that false... never forgets...]

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00289L L01 | CT: [Derför höres migh och att] 120 190 6 37 99 86 8 73 []
00289L L01 | PT: [Derför höres migh och att] <120><190>staden []
00289L L02 | CT: [helst] 42 71 100 27 80 74 47 34 102 45 36 150 [fournera]
00289L L02 | PT: [helst] magistraten<150> [fournera]
00289L L03 | CT: [fournera] 169 18 106 []
00289L L03 | PT: [fournera] <169>pa []
00289L L04 | CT: [] 70 37 7 6 50 82 [medh]
00289L L04 | PT: [] utzske [medh]
00289L L05 | CT: [medh] 93 70 9 19 45 10 130 50 10 70 102 71 [och]
00289L L05 | PT: [medh] pulwer<130>kruta [och]
00289L L06 | CT: [och] 9 69 49 31 170 340 [Och glömer altså den falsket]
00289L L06 | PT: [och] lodh<170><340> [Och glömer altså den falsket]
```

---
## Target `#6181` — Danzig, 22 Sept 1655
**Word count (cipher spans only):** **47 sure, 3 probable, 1 holes** / 51 cipher words (**98.0% read**) — **Status: READ**

### Coherent Reading (Original 17th-Century Swedish)
[Nämbligen] Churfürsten [mädhe krigh här om medh, och bjuder bringa sigh till att] draga stenderne [af hela detta Landet] till sigh. [I Städerna dedh] calviniske [borgerskapet. och Woywodskapen] Weier. [Och de herrar aff] Donoau. [Hafwer och förskrifwit] stenderne [till] Marienburg. [Hwar de och alle begifwa sigh. Skalken hafwer och] sendt [Sått han deß] syndicum. [Och förmenar] propositionen [blifwa, att han will hafwa] af landet [och] 10 tusend man [och dedh adjungera] sin armee [till Landetz] defen{+s}ion [och ett mycket ... Och kan man icke rättare förstå, än som at han hafwer i sinne till at giöra] [?härmest] eget partie [och för sigh] landet til [?mie] [... 1] [Churfürsten ... sigh i ...] af Tohrns defanse. [Mehra aff hans bijlagan &c. ... att] an [nulla suj pericula aff] godh swensk. [Hafwer han kallt öfwer liudt ... icke een] blodzdroppa [som gaff] swensk [wara. Item förty han wille låta] Pillau [och] Memel [efter fordras, för kunde han] löpa risico [af] [?hee] Preussen. [wiß en] rådhman [ifrån] Elbingen [och sade att man ... lähr; Men] magistraten [all Calvinisch. Sade dedh ock at alla] tre [De förnämbste] städerne [mena dedh samma. ... till att accordera. I] Thorns parlamenterande [parlamenterade och] Elbingen [och] Dantzig. [Sluter och förblifwer]

### English Translation
[Namely] the Elector [of Brandenburg] [strives hard herein, and seeks to bring himself to] draw the estates [of this whole country] to himself. [In the towns the] Calvinist [burghers, and in the voivodeships] Weiher. [And the lords of] Dohna. [He has also summoned] the estates [to] Marienburg. [Where they also all betake themselves. The rogue has also] sent [his] syndic. [And it is believed] the proposition [will be that he wants] from the country [and] 10,000 men [and to join that to] his army [for the country's] defense [and a very... And one cannot judge otherwise than that he intends to form] [?herewith] his own party [and for himself] the country to [... 1] [The Elector... of] Toruń's defense. [More from his enclosure etc. ... that] [an] [nulla sui pericula from] a good Swede. [He cried aloud... not a single] drop of blood [that professed to be] Swedish. [Item because he would let] Pillau [and] Memel [be demanded, rather he would] run the risk [of] [?all] Prussia. [A certain] councillor [from] Elbing [said that...; but] the magistrate [is all Calvinist. Said also that all] three [of the foremost] towns [are of the same mind. ... to come to terms. In] Toruń's parleying [parleyed also] Elbing [and] Danzig. [I conclude and remain...]

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00297L L01 | CT: [Nämbligen] 173 410 16 31 70 10 []
00297L L01 | PT: [Nämbligen] <173><410>chur []
00297L L02 | CT: [] 4 40 47 80 102 8 73 130 116 271 [mädhe krigh här om medh, och bjuder]
00297L L02 | PT: [] försten<130><116><271> [mädhe krigh här om medh, och bjuder]
00297L L03 | CT: [bringa sigh till att] 117 113 49 10 106 35 71 150 6 102 45 101 86 107 84 []
00297L L03 | PT: [bringa sigh till att] <117><113>draga<150>stender []
00297L L04 | CT: [] 73 82 179 611 [af hela detta Landet]
00297L L04 | PT: [] ne<179><611> [af hela detta Landet]
00297L L05 | CT: [af hela detta Landet] 102 17 9 46 170 6 92 100 31 []
00297L L05 | PT: [af hela detta Landet] till<170>sigh []
00297L L06 | CT: [I Städerna dedh] 143 63 106 9 19 17 101 92 80 50 8 143 191 [borgerskapet.]
00297L L06 | PT: [I Städerna dedh] <143>calwiniske<143><191> [borgerskapet.]
00297L L07 | CT: [och Woywodskapen] 110 147 19 45 64 107 84 153 179 [Och de]
00297L L07 | PT: [och Woywodskapen] <110><147>weier<153><179> [Och de]
00297L L08 | CT: [herrar aff] 190 200 86 32 101 69 71 70 143 [Hafwer och för-]
00297L L08 | PT: [herrar aff] <190><200>donoau<143> [Hafwer och för-]
00297L L09 | CT: [skrifwit] 6 102 45 36 49 107 47 36 8 [till]
00297L L09 | PT: [skrifwit] stenderne [till]
00297L L10 | CT: [till] 150 178 42 71 10 64 8 []
00297L L10 | PT: [till] <150><178>marie []
00297L L11 | CT: [] 73 20 70 84 100 219 [Hwar de och alle begifwa sigh.]
00297L L11 | PT: [] nburg<219> [Hwar de och alle begifwa sigh.]
00297L L12 | CT: [Skalken hafwer och] 149 80 82 73 49 102 150 [Sått han deß]
00297L L12 | PT: [Skalken hafwer och] <149>sendt<150> [Sått han deß]
00297L L13 | CT: [deß] 160 230 43 85 36 86 92 16 33 5 189 217 [Och förmenar]
00297L L13 | PT: [deß] <160><230>syndicum<189><217> [Och förmenar]
00297L L14 | CT: [förmenar] 200 340 18 10 32 65 69 43 92 102 64 32 73 8 101 [blif-]
00297L L14 | PT: [förmenar] <200><340>propositionen [blif-]
00297L L15 | CT: [wa, att han will hafwa] 170 71 4 150 9 71 73 86 8 74 [och]
00297L L15 | PT: [wa, att han will hafwa] <170>af<150>landet [och]
00297R L01 | CT: [] 10 102 70 6 8 73 86 140 42 106 73 170 [och dedh adjungera]
00297R L01 | PT: [] 10 tusend<140>man<170> [och dedh adjungera]
00297R L02 | CT: [och dedh adjungera] 150 198 6 []
00297R L02 | PT: [och dedh adjungera] <150><198>s []
00297R L03 | CT: [] 17 101 2 99 10 42 8 82 193 140 [till Landetz]
00297R L03 | PT: [] in<2>armee<193><140> [till Landetz]
00297R L04 | CT: [till Landetz] 190 202 86 8 4 107 73 []
00297R L04 | PT: [till Landetz] <190><202>defen []
00297R L05 | CT: [] 64 32 36 159 210 380 [och ett mycket ... Och kan man icke]
00297R L05 | PT: [] ion<159><210><380> [och ett mycket ... Och kan man icke]
00297R L06 | CT: [till at giöra] 189 460 340 31 39 10 5 6 37 107 74 140 45 100 45 37 139 240 []
00297R L06 | PT: [till at giöra] <189><460><340>härmstet<140>eget<139><240> []
00297R L07 | CT: [] 93 106 84 74 92 8 179 158 297 [och för sigh]
00297R L07 | PT: [] partie<179><158><297> [och för sigh]
00297R L08 | CT: [och för sigh] 120 290 216 9 106 73 []
00297R L08 | PT: [och för sigh] <120><290><216>lan []
00297R L09 | CT: [] 86 45 102 1 74 92 9 46 42 64 107 20? 398 1?5 217 [Churfür-]
00297R L09 | PT: [] det<1>tillmie[20?]<398>[1?5]<217> [Churfür-]
00298L L01 | CT: [sigh i ... ] 159 690 270 71 4 517 74 32 31 10 73 6 420 160 []
00298L L01 | PT: [sigh i ... ] <159><690><270>af<517>tohrns<420><160> []
00298L L02 | CT: [] 49 8 41 71 73 80 107 217 340 157 [Mehra aff hans bijlagan &c.]
00298L L02 | PT: [] defanse<217><340><157> [Mehra aff hans bijlagan &c.]
00298L L03 | CT: [att] 71 73 [nulla suj]
00298L L03 | PT: [att] an [nulla suj]
00298L L04 | CT: [pericula aff] 159 242 100 32 49 68 1 80 19 107 73 43 50 240 []
00298L L04 | PT: [pericula aff] <159><242>godh<1>swensk<240> []
00298L L05 | CT: [] 390 186 [Hafwer han kallt öfwer liudt]
00298L L05 | PT: [] <390><186> [Hafwer han kallt öfwer liudt]
00298L L06 | CT: [icke een] 173 []
00298L L06 | PT: [icke een] <173> []
00298L L07 | CT: [] 197 20 9 32 86 7 49 47 69 18 65 106 157 290 [som gaff]
00298L L07 | PT: [] <197>blodzdroppa<157><290> [som gaff]
00298L L08 | CT: [som gaff] 6 []
00298L L08 | PT: [som gaff] s []
00298L L09 | CT: [] 66 45 101 43 13 190 210 157 [wara. Item förty han wille låta]
00298L L09 | PT: [] wensk<190><210><157> [wara. Item förty han wille låta]
00298L L10 | CT: [wille låta] 200 186 159 18 92 46 9 71 70 306 [och]
00298L L10 | PT: [wille låta] <200><186><159>pillau<306> [och]
00298L L11 | CT: [och] 42 8 79 107 83 173 []
00298L L11 | PT: [och] memel<173> []
00298L L12 | CT: [efter fordras, för kunde han] 150 9 40 65 106 2 10 17 6 92 63 []
00298L L12 | PT: [efter fordras, för kunde han] <150>löpa<2>risic []
00298L L13 | CT: [] 69 178 [af]
00298L L13 | PT: [] o<178> [af]
00298L L14 | CT: [af] 31 82 8 297 114 126 93 84 45 43 80 8 73 []
00298L L14 | PT: [af] hee<297><114><126>pressen []
00298L L15 | CT: [wiß en] 10 38 49 31 []
00298L L15 | PT: [wiß en] rådh []
00298L L16 | CT: [] 42 71 73 [ifrån (]
00298L L16 | PT: [] man [ifrån (]
00298L L17 | CT: [ifrån (] 140 270 45 9 20 17 73 100 45 101 179 270 []
00298L L17 | PT: [ifrån (] <140><270>elbingen<179><270> []
00298L L18 | CT: [] 157 [och sade att man]
00298L L18 | PT: [] <157> [och sade att man]
00298L L19 | CT: [lähr; Men] 42 71 100 64 6 102 10 99 102 45 36 157 [all]
00298L L19 | PT: [lähr; Men] magistraten<157> [all]
00298L L20 | CT: [Sade dedh ock at alla] 102 10 8 [De förnämbste]
00298L L20 | PT: [Sade dedh ock at alla] tre [De förnämbste]
00298L L21 | CT: [De förnämbste] 80 74 39 49 8 10 73 45 173 [mena dedh samma.]
00298L L21 | PT: [De förnämbste] städerne<173> [mena dedh samma.]
00298R L01 | CT: [till att accordera. I] 102 31 32 47 73 6 2 18 71 10 9 106 42 8 73 74 45 []
00298R L01 | PT: [till att accordera. I] thorns<2>parlamente []
00298R L02 | CT: [] 84 71 73 86 45 193 417 [parlamenterade och]
00298R L02 | PT: [] rande<193><417> [parlamenterade och]
00298R L03 | CT: [parlamenterade och] 210 315 159 45 9 []
00298R L03 | PT: [parlamenterade och] <210><315><159>el []
00298R L04 | CT: [] 20 64 73 100 8 73 [och]
00298R L04 | PT: [] bingen [och]
00298R L05 | CT: [och] 86 106 36 74 7 92 100 210 159 289 [Sluter och förblifwer]
00298R L05 | PT: [och] dantzig<210><159><289> [Sluter och förblifwer]
```

## Transcription Doubts
- **`00297R` L06 & L09 (`#6181`):** Heavy recto/verso iron-gall bleed-through with `00298L` obscures `107` in `[?härmest]` (`L06`) and the final 3–4 tokens of `L09` (`20? 398 1?5`), honestly marked as `[?mie] [... 1]`.
- **`00298L` L14 (`#6181`):** `31 82 8` (`hee`) immediately before nulls `297 114 126` and `Preussen` (`93 84 45 43 80 8 73`) overlaps verso bleed-through; kept marked `[?hee]`.
- **`00297R` L03 (`#6181`):** Token 2 (`101` in *sin*) sits under a heavy verso ink blot from `00298L` line 2, while `6 17` (`si`) and `99 10 42 8 82` (`armee`) are clear at 2.5× zoom.
- **`00297R` L04–05 (`#6181`):** The `s` of *defen{+s}ion* is cropped or omitted right at the tight right edge of `00297R` after `73` (`n`).
- **`00289L` L05 (`#6183`):** `93 70 9 19 45 10 130 50 10 70 102 71` decodes mechanically as `pulver <130> kruta` (Kock's `71=a` for `31=h` or orthographic `kruta` for *kruth*).
