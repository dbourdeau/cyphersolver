# De Sturler (Berlin) to the Batavian Committee of Foreign Affairs, Dispatch N° 92 (22 April 1797) and Surviving 1796 Key Booklet

**Status:** Already solved in period (faint contemporary pencil interlinear glosses by a 1797 Hague Foreign Affairs clerk, visible on native-3000px scans). This package locates and transcribes the surviving 1796 physical key booklet in Nationaal Archief `2.01.08 inv. 252` (scans `0344`–`0347`, `0352`–`0353`), provides a diplomatic double-transcribed edition and deterministic replay of Dispatch `N° 92` (`inv. 253`, scans `0420R`–`0421L`, 22 April 1797; `35/36 = 97.2%` resolved mechanically, `32/36 = 88.9%` from the `inv. 252` booklet alone, `1` open code `340`), corrects a 1797 clerk decipherment slip (`192 Caroline = France`, misglossed `Prusse`), and supplies an English translation.

**Human role:** No person has compared the transcriptions or readings with the scans.

---

## Sources & Archival Provenance

See `sources.tsv` for exact Nationaal Archief IIIF URLs and raw SHA-256 digests of the nine scans used here (images kept locally and not committed).

- **Contemporary inventory (`NL-HaNA 2.01.08 inv. 443`, scan `0006`, *Loge L. Pruissen*):** Explicitly lists *"Correspondentie van Bourdeaux Chargé d'Affaires te Berlyn. — van Sturler Correspond.t te Berlyn. Cijffer voor voorn.e Correspondent:"*, confirming that the Committee of Foreign Affairs filed a dedicated cipher key alongside De Sturler's Berlin reports.
- **Surviving physical key booklet (`NL-HaNA 2.01.08 inv. 252`, scans `0344`–`0347`, `0352`–`0353`):** Downloaded via Nationaal Archief open IIIF at native 3000px resolution. Contains a 400+ entry alphabetical numbered cover-name nomenclator (`0344`–`0347`), instructions with a worked example (`0352`), and a 3-column homophonic letter-spelling table (`0353`).
- **Cipher dispatch (`NL-HaNA 2.01.08 inv. 253`, scans `0420` recto and `0421` verso):** Dispatch `N° 92`, dated `22 avril [1797]`, received `1 mey 1797`, written in French by covert Batavian correspondent De Sturler in Berlin. Downloaded via Nationaal Archief open IIIF at native 3000px resolution.

---

## Prior-Art Check

A 1797 Hague Foreign Affairs clerk penciled interlinear glosses above the cipher passages on `inv. 253` scans `0420R`–`0421L`, so the letter was already read in its own time (`outcome.class: "already solved"`). Across Cyphersolver targets (where `bourdeaux1799` covers only chargé d'affaires Etienne Bourdeaux's Dutch Berlin legation code and never De Sturler), open pull requests, recent issues, DECODE, H. T. Colenbrander's *Gedenkstukken der Algemeene Geschiedenis van Nederland van 1795 tot 1840*, Karl de Leeuw's *Cryptology and Statecraft in the Dutch Republic* (2000), and web searches, no modern transcription, key edition, or published reading of De Sturler's cipher was found; we welcome corrections if an earlier reading is known.

---

## How the Cipher Works

De Sturler's 1796 Berlin cipher (key booklet in `inv. 252`, scans `0344`–`0347`, `0352`–`0353`) combines two layers embedded inside clear French prose:

1. **Three-column homophonic spelling table (`inv. 252`, scan `0353`):** Maps the 24-letter French alphabet (`I/J` and `V/W` merged: `A B C D E F G H I K L M N O P Q R S T U V X Y Z`, with row `26/50/74` = `U` and row `27/51/75` = cursive capital `V`) to numbers `7`–`78`, with three homophones per letter spaced by `+24` (`A = 7, 31, 55`; `B = 8, 32, 56`; ...; `U = 26, 50, 74`; `V = 27, 51, 75`; ...; `Z = 30, 54, 78`). Scan `0352` explains the rule and gives a worked example: *"ce Chiffre est pour former des mots, par exemple pour Dresden metez 10.71.35.24.34.59.19. pour une meme letre on cherche les chiffres dans les trois colones et l'on varie, ce qui rend la Chose impossible a deviner"* (`10=d, 71=r, 35=e, 24=s, 34=d, 59=e, 19=n`). When spelling German surnames containing `w`, De Sturler uses `V` (`75` in `Zastrow = 78.7.48.25.47.68.75 -> zastrov`, declared as `V/W` polyphony in `key.json` and `replay.py`).
2. **Numbered cover-name nomenclator (`inv. 252`, scans `0344`–`0347`):** An alphabetical list of 400+ states, officials, titles, and diplomatic/financial terms, each paired with both a number and one or more literary, biblical, or geographic cover names (attested in Dispatch `N° 92`: `40 Angleterre`, `76 Bischofswerder — Simon J.`, `100 Caillard — Berthold`, `177 Empereur — Dolbreuse`, `192 France — Caroline`, `197 Fred. Guillaume — Malachias`, `203 Finance — Fresques. Peintures.`, `225 General — Marguillier`, `228 Prince de Galles — Cassandre`, `238 Hoym, Ministre — Julienne`, `239 Hanovre — Underwalden`, `294 Marine — Baudrier`, `295 Ministre — Evêque`, `306 Mollendorf — Syxtus`, `353 Prusse — Californie`, `354 Pologne — Estramadure`, `377 Roi — Rose`, `383 Russie — Andalousie`). In dispatches, De Sturler writes the cover word alone (`[C:...]`), the number alone (`[N:...]`), or both together as a redundant pair (`[P:cover+num]`, e.g., `Julienne 238`, `l'estramadure 354`, `Cassandre 228`, `Marguillier 225`, `Marmontel 367`, `Sixtus 306`, `Rose 377`).

### Worked line (`L06`, scan `0420R`)

Plaintext frame with cipher codes:
`le [S:78.7.48.25.47.68.75] Collegue de [C:Simon_Judas], n'est`

- `78` -> `z` (column 3 of `0353`)
- `7` -> `a` (column 1)
- `48` -> `s` (column 2)
- `25` -> `t` (column 1)
- `47` -> `r` (column 2)
- `68` -> `o` (column 3)
- `75` -> `v` (column 3; `V/W` merged -> `w`)
  -> **`zastrov`** = **`Zastrow`** (General Friedrich Wilhelm von Zastrow)
- `Simon Judas` -> entry `76` (`inv. 252` scan `0344`: `76. Bischofswerder — Simon J.`) -> **`Bischofswerder`**

Result: *"le Zastrow Collegue de Bischofswerder, n'est..."*

### Clerk slip corrected by the key booklet (`L20`, scan `0421L`)

In `L20` (*"sa confession de foy sur la Caroline"*), the 1797 Hague clerk penciled *Prusse* above `la Caroline`. Checking De Sturler's surviving key booklet (`inv. 252`, scans `0345` and `0346`) shows that **`192. France — Caroline`** means **France**, whereas **Prussia** is **`353. Prusse — Californie`**. Context confirms `France`: Antoine Bernard Caillard, the French minister in Berlin, was waiting to learn Tsar Paul I's policy toward France.

---

## What Was Happening

In April 1797, the Batavian Republic's *Commissie tot de Buitenlandse Zaken* maintained a covert French-writing correspondent named **De Sturler** in Berlin alongside regular chargé d'affaires Etienne Bourdeaux (`NL-HaNA 2.01.08 inv. 252`–`253`). At the time of Dispatch `N° 92` (22 April 1797), King **Frederick William II of Prussia** (`197`, *"l'abbé 197"*; `377`, *Roi — Rose*) was visibly dying (he passed away on 16 November 1797), making the personal advisers around both the dying King and the **Crown Prince** (future King **Frederick William III**, `367`, *Marmontel*) decisive for Prussian neutrality and the Batavian Republic's security.

De Sturler's report gives a sharp insider dossier on Berlin's ruling circle:
- **Financial plans (`203. Finance — Fresques. Peintures.`):** De Sturler transmits financial plans (*"les Fresques en peintures"*, *"les Fresques"*, *"une peinture en Fresque"*, glossed *plans de finance* / *Plans* / *Plan de finance*) prepared by a confidential Berlin source for **Count Karl Georg Heinrich von Hoym** (`238`, *Julienne*), Prussian minister for Silesia and the newly annexed Polish provinces (*"grand Ministre de Pologne"*, `295` *Eveque*, `354` *estramadure*), who is also linked to naval supply contracts (*"fournitures de Marine"*, `294` *Baudrier*).
- **General Friedrich Wilhelm von Zastrow** (`78.7.48.25.47.68.75`), Prussian Adjutant-General (`55.10.39.74.34.7.67.25`, `225` *Marguillier*) alongside **Johann Rudolf von Bischoffswerder** (`76`, *Simon Judas*), distinguishing him from a deceased Hanoverian namesake formerly linked to the Prince of Wales (`228`, *Cassandre*) and noting his patronage by Field Marshal **Wichard Joachim Heinrich von Möllendorf** (`306`, *Sixtus*) as well as his standing with both the King (`197`, `377` *Rose*) and the Crown Prince (`367`, *Marmontel*).
- **Karl Leopold von Köckritz** (`40.20.11.16.59.71.15.49.78`), the Crown Prince's trusted Adjutant-General, described as limited outside equestrian matters yet influential and amenable to bribes (*"Canards et poulardes"* = florins and louis d'or, followed by open code `340`).
- **Antoine Bernard Caillard** (`100`, *Berthold* / *Bertold*), the French Republic's envoy in Berlin, frustrated by British influence (`40`) over **Russia** (`383`) under newly crowned **Tsar Paul I** (`177`), yet hoping soon to learn Paul I's true stance toward **France** (`192`, *Caroline*).

---

## Counts & Verification

- **Double transcription & diplomatic preservation:** Native-3000px scans `0420` and `0421` were sliced into 1-bit strips (`<= 18 KB` each; tight re-inspection zooms `<= 10 KB`). Pass 1 and a blind Pass 2 on opaque copies were reconciled line by line, with faint contemporary pencil clerk glosses recorded separately from the ink ciphertext. All paired `<cover_word> <number>` expressions (`Julienne 238`, `l'estramadure 354`, `Cassandre 228`, `Marguillier 225`, `Marmontel 367`, `Sixtus 306`, `Rose 377`) are preserved verbatim as single `[P:cover+num]` tokens. The page catchword `Marguillier 225.` at bottom right of `0420R` repeats the first word of `0421L` (`L08`) and is excluded from cipher-word counts.
- **Mechanical replay (`decode.py --check` & `docs/_replay.py desturler1797 --check`):**
  - **35 / 36 cipher words (97.2%)** resolve mechanically via `key.json` (`28` distinct tagged cipher tokens; `19` distinct nomenclator entries; `0` silent edits, `0` dropped tokens, `1` declared `V/W` polyphony on `75` in `Zastrow`, `1` open code `[O:340]`).
  - **32 / 36 cipher words (88.9%)** resolve from the `inv. 252` key booklet alone, before adding blank expansion slot `367 = Prince Royal` (`Marmontel 367` / `367`, 3 occurrences attested by the 1797 clerk gloss).
  - **Image-only unambiguous count before key/gloss disambiguation on minor 1-bit ink ambiguities:** `28 / 36` (`77.8%`) strictly excluding all 7 token occurrences where Pass 2 flagged any digit ambiguity (`31 / 36 = 86.1%` if counting the 3 paired tokens whose cover word `estramadure` / `Marmontel` was already legible on the image; see `## Transcription doubts`).
- **Non-circular negative control (`control.py`):** Evaluated solely with external repository language resources (`lang/lm.py` `fr-1600-letters` and `lang/lexicons/fr.json.gz`, 2,000 random 24-row spelling-table permutations, seed `1797`, zero target-derived word lists):
  - Dispatch `N° 92` spelled runs alone (3 distinct runs): `true = -4.2499` vs null mean `-7.2988` (sd `0.7803`), **`z = +3.91`** (`0/2000 >= true`, `p = 0.0005`).
  - Dispatch `N° 92` + `inv. 252` scan `0352` worked example `Dresden` (4 distinct runs): `true = -4.5017` vs null mean `-7.2418` (sd `0.6869`), **`z = +3.99`** (`0/2000 >= true`, `p = 0.0005`).
  - Spelled-word French sentence frames (`L06`, `L08`, `L13`, `L14`): `true = -3.0891` vs null mean `-3.7586` (sd `0.1797`), **`z = +3.73`** (`0/2000 >= true`, `p = 0.0005`).
  - External `lang/lexicons/fr.json.gz` coverage across all 35 resolved cipher words: `23/35` (the remaining 12 are foreign proper names and surnames).

---

## Transcription doubts

- `354` (`L04`, `l'estramadure 354`, scan `0420R`) - read: 354 (Pologne); checked: image, decode, transcription; Pass 2 flagged `184|154` on the 1-bit strip because the top curve of `3` is faint and crossed by a descender from `Julienne`, while the enlarged native-3000px crop shows the paired cover word `l'estramadure`, `inv. 252` scan `0346` confirms `354. Pologne — Estramadure`, and the 1797 clerk gloss reads `la Pologne`.
- `55`, `39`, `67` (`L08` and `L13`, `55.10.39.74.34.7.67.25`, scan `0421L`) - read: 55.10.39.74.34.7.67.25 (adiudant / adjudant); checked: image, decode, transcription; Pass 2 flagged minor 1-bit ink ambiguities `54|55`, `39|29` (on `L08`), and `69|67`, and in the `inv. 252` scan `0353` spelling table only `55=a`, `39=i/j`, `67=n` spell `adiudant` (matching the 1797 clerk gloss `adjudant`).
- `367` (`L10` and `L12`, `Marmontel 367`, scan `0421L`) - read: 367 (Prince Royal); checked: image, decode, transcription; Pass 2 flagged a hooked top stroke on `7` as `364|369|367` on `L10` and `L12`, whereas `L13` shows `367` clearly, both `L10` and `L12` carry the paired cover word `Marmontel`, and the 1797 clerk gloss reads `le Prince Royal` on all three lines.
- `377` (`L11`, `pres du 377`, and `L12`, `la Rose 377`, scan `0421L`) - read: 377 (Roi); checked: image, decode, transcription; an initial pass misread `L11` as `197` and missed the small ink `377` tucked beside `Rose` on `L12`, whereas native-3000px zoom confirms `du 377.` (glossed `le roi`) on `L11`, `Rose 377` (glossed `le Roi`) on `L12`, and `inv. 252` scan `0347` confirms `377. Roi — Rose`.
- `15` (`L14`, `40.20.11.16.59.71.15.49.78`, scan `0421L`) - read: 15 (i, in koekeritz); checked: image, decode, transcription; Pass 2 flagged `15|75` on the seventh group, and in the `inv. 252` scan `0353` spelling table only `15=i` spells `koekeritz` (`75=v/w`, matching the 1797 clerk gloss `koekeritz`).
- `177` (`L19`, `de cet 177`, scan `0421L`) - read: 177 (Empereur); checked: image, decode, transcription; Pass 2 flagged `177|174|179` on the two crossed sevens, while native-3000px re-inspection, `inv. 252` scan `0345` (`177. Empereur — Dolbreuse`), and the 1797 clerk gloss `Empereur` all confirm `177`.

## Remaining gaps

- **`[O:340]` (`L15`, `les Canards et poulardes 340`) — blocker: outside source (updated 1797 key sheet not digitized online).** In the surviving `inv. 252` scan `0346` key table, entry `340` is `Ocean — Mouchoir`, which does not match De Sturler's context or the 1797 clerk's gloss (`florins` / `Louis` over `Canards et poulardes`). Either De Sturler slipped from `334` (`Or`) or used an updated copy of the table (which also filled blank expansion slot `367 = Prince Royal — Marmontel`). Settling both `340` and `367` directly from a key sheet would require physical inspection of Samuel Egbert Croiset's undigitized 1796 cipher portfolio (`NL-HaNA 2.21.045 inv. 21`, physical reading room only).
