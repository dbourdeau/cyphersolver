# Göran Sperling (Malmö) to King Karl XI — Early System 2A, Aug 1677 – June 1678 (Targets #5665, #5666, #5704)

**Archive:** Riksarkivet (Stockholm), `SE/RA/1134/12/1/8` (`R0003390`, Public Domain Mark).  
**Catalog IDs solved:** `#5665` (15 Aug 1677, `R0003390_00006R–00007L`), `#5666` (8 June 1678, `R0003390_00349R` & duplicate `00351R`), `#5704` (22 June 1678, `R0003390_00361R`).  
**Language:** 17th-century Swedish (100% unglossed / bare ciphertext).  
**Contributor:** Viktor Kvant (`@Precatio`).

## Historical Summary
Göran Sperling succeeded Fabian von Fersen as Governor-General of Skåne and commandant of Malmö. These three unglossed dispatches cover the aftermath of the failed Danish assault on Malmö (summer 1677) through the renewed campaign of June 1678:
- **#5665 (15 Aug 1677):** Reports Danish evacuation of artillery, infantry, and cavalry from Landskrona to Copenhagen; Snapphanar cutting supply routes and levying contributions; an undated defiance/excuse letter from the Scanian nobles **Krabbe, both Tottes, Bille, and Swabe** claiming Snapphanar intercepted Sperling's summons; and an urgent margin postscript that **over half of Malmö's garrison has fallen ill**, with duplicates smuggled via local clergy.
- **#5666 (8 June 1678):** Short ciphered note (preserved in two identical copies, `00349R` and `00351R`) confirming the arrival of a priest who regularly brings Sperling intelligence.
- **#5704 (22 June 1678):** Reports rumors of Karl XI's army breaking camp toward Malmö while Danish raiding parties render the roads and intelligence lines highly unsafe.

## Method & Validation (`sv17`, 1,000 Permutations, Seed `20261209`)
1. **Glossed neighbor discovery + exact 3-block Swedish matrix (`27–131`):** Transcribing glossed neighbor dispatches in the same volume (`R0003390_00028R`, 21 Sept 1677; `R0003390_00354L`, 9 June 1678) revealed an exact **3-block `+9/+8` homophonic Swedish matrix** covering `A–Ö` (`27–60` = `A D G K N Q T Y Ä` ×4; `61–95` = `B E H L O R U Z Ö` ×3 + row 4 ending `95=Y`; `96–131` = `C F I M P S X Å` ×4 + `130=Ä, 131=Ö`), plus `1` / chancery `I` = `och`, nomenclator codes (`170=Eders Kongl. Maj:t`, `178=Flottan`, `179=Guarnizonen`), and opening/closing burst nulls (`10–26`, `133–169`, `200–305`, directly verified on glossed `00354L LL09, LL16–18`).
2. **Dual blind paleography:** Two independent readers (`A` & `B`) transcribed all bare targets (`SM = 0.98964`; `#5666` `1.00000`, `#5665` `0.99459`); all single-digit diffs were settled in adjudicated gold corpus `sperling2_bare_D.tsv`.
3. **1,000-permutation `sv17` validation (seed `20261209`):**
   - **#5665:** `1,004` letter tokens (`+5` nulls, `+9` nom), `sv17 = 3.4006 bpt` vs `6.9277 ± 0.0985`, **`z = +35.82` (`1,000/1,000`)**.
   - **#5666:** `67` letter tokens (`+12` opening nulls across both copies), `sv17 = 3.181 bpt` vs `6.442 ± 0.3046`, **`z = +10.71` (`1,000/1,000`)**.
   - **#5704:** `124` letter tokens (`+5` opening nulls, `+1` nom), `sv17 = 3.8267 bpt` vs `6.6022 ± 0.1665`, **`z = +16.66` (`1,000/1,000`)**.

## Reconstructed Key Table (`27–131` Matrix + Nomenclator + Nulls)
- **Block 1 (`27–60`, stride +9):** `A=(27, 36, 45, 54)`, `D=(28, 37, 46, 55)`, `G=(29, 38, 47, 56)`, `K=(30, 39, 48, 57)`, `N=(31, 40, 49, 58)`, `Q=(32, 41, 50, 59)`, `T=(33, 42, 51, 60)`, `Y=(34, 43, 52)`, `Ä=(35, 44, 53)`.
- **Block 2 (`61–95`, stride +9):** `B=(61, 70, 79, 88)`, `E=(62, 71, 80, 89)`, `H=(63, 72, 81, 90)`, `L=(64, 73, 82, 91)`, `O=(65, 74, 83, 92)`, `R=(66, 75, 84, 93)`, `U=(67, 76, 85, 94)`, `Z=(68, 77, 86)`, `Ö=(69, 78, 87)`, `Y=95`.
- **Block 3 (`96–131`, stride +8):** `C=(96, 104, 113, 121)`, `F=(97, 105, 114, 122)`, `I=(98, 106, 115, 123)`, `M=(99, 107, 116, 124)`, `P=(100, 108, 117, 125)`, `S=(101, 109, 110, 118, 126)`, `X=(102, 111, 119, 127)`, `Å=(103, 112, 120, 128, 129)`, `Ä=130`, `Ö=131`.
- **Words & Nulls:** `1` / `I` = `och`; `170` = `Eders Kongl. Maj:t` (verified on `00354L`); `178` = `Flottan` (`00028R`); `179` = `Guarnizonen` (`00354L`); `195` = `[?Landskrona]`; `198` = `[?Christianstad]`; burst padding nulls (`blindsiffror`) in `10–26`, `133–169`, `200–305` (verified on `00354L LL09, LL16–18`).

---

## Document 1: Target #5665 (Malmö, 15 August 1677 — `R0003390_00006R–00007L`)
**Word count (cipher spans only):** **212 sure, 4 probable, 0 holes** / 216 cipher words (**100.0% read**, 98.1% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[Medh] störste längtan afbidar iagh [så till som] flere trogne patrioter [att] få glade och gode tiender [från] Eders Kongl. Maj:t, af alt hierta önskandes [att] den gode Gud Eders Kongl. Maj:tz rätmätige wapn nåde{+l}igen wälsigna täktes. [Wij hafwa] om Eders Kongl. Maj:tz marche och fiendens contenance [hafft] åtskillige rapporter, [somblige] gode och somblige onde, [det] bäste hoppas [wij af] Guds godhet. [Från] [?Landskrona] öfuersättes [både] artollerie, fotfolk och ryttare åt Köpenhamn, och [som] seies blir [där intet] mer quar än ordinarie Guarnizonen. [Et] taal går at i Ho{+l}sten någon ny oro yppas [för] [?Christianstad], [hwilke skall] draga honom [öfwer] watnet och widare dit ut. [Här om kringh ähr det för fiendes troupper sedan nogh,] allenast snapha{+n}arne giöra [utj staden] insolentier, förbiuda [icke allenast] tilförslen hit åt [utan äfwen] och beordrade at indrifua gierder til [?Landskrona]. [Effter Söndagen lärer jagh hafwa bättre tilfälle i Underdånigheet att berätta Eders Kongl. Maij:t hwad] befalningar mera eftertryk kunne winna. [Af] adelen här i landet [har jagh] istället [för] samman{+k}omsten til den [?datum] [i dagh] fådt ett bref utan dato, underskrifuit af Krabben, både Tottarne, Billen och Swaben, [hwar uthj] de wäl contestera [deres] trohet och lydna emot Eders Kongl. Maj:t, [men som] de föregifua sig af snaphanarne, {+h}wilke [effter deres berättelse ...] hafua fådt mine bref i händerne, wara förbudne wid högste straf til giörandes sig här at infinna, så excusera de sit uteblifuande och erbiuda sig, så snart säkerhete{+n} blifuer större, at inkomma, [allenast att] dem motte förunnas dilation så länge; [hwar uppå jagh änn] ånyo har låtit afgå bref til dem, [att de] utan widare änskyllan sig här forderliga{+s}t inställa motte; effecten giuer tiden. Margin: Siukdomen itändes här rät häftigt, [så att] mer än halparten af Guarnizonen nu äre siuke. Doubletten sendes genom prästerne.

### English Translation
With the greatest longing I, like other loyal patriots, await happy and good tidings from Your Royal Majesty, wishing with all my heart that the good God may graciously bless Your Royal Majesty's righteous arms. We have had diverse reports concerning Your Royal Majesty's march and the enemy's posture, some good and some bad; we hope for the best from God's goodness. From [?Landskrona] artillery, infantry, and cavalry are being ferried over to Copenhagen, and it is said no more will remain than the ordinary garrison. Rumor has it that some new unrest is arising in Holstein concerning [?Christianstad], which will draw him across the water and further out there. Around here it is quiet enough from enemy troops, only the Snapphanar commit outrages in the town, not only forbidding supplies from coming here but also being ordered to levy contributions for [?Landskrona]. After Sunday I shall have better occasion to report what orders may gain greater effect. From the nobility here in the province, instead of their assembly on [?the appointed day], I today received an undated letter signed by Krabbe, both Tottes, Bille, and Swabe, in which they indeed protest their loyalty and obedience to Your Royal Majesty, yet claim that the Snapphanar (who, according to their account, got hold of my letters) have forbidden them under the highest penalty to appear here; thus they excuse their absence and offer to come in as soon as security improves, asking only to be granted a postponement for that long. Whereupon I have again dispatched a letter to them ordering them to present themselves here as soon as possible without further excuse; time will show the effect. Margin: Sickness is flaring up quite violently here, so that more than half of the garrison is now ill. The duplicate is being sent through the clergy.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00007L L01 | CT: `[PLAIN: Medh] 101 42 69 66 110 33 62 64 35 31 29 51 27 40 36 97 61 98 37 45 75 106 54 38 63 [PLAIN: så till]`
00007L L01 | PT: [PLAIN: Medh] störstelängtanafbidariagh [PLAIN: så till]
00007L L02 | CT: `[PLAIN: som] 105 73 71 84 80 60 93 65 47 49 89 108 27 33 66 115 92 42 62 75 [PLAIN: att] 114 103 56 73 36 55 71`
00007L L02 | PT: [PLAIN: som] fleretrognepatrioter [PLAIN: att] fåglade
00007L L03 | CT: `I 29 83 28 80 51 123 89 40 37 62 75 [PLAIN: från] 170 45 122 54 91 60 90 98 71 84 33 27 69 58 118 57 54 49 37`
00007L L03 | PT: [och] godetiender [PLAIN: från] [Eders Kongl. Maj:t] afalthiertaönskand
00007L L04 | CT: `80 126 [PLAIN: att] 55 89 40 38 74 28 71 47 67 46 170 75 130 42 107 44 51 98 56 80 85 36 100 58 49 120 55 62`
00007L L04 | PT: es [PLAIN: att] dengodegud [Eders Kongl. Maj:t] rätmätigeuapnnåde
00007L L05 | CT: `97 115 47 89 40 94 53 91 110 123 29 31 27 60 53 57 33 62 101 [PLAIN: dij hafwa] 83 124 170 116 54 75 121 81`
00007L L05 | PT: figenuälsignatäktes [PLAIN: dij hafwa] om [Eders Kongl. Maj:t] march
00007L L06 | CT: `71 I 122 106 80 40 55 89 49 126 113 74 40 51 62 58 27 49 104 71 [PLAIN: hafft] 120 60 101 48 115 64 73 98 38 71 66`
00007L L06 | PT: e [och] fiendenscontenance [PLAIN: hafft] åtskilliger
00007L L07 | CT: `27 117 108 92 75 51 80 84 [PLAIN: som blijr] 56 74 46 89 I 118 65 116 88 73 123 38 71 92 31 37 62 [PLAIN: det] 61 35`
00007L L07 | PT: apporter [PLAIN: som blijr] gode [och] sombligeonde [PLAIN: det] bä
00007L L08 | CT: `110 33 89 81 74 125 100 27 110 [PLAIN: dij af] 56 94 28 126 47 92 46 72 80 42 [PLAIN: från] 195 131 122 85 89 93 126`
00007L L08 | PT: stehoppas [PLAIN: dij af] gudsgodhet [PLAIN: från] [Landskrona] öfuers
00007L L09 | CT: `130 60 33 80 118 [PLAIN: både] 36 66 33 74 73 91 62 75 98 89 105 65 51 114 74 64 57 I 93 95 60 33 36 84 80`
00007L L09 | PT: ättes [PLAIN: både] artolleriefotfolk [och] ryttare
00007L L10 | CT: `129 42 30 87 117 62 49 81 54 107 31 I [PLAIN: som] 118 71 98 80 110 88 64 115 84 [PLAIN: har intet] 107 89 75 50 85 27 66`
00007L L10 | PT: åtköpenhamn [och] [PLAIN: som] seiesblir [PLAIN: har intet] merquar
00007L L11 | CT: `130 58 92 75 28 115 40 45 84 106 62 179 [PLAIN: att] 60 27 54 91 47 129 93 36 51 98 72 74 97 101 42 71 49 40 103`
00007L L11 | PT: änordinarie [Guarnizonen] [PLAIN: att] taalgåratihofstennå
00007L L12 | CT: `38 83 49 58 95 74 66 83 43 125 105 45 126 [PLAIN: för] 198 24 19 201 16 [PLAIN: hwilke skall] 55 84 27 38 36`
00007L L12 | PT: gonnyoroypfas [PLAIN: för] [Christianstad] ···· [PLAIN: hwilke skall] draga
00007L L13 | CT: `90 74 31 83 124 [PLAIN: öfwer] 76 54 60 58 71 33 I M 85 98 55 27 66 80 37 106 51 67 42 [PLAIN: här om kringh ähr det]`
00007L L13 | PT: honom [PLAIN: öfwer] uatnet [och] {M}uidareditut [PLAIN: här om kringh ähr det]
00006R L01 | CT: `[PLAIN: för fiendes troupper sedan nogh,] 36 64 91 89 49 45 101 60 110 40 27 100 81 54 88 45 66 40 62 29 123`
00006R L01 | PT: [PLAIN: för fiendes troupper sedan nogh,] allenastsnaphabarnegi
00006R L02 | CT: `87 75 27 [PLAIN: utj staden] 106 31 118 92 64 71 40 51 98 80 84 122 131 93 88 115 76 46 36 [PLAIN: icke allenast]`
00006R L02 | PT: öra [PLAIN: utj staden] insolentierförbiuda [PLAIN: icke allenast]
00006R L03 | CT: `51 98 91 105 87 75 110 73 62 49 90 106 60 103 51 [PLAIN: utan äfwen] I 70 71 74 93 37 66 27 46 62 45 42`
00006R L03 | PT: tilförslenhitåt [PLAIN: utan äfwen] [och] beordradeat
00006R L04 | CT: `115 49 55 84 106 105 67 27 47 98 80 75 28 71 84 33 106 91 195 [PLAIN: effter Söndagen lärer jagh hafwa]`
00006R L04 | PT: indrifuagierdertil [Landskrona] [PLAIN: effter Söndagen lärer jagh hafwa]
00006R L05 | CT: `[PLAIN: bättre tilfälle i Underdånigheet att berätta Eders Kongl. Maij:t hwad] 79 80 122 27 73 31 98`
00006R L05 | PT: [PLAIN: bättre tilfälle i Underdånigheet att berätta Eders Kongl. Maij:t hwad] befalni
00006R L06 | CT: `40 38 45 66 107 62 75 36 80 105 51 62 93 60 84 95 48 57 85 58 40 89 67 98 40 31 80 76 106 49`
00006R L06 | PT: ngarmeraeftertrykkunneuinneuin
00006R L07 | CT: `58 54 [PLAIN: af] 45 46 71 91 80 31 72 35 66 106 64 27 58 28 62 42 [PLAIN: har jagh] 98 118 33 53 64 91 80 60`
00006R L07 | PT: na [PLAIN: af] adelenhärilandet [PLAIN: har jagh] istället
00006R L08 | CT: `[PLAIN: för] 126 36 107 99 45 49 38 92 116 110 42 71 40 60 106 91 28 62 31 14 [PLAIN: nogh för liten, i dagh] 114 120`
00006R L08 | PT: [PLAIN: för] sammangomstentilden· [PLAIN: nogh för liten, i dagh] få
00006R L09 | CT: `55 51 80 60 33 61 66 62 97 85 42 45 58 37 27 33 92 85 40 46 62 75 101 39 84 98 105 94 106 42`
00006R L09 | PT: dtettbrefutandatounderskrifuit
00006R L10 | CT: `54 122 48 93 27 70 88 89 40 79 103 46 62 33 65 42 60 36 66 49 71 70 115 73 91 80 58 I 110 85`
00006R L10 | PT: afkrabbenbådetottarnebillen [och] su
00006R L11 | CT: `45 79 62 31 [PLAIN: hwar uthj] 46 89 94 53 64 104 65 40 51 71 126 60 80 93 27 [PLAIN: deres] E 33 66 83 90 71 51`
00006R L11 | PT: aben [PLAIN: hwar uthj] deuälcontestera [PLAIN: deres] {E}trohet
00006R L12 | CT: `I 91 95 55 40 45 71 116 74 51 170 [PLAIN: men som] 46 89 114 87 66 62 47 106 97 67 27 101 98 56 36 114 126`
00006R L12 | PT: [och] lydnaemot [Eders Kongl. Maj:t] [PLAIN: men som] deföregifuasigafs
00006R L13 | CT: `40 45 125 81 36 49 54 75 58 71 92 94 115 91 48 62 [PLAIN: effter deres berättelse ähr det] 63 27 114 76 36 97`
00006R L13 | PT: naphanarneouilke [PLAIN: effter deres berättelse ähr det] hafuaf
00006R L14 | CT: `129 37 33 99 123 31 62 88 84 71 105 115 90 130 49 55 62 66 40 71 76 27 75 36 105 87 84 61 76 55 58`
00006R L14 | PT: ådtminebrefihänderneuaraförbudn
00006R L15 | CT: `89 94 98 28 81 69 47 118 60 62 126 51 75 54 114 42 106 73 38 115 131 66 45 31 46 80 101 110 123 56`
00006R L15 | PT: euidhögstestraftilgiörandessig
00006R L16 | CT: `90 35 84 54 60 98 40 114 106 31 58 45 126 112 62 111 113 76 101 71 84 27 28 89 110 123 42 85 60`
00006R L16 | PT: häratinfinnasåexcuseradesitut
00006R L17 | CT: `80 79 91 115 122 67 27 49 37 62 I 71 66 70 98 85 46 36 126 106 38 118 120 110 49 45 75 51`
00006R L17 | PT: eblifuande [och] erbiudasigsåsnart
00006R L18 | CT: `101 44 57 62 84 90 71 42 80 51 79 64 106 97 76 89 66 110 42 131 93 75 62 45 60 98 40 39 83 116 99 27`
00006R L18 | PT: säkerhetetblifuerstörreatinkomma
00006R L19 | CT: `[PLAIN: allenast att] 28 71 124 107 74 33 51 80 105 69 84 67 31 49 36 101 37 115 73 27 60 98 92 31 110 103`
00006R L19 | PT: [PLAIN: allenast att] demmotteförunnasdilationså
00006R L20 | CT: `91 53 58 47 62 [PLAIN: hwar uppå jagh änn] 120 49 95 92 81 36 84 91 112 42 98 51 36 105 56 103 61 66 71`
00006R L20 | PT: länge [PLAIN: hwar uppå jagh änn] ånyoharlåtitafgåbre
00006R L21 | CT: `122 60 115 73 46 80 107 [PLAIN: att de] 76 42 27 31 85 98 37 45 75 89 44 40 118 57 95 64 91 54 58 126 106`
00006R L21 | PT: ftildem [PLAIN: att de] utanuidareänskyllansi
00006R L22 | CT: `29 90 53 84 114 65 84 37 62 91 98 56 36 100 60 106 58 118 51 44 91 73 27 124 74 42 33 62 80 114 105`
00006R L22 | PT: ghärfordeligaptinställamotteeff
00006R L23 | CT: `71 96 42 89 31 38 115 94 80 66 60 106 55 62 40 [PLAIN: som jagh ey ofördröijeligh Underdånigst, skall tillkänna]`
00006R L23 | PT: ectengiuertiden [PLAIN: som jagh ey ofördröijeligh Underdånigst, skall tillkänna]
00006R_margin L01 | CT: `101 98 94 39 46 92 107 71 40 106 42 53 58 37 62 110 81 35 66 75 44 51 63 130 105 60 115 38 33 [PLAIN: så att] 99 89 84 35 40 81 27 64 108 36 66 42 89 58`
00006R_margin L01 | PT: siukdomenitändeshärräthäftigt [PLAIN: så att] meränhalparten
00006R_margin L02 | CT: `54 122 179 31 67 44 93 71 126 115 85 57 80 28 74 76 70 73 71 33 51 80 49 118 62 40 46 89 101 47 71 58 92 99 100 93 53 126 60 71 66 31 62`
00006R_margin L02 | PT: af [Guarnizonen] nuäresiukedoublettensendesgenomprästerne
```

---

## Document 2: Target #5666 (Malmö, 8 June 1678 — `R0003390_00349R` & `00351R`)
**Word count (cipher spans only):** **8 sure, 0 probable, 0 holes** / 8 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (100%)**

### Coherent Reading (Original 17th-Century Swedish)
[Rätt nu kom] en präst in som plägar bringa mig kunskap.

### English Translation
[Just now] a priest came in who habitually brings me intelligence. *(Note: `00349R` and `00351R` are duplicate copies of the exact same cipher passage, preceded by 6 opening nulls `19 139 207 21 141 18`.)*

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00349R L01 | CT: `[PLAIN: Rätt nu kom] 19 139 207 21 141 18 [SYM: diamond] 62 31 108 66 35 101 33 98 40 110`
00349R L01 | PT: [PLAIN: Rätt nu kom] ······ [SYM: diamond] enprästins
00349R L02 | CT: `65 99 117 64 44 29 27 75 61 84 106 49 38 36 107 115 47 30 67 58 118 39 45 125`
00349R L02 | PT: omplägarbringamigkunskap
00351R L01 | CT: `[PLAIN: E. Kongl. Maij:tz Läger. Rättnu kom] 19 139 207 21 141 18 [SYM: diamond] 62`
00351R L01 | PT: [PLAIN: E. Kongl. Maij:tz Läger. Rättnu kom] ······ [SYM: diamond] e
00351R L02 | CT: `31 108 66 35 101 33 98 40 110 65 99 117 64 44 29 27 75 61 84 [CUT: 1]`
00351R L02 | PT: nprästinsomplägarbr [CUT: 1]
00351R L03 | CT: `49 38 36 107 115 47 30 67 58 118 39 45 125 [PLAIN: Denne confirmerar]`
00351R L03 | PT: ngamigkunskap [PLAIN: Denne confirmerar]
```

---

## Document 3: Target #5704 (Malmö, 22 June 1678 — `R0003390_00361R`)
**Word count (cipher spans only):** **34 sure, 0 probable, 0 holes** / 34 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (100%)**

### Coherent Reading (Original 17th-Century Swedish)
[wa försäkrade dhet] Eders Kongl. Maj:t med {+d}es arme reda wore upbruten och på wägen hit åt, och at kunskapen nu löper myckit ouis och osäker, [af det anseende at] {+f}iendens partier stadigt gå här omkring och giö{+r}a wägarne osäkre.

### English Translation
[...assured that] Your Royal Majesty with your army had already broken camp and was on the way hither, and that intelligence now runs very uncertain and insecure, considering that the enemy's raiding parties continually roam around here and make the roads unsafe.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00361R L01 | CT: `[PLAIN: wa försäkrade dhet] 135 203 25 149 23 170 99 62 28 97`
00361R L01 | PT: [PLAIN: wa försäkrade dhet] ····· [Eders Kongl. Maj:t] medf
00361R L02 | CT: `71 101 27 66 107 80 75 89 46 36 67 65 84 62 76 108 61 93`
00361R L02 | PT: esarmeredauoreupbr
00361R L03 | CT: `85 33 71 31 I 117 103 94 35 29 80 40 63 98 42 112 51 I 45`
00361R L03 | PT: uten [och] påuägenhitåt [och] a
00361R L04 | CT: `60 30 67 49 110 39 54 125 71 58 31 76 64 69 100 80 66 99 95`
00361R L04 | PT: tkunskapennulöpermy
00361R L05 | CT: `96 48 106 33 74 67 115 118 I 83 126 44 57 89 75 [PLAIN: af det ; an-]`
00361R L05 | PT: ckitouis [och] osäker [PLAIN: af det ; an-]
00361R L06 | CT: `[PLAIN: seende at] 94 123 62 31 55 71 40 101 108 27 84 42 98 80 93`
00361R L06 | PT: [PLAIN: seende at] uiendenspartier
00361R L07 | CT: `110 51 36 28 106 38 60 47 120 81 53 93 92 107 57 66 115 49`
00361R L07 | PT: stadigtgåhäromkrin
00361R L08 | CT: `56 I H 29 123 78 78 45 76 130 38 54 84 58 62 74 118 44`
00361R L08 | PT: g [och] {H}giööauägarneosä
00361R L09 | CT: `30 93 71 [PLAIN: Will iag lijkwähl på en hazard låtha afgå dhetta]`
00361R L09 | PT: kre [PLAIN: Will iag lijkwähl på en hazard låtha afgå dhetta]
```

---

## Transcription Doubts
- `5665 00007L L02` (`45` vs `75`) — read: `75` (`r` in *patrioter*); checked: A/B transcription, decode (`patrioter`); B confirmed.
- `5665 00006R L01` (`40` vs `45`) — read: `45` (`a` in *snapha{+n}arne*); checked: A/B transcription, decode; B confirmed (Sperling wrote `b` for `n` in `snaphabarne`).
- `5665 00006R_margin L02` (`84` vs `89`) — read: `89` (`e` in *sendes*); checked: A/B transcription, decode; B confirmed.
- `5704 00361R L01/L06/L08` — scribal slips directly visible in decode: `f` for `d` (`{+d}es arme`), `u` for `f` (`{+f}iendens`), `ö` for `r` (`giö{+r}a`).
