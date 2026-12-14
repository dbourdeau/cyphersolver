# Låst plan: Stanislaus 1715 (Zweibrücken) v2 – parallelljustering mot memorialet (645–649)

**Låst:** 2026-12-04, innan bilderna `40008936_00645.jpg`–`40008936_00649.jpg` öppnats eller lästs. Avvikelser loggas längst ner.

**Bakgrund:**
- Plan v1 (`planer/2026-12-04-stanislaus-1715-blind.md`) visade att en ren 1-bokstavshomofon lösare (`fr17`) misslyckas på Zweibrücken-brevet 24 maj 1715 (`seed 1 = 4,281 bpt`, oläsbar bokstavsström). Talfördelningen (2 617 taltokens, 198 unika tal i `1–599`, varav 30 tal i 500-serien utgör 40 %) visar att koden är en **fransk stavelse- och ordnomenklator**.
- I samma volym (`SE/RA/2115/III/8/326`, IIIF `40008936`) ligger direkt efter chifferbrevet (`638–644`) fem sidor (`645–649`) med ett franskt klartextmemorial från Zweibrücken (”à Deux Ponts”) med numrerade punkter. Chifferbrevet `638–644` bär också numrerade stycken (`1.?`, `2.`, `5.`/`3.`, `4.`, `9.`, `6.`, `7.`, `8.`) samt två dateringar `à Deuxponts le 24 de Mai 1715. Stanislas Rey` (på `641` och `644`), vilket tyder på antingen omkastade ark eller två närbesläktade skrivelser.
- Bilder `40008936_00645.jpg`–`40008936_00649.jpg` finns lokalt i `data/cache/sverige/ra_volymer/bilder/40008936/`.

**Förkontroll:** Varken DECODE eller Cyphersolver har volymen som chiffermål (kontrollerat 2026-12-01 och 2026-12-04). Dallé & Zimmermann (2022) gäller ett senare brev från 1724.

## Steg

1. **Oberoende tvåläsaravskrift av klartextmemorialet (`645–649`).**
   - Två oberoende läsare (Läsare A och Läsare B) beskär och skriver av `40008936_00645.jpg`–`40008936_00649.jpg` ordagrant (rad för rad, med sid- och punktmarkeringar) till `rapporter/stanislaus_1715/memorial_A.md` respektive `rapporter/stanislaus_1715/memorial_B.md`.
   - Ingen av läsarna får läsa den andra läsarens fil eller chiffertalen i `638–644`.
   - Avskrifterna jämförs och sammanjämkas till `rapporter/stanislaus_1715/memorial_enigt.tsv` (en rad per numrerad punkt/stycke, med osäkra ord märkta). Samtidigt verifieras arkordningen i `638–644` (särskilt `641` kontra `642–644` och `639 H7` `5.`/`3.`) enbart ur klartextmarkörer och styckenumerering.

2. **Låst uppdelning och nyckelutvinning (IBM Model 1 + monoton EM).**
   - **Avskilt hållprov (aldrig i träning):** De **två sista** matchade numrerade punkterna (förväntat §8–§9; minst 20 % av de matchade chiffertokensen) hålls helt utanför både IBM Model 1 och EM. Om `645–649` är kortare/annorlunda uppdelat än 9 punkter avskiljs de sista >= 20 % av de matchade punkterna (minst 2 punkter) innan lösaren körs, och den exakta uppdelningen loggas som precisering i denna plan innan lösaren startas.
   - **Träningsmängd:** Övriga matchade numrerade punkter (förväntat §1–§7).
   - **Modell:** Tvåvägs IBM Model 1 (ord/stavelse-ankare för tal `< 500`, bokstavs-/stavelseankare för `500–599`) följt av monoton Viterbi-EM (samma princip som `skript/stenbock_sidjustering_v3.py`, anpassad till franska: `500–599` begränsas till 1–4 tecken, `1–499` tillåts mappa till 1–20 tecken, `LOG_TOM = log(1e-6) < LOG_OSETT`).

3. **Förregistrerad blind grind (Grind A) på hållprovet.**
   - Den frysta träningsnyckeln (tränad enbart på träningspunkterna) används för att avkoda de avskilda hållprovspunkterna (förväntat §8–§9).
   - Mått: normaliserad teckenlikhet (`SequenceMatcher.ratio()`, gemena franska bokstäver a–z utan diakriter/skiljetecken) mellan avkodat chiffer och enigt memorial på hållprovet, jämfört mot **20 frekvensmatchade nollpermutationer** av nyckeln (`default_rng(20261204)`).
   - **Grind A KLARAD om:**
     - teckenlikhet på hållprovet **>= 0,60**, OCH
     - strikt över max av samtliga 20 frekvensmatchade nollnycklar (`z >= 5`).

4. **Full avkodning, arkordning och kodnamn (bara om Grind A klaras).**
   - Avkodning av samtliga sidor i `638–644` (inklusive eventuella avsnitt som saknar motsvarighet i memorialet `645–649`, t.ex. om `641` eller `644` innehåller egen text).
   - Fullständig nyckeltabell (`rapporter/stanislaus_1715/nyckel.tsv`), identifiering av kodnamnen (*Alcibiades*, *Tibère*, *Julien*, *Mauger*, *Cochante*, *Vocheron*) direkt ur texten, samt slutrapport i `rapporter/stanislaus_1715/RESULTAT.md`.

Om Grind A inte klaras (t.ex. om `645–649` inte är en direkt parallelltext till `638–644` utan bara en fri sammanfattning): negativt utfall loggas ärligt här, utan efterhandsjustering av grinden.

## Utfall

**KLARAD — Grind A passerad med stor marginal (2026-12-04).** Full slutrapport i `rapporter/stanislaus_1715/RESULTAT.md`, nyckel i `rapporter/stanislaus_1715/nyckel.tsv`, resultatdata i `rapporter/stanislaus_1715/memorial_resultat.json`.

- **Steg 1:** Oberoende avskrift A och B av `40008936_00645`–`649` gav >99,5 % teckenöverensstämmelse över samtliga nio numrerade punkter (`1mo`–`9no`).
- **Steg 2–3 (Grind A, enbart tränad på §1–§7, 1 395 tokens):**
  - Blint hållprov **`§8`** (`643 V + 640 H + 641 V`, 336 tokens): **`0,8820`**
  - Blint hållprov **`§9`** (`641 V + 641 H`, 325 tokens): **`0,8817`**
  - Blint hållprov **`§8 + §9` totalt** (661 tokens = 32,2 % av memorialet): **`0,8819`** (95,5 % täckning)
  - 20 frekvensmatchade nollnycklar (`default_rng(20261204)`): medel `0,1887`, std `0,0430`, max `0,2818`, **`z = +16,11`** → **PASS** (`>= 0,60`, `> max(noll)`, `z >= 5`).
- **Steg 4:** Omtränad full nyckel (`§1–§9`: 193 symboler) avslöjade en systematisk fransk +10-stavelsetabell (`la/le/li/lo/lu`, `ra/re/ri/ro/ru`, `sa/se/si/so/su`, osv.) + alfabet i `504–592`, identifierade samtliga 8 kodnamn automatiskt (*Alcibiades, Belgiques, Cochante, Julien, Mauger, Portube, Tibère, Vocheron*) och avkodade det helt separata, otolkade tresidiga följebrevet **`643 H + 644 V + 644 H`** (575 chiffertal, 97,4 % täckning, *”c’est un aveugle qui juge des couleurs par la seule imagination”*).

## Avvikelser

1. **Verifierad fysisk arkordning (`640–644`):** Visuell granskning av bilderna `640`, `641`, `642`, `643` visade att det inre lägget bundits fel och att `643 H + 644` är ett separat dokument på annat papper:
   - `640 H` är mitten av **§8** (framsidan av samma fysiska blad som `641 V`), inte §5.
   - Första halvan av §5 sitter på den överhoppade/oskärmade framsidan av `642 V` (synlig som bläckgenomslag); `642 V1–V14` är andra halvan av §5 (`§5b`).
   - `643 H + 644 V + 644 H` (575 CH) är ett separat personligt följebrev som inte finns i memorialet `645–649`.
   - Uppdelningen mellan träning (`§1–§7`) och avskilt hållprov (`§8–§9`, 32,2 % > 20 %) följde planen exakt.
2. **Buggrättning `autojunk=False` i `difflib.SequenceMatcher`:** Pythons `SequenceMatcher` har `autojunk=True` som standard, vilket för strängar >200 tecken felaktigt flaggar alla vanliga bokstäver (>1 % frekvens) som ”skräp” (första körningen gav `0,303` trots 88 % exakt träff). Samma `autojunk=False` användes för både vår nyckel och samtliga 20 nollnycklar; grinden (`>= 0,60`, `> max(noll)`, `z >= 5`) ändrades inte.
