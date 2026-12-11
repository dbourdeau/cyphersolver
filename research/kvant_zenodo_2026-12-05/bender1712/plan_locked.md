# Låst plan: Kungens kod i Bender 1712 (Karl XII → Magnus Stenbock)

**Låst:** 2026-12-01, innan någon avskrift eller nyckel finns. Avvikelser loggas längst ner.
**Viktor 2026-12-01:** "ja" till planen *Kungens kod i Bender 1712*.

## Material

Riksarkivet, Ericsbergsarkivet, Autografsamlingen, SE/RA/720266/01/Vol. 282-302/292, *Karl XII:s brev till Magnus
Stenbock 1705–1713, till Hummerhielm m.fl.*, 398 bilder, IIIF A0040373. Bilderna är märkta Public Domain Mark i RA:s
IIIF. Våra avskrifter får därför committas, men bilderna läggs inte i git.

Svep v1 och granskningen (`rapporter/karolinsk_forteckning.md`) fann:
- tolkade brev: stavelser och ord skrivna ovanför varje siffergrupp;
- otolkade brev där klartext varvas med chifferstycken;
- minst en dubblett (P.S. på bild 228 är otolkad, och samma talföljd står tolkad på bild 250).

Koden består av 2-siffriga stavelser, 3–4-siffriga ord och tecknet GG.

## Frågan

Kan kungens kod byggas upp ur de tolkade breven så väl att den läser de otolkade? Har de otolkade styckena redan en
tolkning någon annanstans, på en annan bild eller i tryck?

## Steg (i ordning, varje steg loggas)

1. **Inventering av hela volymen.**
   - Alla 398 bilder har redan lästs i svep v1. Sidor med minst en sifferrad (S1 ≥ 1, eller minst 15 sifferord) samt
     grannsidorna läggs på kontaktark och klassas av huvudgranskaren (C, CT, N, R, A).
   - Resultatet blir en lista över breven: datum, ort, kontrasignatur, bilder och tolkat eller otolkat.
2. **Förkontroll.**
   - Cyphersolvers repo (lokal klon) och DECODE-indexet söks på referens, bildid, "Stenbock" och "Feif".
   - Tryckta utgåvor söks på webben (Carlson, *Konung Karl XII:s egenhändiga bref*; Historiska handlingar;
     *Handlingar rörande Skandinaviens historia*) och resultatet noteras.
   - Om ett otolkat stycke visar sig tryckt i klartext blir det **valideringsmaterial**, inte ett mål.
3. **Avskrift** (protokoll v2: två oberoende läsare, Anthropics språkmodell Claude, och en domare vid oenighet).
   - **Tolkade sidor:** varje siffergrupp parad med ordet eller stavelsen ovanför. Grupper utan läsbar tolkning
     markeras `?`.
   - **Otolkade stycken:** bara siffergrupperna.
   - Grind: överensstämmelse ≥ 95 % mellan läsarna. Klarar en sida det inte, läses den om eller utesluts med noten.
4. **Dubblettsökning.** Varje otolkat stycke jämförs mot alla tolkade stycken: längsta gemensamma följd av grupper.
   Ett stycke räknas som redan tolkat om minst 80 % av dess grupper ingår i gemensamma följder på minst 6 grupper.
5. **Nyckeln och kontrollen på ett avskilt brev** (det som avgör om nyckeln duger).
   - Det tolkade brev som har flest grupper hålls utanför (valideringsbrevet).
   - Nyckeln K byggs bara ur de övriga tolkade breven, med varje värdes vanligaste tolkning.
   - Konflikter (ett värde som får olika tolkningar) redovisas.
   - K tillämpas på valideringsbrevets tal.
   - **Mått:** täckning (andel grupper vars värde finns i K) och träffsäkerhet (andel täckta grupper där K ger samma
     tolkning som den samtida, varvid stavning normaliseras: å/a, w/v, versaler).
   - **Grind:** träffsäkerhet ≥ 90 %. Klarar K inte grinden stoppar planen här, och utfallet redovisas som negativt.
6. **Läsningen av de otolkade styckena** (bara om grind 5 klaras).
   - Den slutliga nyckeln K* byggs av alla tolkade brev och tillämpas på de otolkade styckena som inte räknades som
     tolkade i steg 4.
   - Okända värden skrivs `[nnn]`.
   - **Mått per stycke:** täckning, samt slumpprovet. Den svenska 1700-talsmodellen (sv18, eller sv17 om sv18 saknas)
     ger bitar per tecken för läsningen, mot 1 000 nollvarianter där K*:s värden permuteras inom samma längdklass
     (2-, 3- respektive 4-siffriga).
   - **Utlåtande:**
     - *läst*: täckning ≥ 80 %, z ≥ 4 och läsningen under mittpunkten mellan nollmedianen och medianen för
       riktig sv18-text av samma längd;
     - *delvis läst*: täckning 50–80 % och z ≥ 4;
     - annars *inte läst*.
7. **Funck-breven som sidokontroll** (Turcica 2119.1/I/6/13, R0003490). Vi mäter hur stor andel av talvärdena i
   Funck-styckena som finns i K*. Är andelen över 60 % provas K* där, med samma mått. Annars noteras att koden
   troligen är en annan. Ingen lösning av Funck-koden ingår i den här planen.

## Regler

- Inga ledtrådar ur en språkmodells egna gissningar. Klartext får bara komma ur de samtida tolkningarna på sidorna
  och ur tryckta utgåvor. Läsarna skriver av och tolkar inte.
- Läsningen av de otolkade styckena granskas av en människa (Viktor eller en sakkunnig) innan den publiceras.
- En tung körning åt gången.

## Utfall som räknas

- **Positivt:** grind 5 klaras och minst ett otolkat stycke blir *läst* eller *delvis läst*.
- **Negativt:** grind 5 klaras inte, eller inget otolkat stycke når *delvis läst*. Det redovisas med siffror.
- **Neutralt:** alla otolkade stycken visar sig vara dubbletter eller tryckta. Då redovisas materialet som en
  matchad korpus av chiffer och klartext ur kungens fältkansli, för bokens kapitel och för mätningen av vad som var hemligt.

## Logg

- **Steg 1, inventering (2026-12-01):**
  - 57 sidor granskades: 36 kandidater ur svepet plus deras grannsidor.
  - Tolkade (CT): bild 224–228, 234–236, 249 och 250.
  - Otolkade (C): 216–223, efterskriften på 228, 230–232, 237–239, 241–244 och 246–248.
  - Volymen har flera exemplar av samma brev: 236 är det tolkade exemplaret av 232 (Bender 7 mars 1712), 250 tolkar
    efterskriften på 228, och 246 upprepar efterskriften på 241.
  - Bild 166 är en förteckning över brevdatum 1706–1712.
  - Daterade brev: Bender 23 febr, 7 mars och 18 juni 1712, Demitoka 19 aug 1714. Kontrasignaturer: C. Feif och
    H. von Müllern.
  - Data: `data/cache/sverige/bender/inventering.json`.
- **Steg 2, förkontroll (2026-12-01):**
  - Cyphersolver har volymen bara som upplöst enhet (`sweep_2026-11-11/13 …/units.json`). Den finns inte i deras
    katalog, spår eller mål.
  - DECODE-indexet har bara R4101 (Stenbock 1713, ett annat brev).
  - Webbsökning efter tryckt utgåva av chifferbreven gav ingen träff. Carlsons *Konung Karl XII:s egenhändiga bref*
    gäller egenhändiga brev, och vi har inte kontrollerat om den innehåller dessa. Frågan är öppen och tas upp igen
    innan något publiceras.

- **Steg 3, avskrift (läsare B2, otolkade sidor, 2026-12-01):**
  - 21 sidor är skrivna. Tre sidor är ändå tolkade:
    - 223 har en tolkning över 76 av 77 grupper (t.ex. 550 = för, 1025 = utan, 939 = som, 997 = till);
    - 247 och 248 har en löpande klartextrad över varje sifferrad, inte uppdelad grupp för grupp.
  - Dubbletter: 216 = 223, 237 ≈ 242, 238/239 ≈ 243/244 och 241 ≈ 246, med några siffror som skiljer sig.
  - **Bild 247 har en blyertsanteckning "Otryckt"** i marginalen, vilket talar emot att brevet är utgivet. Det
    noteras till förkontrollen och utesluter inte att andra brev är tryckta.
  - Läsare A2 är också klar. **Överensstämmelse A2/B2 över de 21 sidorna: 3 525 av 3 624 grupper = 97,3 %**
    (`skript/bender/jamfor.py`). Grinden 95 % är klarad.
  - Tre sidor ligger under 95 %: 222 (93,7 %), 230 (86,6 %) och 243 (94,9 %). Skillnaden sitter i avskurna remsor av
    uppslag, där A tog med delvis synliga grupper och B inte gjorde det. Remsorna finns hela på grannbilderna
    (221, 231, 244) och räknas inte som egna stycken.
  - Tolkningarna på 223: 59 av 74 lika (79,7 %). De är svårlästa och avgörs mot bilden.
  - **Tolkade sidor (A/B):** de tal båda läste stämmer till 96–100 % per sida (224: 208/208, 225: 231/237,
    226: 98,9 %, 227: 99,6 %, 228: 95,7 %, 234: 37/37, 235: 132/137, 236: 99,0 %, 249: 96,8 %, 250: 98,1 %).
    Totalsiffran 85,3 % är lägre bara för att B skrev av de avskurna dubbelremsorna på 224/225/234/235 och A
    inte gjorde det. Grinden på 95 % gäller talen och är klarad.
  - **Tolkningarna ovanför talen stämmer till 1 085 av 1 472 = 73,7 %.** De är små kursiva ord vid gränsen för
    upplösningen. Konsekvens för steg 5, bestämd innan nyckeln byggs: varje värdes tolkning tas som majoriteten över
    alla förekomster hos båda läsarna (normaliserat: små bokstäver, ?/# bort), och värden utan majoritet räknas som
    okända.
  - **Läsare A korrigerade P.S. på 228 mot den tolkade dubbletten på 250** (179→174 m.fl.). Det gick utöver
    protokollet, eftersom läsaren skulle läsa varje sida för sig. Korrigeringarna behålls men markeras, och
    dubblettsökningen i steg 4 görs på B:s oberoende läsning.

- **Förkontroll, tillägg (litteraturgenomgången S0, 2026-12-01):**
  - Cyphersolver har byggt upp Karl XII:s fältkod från Bender (K1710, ur breven till rådet 26 april 1710, kopiorna
    i Stade): bokstäver 31–98, stavelser 99–182, tal 183–211, ändelser 212–304, ord och namn 310–1102.
  - Stenbock-breven passar den indelningen (47 = n, 100 = be, 175 = ti, 357 = armée, 997 = till). **Troligen samma
    kod.** Vår nyckel ur de tolkade breven blir därför en oberoende kontroll av K1710.
  - **Nytt steg 5b (före steg 6):** jämför vår nyckel med K1710 värde för värde. Stämmer de, läses de otolkade
    styckena med K1710, och Cyphersolver anges med namn.
  - Carlson 1893 har inte breven till Stenbock 1712 eller till Funck 18 juni 1712. Kansliets klara utkast
    ("Utrikes koncept") kan finnas i Riksarkivet och kontrolleras innan något kallas oläst.

- **Steg 7, Funck (2026-12-01):** båda läsarna har skrivit av 9 sidor ur Turcica 2119.1/I/6/13 (980 grupper). Talen
  läses lika till 98,0 %. Tolkningarna läses lika bara till 39,9 %, eftersom hela ord står över flera grupper.
  **Kodfamiljer (S1, låst regel): Funck-breven (svenska ark) har annan kod än Stenbock-breven.** Samstämmigheten är
  3–4 % av 28–34 gemensamma tal, på nivå med slumpen (99:e percentilen 4 %). Exempel: *Eder* = 447 hos Funck och 499
  hos Stenbock. Kontroll: det latinska memorialet till sultanen 1 aug 1712 har också en egen kod (0–8 %). Kungens
  fältkansli i Bender använde alltså minst två koder samtidigt. Stenbock-koden jämförs med K1710 i steg 5b.

- **Steg 4, dubbletter (2026-12-01, `skript/bender/nyckel.py`, `rapporter/bender/steg4_5.json`):**
  - Redan tolkade på sin tid, med minst 80 % av grupperna i gemensamma följder om minst 6 grupper: 216–221 (88–99 %),
    efterskriften på 228 (95 %), 231 (90 %) och 232 (98 %).
  - **Verkligt otolkade:** 237/242, 238–239/243–244, 241/246 (efterskrift, Bender 18 juni 1712), 230 och delar av 222.
- **Steg 5, nyckeln mot det avskilda brevet {224,225}:** nyckeln har 226 värden. Mot 317 grupper där A och B läst samma
  tolkning är täckningen 93,4 % och träffsäkerheten 94,3 %. **Grinden 90 % är klarad.**
- **Steg 5b, jämförelse med K1710 (Cyphersolver):** 111 av 173 gemensamma värden är lika (64 %), och 122 (70,5 %) med
  prickar och ringar på å, ä, ö borttagna. Bokstäver och stavelser (de låga talen) stämmer i stort. Orden (de höga
  talen) skiljer sig ofta, till exempel 500 skall/eders, 689 mest/macht och 612 sven/huru. Det kan vara en reviderad
  ordlista 1710–1712, eller våra placeringsfel på sidorna med löpande tolkning. **Obestämt.** Steg 6 använder därför
  vår egen nyckel, som klarade grinden.
- **Steg 6, läsning (`skript/bender/las.py`, `rapporter/bender/steg6.json`):** sv18-modellen, 1 000 nollnycklar
  blandade inom samma längdklass, och mittpunktsregeln.

  | Stycke | Grupper | Täckning | bpt | Nollmedian | Mittpunkt | z | Utlåtande |
  |---|---|---|---|---|---|---|---|
  | 238–239 | 470 | 91 % | 3,56 | 4,51 | 3,67 | 5,0 | läst |
  | 243–244 (kopia) | 483 | 91 % | 3,65 | 4,56 | 3,70 | 4,8 | läst |
  | 241, efterskrift Bender 18/6 1712 | 82 | 82 % | 3,21 | 4,61 | 3,72 | 4,6 | läst |
  | 246 (kopia) | 83 | 82 % | 3,21 | 4,63 | 3,73 | 4,7 | läst |
  | 237 / 242 | 66 / 68 | 95 % | 3,8 | 4,6 | 3,7 | 2,5 | inte läst (för kort) |
  | 222 | 134 | 93 % | 3,73 | 4,55 | 3,69 | 3,5 | inte läst |
  | 230 | 58 | 90 % | 4,05 | 4,51 | 3,68 | 1,6 | inte läst |

  - **Positivt utfall enligt planen.** Kopiorna läses oberoende av varandra och får samma utlåtande.
  - Innehållet i korthet: trupptransporter till Pommern (efterskriften); befallning om omsorg för transporten,
    furage, regementena, och Seland nämns (238–239). Utskrifterna står i JSON-filen.
- **Innan något publiceras:**
  - (a) granskning av läsningen av en människa;
  - (b) kontroll mot kansliets klara koncept i Riksarkivet ("Utrikes koncept"), där klartexten kan finnas;
  - (c) uppgiften att Cyphersolvers K1710 ligger nära koden, med deras namn angivet.

- **Konceptkontrollen förbereds (2026-12-01):** kansliets register och koncept finns digitaliserade:
  - Riksregistraturet, SE/RA/1112.1 (1712 = volym 656–662, cirka 7 000 sidor);
  - Kanslitjänstemäns koncept, SE/RA/1441;
  - Utrikesexpeditionens utgående diarier från 1709, SE/RA/11201.
  Registraturen 1711–1712 laddas ner riktat (`skript/hamta_riktat.py`). Sedan söks breven till Stenbock 23 februari,
  7 mars och 18 juni 1712 och brevet på 238–239. Finns de i klartext blir våra läsningar en kontroll, inte nya läsningar.

- **Konceptkontrollen startad (2026-12-01 kväll):** Riksregistraturet vol. 656–661 är nedladdat helt och 662 till
  hälften. En sökare letar upp registrerade brev till Stenbock 1712 och skriver av dem **blint**, utan tillgång till
  våra läsningar, planen eller avskrifterna. Först avgörs om registret alls har brev utfärdade i Bender. Jämförelsen
  med våra läsningar görs efteråt och loggas här.

- **Konceptkontrollen klar (2026-12-01 natt), `rapporter/bender/konceptkontroll.md`:**
  - Riksregistraturet vol. 657 (A0039152) är kungens fältkansli i Bender 1712. De övriga volymerna är rådets
    registratur i Stockholm.
  - Breven till Stenbock 23 februari (bild 127–130), 7 mars (166–167) och 18 juni (341–342) står där i klartext. Inga
    andra brev till Stenbock januari–augusti.
  - **Både 238–239 och efterskriften 241 är brevet av den 18 juni 1712, och registret bekräftar läsningarna** genom
    hela texten. Ett exempel som jag själv läst i bilden: "derefter rättat Wår afresa härifrån" mot vår "efter rättat
    vår afresa här".
  - Två värden i nyckeln är fel: *furage* står där registret har *hwar*, och *seland* där det har *hwad*.
  - Utfall enligt planen: läsningarna är en **kontroll, inte nya läsningar**. Kontrollen är blind och stark. Mål
    `stenbock-bender-1712` går till steg 10.

## Avvikelser

- **2026-12-01, före beräkningen i steg 4–5 (förtydligande, inga resultat sedda):**
  - **Steg 5, referens:** träffsäkerheten mäts mot den samtida tolkningen bara där läsare A och B läst samma tolkning
    (normaliserad). Tolkningarna läses annars lika till bara 74 %, och då skulle läsfel räknas som nyckelfel.
    Grinden 90 % ligger fast.
  - **Brev:** sidgrupperna räknas som brev: {224,225}, {226,227}, {228 brödtext}, {234,235,236}, {223}, {247,248},
    {249}, {250}.
  - **Avskilt valideringsbrev:** det med flest grupper, {224,225}.
  - **Steg 4:** görs med läsare B:s oberoende läsning av 228 (A hade rättat mot 250). Grupper på avskurna
    dubbelremsor räknas inte två gånger.
