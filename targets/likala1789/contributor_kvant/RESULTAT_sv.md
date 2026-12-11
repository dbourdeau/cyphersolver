# Resultatrapport: Gustav III:s krigsapostille från Lägret vid Likala 6 juli 1789 och hans egen chifferpromemoria (`K 368`)

**Datum:** 2026-12-07  
**Förkontroll:** 0 träffar i DECODE och 0 träffar i Cyphersolver (`likala`, `gustav iii`, `A0073763`, `K 368`)  
**Arkiv & signum:** Riksarkivet, `Kungliga arkiv · Hertig Karl d.y.:s brev och handlingar`, `SE/RA/710003/03/010/K 368` (`A0073763`):
- **Exemplar 1 (med blyertssegmentering `/`):** bild `322–323` (`bl. 316–317`), egenhändigt undertecknat *Gustaf* (*”Detta skickas dubbelt, et exemplar til Hangö, och det andra genom Stockholm til Carlscrona.”*)
- **Exemplar 2 (dubblett, osegmenterat):** bild `326–327` (`bl. 320–321`), egenhändigt undertecknat *Gustaf*
- **Samtida tolkningsblad (Hertig Karls kansli):** bild `324` (`bl. 318`), styckemärken `1`–`8`
- **Gustav III:s chifferpromemoria:** bild `325` (`bl. 319`)

---

## 1. Gustav III:s chifferpromemoria (`bl. 319`, diplomatarisk avskrift)

> *”Promemoria*  
> *Numrorne 3 och 7 äro blinde. Det vill säga att de kunna sättas framman före och efter hwad Ziffretal man behagar, utan att förvilla. följakteligen äro likaledes blinde 37 och 73.*  
> *Det är sällan nödigt att ett bref Chiffreras helt och hållet, åtminstone kan det wid de fläste tillfällen undvikas. Men angeläget är att då ställen Chiffreras för att dölja hwad som skulle uptäcka Saken, den försigtighet i agt tages att Chiffreringen icke börjas eller slutas med något ord hwartill man af det förutgående eller efterföljande ordet **en clair** kan sluta, emedan sådant kan leda till Chiffrens uptäckande. Det säkraste är derföre att Conceptet förut genomgås och de ord och meningar understrykas som skola sättas i Chiffre.*  
> *Som orden stå i Alphabetisk ordning är denna Chiffre att nyttja både till Chiffrering och Dechiffrering.”*

Detta är en ovanligt klarsynt 1700-talsinstruktion om **crib-skydd** (att inte lämna förutsägbara gränsord vid övergången mellan *en clair* och chiffer) kombinerad med en **prefixfri självsynkroniserande kodkonstruktion**.

---

## 2. Chiffrets mekanik och korskontroll (Ex. 1 vs Ex. 2)

Fullständig transkribering finns i `data/cache/sverige/likala1789/apostille_1789-07-06.tsv` (korskontrollerad siffra för siffra mellan Ex. 1 och Ex. 2: **0 avvikelser** över samtliga 1 080 synliga siffror; en enda siffra i `46?` i block `C5` ligger dold i det fysiska ryggvecket i båda exemplaren).

- **8 chifferblock (`C1`–`C8`):** **343 koder** (154 unika, totalt **1 081 siffror**):
  - **291 st. 3-siffriga koder** inledda med `[1, 2, 4, 6, 8, 9]`
  - **52 st. 4-siffriga koder** inledda med `0` (`0006`–`0097` samt `0503`–`0582`, för ord `k–v`, siffror som `0557 = 2` samt skiljetecken `0569/0571 = ,`, `0570 = ;`, `0573 = .`)
- **Prefixfrihet och blinda `3`/`7`:** Inte en enda giltig kod börjar på `3`, `7` (eller `5`). En ensam `3` eller `7` kan därför stoppas in var som helst utan att störa dekodningen. Trots promemorians instruktion valde fältsekreteraren vid Likala den 6 juli 1789 att **inte infoga ett enda blindtal (`0` st.)**.
- **Rättelse av hertig Karls kanslists tolkningsfel (`bl. 318`, Block 2):** Kanslisten skrev och strök först *”i lictet hamnar en någre”* och ersatte det med *”i Simva hamn en”*. Kodsammansättningen `125/466/231/614/974/233` (`i` + `si` + `el` + `fva` + `hamn` + `en`, jfr `974 = hamn` i *Fredrics-hamn*) visar att kungen i själva verket skrev **`i sielfva hamnen`**.

---

## 3. Vad Gustav III lade öppet vs. i chiffer (6 juli 1789, veckor före Svensksund)

| Öppet (*en clair*) | Doldt i chiffer (`C1`–`C8`) |
|---|---|
| Fiendens skärgårdsflotta beräknas till 145 segel men syns ännu inte; stora flottan i Kronstadt fördröjd av smittsam sjukdom; baron Rayalin sänd mot Porkala; danska hovet lovar vara inaktivt. | 1) Fienden tros ha följt livländska kusten (`C1`); 2) Prinsen av Nassaus plan på landstigning bakom Helsingfors, 2 ryska krigsskepp & 2 fregatter vid Porkala + landstigning *i sielfva hamnen* (`C2`); 3) Egna strandtrupper *”ganska otillräkeliga”* – läget *”både för Finland och Arméen högst farligt”* (`C3`); 4) Skydda kusterna och få loss transporterna från Barösund – ***”utan hvilka arméen löper fara att svälta ihjäl”*** (`C4`–`C5`); 5) Offensiv order till Hertig Karl att ta station mellan Reval och Sveaborg och **bemästra sig de ryska linjeskeppen vid Porkala** för att hindra rysk landstigning *”i ryggen”* (`C6`–`C7`); 6) Tvivel om att Rayalin lyckas då ryska krigsskepp ligger vid Porkala (`C8`). |
