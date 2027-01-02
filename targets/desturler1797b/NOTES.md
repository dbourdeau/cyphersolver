# De Sturler (Berlin / Potsdam) to the Batavian Committee of Foreign Affairs, 1797 Five-Layer Book Cipher ("System B", Dispatches N° 11, N° 12, N° 22, and S.R. 7 October 1797)

**Status:** Already solved in period (faint contemporary pencil/ink interlinear glosses by a 1797 Hague Foreign Affairs clerk, visible on native-3000px scans). This package transcribes the surviving 1797 physical key sheets in Nationaal Archief `2.01.08 inv. 252` (scans `0348` and `0350`), identifies the previously unnamed printed book-cipher dictionary as **Pieter Marin / Jean Holtrop, *Dictionnaire portatif, en deux parties: I. François et Hollandois*, 9th ed., Vol. I (Dordrecht: Abraham Blussé & Fils, 1786)** (exact French-Dutch companion volume to Breukelman's 1787 Vol. II), provides diplomatic blind-double-transcribed editions and deterministic mechanical replay of four complete June–October 1797 dispatches (`inv. 253`, scans `0456R`, `0454R`, `0475R`–`0476L`, `0477R`; `231/231` tokens have a key value, `221/231 = 95.7%` strictly clean counting `10` scribal slips as holes, `replay.json`: `222/231 = 96.1%` exact with `0` unmarked differences; recounted on 1 January 2027, see `## Recount of the dictionary numbers`), runs four non-circular external-corpus permutation controls (`z = +5.40` to `+7.42`, `p = 0.0005`), and supplies English translations. Companion to De Sturler's earlier 1796–April 1797 system in sibling target `desturler1797`.

**Human role:** No person has compared the transcriptions or readings with the scans.

---

## Sources & Archival Provenance

See `sources.tsv` for exact Nationaal Archief open IIIF 3000px URLs, Google Books reference, and raw SHA-256 digests of every source used here (images and dictionary PDF kept locally and not redistributed).

- **Surviving physical key sheets (`NL-HaNA 2.01.08 inv. 252`, scans `0348` and `0350`):** Downloaded via Nationaal Archief open IIIF at native 3000px resolution. Scan `0350` holds the 33-entry 3-homophone Berlin court nomenclator (`1`–`99`) and agreed cover addresses (`Mr Silvain`, `Madame du Verger`, `Mr Barbison`); scan `0348` is the overlaid slip holding the 43-sign French grammar/function shorthand table, the 10-sign digit-to-letter cipher (`1=L`..`0=M`), and the 2-column 1797 homophonic spelling table (`1`–`79`). Neither sheet names the printed dictionary used for the `page.line` / `page.2.line` book cipher.
- **Identified printed book-cipher dictionary:** Pieter Marin / Jean Holtrop, *Dictionnaire portatif, en deux parties: I. François et Hollandois*, 9th ed., Vol. I (Dordrecht: Abraham Blussé & Fils, 1786; 1,060 pp.; public-domain scan Google Books `x19iJYgiVxoC`). Of the 91 different book numbers in the four dispatches, 83 give in this printing the word the sentence wants (three of them in a neighbouring form: *Déclaré*, *Ministère* and *Adopté*); the other 8 are one-off slips of count or a missing point (see `## Remaining gaps`).
- **Four cipher dispatches (`NL-HaNA 2.01.08 inv. 253`):** Downloaded via Nationaal Archief open IIIF at native 3000px resolution:
  1. `dispatch-no11-0456R`: Dispatch `N° 11`, Berlin, 18 June 1797, received 26 June 1797 (`0456` recto; 94 cipher tokens).
  2. `dispatch-no12-0454R`: Dispatch `N° 12`, Berlin, 20 June 1797, received 26 June 1797 (`0454` recto; 50 cipher tokens).
  3. `dispatch-no22-0475R-0476L`: Dispatch `N° 22`, Potsdam, 22 August 1797, received 29 August 1797 (`0475` recto and `0476` verso; 25 cipher tokens).
  4. `dispatch-sr07oct-0477R`: Secret Report (`S.R.`), Berlin, 7 October 1797, received 13 October 1797 (`0477` recto; 62 cipher tokens).

---

## Prior-Art Check

A 1797 Hague Foreign Affairs clerk penciled or inked interlinear decipherment glosses across all four dispatches on `inv. 253` scans `0456R`, `0454R`, `0475R`–`0476L`, and `0477R`, so the messages were already read in their own time (`outcome.class: "already solved"`). Across Cyphersolver targets (where `bourdeaux1799` covers only chargé d'affaires Etienne Bourdeaux's Dutch legation code and sibling `desturler1797` covers De Sturler's earlier 1796–April 1797 nomenclator/spelling system), open and closed pull requests, issues, DECODE, H. T. Colenbrander's *Gedenkstukken der Algemeene Geschiedenis van Nederland van 1795 tot 1840*, Karl de Leeuw's *Cryptology and Statecraft in the Dutch Republic* (2000), Graeme Callister's 2013 York PhD thesis, and web searches, no modern transcription, key edition, Marin-1786 Vol. I attribution, or published reading of De Sturler's System B was found; we welcome corrections if an earlier reading is known.

---

## How the Cipher Works

Between May and October 1797, De Sturler replaced his 1796 cover-name booklet (`desturler1797`) with a compact five-layer system combining four manuscript key tables (`inv. 252`, scans `0348` and `0350`) and an unnamed printed French-Dutch dictionary:

1. **Layer 1 — Marin & Holtrop 1786 Vol. I Book Cipher (`[B:page.n]` or `[B:page.2.n]`):** Un-underlined numeric references pointing to the `n`-th indented French headword in column 1 (`page.n`) or column 2 (`page.2.n`) of Pieter Marin / Jean Holtrop, *Dictionnaire portatif: I. François et Hollandois*, 9th ed., Vol. I (Dordrecht, 1786). Dictionary headwords are cited in base/lemma form (`Partir`, `Rester`, `Heure`, `Homme`), and De Sturler even encodes `Pyrmont` as a two-entry rebus (`720.2.7 Pire` + `585.5 Mont` on `N12_L03`). A smoking-gun proof that both De Sturler and the 1797 Hague clerk held this exact 1786 printing is `N11_L14`, where De Sturler wrote `980.2` (Marin 1786 p. 980 col. 1 #2 = `Titrer`) in *"presque `980.2` Foible"* and the clerk mechanically looked up `980.2` and wrote `titer` above it.
2. **Layer 2 — Berlin Court 3-Homophone Nomenclator (`[N:code]`, `inv. 252` scan `0350`):** 33 diplomatic figures and states assigned three homophones each across `1`–`99` (often double-underlined in dispatches, e.g. `le Roi de Prusse = 10, 17, 24`; `Haugwitz = 3, 11, 18`; `Lucchesini = 7, 22, 23`; `le Prince Henri = 26, 33, 40`; `le Prince Royal = 28, 35, 42`; `Caillard = 48, 53, 58`; `l'Empereur = 62, 68, 74`; `l'Empereur de Russie = 63, 69, 75`; `la France = 66, 72, 78`; `Georges III = 81, 88, 95`; `le Landgrave de Hesse = 83, 90, 97`).
3. **Layer 3 — 1797 Two-Column Homophonic Spelling Table (`[S:...]`, `inv. 252` scan `0348`):** Single-underlined dot-separated numbers `1`–`79` mapping 24 letters (`i/j` merged at `8/18`, `u/v` merged at `30/70`, `w` separate at `33/73`) to two homophones each in four disjoint blocks (`a..i` `+10`: `5/15`..`8/18`; `k..q` `+30`: `20/50`..`25/55`; `r..t` `+20`: `42/62`..`46/66`; `u/v..z` `+40`: `30/70`..`39/79`). Used for proper names (`potsdam`, `lille`, `suede`, `brounswyk`, `finkenstein`, `elgin`, `hanovre`, `baliviere`, `schulz`, `touwenzien`) and short French words (`de`, `ne`, `et`, `ses`, `un`, `bon`, `du`, `ici`).
4. **Layer 4 — French Grammar & Function Shorthand (`[G:...]`, `inv. 252` scan `0348`):** 43 geometric and planetary glyphs for frequent function words (`Γ = la`, `F = le`, `E = est`, `┐ = ce`, `♁ = que`, `≡| = il`, `= = du`, `▽ = de`, `[|] = pour`, `[||] = pres`, `ɸ = pas`, `⊗ = se`, `φ = si`, `×-bar = avec`, `×4 = tres`, `|||| = au`).
5. **Layer 5 — Digit-to-Letter Numeral Cipher (`[D:...]`, `inv. 252` scan `0348`):** Maps `1=L, 2=P, 3=D, 4=N, 5=S, 6=Q, 7=A, 8=F, 9=G, 0=M` for plaintext numbers (`P` = `2` in `2 Heure` on `N11_L04` and `N11_L05`; `QM` = `60` in `60 Mille Homme` on `SR_L11`).

### Worked line (`SR_L11`, scan `0477R`, combining four layers in one line)

Ciphertext line:
`[N:68], [G:il] [B:337.2.6] - [B:545.2] - [B:205.3] [D:QM] [B:573.2] - [B:439.8] [G:au]`

- `68` (Layer 2, `0350`: `62. 68. 74`) -> **`l'Empereur`**
- `≡|` (Layer 4, `0348`) -> **`il`**
- `337.2.6` (Layer 1, Marin 1786 p. 337 col. 2 #6) -> **`Faire`**
- `545.2` (Layer 1, Marin 1786 p. 545 col. 1 #2) -> **`Marcher`**
- `205.3` (Layer 1, Marin 1786 p. 205 col. 1 #3) -> **`D'abord`**
- `Q.M.` (Layer 5, `0348`: `Q=6`, `M=0`) -> **`60`**
- `573.2` (Layer 1, Marin 1786 p. 573 col. 1 #2) -> **`Mille`**
- `439.8` (Layer 1, Marin 1786 p. 439 col. 1 #8) -> **`Homme`**
- `||||` (Layer 4, `0348`) -> **`au`** (continuing into `SR_L12`: `905.2.3 Secours`)

Result: *"l'Empereur, il Faire Marcher D'abord 60 Mille Homme au Secours..."* ("the Emperor [Francis II], he will march 60,000 men at once to his aid...").

---

## What Was Happening

Between June and October 1797, covert Batavian correspondent **De Sturler** reported from Berlin and Potsdam on the final months of **King Frederick William II of Prussia** (who died on 16 November 1797) and the diplomatic realignment surrounding the Franco-Austrian peace negotiations (preliminaries of Leoben leading to the Treaty of Campo Formio, 17 October 1797) and Anglo-French talks at Lille (`NL-HaNA 2.01.08 inv. 253`):

- **June 1797 (`N° 11`, 18 June; `N° 12`, 20 June):** As the King's health collapsed (a courier rushed to Paris for a physician; Ottoman envoy Ali Aziz Efendi's audience lasted only minutes), **Prince Henry** (`26/33/40`) and the **Crown Prince** (`28/35/42`, future Frederick William III) unsuccessfully urged the King not to travel to the Pyrmont spa (`Pire-Mont`, `pirmont`), where his mistress **Countess Lichtenau** (née Wilhelmine Rietz, `ritz`) waited with **Abbé Balivière** (`baliviere`). Only aging cabinet minister **Finckenstein** (`finkenstein`) remained in Berlin, embarrassing French envoy **Antoine Bernard Caillard** (`53/58`), while British envoy **Lord Elgin** (`elgin`, cover name *Walter Douglas*) misled **Count Haugwitz** (`11/18`) and Caillard via Hamburg before reappearing in Berlin.
- **August 1797 (`N° 22`, Potsdam, 22 August):** De Sturler returned from Pyrmont to report Swedish King **Gustav IV Adolf**'s hasty visit, Prussian diplomat **Girolamo Lucchesini**'s (`23`) intrigue en route to the Low Countries and **Lille** (`lille`), Berlin's alarm at news of Austro-French peace (`Paix de l'Empereur avec la France`), a projected northern alliance between **George III** (`88`), **Tsar Paul I** (`63`), **Prussia** (`17`), and **Sweden** (`suede`) drawing in the **Landgrave of Hesse-Kassel** (`83`) — confirmed to De Sturler by the **Duke of Brunswick** (`brounswyk`, `Duc`) — and **Louis XVIII** refitting his campaign equipage at Gotha.
- **October 1797 (`S.R.`, 7 October):** De Sturler judged the King could not live eight days; the Crown Prince (`28/42`) prepared for the succession, intending to retain **Haugwitz** (`3/11`), uphold Prussian neutrality, and summon Haugwitz's brother-in-law **Tauentzien** (`touwenzien`), whom De Sturler rated favorable to the Batavian Republic. Meanwhile, **Tsar Paul I** (`63`) warned that if war resumed against Austria (`68`), Russia would march **60,000 men** (`QM 573.2 439.8`) to Austria's aid.

---

## Counts & Verification

- **Double transcription & zoom reconciliation (`work/readers.tsv`):** All five manuscript pages (`0456R`, `0454R`, `0475R`–`0476L`, `0477R`) were downloaded at native 3000px and sliced into 20 crisp 1-bit B&W strips (`<= 9.5 KB` each). Pass 1 and two blind Pass 2 readers over opaque strip copies (`b01.png`–`b20.png`) were reconciled line by line with targeted native-3000px zooms, keeping faint contemporary 1797 clerk glosses strictly separate from the ink ciphertext.
- **Mechanical replay (`decode.py --check` & `docs/_replay.py desturler1797b --check`):**
  - `decode.py --check`: all **`231 / 231`** cipher tokens have a value in `key.json`.
  - `docs/_replay.py desturler1797b --check`: **`words 231: exact 222 (96.1%)`**, `marked 9`, **`unmarked 0 (0.0%)`**, `dropped 0`, `unread 0`, `open codes 0`, `added 0`, `result: reproduces (every difference marked)`. (`980.2` *Titrer* is exact in the replay, because the reading keeps the key's word in brackets, but is a hole in the strict count.)
  - **Strict word-count rule (all `10` scribal slips, including the literal lookup `980.2 = Titrer`, count as holes):** **`221 / 231` (`95.7%`)** across the four dispatches (`N° 11`: `88/94 = 93.6%`, `6` holes; `N° 12`: `49/50 = 98.0%`, `1` hole; `N° 22`: `24/25 = 96.0%`, `1` hole; `S.R.`: `60/62 = 96.8%`, `2` holes).
  - **Count from the image alone, before the key and the sentence settle doubtful digits:** `199 / 231` (`86.1%`): the `221` read tokens less the `22` doubtful ones listed in `## Transcription doubts`.
- **Non-circular negative controls (`control.py`):** Evaluated solely with external repository language resources (`lang/lm.py` `fr-1600-letters`, `lang/lexicons/fr.json.gz`, and `lang/corpora.py` `fr-henri4`, 2,000 random trials, seed `17970618`, zero target-derived word lists):
  - Layer 3 spelling runs alone (38 runs, 24 homophone pairs): `true = -3.5546` vs null mean `-6.7386` (sd `0.5173`), **`z = +6.15`** (`0/2000 >= true`, `p = 0.0005`).
  - Layer 3 spelling in sentence context (23 lines): `true = -3.2569` vs null mean `-3.7752` (sd `0.0914`), **`z = +5.67`** (`0/2000 >= true`, `p = 0.0005`).
  - Layer 4 grammar shorthand word-bigrams (`fr-henri4`, 17 signs, 85 pairs, 57 attested): `true = -655.48` vs null mean `-827.61` (sd `31.89`), **`z = +5.40`** (`0/2000 >= true`, `p = 0.0005`).
  - Layer 1 Marin 1786 book-cipher word-bigrams (`fr-henri4`, 91 codes, 144 pairs, 58 attested): `true = -1413.99` vs null mean `-1638.48` (sd `30.25`), **`z = +7.42`** (`0/2000 >= true`, `p = 0.0005`).
  - External `lang/lexicons/fr.json.gz` coverage on Marin book-cipher words: `95 / 103` (`92.2%`).

---

## Recount of the dictionary numbers (1 January 2027)

All 91 different book numbers were counted again by eye on the page images of the 1786 printing, from the first indented headword of the column, and a second time by independent readers who were given the numbers without the key (the lines flush with the margin are not counted; indented reflexive entries such as *s'en aller*, entries marked † and repeated headwords are). The two counts agree on every number but one: `205.3` is *D'abord* when the article on the letter D at the head of the page is counted as entry 1, and *Dace* when it is not; the word is used three times and only *D'abord* fits. The column of `678.2.1` *Pas* was cut off in the second readers' image; the later check (below) counted it and agrees.

- **Eight key values were wrong and are corrected:** `24.22` Aller → *Allegre*, `25.4` Alliance → *Allaire*, `60.15` Aussitôt → *Auspicine*, `213.12` Déclarer → *Déclaré*, `324.2.4` Eventer → *Éventement*, `575.8` Ministre → *Ministère*, `731.2` Plus → *Pluriel*, and `477.2.10` Intelligiblement → *Intelligemment* (taken out of the key, because the dispatch has `437.2.10`). Four of them (`24.22`, `25.4`, `60.15`, `731.2`) had been given the word the sentence wants instead of the word the number points to; they are slips of De Sturler's and now count as holes. `324.2.4` was already a hole.
- **Three numbers count as read in a neighbouring form:** *Déclaré* for *déclarer* (`a fait Déclaré Hier que`), *Ministère* for *ministre* (`de tous les Ministère de Cabinet`, where the 1797 clerk also wrote *ministères*) and *Adopté*, where the clerk wrote *adoptera* and `13.2.26` is *Adopter*. Without these three the strict count is `218/231` (`94.4%`).
- **Eight readings of the manuscript were wrong and are corrected on the 3000px scans:** `N11_L04` box without divider → box with a faint divider (*pour*); `N11_L06` corner with one bar → two bars (*qui*); `N11_L13` `26.14` → `26.15` (*n'a*); `N11_L14` two bars → three bars (*il*); `N12_L06` `26.27.15` → `26.37.15` (*n'y a*); `SR_L03` `10` → `17` (the same person); `SR_L06` `12.2.25` → `13.2.25` (*Adopté*; `13.2.26` is *Adopter*); `SR_L10` `477.2.10` → `437.2.10` (*Hier*). Seven of these had been counted as slips of De Sturler's (`SR_L03` was not). Two of the eight are ambiguous on the image and are settled by context: `37` on `N12_L06`, where `27` is the better shape, and the box on `N11_L04`, whose divider is a faint broken line. Those that the image alone does not settle are listed below.
- **Strict count before and after:** `218/231` (`94.4%`) → `221/231` (`95.7%`): seven tokens gained from the manuscript, four lost in the dictionary.
- **Independent AI check (1 January 2027):** a separate AI reader, who had not made the recount, read the eight changed signs and 20 unchanged ones on the scans before seeing our values, and counted 22 dictionary places by eye. The image supports the new value at six of the eight signs (`17`, `il`, `437`, `26.15`, `qui`, `13`) and allows both the old and the new value at the two named above. The first choice equals the transcription at all 20 unchanged signs, and all 22 dictionary places agree. The strict count `221/231` was reproduced. The image-only figure was checked as arithmetic only; its `22` tokens were not all read again. The clerk's gloss was visible on the page during the check. No person has compared the readings with the scans.

---

## Transcription doubts

- `955.2.17` (`SR_L05`, scan `0477R`) - read: 955.2.17 (Système); checked: image, decode, transcription; Pass 2 flagged `955.2.14|17`, while native-3000px zoom shows De Sturler's crossed `7` matching `590.7` directly above and Marin 1786 p. 955 col. 2 entry #17 is `Système`.
- `17` (`SR_L03`, `chez 17`, scan `0477R`) - read: 17 (le Roi de Prusse); checked: image, decode, transcription; the ink is pale and the second digit allows 7 or 9 (first transcribed as `10`); `10` and `17` are both `le Roi de Prusse` in `inv. 252` scan `0350`, `19` is `la Reine de Prusse`, and the 1797 clerk gloss reads `le Roi de Prusse`.
- `17` (`N11_L04`, `avec le 17`, scan `0456R`) - read: 17 (le Roi de Prusse); checked: image, decode, transcription; a second reader allowed 7 or 9; `19` (`la Reine de Prusse`) does not fit the masculine `le` before it or the man who is to be persuaded not to leave.
- `box1` (`N11_L04`, after `17`, scan `0456R`) - read: box with one divider (pour); checked: image, decode, transcription; settled by context, the image allows both the empty box and the divided one: the divider is a faint broken line (a smudge at the top, a tick at the bottom line); the empty box is `quoi`, which makes no sense in `[box] le Persuader de ne pas Partir`.
- `37` (`N12_L06`, `26.37.15`, scan `0454R`) - read: 37 (y, in n'y a); checked: image, decode, transcription; settled by context, the image allows 27 and 37 and 27 is the better shape; `27` is unassigned in scan `0348`, `37=y`, and the 1797 clerk gloss reads `n'ÿ a`.
- `13` (`SR_L06`, `13.2.25`, scan `0477R`) - read: 13.2.25 (Adopté); checked: image, decode, transcription; the second digit is one curve that allows 3, and less well 0, 2, 5 or 9; of pages 10, 12, 13, 15 and 19 of Marin 1786 only p. 13 has a 25th entry in col. 2 (the others have 19, 24, 17 and 22); the 1797 clerk gloss reads `adoptera`.
- `437` (`SR_L10`, `437.2.10`, scan `0477R`) - read: 437.2.10 (Hier); checked: image, decode, transcription; the middle digit is written over and allows 1, 2, 3 or 7; the entries are *Grimoire* (417), *Hamade* (427), *Hier* (437) and *Intelligemment* (477), and the 1797 clerk gloss reads `hier`.
- `33.4` (`SR_L07`, `66.21.70.33.4.26.79.18.14.56`, scan `0477R`) - read: 33.4 (w-e, in touwenzien); checked: image, decode, transcription; Pass 2 flagged tight spacing `324|32.4|33.4`, while `32` is unassigned in scan `0348` and `33=w, 4=e` spells `touwenzien` (General Tauentzien).
- `17` (`N22_L24`, scan `0476L`) - read: 17 (le Roi de Prusse); checked: image, decode, transcription; Pass 2 flagged `17|19|14` on the double-underlined code, while `inv. 252` scan `0350` assigns `17` to `le Roi de Prusse` (`14 = Monsieur Rietze`, `19 = la Reine de Prusse`) and the 1797 clerk gloss confirms `le Roi de Prusse`.
- `33`, `37` (`N22_L26`, `7.42.21.30.26.44.33.37.20`, scan `0476L`) - read: 33, 37 (w, y, in brounswyk); checked: image, decode, transcription; Pass 2 flagged `32` and `37|34|39`, while `32` and `34` are unassigned in scan `0348` and `33=w, 37=y` spells `brounswyk` (matching the 1797 clerk gloss `Brounswyk`).
- `40`, `677.1` (`N12_L01` and `N12_L02`, scan `0454R`) - read: 40 (le Prince Henri) and 677.1 (Partir); checked: image, decode, transcription; Pass 2 flagged `10|40|20` and `077|677.1`, while `inv. 252` scan `0350` confirms `40 = le Prince Henri`, Marin 1786 p. 677 col. 1 #1 is `Partir`, and the 1797 clerk glosses confirm both.
- `7.5.22.8` (`N12_L03`, `7.5.22.8.30.18.4.42.14`, scan `0454R`) - read: 7.5.22.8 (b-a-l-i, in baliviere); checked: image, decode, transcription; Pass 2 flagged missing dot `75:22.8`, while `75=x` fails to spell a word and `7=b, 5=a` spells `baliviere` (Abbé Balivière, confirmed by the 1797 clerk gloss).
- `2.4` (`N12_L06`, `575.8 2.4 105.4`, scan `0454R`) - read: 2.4 (de, in Ministère de Cabinet); checked: image, decode, transcription; Pass 2 read single-underlined `24` (`m`) without a visible dot, whereas `2=d, 4=e` gives `de` between `575.8` (`Ministère`) and `105.4` (`Cabinet`).
- `3.18.26.50.14.26` (`N12_L06`, `finkenstein`, scan `0454R`) - read: 3.18.26.50.14.26 (f-i-n-k-e-n); checked: image, decode, transcription; Pass 2 flagged `5.0|50`, `24|14|74`, `20|26`, while native-3000px zoom confirms `50=k`, `14=e`, `26=n` completing `finkenstein` with `N12_L07` (`44.46.4.18.26`).
- `18` (`N12_L17`, `à 18`, scan `0454R`) - read: 18 (Haugwitz); checked: image, decode, transcription; Pass 2 flagged ink blotting `18|12|19|48|68`, while `inv. 252` scan `0350` gives `18 = Haugwitz` and the 1797 clerk gloss confirms `Haugwitz`.
- `46.2.1` (`N12_L21` and `N11_L04`, scans `0454R` and `0456R`) - read: 46.2.1 (Arrivé); checked: image, decode, transcription; Pass 2 flagged `1|4.6.2.1` on the opening `4`, while Marin 1786 p. 46 col. 2 #1 is `Arrivé` and the 1797 clerk gloss reads `arrivé` in both dispatches.
- `861.2.7`, `377.6`, `2.30` (`N11_L04`, `N11_L07`, `N11_L11`, scan `0456R`) - read: 861.2.7 (Rester), 377.6 (Frapper), 2.30 (du); checked: image, decode, transcription; Pass 2 flagged `861.2.4|7`, `349|377|375.6`, and `2.36|56`, while native-3000px zooms confirm crossed `7`s in `861.2.7` and `377.6` and closed `0` in `2.30`, all matching Marin 1786 and scan `0348`.
- `53` (`N11_L16`, `53.8.42.54.21.26.66`, scan `0456R`) - read: 53 (p, in pirmont); checked: image, decode, transcription; Pass 2 flagged `59|69|53|63`, while only `53=p` exists in scan `0348` and spells `pirmont` (matching De Sturler's own clear spelling `Pirmont` on `N22_L03`).

## Remaining gaps

- **Ten tokens that do not give the word the sentence wants, counted strictly as holes — blocker: encipherment error in the surviving manuscript.** All ten are legible on the 3000px scans, so no clearer image can change them; only De Sturler's draft or a second copy of the dispatches could show what he meant to write. The word in brackets in the readings is supplied from the sentence and the 1797 clerk's gloss.
  - Dictionary numbers, N° 11: `60.15` *Auspicine* (for `60.16` *Aussi*; the clerk wrote *aussitôt* and struck the end), `24.22` *Allegre* (for `24.2.2` *Aller*; the point between the two 2s is missing), `731.2` *Pluriel* (for `731.3` *Plus*), `190.2.18` *Courge* (for `190.2.19` *Courier*), `980.2` *Titrer* (the clerk looked it up and wrote *titer*; intended word unknown).
  - Dictionary numbers, N° 22: `25.4` *Allaire* (for `25.5` *Alliance*).
  - Dictionary numbers, S.R.: `1047.2.6` *Vivifier* (for `1047.2.10` *Vivre*; the clerk wrote *vivifiera*, struck it and wrote *vivra*), `324.2.4` *Éventement* (for `324.12` *Evénement*).
  - Spelling table: N° 11 `30.8.4.22.56.14` *uielne* (for *vienne*), N° 12 `14.52.16.11.56` *elghn* (for *elgin*).
