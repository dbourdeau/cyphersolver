# Låst plan – Kurland 1786 (`K 376`) & Manderström 1768 (`K 370`)

*Låst: 2026-12-08 innan högupplöst läsning/avkodning.*

## 1. Material & Arkivproveniens
1. **Kurland 1785–1791 (`SE/RA/710003/03/010/K 376`, `A0073771`):**
   - *Kungliga arkiv – Svenska prinsar och prinsessor – Hertig Karl d.y. Order m.m.*
   - Omslag i Gustaf Adolf Reuterholms hand (`00035`): *”N:o 68. Den Hemliga Correspondencen med de Curländska F. Bröderne, angående Hertig Carls Election til Hertig därsammastädes – Af Hans Kgl. Höghet skänckt til mina Samlingar — G.A.R.”*
   - Katalogstatus: **0 träffar** i DECODE (415 poster) och Cyphersolver.
   - Huvudmål:
     - Ladda hem högupplöst IIIF (`full/max`) av `A0073771_00020–00036`.
     - Dubbelläsa (två oberoende läsare A/B → diff D) den **helt oglosserade chiffersidan `00031`** (15 rader 3-siffriga koder), nedre halvan + baksidan av **`00030`** (`1786. 25. 9b`), samt originalnyckeln **`No 2 Clée pour Déchiffrer`** (`00032–00033`, `121–999`).
     - Avkoda `00030–00031` deterministiskt med `No 2 Clée pour Déchiffrer` och kontrollera vetenskapligt hederligt hur mycket av texten som är **helt ny och aldrig tidigare utskriven** jämfört med utkastet/klartexten på `00027–00028` och `00026`/`00029`.
     - Transkribera följebreven (`00018–00022`, `00034–00035`) inkl. de två ordchiffernycklarna (`00034`).
2. **Manderström 1768 (`SE/RA/710003/03/010/K 370`, `A0073765`):**
   - *Kungliga arkiv – Hertig Karl d.y. Kvartserie M–P*, bilder `00039–00040`.
   - Katalogstatus: **0 träffar** i DECODE och Cyphersolver.
   - Huvudmål:
     - Ladda hem högupplöst IIIF (`full/max`) av `A0073765_00039–00040`.
     - Dubbelläsa både chifferraderna (`000`/`0x0`/`xxx`-avskiljare + 3-siffriga koder) och Christopher Manderströms svenska klartext (`17 27/10 68`) om *”B.H.”* (Brita Horn) och *”C.”* (Carl).
     - Rekonstruera nyckelstrukturen (bokstavs-/stavelse-/ordkoder + nuller `000`/`0x0`/`xxx`).

## 2. Verifieringsgrindar
- **Dubbelläsning A/B → D:** Minst 98 % exakt kodsiffersamstämmighet mellan A och B före D-skiljedom på varje oglosserad chiffersida och på varje uppslagen nyckelpost.
- **Statistisk kontroll (Kurland 1786):**
  - 1 000-permutations `fr17`-språkmodell (`bpt` + `z`-poäng) på den avkodade franska klartexten från `00030–00031` (krav: `z >= 5.0` och 1 000/1 000 slagna).
  - Korskontroll mot redan glosserade rader på `00026`, `00029` och översta delen av `00030` (krav: ≥95 % exakt överensstämmelse med `No 2 Clée pour Déchiffrer`).
- **Hederlighetskontroll:** Jämför den avkodade texten på `00030–00031` ord för ord mot `00027–00028` och `00026`/`00029` så att vi exakt kan skilja mellan vad som redan fanns i utkast/klartext och vad som är helt ny, aldrig tidigare utskriven chiffertext.

## 3. Leveranser
- `data/cache/sverige/kurland1786/` (full-res IIIF + beskurna remsor + A/B/D-avskrifter)
- `data/cache/sverige/manderstrom1768/` (full-res IIIF + beskurna remsor + A/B/D-avskrifter)
- `skript/kurland_1786.py` + `rapporter/kurland_1786/RESULTAT.md` + `nyckel_kurland_1786.tsv` + `resultat.json`
- `skript/manderstrom_1768.py` + `rapporter/manderstrom_1768/RESULTAT.md` + `nyckel_manderstrom_1768.tsv` + `resultat.json`
