# Cyphersolver No. 566 — Route 2 Decryption Report
## Previously Unworked Long Cipher Letter of Willem Lodewijk of Nassau-Dillenburg (`1620 Martius 22/12`, `fol. 22r–23r`)

- **Archive & Call Number:** Hessisches Hauptstaatsarchiv Wiesbaden (`HHStAW`), `Abt. 171 Nr. S 995`, `fol. 22r–23r`
- **Scans:**
  - `00020.jpg` (right page = `fol. 22r`: 2 clear opening lines + **34** cipher lines; `L35` blank)
  - `00021.jpg` (left page = `fol. 22v`: **33** cipher lines, deskewed at `slope = 0.0960 px/px`)
  - `00021.jpg` (right page = `fol. 23r`: **6** cipher lines + clear closing + encrypted dateline + signature + **8-line** clear cursive postscript)
- **Key Book:** `HHStAW Abt. 171 Nr. C 667`, scans `42–55` (upper `"1620"` pigpen grid on scan `55` right; `Vocabula.` dot-cluster table on scan `55` left; nomenclators on scans `44–54`)
- **Author → Recipient:** Count Willem Lodewijk of Nassau-Dillenburg → his brother Count Johann VII of Nassau-Siegen (*E. L.*)
- **Exact Encrypted Date (Blind-Verified 100%):** **`Datum Hage den 22/12 Martius 1620`** (22 March New Style / 12 March Old Style; written ~10 weeks before Willem Lodewijk's death and ~3 months before the Treaty of Ulm on 3 July 1620)
- **Deterministic Coverage (`python3 scripts/verify_all.py`, exit code `0`):**
  - `fol. 22r` (`L01–L34`): **`183 / 205 = 89.3%`** (`178` pigpen, `3` nomenclators, `2` `Vocabula.`, `22` honest `[?]` spans)
  - `fol. 22v` (`L01–L33`): **`182 / 214 = 85.0%`** (`178` pigpen, `1` nomenclator, `3` `Vocabula.`, `32` honest `[?]` spans; **strategic climax `L18–L33` = `99 / 102 = 97.1%`**)
  - `fol. 23r` (`L01–L06` + dateline): **`45 / 45 = 100.0%`** (blind-verified)
  - **TOTAL (`fol. 22r–23r`):** **`410 / 464 = 88.4%`** strict deterministic tokens (zero force-fitting)

---

## 1. Key Discoveries: `Vocabula.` Dot-Clusters, `⊿ = w`, & Nomenclators

### 1.1 `C 667` Scan `55` Left Page `Vocabula.` Dot-Cluster Symbols
Strictly blind auditing proved that `Nüllen. ω` (`C 667` scan `54`) contains zero pure dot-cluster symbols; all 5 dot-clusters in this letter come from `Vocabula.` on scan `55` left:

| Location | Dot-Cluster Shape | `C 667` Scan 55 `Vocabula.` Row | Resolved Word | Syntactic Context |
|---|---|---|---|---|
| `22r L30` | 5 hollow circles (`C`/pentagon) | Row `8` left box | **`[Voc:wir]`** (*wir*) | `wie [wir] avch insonderheit / gvtgefvnden` ("as **we** also especially found good") |
| `22r L31` | 3 hollow circles (`∴` upward triangle) | Row `3` left box | **`[Voc:die]`** (*die*) | `das [die] pfaltzische sich / damit conformirt` ("that **the** Palatines conformed thereto") |
| `22v L08` (#1) | 4-dot vertical stem crossed at 3rd dot | Row `9` inline dot-cross | **`[Voc:ihr]`** (*ihr*) | **Blind-confirmed**: `[ihr] zvversicht [das] die vnion...` ("**their** confidence...") |
| `22v L08` (#2) | 3 hollow circles (`: °` right-pointing) | Row `4` left box | **`[Voc:das]`** (*das*) | `[ihr] zvversicht [das] die vnion sich stetes...` ("confidence **that** the Union...") |
| `22v L23` | 3 hollow circles (`: °` right-pointing) | Row `4` left box | **`[Voc:das]`** (*das*) | `dorffen {w} [Voc:das] das ihnen` (scribal dittography immediately before pigpen `das`) |

### 1.2 Nomenclators & Dateline Symbols
- **`22r L01` `As`** (`C 667` scan `44` Col A Row `17`): **`Printz Moritz.`** (blind-confirmed)
- **`22r L05`, `22v L16` `B`** (`C 667` scan `44` Col B Row `3`): **`König inn Böhmen.`** (same chancery allograph attested 9× in `targets/nassau1620`; blind audit honestly noted calligraphic deviation from formal key-book hook)
- **`22r L09` `Q`** (`C 667` scan `49` Col Q Row `1`): **`Pfaltz.`** (same rapid oval+bar allograph attested in `41r L03`; locked by official regency title `[Q=Pfaltz.] hinterlassene stathalter (+) rathe`)
- **`22v L05` `[?T_blot]`**: Blind-confirmed downgrade — matches pigpen x-height, likely blotted pigpen `┌` or scribal cancellation rather than `T = Antorff.`
- **`23r` Dateline** (blind-verified 100%): `[D.=Hage] den [W-=20]+[W°=2]/[W°=12] [S=Martius] (1620)` → **`Datum Hage den 22/12 Martius 1620`**

---

## 2. Complete Line-by-Line Decryption (`fol. 22r–23r`)

### 2.1 `fol. 22r` (`00020.jpg` right)
- `O1` (clear): *Wohlgeborner freundtlicher Lieber Bruder, [Auss?] E. L.*
- `O2` (clear): *[Zweyen?] den 23. Februarij datirten schreiben [ersehe ich daß?] E. L.*
- `L01`: *(von)* `[As=Printz_Moritz.]` *(vndt)* `mein gedancken horen wolten`
- `L02`: `vff zwei vnderschiedliche fragen {w} {3} (1.) ob`
- `L03`: `die vnirten ratione statvs {w} {E} vndt ihres eigen`
- `L04`: `interesse [?5c:DUDJN] zvgehen {3} {E} das frembt kriegs`
- `L05`: `volck solt dvrch [?12c:JONJOLNNFDCD] gegen [B=König_inn_Böhmen.] ziehen [?6c:JNODOD]`
- `L06`: `vnd der [?3c:blot] nicht schvldig were {3} dasselbige`
- `L07`: `es ihre vff was obriegkeit es wolle {w} zvvor`
- `L08`: `hinderen vnd obschlagen {w} (2.) ob die in der`
- `L09`: `vnion [Q=Pfaltz.] hinterlassene stathalter (+) rathe {w}`
- `L10`: `vnd [?7c:JNFODON] {w} do sie nvr gleich [?10c:OJCNDCOFFF]`
- `L11`: `[?7c:UFNFUJF] wehren konten {3} vnderlassen kon-`
- `L12`: `ten {w} {3} vff die erste frage {E} {3} sehen wir nit`
- `L13`: `wie [?3c:D7O=die?] vnion [?5c:ODJ7F] [?7c:OOUUJDJ] [?4c:DJNN] [?7c:UONOLOD] [?5c:FFJ7D]`
- `L14`: `ziehen lassen {E} avs [?7c:CU7ONUD] [?8c:DJUJLNOD] vnder-`
- `L15`: `gang des konigs vnd konigreichs bohemen {3}`
- `L16`: `[?3c:JNO] erhaltvng derselben der vnion nit`
- `L17`: `weniger {w} {3} avs ihrer eigenen wohlfarth`
- `L18`: `gelegen ist {3} vnd weise nvr wvrden [?6c:JOFFOD]`
- `L19`: `solches zvverhinderen {w} {3} billig kein`
- `L20`: `bedencken haben solten {w} {E} das es aber in`
- `L21`: `der vnion [?9c:JNOUOUJFF] [?7c:UODODJF] [?5c:ODJNJ] {3} vnd`
- `L22`: `avs vielen erheblichen vrsachen vff`
- `L23`: `gewisse conditionen dem lantsbergsche`
- `L24`: `regiment vnd lippischen revtern den`
- `L25`: `pass sie vergvnden wolten {w} das es seiner`
- `L26`: `[?6c:OONODF] gehabt {3} vnd in allen foge besser`
- `L27`: `gewesen were mit gemeinem consens den`
- `L28`: `pass fvr diesmahl dergestalt vergvnnen`
- `L29`: `als dardvrch in spaltvng vnd vneinig-`
- `L30`: `keit zvfallen {3} {E} wie [Voc:wir] avch insonderheit`
- `L31`: `gvtgefvnden {w} das [Voc:die] pfaltzische sich`
- `L32`: `damit conformirt {w} vnd absonderlich`
- `L33`: `nichts vnderfangen haben {3} {E} vnd [?3c:7DD]`
- `L34`: `alle wege notig achten {w} das sie lassen`

### 2.2 `fol. 22v` (`00021.jpg` left — deskewed)
- `L01`: `[?3c:NJU] [?4c:FNOD] gehen [?4c:JCOD] {w} privat [?1c:F] vnd [?8c:OF7ODNOD]`
- `L02`: `[?6c:CONLOF] nichts [?11c:UDJONJUONOD] {3} {w} sondern [?4c:JNUF]`
- `L03`: `avff ihrem eigenen bodem bleiben vnd den selbi-`
- `L04`: `gen defendiren {w} vff das sie den feindt da-`
- `L05`: `[?8c:JNDNF7OD] {3} vnd [?10c:OU7OOFFONL] [?T_blot] [?8c:DCJUUODD] ver-`
- `L06`: `derben des landts {3} selbst mit [?7c:UONLNFF] der`
- `L07`: `vnion vnd anderer confederirten [?9c:UDFJLNJOD]`
- `L08`: `[Voc:ihr] zvversicht [Voc:das] die vnion sich stetes [?6c:OUFJOD]`
- `L09`: `halten {w} vnd [?14c:LOUOFU7JJF] [?13c:UFJFNUUFJNFDF] von`
- `L10`: `[?9c:DJNONUONJ] [?7c:OOU7UJF] {3} den pass verwahren`
- `L11`: `vnd darvff bedacht sein wirdt {3} {E} zvm fall`
- `L12`: `sie deswegen nicht eins [?4c:JOND] den [?6c:JUDNOD] {w} vnd`
- `L13`: `[?5c:LOUOL] [?5c:UOUUF] vieler sich vndt [?9c:FJUONOLOD]`
- `L14`: `horen sollen {w} {3} oder aber die secovriren so`
- `L15`: `vber zvversicht dvrch [?8c:JUNFD7OD] vnd bohmen`
- `L16`: `[?7c:JUUUNFD] vberfallen {3} die sie dem [B=König_inn_Böhmen.]`
- `L17`: `mit [?5c:D7OUF] vnd von [?4c:JNFJ] [?10c:UOFFONF7OD] vnd`
- `L18`: `entsetzen hervff [?8c:DJNULOD] {3} dan sie die bohmische`
- `L19`: `sach fvr ihre eigenen halten mvssen {w} vndt`
- `L20`: `die occasion [?3c:UON] warnehmen {w} als danne sie`
- `L21`: `ihre freiheit in ewigkeit versicheren konnen`
- `L22`: `dergegen wan sie bohemen lassen vndergehen`
- `L23`: `sich nicht einbilden dorffen {w} [Voc:das] das ihnen`
- `L24`: `einige conditiones {3} damit man sie ietzo theils`
- `L25`: `mit glatten worten in den schlaff zvbrin-`
- `L26`: `gen {3} {E} theils mit panicis terricvlamentis`
- `L27`: `vnderstehet abzvschrecken {w} den [?4c:FUUN] halten`
- `L28`: `werden {3} {w} vnd wo fern sie nvr eins {3} vndt`
- `L29`: `einander getrev bleiben {3} wvrden sie vff`
- `L30`: `die eine oder andere weise vnfehlbar`
- `L31`: `retten konnen {w} {3} der genige aber {3} {E} so`
- `L32`: `abweichen wvrde {3} solte zv seiner eigenen`
- `L33`: `vndt der vnion vntergang ahnlass vndt`

### 2.3 `fol. 23r` (`00021.jpg` right — 100% blind-verified cipher + clear postscript)
- `L01`: `vrsach geben {E} {3} welches ich E. L. vff dero`
- `L02`: `fragen vnvorgreiflich habe antworten wollen`
- `L03`: `mit erinnervng {3} das E. L. das volck so sie vff`
- `L04`: `den frontieren haben alzeit sicher legen {w}`
- `L05`: `damit dem feindt keine vrsach gegeben werde`
- `L06`: `etwas vff sie zv practiziren .`
- `Date`: `Datum [D.=Hage] den [W-=20]+[W°=2]/[W°=12] [S=Martius] (1620)` → **`Datum Hage den 22/12 Martius 1620`**
- `Sig`: *E. L. treuer Bruder / **Wilhelm Ludwig Graff zu Nassau***
- `PS 1–8` (clear cursive): *In dieser stundt [bekommen wir] / [Allerhandt] Zeitung, derer etliche [vermelden,] / daß der **Gouverneur von Milanen** [beim] / [Hertzogen von Savoyen vmb passagie] vor drey / Regimenter **Neapolitan[ische]** vndt **Milanesen** / andere[r] **Spanischen Soldaten**, [seindt?] in diese landen / zu kommen angehalten, vnd denselb[en] [solche] / [ertheilt] haben etc.*

---

## 3. Continuous English Translation & Historical Significance

> **Opening & Two Questions (`22r O1–L12`):** "Well-born, friendly dear brother, from Your Lordship's letter(s) dated 23 February I see that Your Lordship wished to hear **Prince Maurice's** and my thoughts upon **two distinct questions**: **(1)** whether the United [Princes], by reason of state (*ratione status*) and their own interest, should permit foreign mercenary troops to march against the **King in Bohemia**, or were obliged to hinder and repel them beforehand under whatever authority it may be; **(2)** whether the **Palatine Regency (*[Pfaltz.] hinterlassene Statthalter und Räte*)** within the Union ... even if they could resist, could refrain from doing so."
>
> **Answer to Question 1 (`22r L12–L34`):** "On the first question, we do not see how the Union can let them march through ... since the **downfall of the King and Kingdom of Bohemia** and their preservation concern the Union no less than its own welfare, so that they should rightly have no hesitation in preventing it. Yet since for many weighty reasons, upon certain conditions, they wished to grant passage to the **Landsberg Regiment** and **Lippe Cavalry**, it was better to grant passage for this time by common consent than thereby to fall into schism and disunity — just as **we** also especially approved that **the** Palatines conformed therewith and undertook nothing unilaterally."
>
> **Answer to Question 2 & Prophetic Climax (`22v L01–23r L06`):** "...rather remain on their own soil and defend it ... prevent the ruin of the land ... in **their** confidence **that** the Union will constantly hold ... guard the pass and be mindful thereof; in case they are not united therein ... or else succor (*secovriren*) and relieve (*entsetzen*) those overrun contrary to expectation ... **for they must regard the Bohemian cause as their own (*dan sie die bohmische sach fvr ihre eigenen halten mvssen*)** and seize the opportunity, for then they can **secure their liberty forever (*ihre freiheit in ewigkeit versicheren konnen*)**. Conversely, **if they let Bohemia perish (*dergegen wan sie bohemen lassen vndergehen*)**, they must not imagine that any conditions — with which one now undertakes **partly to lull them to sleep with smooth words (*theils mit glatten worten in den schlaff zvbringen*)**, **partly to frighten them off with panic-inducing terrors (*theils mit panicis terriculamentis vnderstehet abzvschrecken*)** — will be kept. Provided only that they remain **united and faithful to one another**, they will infallibly be able to save themselves one way or another; **whoever however should defect will give occasion and cause for his own and the Union's downfall (*solte zv seiner eigenen vndt der vnion vntergang ahnlass vndt vrsach geben*)**. Which I have wished to answer to Your Lordship's questions without prejudice, with the reminder that Your Lordship always station the troops upon the frontiers safely, so that no pretext be given to the enemy to contrive anything against them."
>
> **Postscript (`23r PS 1–8`):** "At this very hour we receive various reports, several of which state that the **Governor of Milan** has petitioned the **Duke of Savoy** for passage for three regiments of **Neapolitan, Milanese, and other Spanish soldiers** to come into these lands, and that he has granted them the same, etc."

Written just ten weeks before Willem Lodewijk's death and three months before the Protestant Union capitulated in the **Treaty of Ulm (3 July 1620)**, this letter is a remarkable primary-source warning that accurately foresaw the collapse of Bohemia, the Palatinate, and the Protestant Union itself.
