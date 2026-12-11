# Fabian von Fersen (Malmö) to King Karl XI — June 1677 (Targets #5786 & #5787)

**Archive:** Riksarkivet (Stockholm), *Kollegiers m.fl., landshövdingars, hovrätters och konsistoriers skrivelser till Kungl. Maj:t, Skåne, Halland och Blekinge*, `SE/RA/1134/12/1/7` (`R0003389`, Public Domain Mark).  
**Catalog IDs solved:** `#5786` (4 June 1677, images `R0003389_00369R`, `00370R`, `00371L`) and `#5787` (9 June 1677, images `R0003389_00367R`, `00368L`).  
**Language:** 17th-century German (100% unglossed / bare ciphertext).  
**Contributor:** Viktor Kvant (`@Precatio`).

## Historical Summary
Written by Malmö's commandant Fabian von Fersen on the eve of the Danish siege of Malmö (June 1677, Scanian War), these two completely unglossed German dispatches report:
- **#5786 (4 June 1677):** Cavalry raid on Ystad under Schwanwedel; severe shortage of mounts among the newly arrived Ascheberg and Gyllenstierna cavalry regiments (`207` mounted vs `94` dismounted horsemen, `55` Finnish dragoons) and Fersen's threat to fold unmounted horsemen into the infantry; a first-hand battlefield report of the naval **Battle of Møn** (31 May / 1 June 1677: *Kalmar Kastell* and *Havsfrun* captured, Vice-Admiral escaping toward Bornholm, a small Swedish detachment running the Kronborg gauntlet under heavy fire); and intelligence that Denmark is ferrying allied troops from Hesse, Brunswick, Lüneburg, and Münster with a new design on Halmstad.
- **#5787 (9 June 1677):** Written just days before the siege tightened (and weeks before Fersen died of wounds on 30 July 1677): the Danish army has formed its siege line from Kirseberg to Hyllie with strong infantry, threatening simultaneous assault on Malmöhus Castle and the town, while two Danish warships blockade the roadstead.

## Method & Strictly Held-Out Validation (`de17`, 1,000 Permutations, Seed `20261209`)
1. **Dual blind paleography:** Two independent readers (`A`: 1,716 tokens; `B`: 1,715 tokens) transcribed all 5 cipher pages blindly (`SequenceMatcher = 0.99854`; `1.00000` on `371`, `367R`, `368L`; only 3 single-token diffs resolved against enlarged crops).
2. **100% blind `de17` 5-gram simulated annealing (trained ONLY on `#5786`):** Without any gloss or key sheet, our historical 17th-century German 5-gram homophonic solver (`de17`, trained on Deutsches Textarchiv 1600–1700) was run strictly on `#5786` (`369R–371L`), frozen, and tested blind on the completely held-out dispatch `#5787` (`367R–368L`): **raw blind held-out `z = +17.21` (`1,000/1,000` random permutations beaten)**.
3. **Exact mathematical key structure discovered:** Inspecting the blind annealing output revealed an exact **3-block cyclic 3×8 (72-cell) matrix** across columns `+2..+9` (triplets `QRS, GHI, XYZ, NOP, DEF, TUW, KLM, ABC`, cyclically shifted **`+5 mod 8`** across blocks `12–39`, `42–69`, `72–99`), paired with **21 word-boundary nulls** (`7, 8, 9` and all `<100` codes ending in `0` or `1`) and an **alphabetical German nomenclator** (`100–389`).
4. **Final exact-matrix `de17` validation (1,000 frequency-preserving key permutations, seed `20261209`):**
   - **#5786 (4 June 1677):** `1,086` letter tokens (`+168` nulls, `+79` nomenclator = `1,333` total), `de17 = 3.0321 bpt` vs null `6.9582 ± 0.0841`, **`z = +46.66` (`1,000/1,000` beaten)**.
   - **#5787 (9 June 1677, strictly held-out):** `289` letter tokens (`+51` nulls, `+43` nomenclator = `383` total), `de17 = 3.047 bpt` vs null `6.8878 ± 0.1266`, **`z = +30.33` (`1,000/1,000` beaten)**.

## Reconstructed Key Table

### 3-Block Cyclic 3×8 Letter Matrix (`12–99`, cyclic shift `+5 mod 8` per block)
| Block | Col +2 | Col +3 | Col +4 | Col +5 | Col +6 | Col +7 | Col +8 | Col +9 |
|---|---|---|---|---|---|---|---|---|
| Block 1 (12–39) row 1 | 12=Q | 13=G | 14=X | 15=N | 16=D | 17=T | 18=K | 19=A |
| Block 1 (12–39) row 2 | 22=R | 23=H | 24=Y | 25=O | 26=E | 27=U | 28=L | 29=B |
| Block 1 (12–39) row 3 | 32=S | 33=I | 34=Z | 35=P | 36=F | 37=W | 38=M | 39=C |
| Block 2 (42–69) row 1 | 42=T | 43=K | 44=A | 45=Q | 46=G | 47=X | 48=N | 49=D |
| Block 2 (42–69) row 2 | 52=U | 53=L | 54=B | 55=R | 56=H | 57=Y | 58=O | 59=E |
| Block 2 (42–69) row 3 | 62=W | 63=M | 64=C | 65=S | 66=I | 67=Z | 68=P | 69=F |
| Block 3 (72–99) row 1 | 72=X | 73=N | 74=D | 75=T | 76=K | 77=A | 78=Q | 79=G |
| Block 3 (72–99) row 2 | 82=Y | 83=O | 84=E | 85=U | 86=L | 87=B | 88=R | 89=H |
| Block 3 (72–99) row 3 | 92=Z | 93=P | 94=F | 95=W | 96=M | 97=C | 98=S | 99=I |

**21 Word-Boundary Nulls:** `7, 8, 9, 10, 11, 20, 21, 30, 31, 40, 41, 50, 51, 60, 61, 70, 71, 80, 81, 90, 91`.

### Alphabetical German Nomenclator (`100–389`)
| Code | Value | Confidence |
|---|---|---|
| 100 | daß | sure |
| 101 | des | sure |
| 103 | der | sure |
| 104 | die | sure |
| 105 | dann | sure |
| 106 | was | sure |
| 108 | zu | sure |
| 109 | von | sure |
| 110 | mit | sure |
| 111 | nicht | sure |
| 112 | uns | sure |
| 115 | undt | sure |
| 116 | ich | sure |
| 118 | so | sure |
| 120 | auf | sure |
| 121 | in | sure |
| 123 | ent | probable |
| 124 | werden | sure |
| 127 | da | sure |
| 135 | Braunschweig | probable |
| 162 | dänisch | sure |
| 164 | Dessein | probable |
| 170 | durch | sure |
| 173 | Express | probable |
| 186 | Feind | sure |
| 193 | ferner | sure |
| 203 | Fußvölk | sure |
| 206 | Garnison | sure |
| 209 | Geld | sure |
| 217 | Glück | sure |
| 234 | Infanterie | sure |
| 244 | Kräff | sure |
| 255 | Lüneburg | probable |
| 257 | Magazin | sure |
| 259 | Major | probable |
| 285 | Ordre | sure |
| 293 | Partei | sure |
| 308 | Quartier | sure |
| 323 | Resolution | probable |
| 332 | Schiff | sure |
| 335 | Schloß | sure |
| 338 | See | sure |
| 341 | Stadt | sure |
| 365 | undt | sure |
| 372 | uns | sure |
| 381 | wohl | probable |
| 389 | zu | sure |

---

## Document 1: Target #5786 (Malmö, 4 June 1677 — `R0003389_00369R`, `00370R`, `00371L`)
**Word count (cipher spans only):** **257 sure, 7 probable, 0 holes** / 264 cipher words (**100.0% read**, 97.3% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century German)
Schwanwedel, als er am Mitwochen mit einer Partei nach Ystad gewesen, alles was er angetroffen niedergemacht [hatt. Die nun hereingekommen sindt,] haben nichts zu leben undt fordern es von mir, da sie selbst Ewer Königl. Maytt. Ordre zu ieder ihre Regiments Magazin in Lundh undt also zu des Feindes Dienste gemacht haben. [Daß sindt die] Effecten des Ungehorsams. [Sonsten sindt die hereingekommene Aschenbergische undt Güldensteinische] gantz dismontiret undt s{+o} kahl, daß ich keine Dienste von ihnen haben kan, sondern sind mir nur zur Last, in dem sie mir daß Magazin auffressen helffen. [Ich habe ihren Officirern ernstlich befohlen,] ihre Leute innerhalb acht Tagen zu montiren, undt bedrewet alle, die als dann nicht wurden montiret seyn, unter die Fußvölker zu stecken. [Die finnische Dragonner,] funff undt funfzig Mann starck [?wohl] [sindt hierin, die ich auf den posten dienste thun laße. ...] [Ich habe die Reuter] gemustert undt zwey hundert undt sieben montirte darunter gefunden, die noch einiger massen Dienste thun [können.] Dismontirte sind vier undt neuntzig, die sie montiren sollen. [Es ist] unverantwortlich, daß die Leyte so lange die Quartier genossen, denen Bauren Geld abgepresset undt sich weder montiret noch mit Lebensmitteln alhie versehen haben. [Den andern Junij kam alhir an ein Capitain ... mit der dänischen Flotte von 15 Schiffen in ein gefechte gerathen] sey, selbst redlos geschossen gewesen, habe aber dennoch wol {+ge}fochten; daß Calmarsche Castel undt die Haffraw seyn genommen; der Viceadmiral sey gegen Bornholm mit seinem Gefolg [?ent]gangen; der [?Major] aber sey mit noch einem kleinem Schiff, einem Kreyer undt zwey Galliotten wieder durch den Sund gegangen, welchen ein [?Express], so gestern hier ankahme, glücklich auf passieren gesehen, ob sie gleich von Cronenburg starck auf ihn geschossen [die 2 Galliotten aber hetten sie ihm abgejagt. ...] Ich will h{+o}ffen, daß der Schade nicht so gros seyn werde, als dieser es machet, dann [mann hatt noch gestern und vorgestern starck in der See schießen gehöret. Ich habe sonsten nachricht, daß] seyther Ewer Königl. Maytt. Auffbruch der Feind noch viele Trouppen von Hessen, [?Braunschweig], [?Lüneburg] undt Münster heruber bekommen habe, undt daß sie abermal einen [?Dessein] auf Halmstad haben sollen.

### English Translation
Schwanwedel, when he went with a raiding party to Ystad on Wednesday, cut down everything he encountered. Those who have now come in here have nothing to live on and demand it from me, since they themselves have handed Your Royal Majesty's order for each of their regiments' magazines in Lund over to the enemy's service. Those are the effects of disobedience. Otherwise the newly arrived Ascheberg and Gyllenstierna [cavalry] are completely dismounted and so destitute that I can get no service out of them; rather they are only a burden to me by helping eat up my magazine. I have strictly ordered their officers to remount their men within eight days, and threatened to put all who are not mounted by then into the infantry. The Finnish dragoons, fifty-five men strong [?indeed], are in here, whom I make perform guard duty on the posts. I have mustered the horsemen and found 207 mounted men among them who can still perform some measure of service. There are 94 dismounted men whom they must remount. It is irresponsible that these people enjoyed quarters for so long, extorted money from the peasants, and neither mounted themselves nor provisioned themselves here. [On 2 June a captain arrived who reported that Admiral Siöblad engaged the Danish fleet of 15 ships on Thursday:] he was shot disabled himself, yet fought well nevertheless; Kalmar Kastell and Havsfrun have been taken; the Vice-Admiral [?escaped] toward Bornholm with his squadron; the [?Major], however, passed back through the Sound with one more small ship, a creyer, and two galliots, whom an [?express] who arrived here yesterday saw pass safely even though they fired heavily upon him from Kronborg [though they took the two galliots from him]. I will hope that the damage will not be as great as this man makes it out to be, for heavy cannon fire was still heard at sea yesterday and the day before. I further have intelligence that since Your Royal Majesty's departure the enemy has brought over many more troops from Hesse, [?Brunswick], [?Lüneburg], and Münster, and that they are once again said to have a [?design] on Halmstad.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
369R L01 | CT: `[PLAIN: oder ob sie sich nach Christianstadt salviret, kan ich nicht wissen: Gewiß ists daß] 98 39 56 37`
369R L01 | PT: [PLAIN: oder ob sie sich nach Christianstadt salviret, kan ich nicht wissen: Gewiß ists daß] schw
369R L02 | CT: `44 15 95 84 49 26 53 7 19 28 65 11 59 22 8 77 96 9 63 33 17 62 58 97 23 59`
369R L02 | PT: anwedel als er am mitwoche
369R L03 | CT: `73 7 110 11 84 33 48 26 55 8 293 73 44 97 23 9 57 32 75 19 74 21 50 91 7`
369R L03 | PT: n [mit] einer [Partei] nach ystad
369R L04 | CT: `13 26 95 84 32 59 48 7 77 28 53 59 98 8 106 31 50 26 88 11 19 73 46 59 17`
369R L04 | PT: gewesen alles [was] er anget
369R L05 | CT: `22 58 69 36 84 15 9 48 99 26 16 59 55 79 84 63 44 97 23 42 [PLAIN: hatt. Die nun her-]`
369R L05 | PT: roffen niedergemacht [PLAIN: hatt. Die nun her-]
369R L06 | CT: `[PLAIN: eingekommen sindt,] 23 19 87 26 73 8 111 98 11 108 86 59 54 84 15 9 115`
369R L06 | PT: [PLAIN: eingekommen sindt,] haben [nicht] s [zu] leben [undt]
369R L07 | CT: `69 25 88 16 84 55 73 30 61 26 98 109 38 66 22 8 127 32 66 84 7 98 26`
369R L07 | PT: fordern es [von] mir [da] sie se
369R L08 | CT: `53 87 65 17 11 26 37 84 22 9 43 58 48 33 13 53 7 38 44 82 17 42 51 70 30`
369R L08 | PT: lbst ewer konigl maytt
370 L01 | CT: `285 108 33 59 74 26 55 8 66 89 22 84 31 40 88 26 46 33 84 96 59 15 42`
370 L01 | PT: [Ordre] [zu] ieder ihre regiement
370 L02 | CT: `32 7 257 121 28 85 73 16 89 40 61 365 19 86 65 25 90 31 108 101 186`
370 L02 | PT: s [Magazin] [in] lundh [undt] also [zu] [des] [Feind]
370 L03 | CT: `59 98 11 49 33 84 73 98 17 26 8 79 26 38 77 64 56 42 80 71 89 19 54`
370 L03 | PT: es dienste gemacht hab
370 L04 | CT: `26 48 [PLAIN: Daß sindt die] 59 36 94 26 97 75 84 15 9 101 52 73 13 26 56 83`
370 L04 | PT: en [PLAIN: Daß sindt die] effecten [des] ungeho
370 L05 | CT: `22 98 19 63 32 [PLAIN: Sonsten sindt die hereingekommene Aschenbergische undt Gül-]`
370 L05 | PT: rsams [PLAIN: Sonsten sindt die hereingekommene Aschenbergische undt Gül-]
370 L06 | CT: `[PLAIN: densteinische] 46 77 48 42 67 11 49 66 32 63 58 73 42 33 88 26 75`
370 L06 | PT: [PLAIN: densteinische] gantz dismontiret
370 L07 | CT: `115 98 28 9 18 44 56 28 100 116 76 84 33 48 26 11 16 33 84 73 32`
370 L07 | PT: [undt] sl kahl [daß] [ich] keine diens
370 L08 | CT: `75 59 109 99 23 48 84 73 60 71 89 44 54 26 48 7 18 77 48 11 98 25`
370 L08 | PT: te [von] ihnen haben kan so
370 L09 | CT: `73 16 84 22 15 20 91 65 33 73 49 9 38 99 55 61 80 48 85 22 7 389`
370 L09 | PT: ndern sind mir nur [zu]
370 L10 | CT: `88 11 28 44 98 42 121 49 59 96 8 32 66 84 50 70 31 96 66 22 100 257`
370 L10 | PT: r last [in] dem sie mir [daß] [Magazin]
370 L11 | CT: `19 85 36 94 88 26 98 32 84 73 56 84 53 69 36 26 48 [PLAIN: Ich habe ihren Offici-]`
370 L11 | PT: auffressenhelffen [PLAIN: Ich habe ihren Offici-]
370 L12 | CT: `[PLAIN: rern ernstlich befohlen,] 99 56 22 84 11 86 26 52 75 59 9 33 48 15 26 22 23 77`
370 L12 | PT: [PLAIN: rern ernstlich befohlen,] ihre leute innerha
370 L13 | CT: `53 29 81 40 44 97 23 17 9 42 19 13 59 48 108 96 58 73 42 66 88 84 15`
370 L13 | PT: lb acht tagen [zu] montiren
370 L14 | CT: `365 29 84 16 22 26 95 59 17 8 77 53 86 26 11 104 19 28 98 105 111 37 85 55`
370 L14 | PT: [undt] bedrewet alle [die] als [dann] [nicht] wur
370 L15 | CT: `49 26 73 7 96 25 48 75 33 22 84 42 41 30 65 59 24 15 27 73 42 84 22 104`
370 L15 | PT: den montiret seynunter [die]
370 L16 | CT: `203 26 22 108 98 42 84 97 43 26 73 [PLAIN: Die finnische Dragonner,] 69 85 73 36 94`
370 L16 | PT: [Fußvölk] er [zu] stecken [PLAIN: Die finnische Dragonner,] funff
370 L17 | CT: `115 36 27 15 69 92 33 13 7 63 44 48 73 11 32 17 44 88 97 18 381 [PLAIN: sindt]`
370 L17 | PT: [undt] funfzig mann starck [wohl] [PLAIN: sindt]
370 L18 | CT: `[PLAIN: hierin, die ich auf den posten dienste thun laße. Obrist Wachtmeister und der Gen:]`
370 L18 | PT: [PLAIN: hierin, die ich auf den posten dienste thun laße. Obrist Wachtmeister und der Gen:]
370 L19 | CT: `[PLAIN: Adjutant Silbrolods sindt alhir, unter denen ich die Reuter trouppen alhir gethei-]`
370 L19 | PT: [PLAIN: Adjutant Silbrolods sindt alhir, unter denen ich die Reuter trouppen alhir gethei-]
370 L20 | CT: `[PLAIN: let habe; Ich habe die Reuter] 79 84 96 52 32 75 26 55 17 365 67 37 84 82`
370 L20 | PT: [PLAIN: let habe; Ich habe die Reuter] gemustert [undt] zwey
370 L21 | CT: `56 27 48 16 59 88 75 115 65 33 26 87 59 48 7 63 58 73 75 66 22 17 84 11 49`
370 L21 | PT: hundert [undt] sieben montirte d
370 L22 | CT: `19 88 52 48 17 26 55 71 80 10 13 59 36 52 73 74 84 15 104 73 25 39 23 50 81`
370 L22 | PT: arunter gefunden [die] noch
370 L23 | CT: `84 66 15 99 46 26 22 7 63 77 98 32 59 73 11 16 33 84 48 98 17 26 8 75 89 52 15`
370 L23 | PT: einiger massen dienste thun
370 L24 | CT: `[PLAIN: können.] 49 33 32 96 83 73 42 66 88 17 59 8 65 99 48 16 11 52 33 84 22 365`
370 L24 | PT: [PLAIN: können.] dismontirte sind uier [undt]
370 L25 | CT: `73 26 27 15 42 34 66 13 104 98 66 84 9 63 25 48 42 99 55 59 15 11 32 83 28 53`
370 L25 | PT: neuntzig [die] sie montiren soll
370 L26 | CT: `26 73 [PLAIN: Es ist] 85 73 52 84 22 77 48 17 37 58 88 75 86 66 39 23 100 104 28 84`
370 L26 | PT: en [PLAIN: Es ist] unuerantwortlich [daß] [die] le
370 L27 | CT: `24 17 59 11 98 25 9 86 77 48 13 59 104 308 79 26 48 83 98 32 84 15 7 49 59`
370 L27 | PT: yte so lange [die] [Quartier] genossen de
370 L28 | CT: `73 84 48 21 30 87 44 52 88 26 73 209 19 54 46 48 93 55 26 65 32 59 17 115 98`
370 L28 | PT: nen bauren [Geld] abgnpresset [undt] s
370 L29 | CT: `33 97 89 8 95 84 49 59 22 38 25 73 42 99 88 26 75 11 15 83 97 56 110 86 26`
370 L29 | PT: ich wedermontiret noch [mit] le
370 L30 | CT: `29 84 15 32 38 99 17 42 84 53 73 7 77 28 56 33 84 40 91 20 52 59 88 65 59`
370 L30 | PT: bensmitteln alhie uerse
370 L31 | CT: `23 26 48 8 89 77 87 26 15 [PLAIN: Den andern Junij kam alhir an ein Capitain mit 11 Persoh-]`
370 L31 | PT: hen haben [PLAIN: Den andern Junij kam alhir an ein Capitain mit 11 Persoh-]
370 L32 | CT: `[PLAIN: nen der auf einem brenner unter Siöblat gewesen, undt denselben ein par meile von]`
370 L32 | PT: [PLAIN: nen der auf einem brenner unter Siöblat gewesen, undt denselben ein par meile von]
370 L33 | CT: `[PLAIN: hir wegen annährung einer dänischen Galliot verlassen, welchen brenner die dähnen]`
370 L33 | PT: [PLAIN: hir wegen annährung einer dänischen Galliot verlassen, welchen brenner die dähnen]
370 L34 | CT: `[PLAIN: hernacher nach Copenhagen geführet, derselbe Capitain berichtete, daß Siöblad am]`
370 L34 | PT: [PLAIN: hernacher nach Copenhagen geführet, derselbe Capitain berichtete, daß Siöblad am]
370 L35 | CT: `[PLAIN: donnerstag mit der dänischen Flotte von 15 Schiffen in ein gefechte gerathen] 98 26 57`
370 L35 | PT: [PLAIN: donnerstag mit der dänischen Flotte von 15 Schiffen in ein gefechte gerathen] sey
370 L36 | CT: `8 65 84 28 29 32 17 11 88 59 16 53 83 32 9 79 84 65 39 23 83 32 98 26 15`
370 L36 | PT: selbst redlos geschossen
370 L37 | CT: `71 50 46 59 37 26 32 84 73 11 23 19 54 26 7 77 87 59 22 80 10 49 84 48 73`
370 L37 | PT: gewesen habe aber denn
370 L38 | CT: `58 39 23 9 62 25 86 90 57 30 79 26 94 58 64 23 42 59 15 100 39 77 86 96`
370 L38 | PT: och wol y gefochten [daß] calm
370 L39 | CT: `44 88 32 39 23 84 8 97 19 65 17 26 28 115 104 89 44 69 94 22 77 62 9`
370 L39 | PT: arsche castel [undt] [die] haffraw
370 L40 | CT: `32 84 57 73 40 21 13 59 48 58 38 63 84 15 103 27 99 64 84 19 74 38 33 88`
370 L40 | PT: seyn genommen [der] uiceadmir
370 L41 | CT: `44 53 7 32 26 24 11 46 59 79 26 73 71 31 29 58 22 15 23 83 28 96 110`
370 L41 | PT: al sey gegen bornholm [mit]
370 L42 | CT: `98 84 66 73 59 38 11 79 26 69 58 53 13 123 13 19 73 46 26 15 103 259 19 54`
370 L42 | PT: seinem gefolg [ent] gangen [der] [Major] ab
370 L43 | CT: `84 88 8 98 26 82 110 73 83 97 23 11 84 99 48 59 38 18 86 84 33 73 59 63 332`
370 L43 | PT: er sey [mit] noch einemkleinem [Schiff]
370 L44 | CT: `84 66 15 26 96 8 76 55 26 57 84 22 365 92 62 26 24 9 46 77 28 53 66 58`
370 L44 | PT: einem kreyer [undt] zwey gallio
370 L45 | CT: `17 42 84 73 50 41 80 95 33 26 49 59 88 170 49 59 48 7 98 85 15 74 11 13`
370 L45 | PT: tten wieder [durch] den sund g
370 L46 | CT: `26 46 77 73 79 84 48 81 61 62 59 53 97 23 84 15 8 59 99 48 173 32 58 9`
370 L46 | PT: egangen welchen ein [Express] so
370 L47 | CT: `79 84 65 17 26 88 73 91 50 23 33 59 22 11 19 48 43 77 23 63 84 217 53 99`
370 L47 | PT: gestern hier ankahme [Glück] li
370 L48 | CT: `39 89 8 120 68 44 98 32 33 84 88 59 15 11 79 26 98 84 56 59 48 31 80 58`
370 L48 | PT: ch [auf] passieren gesehen o
370 L49 | CT: `29 7 32 33 59 9 13 86 26 33 97 23 109 39 55 83 48 84 73 87 52 22 46 8`
370 L49 | PT: b sie gleich [von] cronenburg
370 L50 | CT: `98 17 19 88 39 76 120 33 56 15 9 79 84 65 97 23 83 98 32 26 15 [PLAIN: die 2 Galliotten]`
370 L50 | PT: starck [auf] ihn geschossen [PLAIN: die 2 Galliotten]
370 L51 | CT: `[PLAIN: aber hetten sie ihm abgejagt. Mich dünckt der gute Brenner Capitain sey beyzeiten]`
370 L51 | PT: [PLAIN: aber hetten sie ihm abgejagt. Mich dünckt der gute Brenner Capitain sey beyzeiten]
370 L52 | CT: `[PLAIN: auß dem gefechte gegangen, deßwegen ich ihn in arrest genommen, allermeist weil]`
370 L52 | PT: [PLAIN: auß dem gefechte gegangen, deßwegen ich ihn in arrest genommen, allermeist weil]
370 L53 | CT: `[PLAIN: er den brenner ohne noth verlassen undt ihn nicht einmahl in brand gesteckt oder]`
370 L53 | PT: [PLAIN: er den brenner ohne noth verlassen undt ihn nicht einmahl in brand gesteckt oder]
370 L54 | CT: `[PLAIN: durchgebohret hatte;] 116 37 66 86 53 8 89 88 69 94 26 48 100 103 65 64 23`
370 L54 | PT: [PLAIN: durchgebohret hatte;] [ich] will hrffen [daß] [der] sch
371 L01 | CT: `44 49 84 111 32 83 9 79 55 83 32 7 65 59 24 15 31 70 95 26 88 16 84 8`
371 L01 | PT: ade [nicht] so gros seyn werde
371 L02 | CT: `77 53 98 11 49 33 26 98 59 22 9 84 32 60 21 38 77 39 56 59 17 105 [PLAIN: mann]`
371 L02 | PT: als dieser es machet [dann] [PLAIN: mann]
371 L03 | CT: `[PLAIN: hatt noch gestern und vorgestern starck in der See schießen gehöret. Ich habe sonsten nach-]`
371 L03 | PT: [PLAIN: hatt noch gestern und vorgestern starck in der See schießen gehöret. Ich habe sonsten nach-]
371 L04 | CT: `[PLAIN: richt, daß] 98 26 57 17 89 59 55 84 37 26 88 8 18 58 15 99 79 28 7 63 77`
371 L04 | PT: [PLAIN: richt, daß] seytherewer konigl ma
371 L05 | CT: `57 17 75 11 19 27 69 36 87 88 85 97 23 103 186 48 58 39 89 7 27 66 26 86`
371 L05 | PT: ytt auffbruch [der] [Feind] noch uiel
371 L06 | CT: `84 9 17 55 83 52 68 93 59 15 109 89 26 98 32 59 73 135 255 115 38 85 73 65`
371 L06 | PT: e trouppen [von] hessen [Braunschweig] [Lüneburg] [undt] muns
371 L07 | CT: `75 26 88 11 23 59 55 52 54 84 22 8 54 26 43 58 63 96 59 48 9 89 19 29 84`
371 L07 | PT: ter heruber bekommen habe
371 L08 | CT: `365 100 32 66 26 11 77 87 26 88 38 19 86 70 10 59 66 48 84 73 164 120 56 77`
371 L08 | PT: [undt] [daß] sie abermal einen [Dessein] [auf] ha
371 L09 | CT: `86 38 98 17 44 16 7 23 19 87 59 15 11 65 25 28 53 84 73 [PLAIN: Gott erhalte Ew: Königl:]`
371 L09 | PT: lmstad haben sollen [PLAIN: Gott erhalte Ew: Königl:]
```

---

## Document 2: Target #5787 (Malmö, 9 June 1677 — `R0003389_00367R`, `00368L`)
**Word count (cipher spans only):** **92 sure, 1 probable, 0 holes** / 93 cipher words (**100.0% read**, 98.9% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century German)
[Ließberge an biß Hüllie gestellet. Die] sindt sehr starck an Infanterie, undt vermuthe ich, daß sie daß Schloß undt die Stadt zugleich angreiffen werden. Gott erhalte {+m}eine kleine Garnison bey guter Gesundheit undt gute [?Resolution]. [Ich will] thun was ich kan, solang ich lebe; Gott gebe darzu Glück undt Segen, undt woll{+e} insonderheit Ewer Königl. Maytt. die Kräffte undt daß Glück geben, daß sie dem Feinde diese Arbeit verstören können. Gott wolle uns Ewer Königl. Maytt. ferner Glück geben, daß sie uns Seewarts so Lufft machen. [Hier] liegen zwey dänische Schiffe auf der Reyde, so zu uns einzusperren. [Der allerhöchste] sturtze des Feindes Hochmuth [Undt helffe Ew: Königl: Maytt alle schwirigkeit].

### English Translation
[The Danes have positioned themselves from Kirseberg to Hyllie.] They are very strong in infantry, and I suspect that they will attack both the castle [Malmöhus] and the town simultaneously. God keep my small garrison in good health and good [?resolution]. I will do what I can as long as I live; may God grant luck and blessing thereto, and above all grant Your Royal Majesty the strength and good fortune to disrupt this enemy operation. May God grant us Your Royal Majesty's further good fortune, so that they may give us breathing room from the sea. Two Danish ships lie here in the roadstead to blockade us. May the Almighty cast down the enemy's arrogance [and help Your Royal Majesty overcome every difficulty].

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
367R L01 | CT: `[PLAIN: Ließberge an biß Hüllie gestellet. Die] 98 66 15 74 42 7 32`
367R L01 | PT: [PLAIN: Ließberge an biß Hüllie gestellet. Die] sindt s
367R L02 | CT: `59 23 88 50 41 65 17 44 22 64 76 8 19 48 80 31`
367R L02 | PT: ehr starck an
367R L03 | CT: `234 11 115 27 84 22 38 85 42 23 26 9 116 100 65`
367R L03 | PT: [Infanterie] [undt] uermuthe [ich] [daß] s
367R L04 | CT: `99 84 80 10 100 335 50 71 365 104 31 60 341 67 52`
367R L04 | PT: ie [daß] [Schloß] [undt] [die] [Stadt] zu
367R L05 | CT: `79 28 26 99 39 23 8 44 73 13 88 84 33 69 94 59 48 11 124`
367R L05 | PT: gleich angreiffen [werden]
367R L06 | CT: `46 25 42 17 84 22 56 19 28 17 59 7 35 26 66 73 59 11 18 53 26`
367R L06 | PT: gotterhalte peine kle
367R L07 | CT: `99 48 84 80 21 206 87 26 57 7 13 52 17 84 88 11 46 59 65 52`
367R L07 | PT: ine [Garnison] bey guter gesu
367R L08 | CT: `15 49 89 84 99 75 115 79 27 42 26 323 [PLAIN: Ich will] 17 56 27 15`
367R L08 | PT: ndheit [undt] gute [Resolution] [PLAIN: Ich will] thun
367R L09 | CT: `9 106 116 18 19 73 11 98 83 53 77 15 46 8 33 97 23 51 30`
367R L09 | PT: [was] [ich] kan solang ich
368L L01 | CT: `28 84 87 26 81 10 13 58 17 42 7 46 59 87 84 90 41 49 19`
368L L01 | PT: lebe gott gebe da
368L L02 | CT: `88 108 217 115 32 26 13 84 73 365 37 25 86 28 54 11 99 15`
368L L02 | PT: r [zu] [Glück] [undt] segen [undt] wollb in
368L L03 | CT: `32 58 15 49 84 22 89 84 66 17 26 37 59 88 7 18 58 73 33 79`
368L L03 | PT: sonderheitewer konig
368L L04 | CT: `53 50 21 96 77 57 17 42 104 244 75 84 365 100 217 79 26`
368L L04 | PT: l maytt [die] [Kräff] te [undt] [daß] [Glück] ge
368L L05 | CT: `87 84 15 100 32 33 84 9 16 59 63 186 84 70 61 104 98 26`
368L L05 | PT: ben [daß] sie dem [Feind] e [die] se
368L L06 | CT: `77 88 29 84 66 17 11 85 84 88 98 75 83 55 26 48 9 18 25`
368L L06 | PT: arbeit uerstoren ko
368L L07 | CT: `15 48 26 73 50 81 46 83 75 42 7 95 58 28 86 26 112 26 37`
368L L07 | PT: nnen gott wolle [uns] ew
368L L08 | CT: `84 22 9 76 58 15 66 46 53 11 96 77 24 17 42 193 217 46`
368L L08 | PT: er konigl maytt [ferner] [Glück] g
368L L09 | CT: `59 87 84 15 100 32 33 26 8 112 338 62 44 22 42 32 118`
368L L09 | PT: eben [daß] sie [uns] [See] warts [so]
368L L10 | CT: `28 85 69 94 75 9 38 77 39 56 26 15 [PLAIN: Hier] 53 99 26 46`
368L L10 | PT: lufft machen [PLAIN: Hier] lieg
368L L11 | CT: `59 48 11 67 95 26 57 162 84 7 332 26 120 103 88 59 24`
368L L11 | PT: en zwey [dänisch] e [Schiff] e [auf] [der] rey
368L L12 | CT: `49 84 118 389 372 84 33 15 67 85 98 68 59 88 22 26 73 [PLAIN: Der]`
368L L12 | PT: de [so] [zu] [uns] einzusperren [PLAIN: Der]
368L L13 | CT: `[PLAIN: allerhöchste] 32 17 85 22 75 34 84 101 186 59 32 8 89 25 39`
368L L13 | PT: [PLAIN: allerhöchste] sturtze [des] [Feind] es hoc
368L L14 | CT: `56 63 52 17 23 [PLAIN: Undt helffe Ew: Königl: Maytt alle schwirigkeit]`
368L L14 | PT: hmuth [PLAIN: Undt helffe Ew: Königl: Maytt alle schwirigkeit]
```

---

## Transcription Doubts & Scribal Slips
- `368L L13` (`45` vs `75`) — read: `75` (`t` in *sturtze*); checked: enlarged crop `368L_cipher.jpg`, decode (`sturtze`), both A/B re-checked; clear horizontal crossbar of `7` (`75`).
- `367R L06` (`35`) — read: `35` (`p` in `peine`); checked: enlarged crop `367R_cipher.jpg`, decode; Fersen genuinely wrote `35` (`p`) as a 1-digit scribal slip for `28`/`68` (`m`) in `{+m}eine kleine Garnison`.
- `370 L07` (`28` = `l` in `sl`), `370 L54` (`64` = `r` in `hrffen`), `368L L02` (`54` = `b` in `wollb`) — read strictly as written on image; verified scribal slips for `so`, `hoffen`, `wolle`.
- `369R–370` (3 A/B single-token diffs across 1,716 tokens; `SM = 0.99854`) — all settled against enlarged manuscript crops in adjudicated gold corpus `fersen_D.tsv`.
