# Nicolas de Harlay de Sancy to Jacques Bongars, Paris, December 1595

**Shelfmark:** Bibliothèque nationale de France, Département des Manuscrits, Français 7126, ff. 85r–86v (Gallica `ark:/12148/btv1b8571076p`, canvases 175–178).
**Key witnesses:** Original contemporary key sheet BnF Français 7131, f. 241r (Gallica `ark:/12148/btv1b10509420g`, canvas 495; Cryptiana "Bongars collection" no. 15) and its cleaned contemporary copy BnF Français 7131, f. 259r (canvas 529; Cryptiana no. 26).
**Dateline, signature, and address (f. 86v):** *"De Paris ce 23e decemb[re] 1595. / Vre humble et plus affectionné pour vous servir, SANCY"* (autograph subscription, signature, and six-line postscript by **Nicolas de Harlay, seigneur de Sancy**, Superintendent of Finance and diplomat of Henry IV; verso address panel: *"A Monsieur, Monsieur Bongars, Residant pour le service du Roy en Allemagne"*).
**Result:** **Read** — **156 of 156 cipher words read (100.0%; 155/156 = 99.4% excluding the single binding-gutter-clipped ending `desdai[gne]` on `85v-35b`)**, with **153/156 exact verbatim (98.1%)**, **471/473 units exact (99.6%)**, 3 marked emendations (`a[u]` on `85r-26`, `desdai[gne]` on `85v-35b`, `[lieu]tenant` on `86r-15`), **0 holes**, and **0 unmarked diffs** in `docs/_replay.py`. Strict image-only verbatim count excluding the 3 marked items is 153/156 (**98.1%**); on units, 471/473 exact (**99.6%**).

## How the cipher works

The contemporary key sheet on BnF Français 7131, f. 241r (no. 15) and its calligraphic cleaned copy on f. 259r (no. 26) organize Bongars's 1594–1603 French-German diplomatic cipher into five numeric and graphic layers:

1. **Three-homophone 22-letter alphabet (`A`–`Z`):** Each letter has a reversed plain two-digit figure (`31` = *a* down to `10` = *z*), a forward overlined two-digit figure (`=10` = *a* up to `=31` = *z*), and an astronomical/alchemical graphic symbol (of which Sancy's clerk uses three on f. 86r line 3 in *Benfeldt*: `sym_venus` = *n*, `sym_l` = *l*, `sym_d` = *d*).
2. **80-syllable CV grid:** Five rows of 16 consonants (`b, c, d, f, g, h, i, l, m, n, p, qu, r, s, t, u`):
   - `ba`–`ua` = overlined `=32`–`=47` (`=33` = *ca*, `=34` = *da*, `=39` = *la*, `=40` = *ma*, `=41` = *na*, `=42` = *pa*, `=43` = *qua*, `=44` = *ra*, `=46` = *ta*, `=47` = *ua*)
   - `be`–`ue` = plain reversed `47`–`32` (`47` = *be*, `46` = *ce*, `45` = *de*, `44` = *fe*, `43` = *gue*, `40` = *le*, `39` = *me*, `38` = *ne*, `37` = *pe*, `35` = *re*, `34` = *se*, `33` = *te*, `32` = *ue*)
   - `bi`–`ui` = plain forward `48`–`63` (`50` = *di*, `54` = *ij*, `55` = *li*, `56` = *mi*, `57` = *ni*, `58` = *pi*, `59` = *qui*, `60` = *ri*, `61` = *si*, `62` = *ti*)
   - `bo`–`uo` = overlined reversed `=63`–`=48` (`=63` = *bo*, `=62` = *co*, `=56` = *lo*, `=55` = *mo*, `=54` = *no*, `=53` = *po*, `=51` = *ro*, `=50` = *so*, `=48` = *uo*)
   - `bu`–`uu` = plain forward `64`–`79` (`66` = *du*, `72` = *mu*)
3. **Dotted common words (`10.`–`87.`):** High-frequency French words and syllables marked with a dot (`11.` = *avec*, `32.` = *est*, `33.` = *et*, `34.` = *en*, `38.` = *faire*, `44.` = *grand*, `49.` = *il*, `58.` = *mais*, `61.` = *ment*, `64.` = *nous*, `67.` = *par*, `70.` = *peu*, `81.` = *tout*, `86.` = *vous*).
4. **Double-dotted numbers (`10..`–`34..`):** Numerals and monetary/troop units (`10..` = *un*, `14..` = *cinq*, `21..` = *trente*).
5. **Diplomatic and geographical nomenclator:** Plain `80`–`99` and symbols (`80` / `lambda_roy` / `pi_roy` = *le Roy*), overlined `=64`–`=99` (`=76` = *Princes*, `=83` = *Roy d'Espagne*, `=85` = *Duc de Lorraine*, `=90` = *Royne d'Angleterre*, `=91` = *Estats des pays bas*, `=96` = *Lansquenets*, `=98` = *Espagnols*), and dotted countries/cities (`88.` = *Allemagne*). Word divisions are suppressed.

### Worked example (f. 85v, lines 16–17)

```
Cipher:  10.. =48 11 =10 25 27 =14 20 31 20 25 22 27 33 16 35 33. 24 19 22 =39 20 45
Key:     un   uo  y  a   g  e  e   n  a  n  g  l  e  te r  re et  h  o  l  la  n  de
Reading: un voyage en Angleterre et Hollande
```

## What was happening

Writing from Paris in **December 1595** — just as Henry IV's **Siege of La Fère** (November 1595 – May 1596) was underway and France's treasury was stretched to breaking point — Superintendent of Finance **Nicolas de Harlay de Sancy** sends **Jacques Bongars** an urgent, unusually candid strategic briefing across 65 bare cipher passages:

- **Fiscal crisis and the 1596 campaign (f. 85r):** Having just settled the Duke of Württemberg's account and dispatched Captain Sage, Sancy writes that he is recovering from the epidemic sweeping France and leaving the next day for the army with the third month's pay for Henry IV's German Landsknechts (*Lansquenets*), having already secured the fourth. Unless Bongars secures the fifth month's pay from Germany, France faces an unimaginable crisis at the start of 1596, because the peasantry (*le peuple*) is so impoverished that it cannot pay the first quarter of the *taille* before 15 May. Meanwhile, key royal councillors (*principaulx conseillers du Roy*) are pressing Henry IV to unite with the Pope (*se unir au Pape*) because the Protestant states of Christendom (*estatz protestans*) have been so indifferent to France's plight.
- **Secret preview of the 1596 Triple Alliance (f. 85v):** Sancy explicitly reassures Bongars that Henry IV has entered into no peace negotiations with Spain (*aucun traicte de paix avec Roy d'Espagne*) and will neither conclude nor negotiate anything without alerting the German Protestant princes (*lesdictz Princes*). Instead, Sancy reveals in cipher that within days he is embarking on a secret mission to England and the Dutch Republic (*"un voyage en Angleterre et Holande pour les sommer de faire une ligue offensive et deffensive avec nous à laquelle nous appellerons touts les Princes d'Allemagne"*) — the exact mission that produced the **Treaty of Greenwich / Triple Alliance of May 1596**!
- **Lorraine, Benfeld, and La Fère (ff. 85v–86r):** Spain (*les Espagnols*) is making tempting offers to Duke Charles III of Lorraine (*au Duc de Lorraine*), and while France is weak Sancy advises concealing French resentment (*dissimuler le mescontentement*) and refraining from pressing Lorraine over the demolition of the fortress of **Benfeld** (*Benfeldt*, *ceste place demolie*). Yet if Henry IV takes **La Fère** (*La Fere*) and **Queen Elizabeth I and the Dutch States** (*la Royne d'Angleterre et les Estats des pays bas*) commit firmly, France will deliver **Strasbourg** (*delivrerons Strasbourg*) and its neighbors from that fear.
- **Mutinous Landsknechts (f. 86r):** Sancy gives a blistering account of the breakdown of discipline among Henry IV's German Landsknechts (*nos Lansquenets*): refusing to accept a lieutenant colonel (*[lieu]tenant colonel*) while their colonel is ill, they pillage the countryside for ten leagues around (*pillent et vollent tout*), refuse to hold muster (*faire monstre*), and leave fewer than thirty armored pikemen (*trente morions*) per company; Sancy blames captains of the Margrave of Baden — especially Schornstetter and Godfriedt von Rieppurg — and asks Bongars to get rid of Schornstetter.
- **Closing and postscript (f. 86v):** Sancy promises to push the Strasbourg Charterhouse settlement in Rome, sends the bishopric ratifications, and adds an autograph postscript that Captain Sage is carrying a table-cut diamond worth 500–600 écus from Henry IV to the Count of Mansfeld, and asking for immediate confirmation of Henry Balbany's death.

## Prior art

- **Contemporary key witnesses:** BnF Français 7131, f. 241r (original) and f. 259r (cleaned copy) preserve the cipher table in contemporary ink.
- **Satoshi Tomokiyo (*Cryptiana*, `bongars.htm`):** Catalogued BnF fr. 7131 ff. 241r and 259r as Bongars ciphers nos. 15 and 26, and mentioned Sancy's letter (`BnF fr. 7126, f. 85`) in a single parenthetical list of letters using no. 15, publishing no transcription, snippet, or reading of ff. 85r–86v.
- **No earlier full reading was found; we welcome corrections if an earlier reading is known.**

## Verification and blind second-reader check

- **Blind second reader (`work/readers.tsv`):** A second agent transcribed all 65 bare cipher segments (473 tokens) across ff. 85r–86r blind on 1-bit PNG strips (`<= 33 KB` each) with no access to `ff. 241r/259r`, `key.tsv`, or any plaintext. It blindly confirmed zero interlinear decipherment glosses across ff. 85r–86r and the autograph signature `SANCY` on f. 86v, and achieved **362/473 (76.5%) exact single-shape blind match**, **394/473 (83.3%) within its explicit multi-shape candidate lists**, and **447/473 (94.5%) exact base-digit/symbol agreement** (where remaining differences were faint dots or overbars). Five genuine blind catches were verified on zoomed crops and adopted into the settled transcription:
  1. `85r-15a`: `70.` (*peu*) in `70. 18 40` = *peuple* (replacing initial `74` *pu*);
  2. `85v-03`: dropping false-positive `30` (confirmed as cursive capital *B* in *Brunsuig*);
  3. `85v-16`: `=14 20` (*e-n*) in *en Angleterre* (replacing initial `34.` *en*);
  4. `86r-05b`: `=12` (*c*) in *craincte* (`29 16 31 23 20 =12 33`);
  5. `86r-08a`: `=18` (*i*) homophone in *conseil* (`40 =62 20 34 =18 22 66 pi_roy`).
- **Mechanical replay (`docs/_replay.py sancy1595 --check`):** **153/156 cipher words exact verbatim (98.1%)**, **3 marked emendations** (`a[u]` on `85r-26`, gutter-clipped `desdai[gne]` on `85v-35b`, `[lieu]tenant` on `86r-15`), **0 holes**, **0 unmarked differences**, and **0 added words**; on units, **471/473 exact (99.6%)**.
- **Statistical validation:**
  - `docs/_validate.py sancy1595 --model fr-1600-letters` (473 read tokens, 111 types, 4.26 tokens/type, 861 letters, polyphony `0.0`): reading `-1.960` vs random keys `-3.625` (**z = +11.2**, p = 0.005, n = 200) and shuffled refit `-2.452` (**z = +19.3**, n = 6, annealer power `-2.357`) — **verdict: `pass`**.
  - `control.py` (`fr-1600-letters`, order 4, N = 2,000 length-preserving permutations): real `-1.9532` vs null mean `-3.6186` (sd `0.1451`, max `-3.2114`, **z = +11.48**, `0/2000` exceed).

## Transcription doubts

- **85r-26 (`13 57 16 31 28 =42 37` -> `unir ad pape`):** The clerk omitted the overbar on `=28` (*u*), writing plain `28` (*d*) in `au Pape` — read: `unir a[u] Pape`; checked: image, decode, transcription.
- **85v-35b (`45 15 =34 =18` -> `desdai[gne]`):** At the far right edge of f. 85v, the final two or three letters after `45 15 =34 =18` (*de-s-da-i*) are tucked into the volume's binding gutter (`"il ne nous desdai[gne] un peu et ne s'en avantage tant qu'il pourra"`) — read: `desdai[gne]`; checked: image, decode, transcription.
- **86r-15 (`54 33 =41 20 14` -> `ijtenant`):** Adjacent-column slip in the `bi`–`ui` syllabary row on `f. 259r`: the clerk wrote `54` (*ij*) instead of `55` (*li*) for *lieutenant* before `=62 =56 38 22` (*colonel*) — read: `[lieu]tenant`; checked: image, decode, transcription.
- **86v dateline (`De Paris ce 23e decemb[re] 1595`):** The Roman numeral day before `decemb 1595` has `x` followed by tightly linked minims compatible visually with `xiiie`, `xiiiie`, `xviiie`, or `xxiiie` (the blind reader noted the minim ambiguity and misread cursive `decemb` as `d'avril`, ruled out by the cipher text's references to the upcoming start of 1596, the Siege of La Fère beginning Nov 1595, and the 1596 England-Holland mission) — read: `23e decembre 1595` (day numeral uncertain within mid/late December 1595); checked: image, decode, transcription.

## Remaining gaps

- **Binding-gutter clipping of final letters of `desdai[gne]` on f. 85v (`85v-35b`) and exact day numeral in mid/late December 1595 on f. 86v:** Blocker: **`needs-physical-access`**. On the digitized Gallica scan of f. 85v, the ending after `45 15 =34 =18` (*de-s-da-i*) sits inside the inner spine gutter; direct physical inspection of the bound folio would confirm the exact clipped digits and the exact Roman day numeral (`x...e decemb 1595`). All 65 bare cipher passages (155/156 fully visible cipher words = 99.4%, 156/156 with the contextually settled ending) are read.
