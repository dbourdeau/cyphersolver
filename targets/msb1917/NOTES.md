# Minensonderkommando Bulgarien — Six Mixed Telegrams (January–April 1917, Catalogue #12025)

Status: in progress. 101 of 124 groups (81.5%) are read: they have a published value for the digits as first transcribed (93), or a value of George Lasry confirmed by a clear text (8, verified 30 December 2026). Nos. 383, 319 and 60 are read (two, one and two groups open, under the floor for short texts); Nos. 315, T. 1102 and T. 949 are read in part. T. 1102 also survives in clear on frame 362.
Method: read after matching with key from external sources (Code 2500, published by George Lasry on ww1ciphers.com).
Catalogue: 12025.

[Transcription](transcription.txt) · [code values used](confirmed_vocab_12025.json) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [check](verify_12025.py)

## Checked in the review of PR #3568 (24 Dec 2026, an AI agent)

- `verify_12025.py` runs and gives the counts below.
- Four of the 64 published values were compared with the message pages they cite (01168, 15075, 26729 and, through Code 18470, 01470): all four agree.
- A group is read here only when the published book gives its value for the digits on the film. The groups marked BRACKETED, PT_CORROB, GARBLE_CORR and UNRESOLVED (23 of 123) are open; their words in the reading are marked. So the "TOTAL SOLVED" line of the table below is an upper figure, not the share read.
- Seven groups marked CONFIRMED had their digits changed on a second look at the film, with the code or the clear copy in view: 5805 and 1507? in No. 315; 10436?, 36713?, 35423, 21842 and 26721 in T. 1102 (10436 to 10925 changes three digits). They were chosen to fit the expected text, so they count as open until someone reads them on the frames without that text (changed after Brice Dudout's review of PR #3568; before, 100 of 123 groups were counted). Their words stand in { } in the reading.
- Group 37435 (f. 377, line 4), used for *Porto*, was missing from the transcription. It is now in `transcription.txt` and counts as open: no message page is cited for its value. `msgs_12025.json` and the script keep the 123 groups of the first transcription.
- Groups read: No. 383 20 of 22, No. 319 11 of 12, No. 315 13 of 22, T. 1102 14 of 27, T. 949 14 of 18, No. 60 21 of 23.
- Nineteen groups of T. 1102 have a published value, and each fits the clear copy as the contributor gives it. Five of them were read again on the film with that copy in view, so 14 are an independent check of the key.
- Not checked: the film frames.

## Summary
Six mixed German plaintext/cipher telegrams from the war-diary appendix (*Anlage 2 zum Kriegstagebuch*, `A.III.9`, 1 Jan–5 Jun 1917) of the Imperial German Navy's *Minensonderkommando Bulgarien* (M.S.B. / M.S.K.B.), preserved in **NARA RG 242, microfilm T1022, roll 278, NAID 336084781, frames 345, 370, 377, 384, 399, and 421** (123 transcribed cipher groups; 86 unique codes after 7 verified manuscript reading restorations, 87 unique in raw transcript).

All six telegrams use the Imperial German Foreign Office diplomatic codebook **Code 2500** **without superencipherment**. Code 2500 is a repaginated (scheme #3), double-numbered, block-shift-2 derivative of **Code 18470** (Germania Etappe family). Every mapped 5-digit Code 2500 group `PPP T U` converts deterministically to its Code 18470 root `QQQ t18 U` via:
- `t18 = (T - 2) mod 5` for `T < 5`
- `t18 = 5 + ((T - 7) mod 5)` for `T >= 5`

This deterministic mapping is automatically verified across all 85 mapped entries by `verify_12025.py` and resolves double-numbered pairs (e.g. `37173` and `37273` both map to `18470:08853 = mine -n`).

Archival cross-checking in the same NARA roll (T1022 roll 278) recovered:
- The **verbatim typed plaintext confirmation** of `nara242-105` (frame 384) on **frame 362** (*Konstantinopel, 21.III.1917, B.Nr. 1646, p. 72*).
- The **plaintext report quoted** in `nara242-104` (frame 377) on **frame 364** (*p. 70*) and the right-hand page of **frame 377** (*Seeflugstation Xanthi N 264 / 311, 28.III.1917, p. 56*), plus the reply on **frame 369** (*Arnim T. 1213, p. 65*).
- Corroborating file index entries on **frames 265–267** (`idx_265`–`idx_267`), the reply to T. 949 on **frame 400**, and the Admiralty Staff approval of Kavala mining on **frame 361**.

## Coverage Summary (Strict Post-Audit Counts)

False-friend dictionary collisions from telegraph garbles (`09470`, `41919`) and the original 1-digit garble `14178` (for `17178 = seemeile en`) are strictly excluded from `CONFIRMED`. Empty-block plaintext identifications (`03433`, `16005`) are separated from intra-block alphabetical bracketing (since Code 18470 permutes 10-entry blocks per page).

| Tier | Strict Standard (Unique / Tokens) | Conservative Raw Floor (0 Transcript Corrections) |
|---|---:|---:|
| **CONFIRMED** (`ww1ciphers.com` individual message URLs) | **64/86 (74.4%) / 100/123 (81.3%)** | 58/87 (66.7%) / 93/123 (75.6%) |
| **BRACKETED** (strict intra-block 10-entry bounds) | **11/86 (12.8%) / 12/123 (9.8%)** | 11/87 (12.6%) / 12/123 (9.8%) |
| **PT_CORROB** (empty block, NARA plaintext identification) | **2/86 (2.3%) / 2/123 (1.6%)** | 2/87 (2.3%) / 2/123 (1.6%) |
| **GARBLE_CORR** (original telegraph/scribal garbles recovered) | **4/86 (4.7%) / 4/123 (3.3%)** | 4/87 (4.6%) / 4/123 (3.3%) |
| **UNRESOLVED** (4 unattested on f377 + unrecovered count `09470`) | **5/86 (5.8%) / 5/123 (4.1%)** | 12/87 (13.8%) / 12/123 (9.8%) |
| **All but UNRESOLVED (upper figure)** | **81/86 (94.2%) / 118/123 (95.9%)** | **75/87 (86.2%) / 111/123 (90.2%)** |

---

## Documents, Readings, English Translations, and Line-by-Line Decryptions

### 1. `nara242-102` — No. 383 (13 April 1917, Frame 345) — **Read (20/22 groups)**
- **Source**: [NARA NAID 336084781, frame 345](https://catalog.archives.gov/id/336084781?objectPage=345) (*M.S.B. to Marine-Attaché Sofia, for Admiralstab, S.K. Türkei, V.O. II. bulg. Armee*)
- **German Reading**:
  > An Marine-Attaché Sofia. Für Admiralstab, S.K. Türkei, V.O. II. bulg. Armee. X. bulg. Division beabsichtigt weitere Minen legen vor [?Lef]teros Bucht und Cerpandi Fluß. Absendung weiterer 40 U. 20 Minen nach [?Drama]. Vorschlag wird übersandt. — M.S.B. Nr. 383.
- **English Translation**:
  > To Naval Attaché Sofia. For Admiralty Staff, Special Detachment Turkey, Liaison Officer II Bulgarian Army. X Bulgarian Division intends to lay further mines off [?Lef]teros Bay and the Cerpandi River. Dispatch of a further 40 U-20 mines to [?Drama]. Proposal is being forwarded. — M.S.B. No. 383.
- **Historical & Archival Note**: Corroborated by file index entry #109 on frame 267 (*"Vorschlag zum Minenlegen vor Lefteros Bucht Cerpandi Fluß"*) and #106 (*"40 U/20 Minen nach Drama"*). *Lefteros Bucht* lies just west of Kavala; *Cerpandi* (*Cerpandi çiftlik*) lies 12 km east of Kavala.
- **Line-by-Line Decryption (Unedited Key Output)**:

| Raw group | Checked code | 18470 | Key output (unedited) | Tier |
|---|---|---|---|---|
| `19237` | `19237` | `12117` | weitere -m, n, s | CONFIRMED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `42056` | `42056` | `11086` | leg -en,t | CONFIRMED |
| `?2060` | `02060` | `18190` | vor | CONFIRMED |
| `42025` | `42025` | `11005` | [?lef] | BRACKETED |
| `24653` | `24653` | `30083` | te | CONFIRMED |
| `1317` | `01317` | `17747` | ros | CONFIRMED |
| `25875` | `25875` | `23455` | bucht | CONFIRMED |
| `7882` | `07882` | `12462` | und | CONFIRMED |
| `39184` | `39184` | `22264` | cer | CONFIRMED |
| `3309?` | `03309` | `23139` | pan | CONFIRMED |
| `11881` | `11881` | `27061` | di | CONFIRMED |
| `28009` | `28009` | `27539` | fluß -es | CONFIRMED |
| `4384` | `04384` | `07264` | absend -en, et, ung | CONFIRMED |
| `19237` | `19237` | `12117` | weitere -m, n, s | CONFIRMED |
| `9766` | `09766` | `13196` | 40 | CONFIRMED |
| `36205` | `36205` | `09535` | U. | CONFIRMED |
| `33665` | `33665` | `10395` | 20 | CONFIRMED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `15418` | `15418` | `29648` | nach | CONFIRMED |
| `15881` | `15881` | `01161` | [?Drama] | BRACKETED |
| `27379` | `27379` | `20959` | vorschlag -s, e, en | CONFIRMED |

---

### 2. `nara242-103` — No. 319 (30 March 1917, Frame 370) — **Read (11/12 groups)**
- **Source**: [NARA NAID 336084781, frame 370](https://catalog.archives.gov/id/336084781?objectPage=370) (*M.S.B. to Marine-Attaché Sofia, for Marineamt / S.K. Türkei & V.O. II. bulg. Armee*)
- **German Reading**:
  > Telegramm 30/III.17. An Marineattaché Sofia. I. Erbitte Auskunft über Standort über am 13.III. mit Nr. 233 bestellten Minen. Benötige sie dringend. II. Für Marineamt. Minenplan [?Cavalla] genehmigt. Bitte um weitere 60 U. 20 Minen, beschleunigt ebenfalls nach Badoma. Bitte S.K. Türkei und V.O. II. bulg. Armee. — M.S.B. 319.
- **English Translation**:
  > Telegram 30 March 1917. To Naval Attaché Sofia. I. Request information on the location of the mines ordered on 13 March under No. 233. Need them urgently. II. For Navy Office. Mine plan [?Cavalla] approved. Request a further 60 U-20 mines, expedited likewise to Badoma. Please forward to S.K. Turkey and Liaison Officer II Bulgarian Army. — M.S.B. 319.
- **Historical & Archival Note**: Corroborated by index #61 on frame 266 (*"Minenplan von Kavalla genehmigt"*) and Admiralty Staff letter `B 9413 III` on frame 361. Badoma was the railhead/mine depot near Dedeagatsch.
- **Line-by-Line Decryption (Unedited Key Output)**:

| Raw group | Checked code | 18470 | Key output (unedited) | Tier |
|---|---|---|---|---|
| `6950` | `06950` | `13480` | bestellt :: | CONFIRMED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `37273` | `37273` | `08853` | mine -n | CONFIRMED |
| `23166` | `23166` | `08096` | plan -es | CONFIRMED |
| `16005` | `16005` | `01235` | [?Cavalla] | PT_CORROB |
| `29036` | `29036` | `26516` | 60 | CONFIRMED |
| `36205` | `36205` | `09535` | U. | CONFIRMED |
| `33665` | `33665` | `10395` | 20 | CONFIRMED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `28913` | `28913` | `26443` | bad | CONFIRMED |
| `1168` | `01168` | `17598` | om | CONFIRMED |
| `2742` | `02742` | `04422` | a | CONFIRMED |

---

### 3. `nara242-104` — No. 315 (29 March 1917, Frame 377) — **Read in part (13/22 groups)**
- **Source**: [NARA NAID 336084781, frame 377](https://catalog.archives.gov/id/336084781?objectPage=377) (*M.S.B. to Marine-Attaché Sofia, for Admiralstab, S.K. Türkei & V.O. II. bulg. Armee*)
- **German Reading**:
  > An Marine-Attaché Sofia. Für Admiralstab, S.K. Türkei und V.O. II. bulg. Armee. Minenplan {Dedeagatsch} und [?Porto] [?Lagos] mit Flugzeug verloren. Flugstation drahtet: "[?Trümmer], Flugmaschine bei Kap Fener [04263] [11453]. Minenplan also {keineswegs} in Feindes Hand geraten." X. bulg. Division benachrichtigt: beabsichtige Minen [03172] [39296] legen, wenn kein Gegenbefehl. — M.S.B. Nr. 315.
- **English Translation**:
  > To Naval Attaché Sofia. For Admiralty Staff, Special Detachment Turkey and Liaison Officer II Bulgarian Army. Mine plan for {Dedeagatsch} and [?Porto] [?Lagos] lost with aircraft. Air station wires: "[?Wreckage], aircraft [04263] [11453] near Cape Fener. Mine plan therefore {in no way} fallen into enemy hands." X Bulgarian Division notified: intend to lay mines [03172] [39296], if no counter-order. — M.S.B. No. 315.
- **Historical & Archival Note**: On the right-hand page of frame 377 (*Seeflugstation Xanthi N 264 / 311, 28.III.17*) and on frame 364 (*p. 70*), the quoted plaintext reads: *"Trümmer des vermissten Flugzeuges bei Kap Fener angetrieben, Minenplan also auf keinen Fall in Feindeshand geraten"* (noting tests showed the chart sank within 30 minutes and its ink blurred). On frame 377 line 4, HD contrast enhancement reveals faint `37435` (`Porto`, via `18470:01815`) between `und` and `43608` (`Lagos`), omitted from the initial transcription. Reply on frame 369 (*Arnim T. 1213*) leaves laying to the X Bulgarian Division / II Army as a tactical matter.
- **Line-by-Line Decryption (Unedited Key Output)**:

| Raw group | Checked code | 18470 | Key output (unedited) | Tier |
|---|---|---|---|---|
| `37273?` | `37273` | `08853` | mine -n | CONFIRMED |
| `23166` | `23166` | `08096` | plan -es | CONFIRMED |
| `43608` | `43608` | `02638` | [?Lagos [Porto Lagos]] | BRACKETED |
| `5093` | `05093` | `16773` | verlor -en | CONFIRMED |
| `5805` | `15805` | `01135` | Dedeagatsch | CONFIRMED |
| `19451` | `19451` | `19581` | [?Trümmer] | BRACKETED |
| `28005` | `28005` | `27535` | flugmaschine | CONFIRMED |
| `4263?` | `04263` | `07193` | [04263] | UNRESOLVED |
| `11453?` | `11453` | `06783` | [11453] | UNRESOLVED |
| `37273` | `37273` | `08853` | mine -n | CONFIRMED |
| `23166` | `23166` | `08096` | plan -es | CONFIRMED |
| `1507?` | `15075` | `29455` | keineswegs | CONFIRMED |
| `28108` | `28108` | `27638` | feind -es | CONFIRMED |
| `21837` | `21837` | `25217` | hand | CONFIRMED |
| `12787` | `12787` | `18867` | geraten | CONFIRMED |
| `26080` | `26080` | `23660` | beabsichtige en | CONFIRMED |
| `37273` | `37273` | `08853` | mine -n | CONFIRMED |
| `3172` | `03172` | `23052` | [03172] | UNRESOLVED |
| `39296` | `39296` | `22376` | [39296] | UNRESOLVED |
| `42056?` | `42056` | `11086` | leg -en,t | CONFIRMED |
| `17830` | `17830` | `15510` | gegenbefehl s | CONFIRMED |

---

### 4. `nara242-105` — T. 1102 (received 24 March 1917, Frame 384) — **Read in part (14/27 groups); clear copy on frame 362**
- **Source**: [NARA NAID 336084781, frame 384](https://catalog.archives.gov/id/336084781?objectPage=384) (*Arnim, Sofia, relaying Sonderkommando Türkei telegram to M.S.B.*)
- **Archival Plaintext Counterpart (Frame 362, *Konstantinopel, 21.III.1917, B.Nr. 1646, p. 72*)**:
  > *"Für M.S.B. Seflugstation Xanthi meldet: Zwischen Kap Fener und Apostoli Rocks Minensperre in cirka 1/2 sm Ausdehnung parallel der Küste gefunden. Ungefähr durch Flugzeug festgestellte Lage 40.55 nord und 25.15 ost. Sonderkommando"*
- **German Reading** *(left-margin binding-occluded groups restored from visible digits + f362 plaintext shown in brackets)*:
  > Sonderkommando Türkei teleg.: Die Flugstation [Xanthi] meldet: Zwischen {Kap} {Fen}er und [...] [?stol]i [?rock(s)] Minen[sperre] in [cirka ← garbled 41919] {eine} {halbe} [Seemeile ← garbled 14178] [Ausdehnung] [?parallel] der Küste gefunden, ungefähr [durch] Flugmaschine {festgestellt}: Lage 40 [Grad] 55 [?Minuten] Nord und [25] Grad 15 [?Minuten] [Ost ← garbled 38694]. — Arnim T. 1102.
- **English Translation**:
  > Special Detachment Turkey telegraphs: Air station [Xanthi] reports: Between {Cape} {Fen}er and [...] [?Apostoli] [?Rocks] a mine [barrage] of [about ← garbled 41919] {one} {half} [nautical mile ← garbled 14178] [extent] found [?parallel] to the coast; approximate position {established} [by] aircraft: 40° 55' North and [25]° 15' [East ← garbled 38694]. — Arnim T. 1102.
- **Line-by-Line Decryption (Unedited Key Output)**:

| Raw group | Checked code | 18470 | Key output (unedited) | Tier |
|---|---|---|---|---|
| `10436?` | `10925` | `28205` | kap | CONFIRMED |
| `36713?` | `26713` | `30343` | fen | CONFIRMED |
| `9032` | `09032` | `24512` | er | CONFIRMED |
| `7880` | `07880` | `12460` | und | CONFIRMED |
| `31530` | `31530` | `21510` | [?stol] | BRACKETED |
| `25768` | `25768` | `11798` | i | CONFIRMED |
| `1351` | `01351` | `17781` | [?roc / rock(s)] | BRACKETED |
| `37273` | `37273` | `08853` | mine -n | CONFIRMED |
| `41919` | `41919` | `14149` | [41919 -> cirka [orig. garble; dict collision 'krin']] | GARBLE_CORR |
| `35423` | `30423` | `28603` | eine | CONFIRMED |
| `21842` | `21892` | `25272` | halb :: | CONFIRMED |
| `14178` | `14178` | `30658` | [14178 -> seemeile en [orig. garble for 17178]] | GARBLE_CORR |
| `3433` | `03433` | `23213` | [?parallel] | PT_CORROB |
| `39098` | `39098` | `12978` | küste -n | CONFIRMED |
| `26896` | `26896` | `30476` | gefunden :: | CONFIRMED |
| `17515` | `17515` | `-` | ungefähr :: | CONFIRMED |
| `28005` | `28005` | `27535` | flugmaschine | CONFIRMED |
| `26721` | `26729` | `30309` | festgestellt :: | CONFIRMED |
| `44032` | `44032` | `07412` | lage | CONFIRMED |
| `9766` | `09766` | `13196` | 40 | CONFIRMED |
| `26197` | `26197` | `23777` | 55 | CONFIRMED |
| `35006` | `35006` | `09936` | [?Minute -n] | BRACKETED |
| `1259` | `01259` | `17689` | nord -en | CONFIRMED |
| `29318` | `29318` | `15248` | grad -es, e | CONFIRMED |
| `29676` | `29676` | `08356` | 15 | CONFIRMED |
| `35006` | `35006` | `09936` | [?Minute -n] | BRACKETED |
| `38694` | `38694` | `12674` | [38694 -> ost -en [orig. garble for 03869]] | GARBLE_CORR |

---

### 5. `nara242-106` — T. 949 (11 March 1917, received 13 March 1917, Frame 399) — **Read in part (14/18 groups)**
- **Source**: [NARA NAID 336084781, frame 399](https://catalog.archives.gov/id/336084781?objectPage=399) (*Arnim, Sofia, relaying Marineamt A.VI.S. 4324 to M.S.B., B.No. 235*)
- **German Reading**:
  > Aus Sofia v. 11.III. Marineamt A.VI.S. 4324 telgt: [09470] Minen [?U]/20 und 60 Minen [?C]/77 gingen ab 8. März v. W'haven. Posen 8795, Saarbrücken 6128, Altona 4892, München 36099, Cassel 11256. Wann sollen [Minen? ← garbled 37292] nach Badoma abgehen? — Arnim T. 949.
- **English Translation**:
  > From Sofia, 11 March. Navy Office A.VI.S. 4324 telegraphs: [09470] U/20 mines and 60 C/77 mines departed Wilhelmshaven on 8 March. [Railcars:] Posen 8795, Saarbrücken 6128, Altona 4892, München 36099, Cassel 11256. When should [the mines? ← garbled 37292] depart for Badoma? — Arnim T. 949.
- **Historical & Archival Note**: HD inspection confirms the plain railcar number on line 5 is `München 36099` (closed lower loop on digit `6`, not `31099`). Follow-up telegram `Arnim T. 960` is on frame 400.
- **Line-by-Line Decryption (Unedited Key Output)**:

| Raw group | Checked code | 18470 | Key output (unedited) | Tier |
|---|---|---|---|---|
| `9470` | `09470` | `14550` | [09470] | UNRESOLVED |
| `37273` | `37273` | `08853` | mine -n | CONFIRMED |
| `36202` | `36202` | `09532` | [?U] | BRACKETED |
| `39665` | `39665` | `01595` | / | CONFIRMED |
| `33665` | `33665` | `10395` | 20 | CONFIRMED |
| `29036` | `29036` | `26516` | 60 | CONFIRMED |
| `37273` | `37273` | `08853` | mine -n | CONFIRMED |
| `29054` | `29054` | `26584` | [?C] | BRACKETED |
| `39665` | `39665` | `01595` | / | CONFIRMED |
| `11849` | `11849` | `27029` | 77 | CONFIRMED |
| `4283` | `04283` | `07163` | abgeh -en, t | CONFIRMED |
| `42690` | `42690` | `02470` | (Indicativ Imperfecti) | CONFIRMED |
| `37292` | `37292` | `08872` | [37292 -> mine -n [prob. scribal/garbled 37273]] | GARBLE_CORR |
| `28913` | `28913` | `26443` | bad | CONFIRMED |
| `1168` | `01168` | `17598` | om | CONFIRMED |
| `2742` | `02742` | `04422` | a | CONFIRMED |
| `4283` | `04283` | `07163` | abgeh -en, t | CONFIRMED |
| `40910` | `40910` | `03640` | ? (question mark) | CONFIRMED |

---

### 6. `nara242-107` — No. 60 (**9 January 1917**, Frame 421) — **Read (21/23 groups)**
- **Source**: [NARA NAID 336084781, frame 421](https://catalog.archives.gov/id/336084781?objectPage=421) (*M.S.K.B. to Marine-Attaché Sofia for Sonderkommando Türkei; header clearly dated `Geheim! 9 Januar 1917`, correcting catalogue date `31 January 1917`*)
- **German Reading**:
  > An Marine-Attaché Sofia für Sond. Türkei. 2589. Verwendung [?E]-Minen in Dedeagatsch möglich, jedoch nach Ansicht Admiralstabs u 20 Minen genügen. Bitte Übersendung von C. 77 und u 20 Minen gem. dortigem Telegramm S.K. 28 D. v. 3.I. weil handlicher. In Kavala kommen nur u 20 Minen in Frage. Absendung erster Transport 5 Tage nach [?Abgang] [...]. — M.S.K.B. Nr. 60.
- **English Translation**:
  > To Naval Attaché Sofia for Special Detachment Turkey. 2589. Use of [?E]-mines in Dedeagatsch is possible, however in the view of the Admiralty Staff U-20 mines suffice. Please send C.77 and U-20 mines per your telegram S.K. 28 D. of 3 January, because they are handier. At Kavala only U-20 mines come into consideration. Dispatch of first transport 5 days after [?departure] [...]. — M.S.K.B. No. 60.
- **Line-by-Line Decryption (Unedited Key Output)**:

| Raw group | Checked code | 18470 | Key output (unedited) | Tier |
|---|---|---|---|---|
| `1470` | `01470` | `17850` | verwend -en, et, ung | CONFIRMED |
| `26696` | `26696` | `30276` | [?E] | BRACKETED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `12575` | `12575` | `18655` | in | CONFIRMED |
| `15805` | `15805` | `01135` | Dedeagatsch | CONFIRMED |
| `37056` | `37056` | `08786` | möglich :: | CONFIRMED |
| `37699` | `37699` | `02079` | Admiralstab -s | CONFIRMED |
| `36204` | `36204` | `09534` | u | CONFIRMED |
| `33665` | `33665` | `10395` | 20 | CONFIRMED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `12716` | `12716` | `18846` | genüg -e, en | CONFIRMED |
| `29058` | `29058` | `26588` | C. | CONFIRMED |
| `11849` | `11849` | `27029` | 77 | CONFIRMED |
| `36204` | `36204` | `09534` | u | CONFIRMED |
| `33665` | `33665` | `10395` | 20 | CONFIRMED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `36204` | `36204` | `09534` | u | CONFIRMED |
| `33665` | `33665` | `10395` | 20 | CONFIRMED |
| `37173` | `37173` | `08853` | mine -n | CONFIRMED |
| `4384` | `04384` | `07264` | absend -en, et, ung | CONFIRMED |
| `8813` | `08813` | `24343` | erste -m, n, r, s | CONFIRMED |
| `17001` | `17001` | `22831` | transport -s | CONFIRMED |
| `2776` | `02776` | `04456` | [?Abgang] | BRACKETED |

---

## Transcription doubts
- `?2060` (`nara242-102`, f345 line 4) - read: `02060` (`vor`); checked: image, decode; leading shadow on telegram margin, clear 4-digit `2060` with zero-padding matching `Code 2500` `02060 = vor`.
- `3309?` (`nara242-102`, f345 line 5) - read: `03309` (`pan`); checked: image, decode; trailing mark is a comma separator, 4-digit `3309` -> `03309 = pan` forming `Cer-pan-di Fluß` (confirmed by f267 index #109).
- `37273?` (`nara242-104`, f377 line 3) - read: `37273` (`mine -n`); checked: image, decode; faded central digits before clear `23166` (`plan -es`), forming `Minenplan`.
- `5805` (`nara242-104`, f377 line 4) - read: `[1]5805` (`Dedeagatsch`); checked: image, decode; strong white-out band at left margin (same column as `[Fl]ugstation`, `[K]ap`); fading loss or scribal omission of leading `1` (same scribe omitted leading `1` in `5075` on line 7 before correcting to `15075`).
- `4263?` (`nara242-104`, f377 line 6) - read: `?04263` (unresolved); checked: image, decode; heavily washed out after `Kap Fener`; unattested in 9,955-entry `18470` corpus (corresponds to `angetrieben` in f364 plaintext).
- `11453?` (`nara242-104`, f377 line 6) - read: `?11453` (unresolved); checked: image, decode; digits `11453` largely legible on HD crop (`18470:06783`), unattested in corpus (corresponds to `angetrieben` in f364 plaintext).
- `1507?` (`nara242-104`, f377 line 7) - read: `15075` (`keineswegs`); checked: image, decode, plaintext; crossed-out `5075` at left rewritten as `15075`, final `5` visible at edge of faded band and confirmed by f364 plaintext `auf keinen Fall`.
- `42056?` (`nara242-104`, f377 line 9) - read: `42056` (`leg -en,t`); checked: image, decode; faded but contour matches `42056` before `wenn kein 17830 (Gegenbefehl)`.
- `10436?` (`nara242-105`, f384 line 3) - read: `10925` (`kap`); checked: image, decode, plaintext; very faint digits compatible with `10925` (`10..2.` and `9` loop trace), confirmed by f362 plaintext `Kap Fener`.
- `36713?` (`nara242-105`, f384 line 3) - read: `26713` (`fen`); checked: image, decode, plaintext; top of digit 1 faded, but distinctive wavy horizontal base stroke of `2` survives; confirmed by f362 `Kap Fener`.
- `35423` (`nara242-105`, f384 line 5) - read: `30423` (`eine`); checked: image, decode, plaintext; HD crop shows oval `0` with faint top (lacking the right-sweeping top flag of `5` in `35006`/`31530`); matches f362 `1/2 sm`.
- `21842` (`nara242-105`, f384 line 5) - read: `21892` (`halb ::`); checked: image, decode, plaintext; HD crop shows clear closed-loop `9` misread as `4`; matches f362 `1/2 sm`.
- `14178` (`nara242-105`, f384 line 5) - read: `14178` (original 1-digit garble for `17178 = seemeile en`); checked: image, decode, plaintext; HD crop unambiguously writes open-top `4` in pos 2 distinct from crossbarred `7` in pos 4 — original transcript is accurate, so classified as `GARBLE_CORR` rather than transcription error.
- `26721` (`nara242-105`, f384 line 7) - read: `26729` (`festgestellt ::`); checked: image, decode, plaintext; top loop of `9` faded, but stem descends below ruled baseline like final `9` in `1259` (whereas all `1`s stop on the baseline); matches f362 `festgestellte`.
- `38694` (`nara242-105`, f384 line 9) - read: `38694` (original garble for `03869 = ost -en`); checked: image, decode, plaintext; HD crop clearly writes `38694`; f362 `25.15 ost` confirms shifted/trailing-digit garble of `03869`.
- `9470` (`nara242-106`, f399 line 3) - read: `09470` (unrecovered garbled count); checked: image, decode; HD crop clearly writes `9470`; collides with double-numbered `09570 -> 18470:14550 (wunderlich ::)`, which is nonsensical where a U/20 mine count is required.
- `37292` (`nara242-106`, f399 line 6) - read: `37292` (probable scribal/telegraph garble for `37273 = mine -n`); checked: image, decode; HD crop clearly writes `37292`.

### How well the film supports the seven changed groups

From the contributor's second version (PR #3568, commit 4fcc62a4, 24 Dec 2026). The contributor looked at full-size crops of frames 377 and 384 and sorted the changes. We did not look at the film. All seven stay open in our count, because the expected text was in view.

| Group | Changed to | Support on the film, by the contributor |
|---|---|---|
| `1507?` (f. 377, line 7) | 15075 | legible: 5075 struck out, 15075 written beside it |
| `21842` (f. 384, line 5) | 21892 | legible: a closed 9, unlike the open 4 of the same line |
| `35423` (f. 384, line 5) | 30423 | by the shape: an oval 0, without the long flag of this writer's 5 |
| `26721` (f. 384, line 7) | 26729 | by the shape: the stem goes below the line, as in the 9 of 1259 |
| `36713?` (f. 384, line 3) | 26713 | by the shape: the wavy base of this writer's 2 |
| `10436?` (f. 384, line 3) | 10925 | not legible: rests on *Kap Fener* in the clear copy, frame 362 |
| `5805` (f. 377, line 4) | 15805 | not legible: a first 1 lost in the faded margin, or left out by the writer |

## Remaining gaps

- 04263 and 11453 (frame 377) - blocker: open-codes; no published value; the clear report on frame 364 has *angetrieben* here; George Lasry reads 42642 11453 *angespült* (other digits for the first group)
- 03172 and 39296 (frame 377) - blocker: open-codes; no published value
- 09470 (frame 399) - blocker: open-codes; the value *wunderlich* makes no sense where a number of mines is needed
- 7 groups with a proposed word (42025, 15881, 16005, 36202, 29054, 26696, 02776) - blocker: open-codes; the words come from the alphabet, the clear copy or the file index (43608, 19451, 31530, 01351, 03433 and 35006 twice are now read: George Lasry's values, confirmed by the clear texts, lasry_verification.tsv)
- 5805, 1507? (frame 377, lines 4 and 7), 10436?, 36713?, 35423, 21842, 26721 (frame 384, lines 3, 5 and 7) - blocker: workable; digits changed to fit the expected text; they need a reading on the frames by someone who does not have that text in view
- 14178, 41919, 37292 and 38694 - blocker: open-codes; garbled in the telegram

## Escalation

- [x] siblings: the file index (frames 265-267) and the replies on frames 369 and 400
- [x] clear-pages: frames 362 and 364
- [x] known-keys: Code 2500 fits without encipherment
- [x] print: none found
- [n/a] key-rebuild: the book is known; only the open values are missing
- [x] retry: the doubtful groups read again on the film by the contributor

## Conditions of Use of Images & Sources
- **Archival Images**: All manuscript scans are public-domain U.S. National Archives and Records Administration (NARA) digitized microfilm frames (RG 242, T1022, roll 278, NAID 336084781), linked via NARA catalog URLs and not committed to git. No reuse or AI-analysis restrictions apply.
- **Codebook Citations**: Individual word attestations cite specific public message pages on George Lasry's [The WWI Cipher Repository](https://www.ww1ciphers.com/) (`ww1ciphers.com/message/...`). No bulk codebook tables or crawler caches are included in this release package (`confirmed_vocab_12025.json` contains exclusively the 86 codes appearing in #12025).

## Credit

Kosuke Hatai (roiponn), with Gemini models: identification of the code, second look at the film, reading and translation, PR #3568 and issue #3563. George Lasry: Code 2500 and Code 18470, [The WWI Cipher Repository](https://www.ww1ciphers.com/code/2500). Catalogue entry and first transcription of the 123 groups: Daniel Bourdeau, sweep of December 2026 (`research/hunt_2026-12-22/nara_242/messages.json`; `msgs_12025.json` is an exact copy of six of its records).

## Tools & Independent Audit
- **Tools used**: AI assistance (Gemini models for cryptanalysis, manuscript inspection, and independent adversarial audit), pure Python 3 standard library (`verify_12025.py`), and macOS `sips` for lossless HD crop and gamma contrast enhancement of NARA TIF scans.
- **Independent Audit**: All manuscript corrections, coverage counts, block-shift mappings, and intra-block bracketing proofs underwent a separate skeptical model audit prior to release; all critical and major findings were incorporated (reclassifying `14178`, excluding `09470`/`41919` from `CONFIRMED`, correcting `01351` to `roc / rock(s)`, separating empty-block plaintext identifications, and enabling live `shift_25_to_18()` assertions).

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his, except by the values verified in the last section.

- NARA, RG 242, T1022, roll 278, frame 0377, March 29, 1917: https://www.ww1ciphers.com/m/8104 (Groups read: ww1ciphers 22, Cyphersolver 13 of 22, total 22). Credit asked: Modern decryption by George Lasry and Kosuke Hatai ([Cyphersolver pull request 3568](https://github.com/dbourdeau/cyphersolver/pull/3568)), December 2026
- NARA, RG 242, T1022, roll 278, frame 0384, March 24, 1917: https://www.ww1ciphers.com/m/8105 (Groups read: ww1ciphers 32, Cyphersolver 14 of 27, total 32). Credit asked: Modern decryption by George Lasry and Kosuke Hatai ([Cyphersolver pull request 3568](https://github.com/dbourdeau/cyphersolver/pull/3568)), December 2026
- NARA, RG 242, T1022, roll 278, frame 0399, March 11, 1917: https://www.ww1ciphers.com/m/8106 (Groups read: ww1ciphers 18, Cyphersolver 14 of 18, total 18). Credit asked: Modern decryption by George Lasry and Kosuke Hatai ([Cyphersolver pull request 3568](https://github.com/dbourdeau/cyphersolver/pull/3568)), December 2026

## Verification of George Lasry's readings (30 December 2026)

His readings of No. 315, T. 1102 and T. 949 were aligned on our transcription (`lasry_verification.tsv`,
`lasry_verification.md`). Where his digits differ from ours (the seven re-read groups, 4263?, 3172, and four groups of
T. 1102 that are not in our transcription) they are not counted. Eight of his values are confirmed by the clear texts and
are now counted: 37435 *Porto* and 43608 *Lagos* (file index, *Porto Lagos*), 19451 *Trümmer* (the quoted report),
31530 *stol*, 1351 *rock -s*, 3433 *parallel*, 35006 *Minuten* twice (clear copy of T. 1102). 11453, 39296, 36202 and
29054 are plausible; his values for the four garbles are rejected. Ours before / his claim / verified: No. 315 13/22/3,
T. 1102 14/32/5, T. 949 14/18/0. fraction_read 0.75 -> 0.815 (101 of 124). Merged readings: `reading_lasry.md`.
The transcription of T. 1102 (four groups only in his) should be compared with the film again.
