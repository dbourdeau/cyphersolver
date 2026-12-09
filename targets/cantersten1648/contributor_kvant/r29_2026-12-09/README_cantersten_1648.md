# Lars Cantersten — Warsaw Dispatches (13 Oct & 4 Nov 1648)
**Archive:** Riksarkivet (Sweden), *Diplomatica Polonica*, `SE/RA/2115/I/5/17` (`R0003211`, Public Domain Mark)  
**Target:** `targets/cantersten1648` (Issue `#1375`, Lead `2259`)  
**Credit:** Viktor Kvant (`@Precatio`, *Tydverk*)  
**Tools:** Local Python cryptanalysis toolkit (`chiffer`) + AI vision/text assistance, verified against Riksarkivet IIIF scans (`lbiiif.riksarkivet.se`).

## Key Structural Clarification (`CT`/`C` Line Lag)

In our original `D/*.tsv` transcription, we split lines horizontally into `CT` (tokens directly beneath a clerk's interlinear gloss) and `C` (tokens without ink directly above them). Concatenating the full token stream per page reveals that **the Stockholm clerk's gloss is shorter than the cipher stream and runs 1–2 lines ahead of the digits**.

As a result:
- **Letter 2 (`032_R`, 4 Nov 1648, 330/330 tokens = 64 words):** Effectively **all words are covered by the contemporary gloss** (only 1 short word `[?haft]` is omitted by the gloss). All five bare segments previously flagged as non-Swedish are simply the second halves of the glossed words right before them:
  - `bågestä` (`L01b`) = tail of **`ringeste`** (`r-bågestä` for `ringeste`)
  - `ilkan` (`L04a`) = tail of **`tidspillan`** (`tidsc-ilkan` for `tijdsspilningh`)
  - `amuan` (`L05d`) = tail of **`sammans`** (`s-amuan`)
  - `asatt` (`L12b`) = **`hopp-as att`**
  - `stt` (`L14b`) = **`me-ste`** (`mt-stt`)
  - In addition, `L08b` `enkannerlimen` is 17th-c. Swedish **`enkannerligen`** ("especially") and `L09a` `grnntsar` is **`gräntsar`** ("borders", where the gloss read `Twänkar`).
  - `032_R` therefore counts as **read primarily via both gloss and table** (63/64 sure = 98.4%, 1 probable, 0 holes; 55 `both`, 8 `gloss`/nomenclator, 1 `table`-only), while still serving as an independent held-out test of the 1648 letter key (`SM = 0.7040` vs null `0.1883`) and of the shared 1648/1657 chancery letter table (`67/80` shared codes, `65/69` frequent).

- **Letter 1 (`009_L–012_L`, 13 Oct 1648, 1,858/1,858 tokens = 433 words):**
  - **Source breakdown:** `339` words confirmed by **both** gloss and table, `39` recovered or corrected by **table** where the gloss is damaged, missing, or diverges (most notably `på Lifland` filling `[?] [?]` on `010_R L14`, `vänskap lycka och vapn` on `010_R L18–19`, `stå vthi så slätta terminis` on `010_R L02–03`, and `widh hufudet ... huaruthinan [1718] Casimir skrifver broder honom öfuerfalla` on `012_L L01–05`), `36` **gloss**/nomenclator codes `> 115`, and `19` **holes** (mostly single unresolved nomenclator/punctuation codes `[148]`, `[116]`, `[129]`, `[121]`, `[297]`, `[128]`, `[266]`, `[143]`, `[294]`, `[140]`, `[622]`, `[153]`, `[280]`).
  - **Word counts:** `405` sure (`93.5%`), `9` probable (`2.1%`), `19` holes (`4.4%`); combined sure + probable = `414 / 433` (`95.6%`).

---

## Letter 2 (`032_R`, Warsaw, 4 Nov 1648) — Coherent Reading & Translation

### Swedish
> Där hade jagh `[?haft]` den ringeste ordre; Polniske Ständerne önskas och åstundas jagh kunnat obligera dem [utan] tidspillan. Mediatorerne parterne till sammans tractat nådt den tid som för fördelachtig, enkannerligen medan gräntsar dem på alla sidor i Tysklandh krigsfolket afdankat fördelachtige Conditiones, hoppas att vid närvarande coniunctur af sakerne meste bästa delen riket Krig öfverdragit erhollit Compenserat olägenheten loco tractatus, större Commissarier än för de andra.

### English
> Had I `[?had]` the slightest order; the Polish Estates wish and desire that I might have obliged them [without] loss of time. The mediators [bringing] the parties together for a treaty having reached a time deemed advantageous, especially while bordering them on all sides in Germany the troops [are] demobilized [offering] advantageous conditions, hoping that in the present conjuncture of affairs—having brought war over the greater and best part of the realm—they may obtain compensation for the inconvenience of the *loco tractatus*, higher-ranking commissioners than for the others.

---

## Letter 1 (`009_L–012_L`, Warsaw, 13 Oct 1648) — Coherent Reading & Translation

### Swedish
- **009_L:** och att Ständerna inthet skola fördiupa sigh i någon vidlyftighet för Prins Casimirs prætension på Swerige `[148]` `[116]` `[129]` `[121]` De Bregi inthet låtha honom blifua kong för än han medh edh afseier samma prætension och vthlofwar han vill giöra fred medh och Sweriges chrono.
- **009_R:** `[297]` `[148]` `[?e]` holla lönt alt att när de komma till tractat de då måge hafva något att tractera öfwer emot Lifland, som de låthas hafua förhopning om. De således föreskrifva: Prinz Casimir skall om möieligit är blifua publicerat, och så vida prætensionen på Swerige angår vara så myket säkrare. `[128]` d'Arpajon `[266]` `[143]` `[?sijst skijle]` härifrån `[?sttdef]` hinte honom `[?så noga]` att Prinz Casimir cedera sin prætension på Swerige, rekommenderade honom in specie och gofvo honom någon deel i Pommern deraf han hafua något för sina barn honom öfuerlefde, hvaraf de kunne hafua sitt underhåld, efter han vthaf chronan Polen inthet hade att vänta. `[294]` och [om] där han blefue kong, om då wille assistera honom emoot Cosacken och makten, och där han Gesandten om någon sådan...
- **010_L:** ...wedergällning hade varit informerat, att Prinz Casimir skulle visserligen hafva cederat sin prætension `[140]` `[622]` om sådana desiderier aldrig hafva hördt, viste icke heller [att hon] med all rätt besutte sitt arfriike Swerige `[?e]` `[622]` `[?cei]` Sigismundi efterkommande vore med all ivstitie därifrån stängde och att inthet behöfde att gifva något till redite för det annan tilkomme än allena Prinz Casimir göra sigh någon anmätning på Swerige; efter uthi de Conditioner de honom föreskrifvandes vorde betaga honom all [möjlighet] till [att] göra sigh i framtiden säker, sigh för hans skull i någon hasard [sätta] fredstractaten angående...
- **010_R:** ...vid desse besvärlige tider och där de stå vthi så slätta terminis att förlänga och upskiuta de saker som Republiquen angå, fulkomligen statuera för än en konung är vald och krönth er; om de äro vidh sådana aduantage dese tider för till någon närmare resolution, och sådan tidh som cession af prætensionen på Swerige falla så svår som den på Lifland, att vidh denna coniunctur af sakerne och där de hafua så stor respect på vänskap, lycka och vapn fulkomligen vetta hvad de hafua sigh til försee, efter pacterne inthet ähro så noga som sigh bör håldne och obseruerade vordne.
- **011_L:** ...werket `[153]` `[280]` Gudh förläne [H. K. Maij:t] ett lyckosamt slut på fredztractaten i Tysklandh, så skulle afhandlingen med Polniske Ständerne denna tiden förmodeligen och med bästa effect vara att ställa i värket.
- **012_L:** och att then ena tager then andra widh hufudet, ty d'Arpaion viiste migh ett bref huaruthinan Prinz Casimir skrifver broder honom öfuerfalla, men han ville söka att komma honom före och göra hvad den andra honom tilltänkt hade.

### English
- **009_L:** "...and that the Estates shall not entangle themselves in any difficulty over Prince Casimir's claim on Sweden `[148]` `[116]` `[129]` `[121]` De Brégy [would] not allow him to become king before he renounces the same claim by oath and promises he will make peace with the Crown of Sweden."
- **009_R:** "`[297]` `[148]` `[?e]` keep everything secret so that when they come to a treaty they may have something to negotiate over regarding Livonia, which they pretend to have hope of. They accordingly prescribe that Prince Casimir shall, if possible, be proclaimed, and insofar as the claim on Sweden is concerned be all the more secure. `[128]` d'Arpajon `[266]` `[143]` `[?lastly departed]` from here `[?sttdef]` reached him `[?so closely]` that Prince Casimir [should] cede his claim on Sweden, recommended him *in specie* and gave him some share in Pomerania from which he might have something for any children surviving him to live on, since he had nothing to expect from the Crown of Poland. `[294]` And if he became king, whether [Sweden] would then assist him against the Cossacks and their force, and if the envoy regarding any such..."
- **010_L:** "...recompense had been informed, that Prince Casimir would certainly have ceded his claim `[140]` `[622]` [replied] never to have heard of such desires, nor knew [otherwise than that Sweden] by full right possessed its hereditary kingdom of Sweden `[?e]` `[622]` `[?cei]`, that Sigismund's descendants were with full justice excluded from it, and that there was no need to give anything in return for what belonged to none other, [nor] for Prince Casimir alone to raise any claim on Sweden; since in the conditions they would prescribe to him they would deprive him of all [means] to secure himself in the future, [nor place] themselves in any hazard for his sake regarding the peace treaty..."
- **010_R:** "...in these troublesome times, and as they stand in such poor straits to prolong and postpone matters concerning the Republic, to resolve fully before a king is elected and crowned; whether they are at such an advantage in these times for any closer resolution, and at such a time that the cession of the claim on Sweden proves as difficult as that regarding Livonia, that in this conjuncture of affairs and while they have such great regard for friendship, fortune, and arms they fully know what to expect, since the pacts have not been kept and observed as strictly as ought to be."
- **011_L:** "...the matter `[153]` `[280]` May God grant [His Royal Majesty] a happy conclusion to the peace treaty in Germany, then the negotiation with the Polish Estates at this time would presumably be put into effect with the best result."
- **012_L:** "...and that the one is seizing the other by the head, for d'Arpajon showed me a letter wherein Prince Casimir writes [that his] brother [intended] to attack him, but he would seek to forestall him and do what the other had intended for him."

---

## Companion Files
- `reading_009L_012L_13oct1648.tsv` — all 433 words / 1,858 tokens of Letter 1 (`009_L–012_L`) with exact `lines`, `groups`, `raw_table`, `gloss`, `source`, `status`, and `note`.
- `reading_032R_04nov1648.tsv` — all 64 words / 330 tokens of Letter 2 (`032_R`) with exact `lines`, `groups`, `raw_table`, `gloss`, `source`, `status`, and `note`.
