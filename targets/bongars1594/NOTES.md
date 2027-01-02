# Jacques Bongars to an unnamed royal envoy, Nuremberg, 15 February 1594 O.S.

> **Correction of 2 January 2027.** The plain French around the cipher, as first published here (PR #5341), had wrong words in it, and the mistake was ours. In one place two cipher signs had been taken for the plain word "des". See "Correction of 2 January 2027" below.

**Shelfmark:** Bibliothèque nationale de France, Département des Manuscrits, Français 7131, ff. 583r–583v (Gallica `ark:/12148/btv1b10509420g`, canvases 1176–1177).
**Key witnesses:** Original contemporary key sheet in the same volume, BnF Français 7131, f. 245r (canvas 503; Cryptiana "Bongars collection" no. 17) and its cleaned contemporary copy on f. 247r (canvas 507; Cryptiana no. 18).
**Dateline and signature (f. 583v):** *"De Nurenberg ce 15 de fevrier 1594 St. v. / Vostre tres obligé et obeissant serviteur"*, signed with a monogram that reads J B d B or B d B (**Jacques Bongars**). The leaf has several corrections by the writer: `ap` struck before `porteroit`, `vouloit` above struck `devoit`, `po^r` struck before `en esperance` (f. 583r), `ra` above `porter`, and a struck start before `venez` (f. 583v).
**Result:** **Read** — **142 of 145 cipher words (97.9%, 3 holes)** on the strict count (146/149 units exact = **98.0%**, 0 unmarked diffs in `docs/_replay.py`). Three marked words count as holes: declared key-sheet polyphony `[le Roy]` (`60` on f. 583r L11) and two scribal slips (`cle[r]ge` on f. 583r L15 and `[et]` for `te` on f. 583r L37). *(Secondary note: all **145 of 145 words (100.0%) are understood** in context.)*

## How the cipher works

The key sheet preserved on BnF Français 7131, f. 245r (no. 17) and cleanly recopied on f. 247r (no. 18) combines three layers:

1. **Two-homophone letter alphabet (`A`–`Z`, 22 letters):** Each letter has one graphic sign (`hn` = *a*, `3d` = *c*, `cd` = *e*, `al` = *n*, `cq` = *r*, `7x` = *s*, `ly` = *t*) and one plain two-digit figure (`12`–`32`, e.g. `23` = *a*, `18` = *c*, `12` = *f*, `14` = *l*, `29` = *n*, `20` = *o*, `21` = *r*, `26` = *s*, `25` = *t*, `28` = *u*, `31` = *x*).
2. **80-syllable numeric CV syllabary:** Arranged across 16 consonants (`b, c, d, f, g, h, j, l, m, n, p, qu, r, s, t, u`) and 5 vowels, alternating forward plain figures and reversed overlined figures:
   - `ba`–`ua` = `42`–`57` (`49` = *la*, `50` = *ma*, `51` = *na*, `53` = *qua*)
   - `be`–`ue` = `=57`–`=42` reversed (`=56` = *ce*, `=55` = *de*, `=54` = *fe*, `=53` = *gue*, `=52` = *he*, `=50` = *le*, `=48` = *ne*, `=46` = *que*, `=45` = *re*, `=44` = *se*, `=43` = *te*, `=42` = *ue*)
   - `bi`–`ui` = `58`–`73` (`59` = *ci*, `60` = *di*, `69` = *qui*, `70` = *ri*, `71` = *si*, `72` = *ti*)
   - `bo`–`uo` = `=73`–`=58` reversed (`=72` = *co*, `=61` = *ro*)
   - `bu`–`uu` = `74`–`89` (`76` = *du*)
3. **Diplomatic nomenclator:** Graphic and astronomical symbols for European rulers, German Protestant princes, Lorraine actors, and financial units (`eq` = *Waldenfels*, `ms` = *Electeur de Brandebourg*, `gm` = *Electeur Palatin*, `bx` = *Marquis d'Anspach*, `ot` = *Marquis de Durlach*, `po` = *Duc de Wirtenberg*, `pv` = *Administrateur de Strasbourg*, `lm` = *Duc de Lorraine*, `th` = *Cardinal de Lorraine*, `cr` = *l'Empereur*, `ct` = *le Pape*, `oo` = *cent*, `ml` = *mille*), plus overlined figures for Rhine and Lorraine cities (`=91` = *Strasbourg* through `=95` = *la Sarre*) and `41` / `60` for *le Roy*. Because `60` already served as *le Roy* in the pre-syllabary nomenclator, it appears on f. 247r both as *Le Roy* (`41. 60.`) and as syllabary *di* (`60`).

### Worked example (f. 583r, line 6)

```
Cipher:  =56  69   14  72  cd  29  25  =55  =50  =42  3d  =52  =55  =91
Key:     ce   qui  l   ti  e   n   t   de   le   ue   c   he   de   Strasbourg
Reading: ce qu'il tient de l'eueche de Strasbourg
```

## What was happening

In February 1594 (Old Style; 25 February 1594 N.S. — two days before Henry IV's coronation at Chartres), the **Strasbourg Bishops' War** (*Guerre des Évêques*, 1592–1604) was locked in a diplomatic stalemate between the Catholic claimant **Cardinal Charles of Lorraine** (`th`, backed by his father **Duke Charles III of Lorraine**, `lm`) and the Protestant **Administrator of Strasbourg, Johann Georg of Brandenburg** (`pv`, grandson of Elector Johann Georg of Brandenburg, `ms`).

Writing in haste from Nuremberg before heading to Frankfurt, Henry IV's resident agent in Germany **Jacques Bongars** reports a proposed financial buyout brokered through **Christoph von Waldenfels** (`eq`, councillor to Brandenburg-Ansbach):

- **The buyout proposal:** Elector Johann Georg of Brandenburg (`ms`) refuses war but will contribute money to Henry IV (`41`, `60`) if the King can induce Duke Charles III of Lorraine (`lm`) to cede his Strasbourg bishopric holdings to the Protestant Administrator (`pv`). Margrave **Georg Friedrich of Brandenburg-Ansbach** (`bx`) offers 200,000 florins from his house and promises to raise another 200,000 florins from the Elector Palatine (`gm`, Friedrich IV), Duke Friedrich I of Württemberg (`po`), Margrave Ernst Friedrich of Baden-Durlach (`ot`), and the city of Strasbourg (`=91`) — 400,000 florins payable over two years.
- **Bongars's skepticism:** Bongars warns that 400,000 florins is far too small to profit Henry IV or compensate Cardinal Charles of Lorraine (`th`), and doubts Duke Charles III will settle without the consent of the Pope (`ct`), Emperor Rudolf II (`cr`), and the local clergy (`cle[r]ge`).
- **Fallback to war & next moves:** Ansbach insists he is personally resolved on war if Lorraine balks, while Württemberg favors the settlement first; Ansbach asks Bongars to come to Strasbourg in fifteen days to meet the **Count of Mansfeld** (`le conte de Mansfelt`, who travelled to Nuremberg with Bongars and is carrying this letter to Württemberg to be forwarded), and begs the recipient — a senior French envoy expected at **Nancy** (`Nanci`) or in Lorraine for the Franco-Lorraine truce talks — to sound out Duke Charles III directly.

## Prior art

- **Contemporary key sheets:** BnF Français 7131, f. 245r (original) and f. 247r (cleaned copy) preserve the cipher table in contemporary ink.
- **Satoshi Tomokiyo (*Cryptiana*, `bongars.htm`):** Catalogued ff. 245r and 247r as Bongars ciphers nos. 17 and 18, tied f. 583 (dated 15 February 1594) to no. 17, read two short snippets (*"ce quil tient de le..."* and *"deux cent mille flori..."*), and explicitly noted that he could not read the signature.
- **Camille Desenclos and Marie-France Vial (2014):** Surveyed Bongars's diplomatic cipher archive in BnF Français 7125–7132.
- **Léon Anquez, *Henri IV et l'Allemagne* (1887):** Uses BnF Français 7131; searched during review and neither this letter nor `beaumont1603` was found there.
- **No earlier full reading was found; we welcome corrections if an earlier reading is known.**

## Verification and blind second-reader check

- **Blind second reader (`work/readers.tsv`):** A second agent transcribed all 37 enciphered manuscript lines (147 cipher tokens) across ff. 583r–583v blind on seven 1-bit PNG strips (`<= 33 KB` each) with no access to `ff. 245r/247r`, `key.tsv`, or any reading. It saw no interlinear decipherment and confirmed the Nuremberg dateline. It achieved **136/147 (92.5%) unambiguous single-shape blind agreement** and **147/147 (100.0%) agreement within its explicit multi-shape candidate lists**. Two blind catches were adopted into the settled transcription:
  1. `583r-37`: `po ly cd gm` — Bongars transposed `ly` (*t*) and `cd` (*e*), writing `te` where `et` was meant between *Duc de Wirtenberg* and *Electeur Palatin*;
  2. `583v-01`: `21` (rather than `cq`) for *r* in `guerre` (`=53 21 =45`), matching `583r-18`.
- **Later correction:** neither this reader nor we had noticed `cd 25` on f. 583r line 15: both had taken it for the plain word *des*. It was found on 2 January 2027, so these agreement figures cover 147 of the 149 signs.
- **Mechanical replay (`docs/_replay.py bongars1594 --check`):** **142/145 cipher words exact verbatim (97.9%)**, **3 marked holes** (`[le Roy]` for key-sheet polyphonous `60`, scribal omission `cle[r]ge`, scribal transposition `[et]` for `te`), **0 unmarked differences**; on units, **146/149 exact (98.0%)**.
- **Statistical validation:**
  - `control.py` (`fr-1600-letters`, order 4, N = 2,000 length-preserving permutations, scoring `60` uniformly at its primary value `di`): real `-2.2081` vs null mean `-2.6020` (sd `0.0754`, max `-2.3729`, **z = +5.22**, `0/2000` exceed).
  - `docs/_validate.py bongars1594` (`fr-1600-letters`, 149 tokens, 60 types, 2.48 tokens/type): real `-2.231` vs random keys `-2.597` (**z = +4.5**, p = 0.005); shuffled refit is **verdict: `underdetermined`** (z = -1.2) because 60 distinct sign types appear across only 149 tokens (2.48 tokens/type) with 15 multi-word nomenclator phrases, allowing a free refit to reassign long strings. The solution rests directly on the surviving contemporary key sheets ff. 245r and 247r together with the `z = +5.22` length-preserving permutation control.

## Transcription doubts

- **583r-11 (`60` after cancelled ink blot):** On the cleaned key sheet f. 247r, figure `60` is listed both as syllabary *di* and as an alternate code for *Le Roy* (`Le Roy — 41. 60.`). After `"apporteroit peu de profit a"` and a cancelled blot, the ink shows `60` (blind reader listed `=60/60/=50/50`) — read: `[le Roy]`; checked: image, decode, transcription.
- **583r-15 (`cd 25` = `et`):** these two signs stand close together and look like the word *des*; enlarged, they are the sign `cd` (*e*) and the figure `25` (*t*), as at the other places where these signs occur. The line reads *"du Pape, de l'Empereur et cle[r]ge du pays"*. Taken first for plain *des* — read: `et`; checked: image, decode, transcription.
- **583r-15 (`18 =50 17 cd` = `clege`):** The four signs decode mechanically to `c-le-g-e` (omitting *r* in *clergé*), with overline on `=50` noted as `=50/50` by the blind reader and confirmed on enlarged crop — read: `cle[r]ge`; checked: image, decode, transcription.
- **583r-37 (`ly cd` = `te`):** Blind reader caught that Bongars wrote `ly` (*t*) before `cd` (*e*) between `po` (*Duc de Wirtenberg*) and `gm` (*Electeur Palatin*), a one-letter transposition for *et* — read: `[et]`; checked: image, decode, transcription.
- **583r-12 (`ny` before `les offres`):** Visually resembles `29` (*n*) on the low-level strip (flagged by the blind reader), but enlarged crop confirms plain French `ny` matching the `ny` four words later (`"n'egaloit ny les offres de Waldenfels ny la recompense"`) — read: `ny` (plain French); checked: image, decode, transcription.

## Correction of 2 January 2027

**What was wrong.** The plain French around the cipher, as published here on 31 December 2026 (PR #5341), had not been copied from the page with care: some words were written from the sense, without a mark. Our check at the time covered the cipher signs; the clear text was not compared with the page. The mistake was ours.

**How it was corrected.** A reader who had not seen our text copied both pages from enlarged images, and each difference was settled on the image. This is an independent AI check; no person has compared the readings with the scans.

**How much.** Of about 620 clear words, 13 places differ: 6 in spelling only, 7 with a wrong word, none with a whole phrase that is not on the page.

| Leaf | Published | On the page |
|---|---|---|
| 583r | apporteroit | porteroit (*ap* struck out) |
| 583r | des (as plain French) | the cipher signs `cd 25` = et |
| 583r | tandis que nous negotieriez | tandis que vous negotieriez |
| 583r | pour hausser leurs sommes | pour hausser ladite somme |
| 583v | la bourse commence a me cesser | la bourse commence a me serrer |
| 583v | si davanture vous veniez | si davanture vous venez |
| 583v | J. d. b. | monogram J B d B or B d B |

**What it touched.** One wrong clear word touched the cipher: two cipher signs had been left out of the transcription because they were taken for the word *des*. They are now in `transcription.txt`, and the count goes from 141 of 144 words to **142 of 145** (97.9% both times). No cipher value was chosen from a wrong clear word.

## Remaining gaps

- Recipient identity (unnamed on f. 583r–v) - blocker: needs-physical-access; folio 583r–v is Bongars's retained draft or copy with no address leaf; the recipient is addressed only as *"Monsieur"* and expected at Nancy or in Lorraine during the February 1594 negotiations with Duke Charles III of Lorraine. On the strict count, 142 of 145 cipher words (97.9%) match verbatim with 3 marked holes (`[le Roy]`, `cle[r]ge`, `[et]`), and all 145 of 145 words are understood.
