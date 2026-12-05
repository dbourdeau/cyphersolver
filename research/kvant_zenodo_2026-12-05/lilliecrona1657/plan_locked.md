# Låst plan: Lilliecrona 1657 (Czehryn) – helt blind homofon nyckel och de låga talen (< 30)

**Låst:** 2026-12-04, innan någon lösare har körts på Lilliecrona 1657. Avvikelser loggas längst ner.

**Bakgrund:** `mal/lilliecrona-1657.md`: 20 sidor brev från Gustaf Lilliecrona i Czehryn (juni–juli 1657, Diplomatica Cosacica `SE/RA/2113/2113.2/1a`, IIIF `40006078`) har godkänd, domaravgjord avskrift `D` (`data/cache/sverige/kosack/avskrift/D/`). Typbestämning: **5 711 taltokens** (5 708 inom `1–109`, bara 3 enstaka avvikande tal `> 120`), **97 unika symboler**, `IC = 0,0322`, `H = 5,500 bitar`, topp 30 = 80,2 %, topp 60 = 97,2 %. Språk: 1600-talssvenska (`sv17`, 5-gram). Öppen fråga: vad är de låga talen (`< 30`) som ofta står i egna följder utan tolkning?

**Förkontroll:** DECODE saknar volymen; Cyphersolver har bara katalogpost (ingen nyckel eller lösning). Samtida kanslitolkning finns ovanför delar av talen, men själva chiffernyckeln är okänd och utnyttjas **inte** av lösaren.

## Steg

1. **Helt blind homofon kryptoanalys (`sv17`, utan att läsa D:s tolkningskolumn).**
   - Indata: samtliga chiffertal `≤ 120` ur de 20 sidorna i `D` (5 708 tokens, 97 unika tal) i läsordning.
   - Lösare: `chiffer.solvers.substitution` (`homofon`, språkmodell `sv17`, 5-gram, λ = 2,0, 20 omstarter, seed 1 och 2), **helt utan låsta symboler** och **helt utan D:s tolkningskolumn**.
   - Domare: `chiffer.domare` (regelversion 3, 50 omblandade nollkörningar).
   - **Grind A: domslut `"stark"`.**

2. **Oberoende kontroll mot kanslistens tolkningar i D.**
   - Samtliga `KLAR`-avgränsade chifferblock (minst 3 tal) på de 20 sidorna som har tolkningstext i `D` avkodas med den blinda nyckeln och jämförs mot den normaliserade tolkningstexten (`1 − Levenshtein / max`, medel över blocken).
   - **Grind B:** medellikhet **≥ 0,65** och högre än alla 20 frekvensmatchade omblandade nycklar (±20 %).

3. **Nyckelredovisning och svar på frågan om låga tal (`< 30`) (bara om A och B klaras).**
   - Fullständig nyckeltabell `1–109`, särskild redovisning av talen `1–35` (bokstäver, homofoner, stavelser eller blindtecken?) samt läsning av eventuella helt otolkade chifferpartier sparas i `rapporter/lilliecrona_1657/RESULTAT.md` och `resultat.json`.

Om Grind A eller B inte klaras: negativt utfall loggas ärligt (t.ex. om koden är ett stavelse-/nomenklatorsystem som kräver EM-justering i stället för 1-bokstavshomofon).

## Utfall

- **Slutförd 2026-12-05** (`skript/lilliecrona_1657.py --noll 50 --arbetare 2`). Full rapport i [rapporter/lilliecrona_1657/RESULTAT.md](../rapporter/lilliecrona_1657/RESULTAT.md) och [resultat.json](../rapporter/lilliecrona_1657/resultat.json).
- **Grind A: GODKÄND (`STARK`).** Helt blind `sv17`-lösning (0 låsta symboler, 0 tolkningstext): **`3,5494 bit/tecken`** mot 50 omblandade nollor median `5,71` (bästa `5,64`), **`z = +81,1`**, `p ≤ 0,020`, `50/50`.
- **Grind B: GODKÄND.** Oberoende kontroll mot 217 kanslitolkade block i `D`: medellikhet **`0,6622`** (`≥ 0,65`) mot 20 frekvensmatchade nollnycklar `0,2152 ± 0,0464`, max `0,3186` (**`z = +9,63`**, `20/20`).
- **Struktur och svar på `< 30`:** Blinda nyckeln avslöjade en 3-cyklisk 7×4-kolumnmatris i svenska alfabetet (`a–ö`, period `+37` samt `106–109 = a,e,i,j`). Talen `4–20` (`33,7 %` av chiffret) är **inte** blindtecken utan första homofonserien med högfrekventa bokstäver (`8=e`, `10=r`, `17=i`, `6=s`, `12=d`, `9=l`, `4=f`). Samtliga 52 otolkade chifferblock blev direkt läsliga.

## Avvikelser

Inga avvikelser från den låsta planen.
