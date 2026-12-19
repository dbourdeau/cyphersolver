# Decoded, Not Read — Draft Swedish Normalization for Catalogue #6163 (`ArkivDigital AID v258798.b3850`)

**Status:** `decoded, not read` (key recovered from adjacent plaintext in Riksarkivet `40006088`/`40006086`; 309/419 = 73.7% `W + S` tokens mapped mechanically, leaving holes in most sentences and below the 80%/95% read bar).  
**Mechanical replay (`verify_replay.py`):** 419 four-digit cipher tokens, **0 mismatches**.  
- **Pure `W` (strictly glossed on Riksarkivet `40006088` & `40006086`):** **271 / 419 (64.7%)**
- **`W + S` (adding `+1` homophone pairs on the `+2` letter/syllable grid `1924–2615`):** **309 / 419 (73.7%)**
- **`W + S + I` (including 31 alphabetically constrained context proposals & boundary nulls, counted honestly as holes):** **352 / 419 (84.0%)**
- **Open unmapped tokens:** **67 / 419 (16.0%)**

**Marking convention:** Plain text outside parentheses = clear Swedish written on the page; inside parentheses `( ... )` = deciphered cipher runs: plain = `W` (contemporarily glossed on `40006088`/`40006086`), `<x>` = `S` (`+1` structural homophone), `{x}` = `I` (context-inferred hole), `[NNNN]` = open unmapped 4-digit code.

---

## Left Page (`L01–L19`)

*(Exact mechanical replay in `decryption_6163.txt`; grouped here into readable Swedish words with every `S`, `I`, and open code preserved.)*

> (`<af>` `{republik}`ns) och om Kronan: (`{NULL}` stå den `[2132]` `[1494]` `<da>`m `[1051]` `<be>`) både nåde benägenhet och wänskap (för sig at `[1756]`n `[5085]` deraf `[1696]` dö för `[2708]`ant) ofwan bemälte (`{NULL}` handehl och fart på Swerige `{NULL}`).
>
> (`{NULL}` `{NULL}` `[3104]` `[0946]`na hafde `[2612]`) Swar (`<at>` sig `[0151]`) wara (redabogen att efter för`[2810]` garantera Konung i `[5800]` `[19?4]` rättigheter till `<en>`gel`[1856]`c`[1337]``<an>` när nögd `[2446]` far`<i>` så måttto sig `[1718]` `[1727]`) men effter det betänkiandet (`{NULL}` `[6830]` `[1756]` sin egen an`<ge>`lägenhet) Hwilken (lägger? `lägg o [1758]` så när på `{hierta}`t at de `[1759]` ey `{kunde}` å`<si>``<da>` `sät[1379]``<ta>` egen `[1696]``<o>` hand`<el>`n och den `{kunde}` `<ey>` för`[0278]`as utan `{republik}`s skad`[1928]`) och där wore (ingen så hög trängande orsak) Hwarföre (`{NULL}` `{republik}`n `{skulle}` därtill `{skrid}`a så länge) H:s M:t (`[7201]` `<ey>` fiendligen an`<g>`re`[2477]` handeln måtte `[3097]`eras `<at>` `{kunde}` den `<an>`modan der`[1783]` ey tillstås) Således (`{blef}` bemält minist`<er>` då af`{färda}`d `{NULL}`).
>
> Men (`[5850]`ande `[4023]`en) och det (är andra `[1142]`het`<en>` kom han `<å>`ter till `[7220]`ar `[0314]` `[9406]` och giorde sådan `[1783]` ställ`[1638]``<ar>``<at>`) Han sade sig wähl kunna begripa (deras ömhet)

*(Note on `L10` `1379`: `key_mullern_1715.tsv` keeps `1379 = secret` from `6088_108_L R02` Statz Secreteraren, whereas here `1926 2524 2186 1379 2533` reads idiomatically as `å sida sätta` (`åsidasätta`), suggesting `1379 = sät` adjacent to `1376 = sätt`.)*

---

## Right Page (`R01–R20`, numbered `20` at upper right)

> (`[?31]`ta låt`<it>` sig för`{stå}`) täckes Eders Excellentz — gunstigast inhämpta at (`[1764]` nu af) H:s M:t (s `[1009]` `[9076]`ste re`<sö>``[2331]`tion af han`[1738]`) at hafwa (`{den}`ne `{republik}`n aldeles å sin sida).
>
> En ting kan fuller af: detta (n `[3503]` `[1997]` höga nöje ut`{rätt}``<ta>`) det är (`{NULL}` holl`{länd}``{are}`s handels och far`[1868]`s fryhet m`[1165]` `[1397]`n) och omskönt det (`[1417]`d de för in`<ne>`warande `{äfwen}` all`<e>`na) Så kunde det (till en `[2620]` wara nögd) på det (`{republik}`n `[2196]` medel`<st>` finge) skäl at wisa (emot iga en`<ge>`l`{sk}`sinte) sig (ingen `[1397]` `[1342]`ning) behöfwa giöra.
>
> Och mig försäkras af dem (`{wiss}` under`{rätt}`else kommer) at (`[4406]` utlåtelser) H:s Kgl: M:t är (e`[2603]`liga) men är (sin`{nad}`) at (sända en för`{näm}` person till) H:s M:t med (hwilken nödt af`<ta>`l `{kunde}` giöras `{NULL}`).
>
> (`{NULL}` den nytte som för `[8503]` `[1997]` höga `[1558]`) däraf kan förwäntas wore (åt`{skill}`ig får) Rep: (en ör`[2545]` `[2198]`d `[2424]` `<f>``<ry>` fart) så at hon (utan fruktan för `[3404]`na) kunde (`[1383]`n `[1165]` `[1397]`n`) så skulle henne (s undersåt`{are}` numera heller `<gå>` till Swerige `<än>` de förbundne `[1153]`er en`<ge>``{länd}``{are}` `[?431]`) af (`<af>``{wun}`d och jalo`{us}`ie och) komma (på andra `{tanka}`r ok Konung i En`<ge>``[85?]`)
