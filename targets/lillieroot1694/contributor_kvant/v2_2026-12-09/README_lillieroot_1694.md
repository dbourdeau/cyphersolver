# Nils Lillieroot — Queen Christina's Pawned Crown Jewels (1694–1695)
**Archive:** Riksarkivet (Sweden), *Kungliga arkiv*, `SE/RA/710003/02/004/g/K 99` (`A0073503`, Public Domain Mark)  
**Target:** `targets/lillieroot1694` (Issue `#1376`)  
**Credit:** Viktor Kvant (`@Precatio`, *Arcana regni* / *Chifferverkstad*)  
**Tools:** Local Python cryptanalysis toolkit (`chiffer`) + AI vision/text assistance, verified directly against Riksarkivet IIIF images (`lbiiif.riksarkivet.se`).

---

## 1. Archival Context & Where `00323R` Fits (New Discovery: Captain Gideon von Nummers, May–June 1695)

Checking the neighboring folios `A0073503_00305` through `00340` clarifies both the parallel inventories and the exact origin of `00323R`:

1. **Beginning of `00323R` (not bound in `K 99`):**
   - `00323R` is a single extracted continuation leaf bound directly between `00323L` (Dutch items 12–16) and `00324` (Dutch items 17–21). Its opening sheet does **not** appear anywhere in `A0073503` (`00305–00340` checked).
   - However, image **`00335R`** is a signed Swedish receipt dated *Haag d. 22 Junij 1695* by **Gideon von Nummers**, stating that Karl XI had ordered him on **8 May 1695** to receive the redeemed jewels from Envoy Extraordinary **Nils Lillieroot**—sealed with the seals of Lillieroot, appraiser **Antoni Grill**, and inspector **Israel Carelsteen**.
   - This identifies **`Capitain Nummers`** on `00323R L10–L11` (`739` = *Capitain*, `212 200 200 84 297` = *Nummers*, previously misread by us as *"numbered captain"*) as **Captain Gideon von Nummers**, and dates `00323R` to **May–June 1695** (making its missing opening page likely part of Lillieroot's regular *Diplomatica Hollandica* dispatch of May/June 1695).
2. **Parallel clear-text inventories in `A0073503` (confirming your `00321` & `00325` finds):**
   - `00315R–00316L`: Clear Dutch inventory of Items 1–40.
   - `00319R–00320L`: Swedish handover addendum (11/21 Dec 1694) signed by **Nils Lillieroot**, **Antoni Grill**, and **Israel Carelsteen**.
   - `00320R–00321`: Clear German inventory (*Memorial derer von Ihro König. May:t glorwürdigsten Andenckens in Holland verpfändeten Jouwelen*), Items 1–19 on `00320R` and Items 20–40 on `00321`.
   - `00325–00327L`: Swedish *Pro Memoria* (11/21 Dec 1694) listing Items 1–40 with valuations totaling 49,287 riksdaler (Item 21 explicitly says *"En gull kied af 63 större och mindre stycken med Deamanter"*, confirming the 63 vs. Dutch *tsestig* = 60 discrepancy you spotted!).
   - `00327R–00329`: Clean signed Swedish fair copy of Items 1–40 by Lillieroot, Antoni Grill, and Israel Carelsteen.
   - `00333–00335L`: Lillieroot's plaintext Swedish financial dispatch to Karl XI dated *Haag 29 Decemb. 1694 / 8 Jan. 1695*.

---

## 2. Complete Dutch Reading & English Translation — Items 1–16 (`00322L`, `00322R`, `00323L`)

*(All 16 items carry the writer's interlinear syllable gloss across the cipher tokens; 100% of words read via both gloss and syllabary, 0 holes.)*

### Leaf `00322L` (Items 1–5)
- **Item 1:** *Eerstelick een Robijn Balais nae de forme van een tros druyven, dewelke met gout wegt twee oncen schaers.*
  - **EN:** "First, a balas ruby in the shape of a bunch of grapes, which with the gold weighs scarcely two ounces."
- **Item 2:** *Een Diamant taffel dicksteen dewelcke wegt negentien caraten en een quart, omset met acht diamanten dewelcke met het gout wegt uyf en sestig caraten.*
  - **EN:** "A thick table-cut diamond weighing nineteen and a quarter carats, surrounded by eight diamonds, which with the gold weighs sixty-five carats."
- **Item 3:** *Een triangulaire parel met een goude draet daerdoor, en met een kleyne diamant daeronder, wegende t'een ent ander acht en seventigh caraten en een half.*
  - **EN:** "A triangular pearl with a gold wire through it, and with a small diamond underneath, weighing altogether seventy-eight and a half carats."
- **Item 4:** *Een parel eenigsints plat met een goude draet daerdoor, dewelcke met het gout wegt drie en uyftig caraten en een half.*
  - **EN:** "A somewhat flat pearl with a gold wire through it, which with the gold weighs fifty-three and a half carats."
- **Item 5:** *Noch een parel op de maniere van lanckwerpige peer, dewelcke wegt twee en twintig en drie quart caraten.*
  - **EN:** "Another pearl in the manner of an elongated pear, which weighs twenty-two and three-quarter carats."

### Leaf `00322R` (Items 6–11)
- **Item 6:** *Twee peerpaerlen gelyk in groote, maer niet in deugde, dewelcke byde wegende ses en veertig caraten.*
  - **EN:** "Two pear-shaped pearls equal in size, though not in quality, both together weighing forty-six carats."
- **Item 7:** *Noch een langwerpige peerparel, dewelcke wegt negentien caraten.*
  - **EN:** "Another elongated pear-shaped pearl, which weighs nineteen carats."
- **Item 8:** *Noch twee langwerpige peerpaerlen, die byde tesamen wegen ses en twintig caraten.*
  - **EN:** "Another two elongated pear-shaped pearls, which both together weigh twenty-six carats."
- **Item 9:** *Een geslepen diamant aen de punt een weynig gebrooken, wegende seven caraten.*
  - **EN:** "A cut diamond slightly chipped at the point, weighing seven carats."
- **Item 10:** *Een sluytband van gout met vyftien stucken, daeraen yder stuck met syn diamant, waervan yder diamant ontrent weegt een carat.*
  - **EN:** "A clasp-band of gold with fifteen pieces, on each piece its diamond, of which each diamond weighs about one carat."
- **Item 11:** *Tien diamanten met gout ingeleyt, synde van onderscheydentlig groote en gewichte.*
  - **EN:** "Ten diamonds set in gold, being of varying size and weight."

### Leaf `00323L` (Items 12–16)
- **Item 12:** *Een ring met een Diamant taffelsteen oogscheynelick wegende ontrent ses caraten.*
  - **EN:** "A ring with a table-cut diamond apparently weighing about six carats."
- **Item 13:** *Een ander ring met een Diamant mede taffelsgewys, dewegende nat beyckt vier a vyf caraten.*
  - **EN:** "Another ring with a diamond likewise table-cut, weighing approximately four to five carats."
- **Item 14:** *Een ander ring met een diamant van minder groote, mede taffelsgewys, dewegende ontrent negen a tien grynen.*
  - **EN:** "Another ring with a diamond of smaller size, likewise table-cut, weighing about nine to ten grains."
- **Item 15:** *Noch een ander ring met een tafel diamantsten wegende vyf a ses grynen.*
  - **EN:** "Yet another ring with a table-cut diamond weighing five to six grains."
- **Item 16:** *Een groote Diamant taffelsteen dienende tot een braselet.*
  - **EN:** "A large table-cut diamond serving for a bracelet."

*(Items 17–21 on held-out leaf `00324` were provided in full in our previous comment: 63/63 words via gloss, 56/63 = 88.9% sure from the Dutch-only training table alone.)*

---

## 3. Swedish Security Dispatch `00323R` (May–June 1695) — Word-by-Word Alignment

Full 241/241-token alignment is provided in `reading_00323R_swedish.tsv`:
- **Total words:** `106` (`101` sure `95.3%`, `3` probable `2.8%`, `2` holes `1.9%`: `[?icke]` = `1203` and `[1903]`).
- **Source breakdown:** `63` `both` (syllabary + gloss), `40` `gloss` (nomenclator codes `> 560` / Swedish-only codes), `2` `table` (`89 = ey` on L18 recovered purely by the Dutch-trained syllabary where the gloss is faded, plus `1203 = [?icke]` bounded alphabetically between `1201 = iag` and `1277 = komma`), `1` `hole` (`1903` on L15).
- **Updated English translation (with Captain Gideon von Nummers identified):**
  > "...be delivered to them sealed just as they now are, namely with Grill's, Carelsteen's, and my own seal, discharging them in such a manner that these seals be opened in their presence and others placed in their stead; once they have inspected and receipted the jewels, I would humbly await Your Royal Majesty's gracious command whether **Captain Nummers** [Gideon von Nummers] should arrive beforehand, in which case he shall nonetheless receive the items without delay. Should any one of the other `[1903]` parties, either through sickness or other unfortunate accident, not (`ey`) be able to receive the jewels and make the journey to Sweden together with the others, whether I should then entrust these jewels to the remaining two or to one of them."
