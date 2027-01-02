# Nicolas de Harlay de Sancy to Jacques Bongars, Paris, 14 December 1595

> **Correction of 2 January 2027.** The plain French around the cipher, as first published here (PR #5349), was wrong in many places, and the mistake was ours. See the section "Correction of 2 January 2027" below. The cipher passages and their count (153 of 156 words) have not changed.

**Shelfmark:** Bibliothèque nationale de France, Département des Manuscrits, Français 7126, ff. 85r–86v (Gallica `ark:/12148/btv1b8571076p`, canvases 175–178).
**Contemporary clear copy in the same volume:** BnF Français 7126, ff. 140r–141r (canvases 285–287), the same letter in clear French in a secretary's hand, with a few cancelled words and small differences of wording, dated *"Du xv^e Decembre 1595"* on f. 141r and docketed *"[x]v^e dec[embre] / de Sancy / a Bongars"* in the top-left margin of f. 140r.
**Key witnesses:** Original contemporary key sheet BnF Français 7131, f. 241r (Gallica `ark:/12148/btv1b10509420g`, canvas 495; Cryptiana "Bongars collection" no. 15) and its cleaned contemporary copy BnF Français 7131, f. 259r (canvas 529; Cryptiana no. 26).
**Dateline, signature, and address (f. 86v):** *"De Paris ce xiiii^e decemb[re] 1595. / V^re humble et plus affectionné pour vou[s] servir, Sancy"*. The day on the sent letter has four strokes after the x: **14 December 1595**. The clear copy (f. 141r) is dated the 15th. Postscript of six lines in a more italic hand, lower left; signature of **Nicolas de Harlay, seigneur de Sancy**, Superintendent of Finance and diplomat of Henry IV; address: *"A Monsieur, Monsieur Bongars, residant pour le service du Roy en Allemagne"*.
**Result:** **Read** — **153 of 156 cipher words exact verbatim (98.1%, 3 strict holes)**, with **471/473 units exact (99.6%)**, **3 marked holes** (`a[u]` on `85r-26`, gutter-clipped `desdai[gne]` on `85v-35b`, `[lieu]tenant` on `86r-15`), and **0 unmarked diffs** in `docs/_replay.py`. Beside the contemporary clear copy in the same volume (**BnF fr. 7126, ff. 140r–141r**; PR #4889 rule), all three holes are directly confirmed verbatim (`unir au Pape` on f. 140r, `Il ne nous desdaigne ung peu` on f. 140v, `de lieu[tenant] Collonnel` on f. 140v; also `lieutenant-colonel` in Anquez 1887, p. 44), giving **156 of 156 words (100.0%)** beside the clear copy alongside the strict ciphertext-only count of **153/156 (98.1%)**. **Not a first break (`first_break: false`)**: the contemporary clear copy survives in the same volume (`ff. 140r–141r`) and an excerpt from `f. 140` was published by L. Anquez in 1887.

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

- **Money and the campaign of 1596 (f. 85r):** The account of what is owed to the Duke of Württemberg has just been settled and Captain Sage has left. Sancy is recovering from the illness that runs through France and leaves the next day for the army with the third month's pay of the king's German Landsknechts (*Lansquenets*); the fourth is provided for. If Germany does not pay the fifth, the need will be extreme at the beginning of 1596, because the people (*le peuple*) cannot pay the first quarter of the *taille* before 15 May. He asks that the **14,000 florins** of Ansbach be sent as soon as they are paid, and promises payment in May of the **12,000 florins** for which the Count is guarantor. Several of the principal councillors of the king (*principaulx conseillers du Roy*) push him to unite with the Pope (*se bien unir au Pape*), because the Protestant states of Christendom (*estatz protestans*) look on without helping.
- **The coming mission to England and Holland (f. 85v):** Sancy assures Bongars that there is no treaty of peace with Spain (*aucun traicte de paix avec Roy d'Espagne*) and that nothing will be concluded or negotiated without notice to the German princes (*lesdictz Princes*). He is about to make within a few days *"un voyage en Angleterre et Hollande pour les sommer de faire une ligue offensive et deffensive avec nous à laquelle nous appellerons touts les Princes d'Allemagne"*. His embassy to England in 1596 led to the treaty of Greenwich (May 1596). He also gives orders about money: **20,000 florins** from the Elector Palatine, 14,000 from Ansbach, 12,000 owed to the Count, and 14,500 [écus] owed to Balbany and Calendrin.
- **Lorraine, Benfeld and La Fère (ff. 85v–86r):** The Spaniards (*les Espagnols*) make great offers to the Duke of Lorraine (*au Duc de Lorraine*). Sancy advises hiding the discontent (*dissimuler le mescontentement*) and not pressing the duke now over **Benfeld** (*Benfeldt*), which is not yet demolished (*cette place demolie*). If the king takes **La Fère** and the Queen of England and the Dutch States (*la Royne d'Angleterre et les Estats des pays bas*) take a good resolution, France will deliver **Strasbourg** and its neighbours from this fear.
- **The Landsknechts (f. 86r):** There is no command among them, because they would not accept a lieutenant colonel (*[lieu]tenant colonel*), and their colonel is ill. They plunder the country for **six** leagues around (*pillent et vollent tout le pais à six lieues à la ronde*) and say they are not obliged to hold a muster (*faire monstre*). Sancy does not think that there are thirty morions (helmets) in any company, for the soldiers have all thrown them away, even the pikemen. The disorders come from the captains of the Margrave of Baden, especially Schornstetter, whom Godfriedt and another captain [Richsslesben / Richslesben] follow; he asks Bongars to rid him of Schornstetter.
- **Closing and postscript (f. 86v):** Sancy is working on the matter of the Charterhouse of Strasbourg, for which Rome gives good hope. He sends the ratification of what he did for the bishopric, and with it that of the treaty of Durlach, which Bongars is to have delivered to the Margrave. Captain Sage carries a table-cut diamond of **1,500 to 1,600 [écus]** from the king for the Count of Mansfeld. Sancy has heard that Henry Balbany is dead and asks for news of it at once.

## Prior art and comparison with BnF fr. 7126, ff. 140r–141r

- **Contemporary clear copy (BnF Français 7126, ff. 140r–141r, canvases 285–287):** A complete contemporary copy of the same letter in clear French stands later in the same volume (like ff. 134 and 136). It has a few cancelled words and differs from the sent letter in small ways: *"avecq luy"* (sent: *avec le Roy*), *"ou j'ay laissé"* (sent, in cipher: *ou il laisse*), *"l'Espagnol"* (sent: *Roy d'Espagne*), *"tous les Princes voisins du Rhin"* (sent: *ses voisins*), the added words *"et n'y a comme dict est aulcun commandement"*, and a shorter postscript. Its date is *"Du xv^e Decembre 1595"*, one day later than the sent letter. Two differences that this file named before (*se bien unir* against *se unir*, *six lieues* against *dix lieues*) do not exist: both leaves have *bien* and *six*. The copy confirms the three holes of the cipher:
  - `85r-26`: f. 140r has **`se bien unir au Pape`** (`a[u]`);
  - `85v-35b`: f. 140v has **`Il ne nous desdaigne ung peu`** (`desdai[gne]`, lost in the binding);
  - `86r-15`: f. 140v has **`de lieu[tenant] Collonnel`** (`[lieu]tenant`).
- **L. Anquez (1887), p. 44:** Léonce Anquez, *Henri IV et l'Allemagne d'après les mémoires et la correspondance de Jacques Bongars* (Paris: Hachette, 1887), p. 44, already printed part of the Landsknechts passage from `f. 140` (`"nul commandement parmi eux ... lieutenant-colonel ... Ils pillent et volent tout le pays ... trente morions"`), citing `fr. 7126, f. 140` (with date scanned/printed as `6 décembre 1595`; f. 141r itself has `Du xv^e Decembre 1595`).
- **Contemporary key witnesses:** BnF Français 7131, f. 241r (original) and f. 259r (cleaned copy) preserve the cipher table in contemporary ink.
- **Satoshi Tomokiyo (*Cryptiana*, `bongars.htm`):** Catalogued BnF fr. 7131 ff. 241r and 259r as Bongars ciphers nos. 15 and 26, and mentioned Sancy's letter (`BnF fr. 7126, f. 85`) in a single parenthetical list of letters using no. 15, publishing no transcription, snippet, or reading of ff. 85r–86v.
- **First-break status (`first_break: false`):** Because the letter survives in full in clear French on `ff. 140r–141r` and part of it was published by Anquez (1887, p. 44), this is **not** a first break. Our cipher reading of `ff. 85r–86v` was produced independently from the contemporary key sheets (`fr. 7131 ff. 241r, 259r`) before `ff. 140r–141r` and Anquez (1887) were pointed out in review and compared side by side.

## Verification and blind second-reader check

- **Blind second reader (`work/readers.tsv`):** A second agent transcribed all 65 bare cipher segments (473 tokens) across ff. 85r–86r blind on 1-bit PNG strips (`<= 33 KB` each) with no access to `ff. 241r/259r`, `key.tsv`, or any plaintext. It blindly confirmed zero interlinear decipherment glosses across ff. 85r–86r and the autograph signature `SANCY` on f. 86v, and achieved **362/473 (76.5%) exact single-shape blind match**, **394/473 (83.3%) within its explicit multi-shape candidate lists**, and **447/473 (94.5%) exact base-digit/symbol agreement** (where remaining differences were faint dots or overbars). Five genuine blind catches were verified on zoomed crops and adopted into the settled transcription:
  1. `85r-15a`: `70.` (*peu*) in `70. 18 40` = *peuple* (replacing initial `74` *pu*);
  2. `85v-03`: dropping false-positive `30` (confirmed as cursive capital *B* in *Brunsuig*);
  3. `85v-16`: `=14 20` (*e-n*) in *en Angleterre* (replacing initial `34.` *en*);
  4. `86r-05b`: `=12` (*c*) in *craincte* (`29 16 31 23 20 =12 33`);
  5. `86r-08a`: `=18` (*i*) homophone in *conseil* (`40 =62 20 34 =18 22 66 pi_roy`).
- **Mechanical replay (`docs/_replay.py sancy1595 --check`):** **153/156 cipher words exact verbatim (98.1%, 3 strict holes)**, **3 marked items** (`a[u]` on `85r-26`, gutter-clipped `desdai[gne]` on `85v-35b`, `[lieu]tenant` on `86r-15`), **0 unread**, **0 unmarked differences**, and **0 added words**; on units, **471/473 exact (99.6%)**. All three strict holes are confirmed verbatim by the contemporary clear copy `ff. 140r–141r` (156/156 = 100.0% beside the clear copy under PR #4889).
- **Statistical validation:**
  - `docs/_validate.py sancy1595 --model fr-1600-letters` (473 read tokens, 111 types, 4.26 tokens/type, 861 letters, polyphony `0.0`): reading `-1.960` vs random keys `-3.625` (**z = +11.2**, p = 0.005, n = 200) and shuffled refit `-2.452` (**z = +19.3**, n = 6, annealer power `-2.357`) — **verdict: `pass`**.
  - `control.py` (`fr-1600-letters`, order 4, N = 2,000 length-preserving permutations): real `-1.9532` vs null mean `-3.6186` (sd `0.1451`, max `-3.2114`, **z = +11.48**, `0/2000` exceed).

## Transcription doubts

- **85r-26 (`13 57 16 31 28 =42 37` -> `unir ad pape`):** The clerk omitted the overbar on `=28` (*u*), writing plain `28` (*d*) in `au Pape` (confirmed as `unir au Pape` on the contemporary clear copy `f. 140r`) — read: `unir a[u] Pape` (counted as 1 strict hole); checked: image, decode, transcription, clear copy `f. 140r`.
- **85v-35b (`45 15 =34 =18` -> `desdai[gne]`):** At the far right edge of f. 85v, the final two or three letters after `45 15 =34 =18` (*de-s-da-i*) are tucked into the volume's binding gutter (`"il ne nous desdai[gne] un peu et ne s'en avantage tant qu'il pourra"`), now confirmed verbatim as `Il ne nous desdaigne ung peu` on the contemporary clear copy `f. 140v` — read: `desdai[gne]` (counted as 1 strict hole); checked: image, decode, transcription, clear copy `f. 140v`.
- **86r-15 (`54 33 =41 20 14` -> `ijtenant`):** Adjacent-column slip in the `bi`–`ui` syllabary row on `f. 259r`: the clerk wrote `54` (*ij*) instead of `55` (*li*) for *lieutenant* before `=62 =56 38 22` (*colonel*), confirmed by `de lieu[tenant] Collonnel` on `f. 140v` and `lieutenant-colonel` in Anquez (1887, p. 44) — read: `[lieu]tenant` (counted as 1 strict hole); checked: image, decode, transcription, clear copy `f. 140v`.
- **86v dateline:** the day on the sent letter is `xiiii^e`, four strokes after the x, in both blind copies of 1 January 2027 and on the enlarged image. This file first had 23, then 15 after the clear copy; both were wrong for the sent letter. The clear copy (f. 141r) is dated `xv^e` — read: `14 decembre 1595` for the sent letter; checked: image (f. 86v and f. 141r).
- **Doubtful words of the clear French:** `[preignantes / priegnantes]` and `[unir / unis]` (ff. 85r, 85v); the letters after `doubter` at the gutter of f. 85v (the clear copy has *"que cependant que nous voyant"*); the captain's name `[Richsslesben / Richslesben]` (the copy has *"Richslesben"*) and `[doppelzolkern / doppelzollern]` (f. 86r), which the translation takes as *Doppelsöldner*, men on double pay. The sign after `v^c` (f. 85v) and `xvi^c` (f. 86v) is a money sign, taken as écus. The raised sign after the numerals `xiiii`, `xii` and `xx` is taken as *mille*. The verb of *"Priant dieu vous [avoir] sur ce"* is missing on the page.

## Correction of 2 January 2027

**What was wrong.** The plain French between the cipher passages, as published here on 31 December 2026 (PR #5349), had not been copied from the page with care. Words that had not been read were filled in with what seemed to fit, without a mark. Our check at the time covered the cipher signs and only a few lines of the clear text; it found one slip there and did not go on to compare the rest with the page. The mistake was ours.

**How it was corrected.** Two readers who had not seen our text each copied all four pages from enlarged images. They agree on every sum, date and name and on practically every word. Each difference from our text was then settled on the image, and the clear copy on ff. 140r–141r was used as a check only. This is an independent AI check; no person has compared the readings with the scans.

**How much.** Out of about 1,600 words, 125 places differ: 63 in spelling only, 50 with a wrong, missing or added word, 8 phrases that are not on the page at all, and 4 phrases that had been left out. The most serious:

| Leaf | Published | On the page |
|---|---|---|
| 85r | cent mille florins d'Ansbach; cent mille florins (the Count) | xiiii^m (14,000); xii^m (12,000) |
| 85v | cinquante mille (Palatine); cent mille (Ansbach); cinquante mille (the Count) | xx^m (20,000); xiiii^m (14,000); xii^m (12,000) |
| 85v | (left out) | de xiiii^m v^c [escus] (14,500, owed to Balbany and Calendrin) |
| 85r | mais qu'ils baillent la main ... qu'ils ont envie de conserver la religion | qu'il ha sur les bras ... qu'ilz sont unis de quelque intelligence |
| 86r | à dix lieues | à six lieues |
| 86r | leur ont tous osté | les ont tous jectez |
| 86r | Godfriedt de Rieppurg l'anime | Godfriedt et [Richsslesben / Richslesben] le suivent |
| 86r | pour m'en faire l'advance | pour mes enfans l'argent |
| 86v | si je ne vay en cour; je les exhorte | si je ne vay en Angleterre; je les en sortiray |
| 86v | celle du comte de Durlach que je feray | celle du traic[té] de Durlach que vous ferez |
| 86v | ce 15e decembre | ce xiiii^e decembre (14) |
| 86v | de cinq cents à six cents escus | de xv a xvi^c [escus] (1,500 to 1,600) |

**What it touched.** No wrong clear word had been used to choose a cipher value, to divide a cipher word or to fill a hole, and the count is unchanged (153 of 156). It did touch the date of the letter, the sums, the summary of the contents and the comparison with the clear copy; all of these are corrected here, in `reading.md`, `translation.md` and `profile.json`.

## Remaining gaps

- **Three strict ciphertext holes (`a[u]` on `85r-26`, gutter-clipped `desdai[gne]` on `85v-35b`, and `[lieu]tenant` on `86r-15`; strict count 153/156 = 98.1%):** Blocker: **`needs-physical-access`**. On `85v-35b`, the ending after `45 15 =34 =18` (*de-s-da-i*) sits inside the inner spine gutter on the Gallica scan; on `85r-26` and `86r-15`, the sent enciphered copy contains two clear scribal slips (missing overbar on `=28` -> `28` *d*; adjacent syllabary entry `54` *ij* for `55` *li*). Direct physical inspection of `f. 85v` would confirm the clipped digits in the gutter, while the intended French words for all three holes are already independently verified by the contemporary clear copy in the same volume (`BnF fr. 7126, ff. 140r–141r`: `unir au Pape`, `desdaigne`, `lieu[tenant] Collonnel`), giving 156/156 (100.0%) beside the clear copy under PR #4889.
