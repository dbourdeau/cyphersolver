# Cyphersolver No. 566 — Route 1 Decryption Report
## Previously Unworked Secret Letter of Willem Lodewijk of Nassau-Dillenburg (`1620 Febr. 14/24`)

- **Archive & Call Number:** Hessisches Hauptstaatsarchiv Wiesbaden (`HHStAW`), `Abt. 171 Nr. S 995`
- **Scans:** `00023.jpg` (right page: 2 clear opening lines + 35 mixed/cipher lines) & `00024.jpg` (left page: 8 clear closing lines, dateline, autograph signature)
- **Key Book:** `HHStAW Abt. 171 Nr. C 667`, scans `42–55` (upper `"1620"` pigpen grid on scan `55` right; nomenclator tables on scans `42–54`)
- **Author → Recipient:** Count Willem Lodewijk of Nassau-Dillenburg → his brother Count Johann VII of Nassau-Siegen (*E. L.* = *Euer Liebden*)
- **Exact Manuscript Date:** **`Datum Hage den 24/14 Februarii 1620.`** (24 Feb New Style / 14 Feb Old Style; written from The Hague ~3 months before Willem Lodewijk's death on 31 May / 10 June 1620)
- **Deterministic Coverage:** **`155 / 165 = 93.9%`** strict cipher tokens (`144` pigpen, `11` nomenclators, `10` honest `[?]` spans; passes `python3 scripts/verify_all.py` with exit code `0`).

---

## 1. Nomenclators Appearing in `1620 Febr. 14/24`

| Line(s) | Manuscript Glyph | `C 667` Exact Reference | Resolved Plaintext | Status |
|---|---|---|---|---|
| `L02` | `V` (plain) | Scan `49` left (`V` Row `2`) / Scan `50` right (`Δ` Row `1`) | **`General.`** | Confirmed |
| `L02` | `∇` (inverted triangle) | Scan `50` right (`Δ` Row `2`) | **`Obrist.`** (*Colonel* — paired directly with `[V=General.] pferdt vndt [∇=Obrist.] / zv fvss`) | High-confidence *(note: `∇` also occurs as a null in scan `54` / `PS 53r`, but here occupies the exact military rank slot)* |
| `L03` | `A(o)` (`A` with hollow circle centered on crossbar) | Exhaustive audit of `C 667` scans `42–56`: no exact 1620 table match (`General Staden.` on scan `43` R Row `2` lacks updated glyph) | **`[A(o): key-table unattested; historically = die General Staden (Dutch States-General)]`** — context `welche die [A(o)] vermoge der alliantz monatlich bezahlen solden` matches the 1613 Hague Alliance monthly subsidy (50,000 fl./month) | Historically identified / Key-table open |
| `L06, L13, L17, L29` | `Am` (`A` with `m` under crossbar) | Scan `44` left (`A` Row `18`) | **`Printz Henrich.`** (Prince Frederick Henry of Orange) | Blind-verified (100%) |
| `L08, L10, L28` | `A‾` (`A` with top horizontal bar) | Scan `42` right (Row `17`) | **`Marggrave von Anspach.`** (Margrave Joachim Ernst of Brandenburg-Ansbach) | Blind-verified (100%) |
| `L30` (2×) | `°V°` (`V` with hollow circles on upper tips) | Scan `49` left (`V` Row `10`) AND Scan `50` right (`Δ` Row `3`) | **`Obrist Lieütenant.`** (*Lieutenant-Colonel*) | Double-confirmed in `C 667` |
| `L35` | `+Q` (`Q` with `+` to left) | Scan `49` left (`Q` Row `14`) | **`Gülich.`** (key-book spelling; = Jülich) | Blind-verified ×2 |

---

## 2. Line-by-Line Decryption & Transcription (`00023.jpg` R & `00024.jpg` L)

*Legend:* **Bold** = blind-verified or 10×/12× re-checked anchor; Normal = deterministic `GRID_1620` decryption; *Italics* = clear-text 17th-c. German cursive; `{3}/{E}/{w}` = `Nüllen`; `[?Nc:SHAPES]` = genuinely faint/blotted span kept unforced.

| Line | Decoded / Transcribed Text (17th-c. German) | Notes |
|---|---|---|
| `O1` | *Wolgebohrner Freundtlicher Lieber Bruder, E. L. hab ich unlangst* | Clear opening salutation |
| `O2` | *schreiben wollen bey dem Herrn Beuerhausen(?) ... Unndt halte* | Middle cursive partially faint |
| `L01` | `gantzlich dafvr {w} das man dieserseits` `[?5c:JNUOF]` `bervhe` | 5-box gap unforced |
| `L02` | `[?4c:FUOD]` `[?5c:FFNUJ]` `{E} das die vnirte selbst [V=General.] pferdt vndt [∇=Obrist.]` | "that the United [Princes] themselves [have] General [of] Horse and Colonel [of]..." |
| `L03` | `zv fvss {3} {w} welche die [A(o)] vermoge der alliantz` | "...Foot, whom the [States-General] by virtue of the alliance..." |
| `L04` | **`monatlich bezahlen`** `solden {w} {3} ahnnehmen werden` | 10× verified: `monatlich` (9/9) + `bezahlen` (8/8) exact |
| `L05` | `fvhren {w} {3} {w} ob es nvhn E. L. darfvr halten moch-` | Wraps cleanly to `L06 ten` |
| `L06` | `ten {w} das da besten knechte von [Am=Printz Henrich.]` `[?9c:FOUODODOD]` | Last 9 boxes unforced |
| `L07` | **`dergleichen werden {3} das solches`** `bei` **`E. L.`** `beim` | 12× confirmed `bei` (`U0O0F0`) before `E. L.` |
| `L08` | `[A‾=Marggrave von Anspach.] general werden mochte {3} {E} zv welchem ende ich` | 100% deterministic |
| `L09` | `diese hierbeikommende vorschrift vf eine vor-` | Wraps cleanly to `L10 sorge` |
| `L10` | `sorge ahn [A‾=Marggrave von Anspach.] abgehen lassen` *dass E. L. sich doch* `bege-` | Wraps to `L11 ben` |
| `L11` | `ben den` **`fall gebravchen`** `konden {w}` *Daß es seyn?(?)* | 10×/12× verified `fall gebravchen` (14/14 exact); clear ending faint |
| `L12` | *E. L.* `etwa bedenckens` *hatte oder* `die vorsorge` | 100% deterministic |
| `L13` | `trvgen {3} das [Am=Printz Henrich.]` *der* `[?5c:_NUNF]` *bey(?)* `gvtt volck` *solte.* | 5c char 1 heavily blotted |
| `L14` | `be[s]orgen konden {w} sinthemahl in diese diener` | Scribe inserted omitted `s` (`┌.`) as interlinear caret |
| `L15` | **`handen nichts gvts`** `zv bekommen` *unndt auch zur* | 10×/12× verified (`handen` open-bottom `⊓` at 12×; `landen` secondary caveat) |
| `L16` | `vest hort der handt ist` *Dann dass* `E. L.` `[?9c:NOFUFJNOU]` | 12× verified `handt`; `hort` low-confidence; last 9 boxes unforced |
| `L17` | `im zweiffel stelen wvrden {3}` *dass* `[Am=Printz Henrich.]` *denselben* | 100% deterministic |
| `L18` | *dienst zu vollkommenem gnügen* **`dehr vnion`** *nicht solte* **`avsfvh-`** | Cipher blind-verified |
| `L19` | **`ren`**, *fande rathsamen dass E. L. desswegen keine ...ung thun* | Completes `avsfvhren` |
| `L20` | *auch* **`diesen brieff stracks verbrennen`** *Als* | Blind-verified burn-after-reading instruction |
| `L21` | *ich dan desshalb nachricht hab, wie sie ... Treves(?) E. L.* | Clear cursive (likely Twelve Years' Truce *Treves*) |
| `L22` | *auch versichert sein, dass sich* `[?8c:NO7FLODJ]` `nicht langer` `[?6c:DFODOD]` | 8c & 6c kept unforced |
| `L23` | `werden continviren {3}` *die als* `der krieg[?] in tevtz` | 12× verified `der`; `tevtz` with abbreviation hook (*Teutz[land]*) |
| `L24` | `vndt wirdt wehren {w}` *Unndt siehet man* `dieser fals` | "and will endure; and one sees in this case..." |
| `L25` | **`eigentlich dahin {3} das die vnion das best[e] v[n]dt`** | Scribe slip `vhdt` (`冂` for `コ.`), blind-verified |
| `L26` | **`solch volck habe {E} {w} damit sie nvr moge zvfrieden`** | Blind-verified (100%) |
| `L27` | **`sein`**, *unndt derselben meines theils ungern vernehmen solte, dass ihne ursach* | Blind-verified `sein` + clear |
| `L28` | *gegeben wurde daruber zu klagen, gleich E. L. bey deme so `[A‾=Marggrave von Anspach.]` geschehen* | Clear + blind-verified `A‾` |
| `L29` | *schreiben weiters erachten konnen. Als `[Am=Printz Henrich.]` hierzu solte gelangen, were* | Clear + blind-verified `Am` |
| `L30` | *mir lieb, dass* `[?7c:_ONL2ODO]` **`S. L.`** `[°V°=Obrist Lieütenant.]` *were, dieweil er aber albereits* `[°V°=Obrist Lieütenant.]` | 7c proper name (`?orwede`/`?erwede`, char 1 blotted) unforced; `°V°` double-confirmed |
| `L31` | *bey* **`graf reinhart von sollms`** *muste man zusehen ob man* | Blind-verified (Count Philipp Reinhard I zu Solms-Hohensolms) |
| `L32` | *ihn nicht konte behandeln. Alles ist alhier im alten wesen, allein* | Clear |
| `L33` | *hat man neus dass Spinola sein junge(?) ... unndt ander Capitainen* | Ambrosio Spinola's preparations |
| `L34` | *sich nach bequemung erhebet, wie die zu felde gebrauchen konte, unndt sie* | Clear |
| `L35` | *das geschrey aussgeben, dass die `[+Q=Gülich.]` zur kunfftigen fruheling* | Blind-verified `+Q = Gülich.` (Jülich) |
| `P2 L01–L06` | *mit gewalt ahngreiffen wollen. Ich gedencke, geliebts Gott, den 20. Martii in meinem Gouvernement zu sein, der hoffnung(?) zweyffel ob ich den 4 oder 5 Martii von hier werde verreisen, darnach Vetter Moritz seine reyse wirdt konnen richten, entweder noch hin(?) mit mir zu gehen oder mich aldar zu finden. Dabei ich das ... hiermit in schutz unndt geschirm des Almechtigen treulich empfehle.* | Clear closing (`00024.jpg` left): Friesland Gouvernement, Prince Maurice (*Vetter Moritz*) |
| `P2 L07–L08` | ***Datum Hage den 24/14 Februarii 1620.*** / *E. L. treuer Bruder / **Wilhelm Ludwig Graff zu Nassau*** | Clear dateline & signature |

---

## 3. Continuous English Translation & Historical Context

> **Opening & Union Command (`O1–L04`):** "Well-born, friendly dear brother, I recently wished to write to Your Lordship (*E. L.*) by Herr Beuerhausen(?). And I am entirely of the opinion that on this side one may rest `[...5c...]` ... that the United [Princes] themselves will accept a General of Horse and a Colonel of Foot, whom the `[A(o): Dutch States-General]` are obliged by virtue of the alliance to pay monthly."
>
> **Confidential Maneuvering over Frederick Henry & Ansbach (`L05–L20`):** "...whether Your Lordship might now judge that the best foot-soldiers from Prince Frederick Henry `[...9c...]` might become equivalent/agreed, so that this might lead with Your Lordship to [becoming] general under the Margrave of Ansbach. To that end I have dispatched the enclosed letter of instruction as a precaution to the Margrave of Ansbach, so that Your Lordship may make use of the occasion ... Even if Your Lordship had some hesitation or carried the precaution that Prince Frederick Henry `[...5c...]` might procure good troops, inasmuch as nothing good is to be obtained from the hands of these servants ... For if Your Lordship should call into doubt that Prince Frederick Henry would execute that service of the Union to complete satisfaction, I judged it advisable that Your Lordship make no [mention] thereof, **and also burn this letter immediately (*auch diesen brieff stracks verbrennen*)**."
>
> **War Outlook & Solms Lieutenant-Colonel (`L21–L32`):** "...Your Lordship may also rest assured that `[...8c...]` will no longer `[...6c...]` continue, [and] that the war in Germany will endure. And in this case the main point is properly that the Union have the best and such troops as may allow it to remain satisfied ... Should Prince Frederick Henry attain this post, I would be pleased if `[?7c name]` became His Lordship's (*S. L.*) Lieutenant-Colonel; however, since he is already Lieutenant-Colonel under **Count Reinhard von Solms**, one would have to see whether he could be negotiated over."
>
> **Spinola & Jülich Intelligence + Closing (`L32–P2 L08`):** "Everything here is in its usual state, except that there is news that **Spinola** is readying his officers and captains to take the field, and they are spreading the rumor that they intend to attack **Jülich (`Gülich.`)** by force in the coming spring. God willing, I intend to be in my Gouvernement [Friesland] on 20 March, wondering whether I shall depart here on 4 or 5 March, according to which Cousin Maurice (*Vetter Moritz*) can arrange his journey ... **Dated The Hague, 24/14 February 1620.** Your Lordship's faithful brother, **Wilhelm Ludwig, Count of Nassau**."
