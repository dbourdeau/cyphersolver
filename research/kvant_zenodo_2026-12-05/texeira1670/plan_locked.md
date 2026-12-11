# Låst plan: chifferbrevet i Azzolinosamlingen, Rom 13 augusti 1670

**Låst:** 2026-12-03, innan avskrift eller lösningsförsök. Avvikelser loggas längst ner.
**Bakgrund:** Viktor 2026-12-03 ("vore kul att prova lösa det … vi provar"). Mål `mal/texeira-1670.md` (status 2 → 3).
Det första chiffret i projektet som saknar varje samtida tolkning: en verklig kryptoanalys, inte läsning med kansliets
hjälp.

## Material

Riksarkivet, Azzolinosamlingen, K 419, *Lettres de Texeira I*, IIIF R0003795, **bild 291** (en sida; baksidan 292 tom),
Public Domain Mark. Påskrift "Rom praes. 13 Augusti 1670". Inledning i svensk klartext, därefter omkring 20 rader
chiffer: kommaavgränsade sifferkedjor (troligen ett ord per kedja), på några ställen tal med punkter och en upphöjd
siffra (*29. 21.³*, *29. 59. 67.*). Ingen tolkning.

## Förkontroll

- DECODE och Cyphersolver (2026-12-02): inget om volymen eller brevet.
- **Kvar före redovisning:** tryckta utgåvor av Azzolinosamlingen och drottning Kristinas korrespondens (t.ex.
  Arckenholtz). Görs innan något kallas olöst eller nytt i text som publiceras.

## Regler mot ledtrådar

- Klartextinledningen används bara för att välja språk (svenska). Den används inte som ledtråd (inga gissade ord,
  namn eller fraser), och inget ur sammanhanget (Kristina, Texeira, Rom, Azzolino, generalguvernören) används som
  ledtråd. Ingen kunskap ur språkmodellers minne används som ledtråd.

## Steg

1. **Avskrift.** Två läsare, oberoende, av bild 291. Format: en rad per sifferkedja (`rad`, `kedja`, `not`), siffrorna
   exakt i ordning, osäker siffra med `?`, avskiljare och upphöjda siffror i `not`. Klartextinledningen och
   avslutningen skrivs av ordagrant för sig. **Grind:** minst 95 % av kedjorna lika. Tvister till domare (D).
2. **Indelning (låst regel).** Varje kedja delas i par om två siffror från vänster. Kedjor med udda antal siffror, och
   punkt-/upphöjda grupper, tas inte med i lösningen; de redovisas för sig. Antalet olika par (S) och deras fördelning
   redovisas. Är fler än 15 % av kedjorna udda prövas indelningen på nytt (loggas som avvikelse före lösning).
3. **Lösning.** Projektets lösare (`chiffer.solvers.substitution`):
   - enkel substitution om S ≤ 29, annars homofon (med projektets standardinställningar för homofon);
   - språkmodell `sv17` (5-gram), parens följd utan ordmellanrum;
   - minst 20 omstarter, två oberoende körningar (seed 1 och 2).
4. **Bedömning (METOD.md, regelversion 3, `chiffer.domare`).** Nollfördelning: samma lösare och inställningar på 50
   omkastade versioner av chiffret. Utlåtande *stark*, *trolig*, *svag* eller *ingen* enligt reglerna, inklusive
   entydighetsavståndet och kravet att ligga närmare svensk text än slumpen.
5. **Stabilitet.** De två körningarna ska ge samma bokstav för minst 90 % av de par som förekommer minst 3 gånger.
6. **Ordprov.** Andelen dekrypterade ord (kedjor) med minst 3 bokstäver som finns i ordförrådet i projektets svenska
   1600-talskorpus (träningsdelen för `sv17`), jämfört med samma andel i nollkörningarna. Redovisas, avgör inte ensamt.
7. **Utlåtande.** *Löst* = minst *trolig* i steg 4 och steg 5 klarat. *Delvis* = *svag* eller steg 5 inte klarat men
   ordprovet klart över nollan. Annars *inte löst*, och det sägs rakt ut. Läsningen granskas av Viktor innan något
   publiceras; personer och sammanhang tolkas inte utan belägg.

## Logg

- 2026-12-03: planen låst. Steg 1 påbörjas.
- 2026-12-03 natt, steg 1: båda läsarna klara (A 189 kedjor, B 188). **Grinden klaras inte: 83,1 % av kedjorna lika**
  (krav 95 %). Skillnaderna är nästan alltid en enda siffra i långa kedjor (3/5/8, 9/4) och tre bläckplumpar.
  Enligt planen går tvisterna (32) till domare. `skript/texeira/jamfor.py`, `data/cache/sverige/texeira/avskrift/tvister.tsv`.
- 2026-12-03 natt, domen och D: 32 tvister avgjorda (A 15, B 9, egen läsning 7, ingen kedja 1). D: 188 kedjor, 47 med
  osäker eller oläslig siffra.
- **Steg 2–7: LÖST.** 127 säkra ord, 524 par, 25 olika par (alla udda andra siffra), inga udda kedjor; 61 kedjor utanför
  (osäkra, punktgrupper). Enkel substitution. 3,34 bpt mot nollmedian 5,63 (bästa 5,52), z 56,9, entydighetsavstånd 46
  tecken mot 524: **STARK**. Stabilitet 100 % (23 par). Ordprov 85 % (noll 3 %). Punktgrupperna (utanför lösningen)
  ger *H.E.*, *H.K.M.*, *K.B.*, *K.M.*: oberoende kontroll. `rapporter/texeira/RESULTAT.md`.

## Avvikelser

- **Förtydligande av steg 3 (2026-12-03, före avskrift och lösning):** "projektets standardinställningar för homofon"
  betyder vägvisarens kalibrerade förslag (METOD.md, regelversion 2): kollapsspärr λ = 2, inget tak, ingen förfas, inga
  okända. Antalet omstarter är 20 (planens krav), också i nollkörningarna. Enkel substitution har inga tillval.
- **Förtydligande av steg 6–7 (2026-12-03, före avskrift och lösning):** ordprovets jämförelse görs mot 200
  slumpnycklar som bevarar lösningens bokstavsfördelning (domarens nollkörningar sparar inte sina nycklar); "klart över
  nollan" = över 99:e percentilen. *Delvis* = *svag*, eller *trolig/stark* utan klarad stabilitet men med ordprovet
  över 99:e percentilen. Skript: `skript/texeira/losa.py`.
- **Efter grinden (2026-12-03, före domen och lösningen):** kedjor som efter domen fortfarande har en osäker (`?`) eller
  oläslig (`#`) siffra tas inte med i lösningen (som udda kedjor) och redovisas för sig. Grindens utfall (83,1 %)
  redovisas i resultatet.
