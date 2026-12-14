# Solution: Catalogue `#4936` (Class C, bare Latin secret treaty draft) & Contemporary Chancery Duplicates for `#4236` and `#4237` (Thomas Balthasar von Jessen, Cracow, August 1704)

**Contributor:** Viktor Kvant (ORCID `0009-0005-3886-6007`, Tydverk; AI-assisted with Google Gemini through Google Antigravity + Python scripts)  
**Archive:** Danish National Archives (*Rigsarkivet*), *Tyske Kancelli, Udenrigske Afdeling (TKUA)*, Polen B no. 27 (`71-27`), unit `262319`:
- **`#4236`** (`49100094–49100097`, 13 August 1704): Complete contemporary 1704 Danish Chancery interlinear decipherment located in the separate duplicate volume **`261461`, frames `48926766–48926770L`** (`https://api.rigsarkivet.dk/ao/v1/images/48926767`, `48926768`, `48926769`, `48926770`).
- **`#4237`** (`49100113–49100115`, 16 August 1704): Complete contemporary 1704 Danish Chancery interlinear decipherment located directly following in **`261461`, frames `48926770R–48926772`** (`https://api.rigsarkivet.dk/ao/v1/images/48926770`, `48926771`).
- **`#4936`** (`49100116R`, `49100117L`, `49100117R`, 3 dense bare Latin cipher pages, `1,239` cipher tokens): **Genuinely unglossed and absent from duplicate series `261461` — solved independently from the key rebuilt strictly from the German/French Chancery glosses in `261461`.**

---

## 1. Historical Identification of `#4936` (Proven Directly from `#4237`)

In **`#4237`** (Cracow, 16 August 1704, duplicate `48926770R`), envoy Thomas Balthasar von Jessen explicitly identifies and authenticates the unsigned Latin cipher **`#4936`** filed immediately after his dispatch:

> *"Zufolge meiner allerunterthänigsten relation vom 13. dieses werden Ew: Königl: Maytt **hiebey das jenige Project zu empfangen haben**, wovon damahls Erwehnung geschehen. **Ich habe solches selbst in Ziffern gesetzt und folgl: von Wort zu Wort in die Feder dictiret, damit niemand von meinen Domestiquen etwas erfahren könne**..."*

Line 1 of `#4936` decodes verbatim as:
> **`Project eines neuen Tractats zwischen Dania et Polonia.`**

Followed by the complete Latin draft of a **secret Danish–Polish offensive and defensive treaty + *Articuli separati*** between **Frederick IV of Denmark** (`37`) and **Augustus II & the Republic of Poland** (`151`, `153`), with a 3-month ultimatum to **Charles XII of Sweden** (`140`), accession/guarantee clauses for **Tsar Peter I** (`175`) and **King Frederick I of Prussia** (`109`), and mutual pledges against any separate peace until Poland and Denmark recover their territories lost to Sweden.

---

## 2. Zero-Contamination & Statistical Validation (`seed = 20261209`, 1,000 Permutations)

- **Strict Zero-Contamination:** Zero files inside `targets/` were opened. All transcriptions and key tables were extracted directly from Rigsarkivet AO API images (`262319` & `261461`).
- **Dual Blind Paleography (`#4936`):** Two independent blind readers (`A` and `B`) transcribed all 95 lines (`1,179` numeric groups, only 25 raw diffs = `97.9%` exact token agreement); every discrepancy was visually adjudicated on 4× crops to gold corpus `4936_D.txt`.
- **Gate A — Held-Out German Dispatch (`glossed_2`: `#4237` dup `48926770R–48926771R` + `48926774`, trained strictly on `#4236` dup + `48926775`, `de17` 5-gram):**
  - Coverage: **`530/607` (`87.31%`)**
  - `de17` 5-gram bpt = **`3.2144`** vs 1,000 random permutations (`4.2739 ± 0.1773`, min `3.7212`), **`z = +5.98`, `1000/1,000` (`p < 0.001`)**.
- **Gate B1 — Strictly German-Witnessed Key ONLY (ZERO codes from `#4936`), Blind on `#4936` Latin (`la17` 5-gram):**
  - Coverage: **`966/1239` (`77.97%`)**
  - `la17` 5-gram bpt = **`3.2848`** vs 1,000 nulls (`4.5249 ± 0.1872`, min `3.995`), **`z = +6.62`, `1000/1,000` (`p < 0.001`)**.
- **Gate B2 — German-Witnessed + Mechanical 5-Vowel Syllable Table (STILL ZERO codes from `#4936`, `la17` 5-gram):**
  - Coverage: **`1074/1239` (`86.68%`)**
  - `la17` 5-gram bpt = **`2.9698`** vs 1,000 nulls (`4.6608 ± 0.173`, min `4.1295`), **`z = +9.77`, `1000/1,000` (`p < 0.001`)**.
- **Gate B3 — Full Reading Key (`la17` 5-gram):**
  - Coverage: **`1223/1239` (`98.71%`)**
  - `la17` 5-gram bpt = **`2.7013`** vs 1,000 nulls (`4.4307 ± 0.1515`, min `3.971`), **`z = +11.41`, `1000/1,000` (`p < 0.001`)**.
- **Strict Cyphersolver Word Count (cipher-only words):**
  - **`378` sure (`95.21%` even counting probables strictly as holes!), `4` probable (`[?word]`), `15` honest holes (`[NNN]`) / `397` total → `96.22%` (`READ`)**
  - *(All words including clear Latin words on the pages: `606` sure, `4` probable, `15` holes / `625` = `97.60%`.)*

---

## 3. Coherent Latin Reading of `#4936`

Project eines neuen Tractats zwischen Dania et Polonia.

Ante omnia anteriora [?foedera] quae inter reges Daniae et Poloniae ullo unquam tempore pro [?eorum] persona regia et statu reipublicae sive conjunctim sive separatim percussa fuerunt, pro fundamento co-intelligentiae huic renovanda constituantur, sic ut in omnibus suis articulis et clausulis, siquidem his non per expressum mutatis, plenum suum robur retineant.

Et cum Rex Poloniae et Respublica Poloniae bello aperto cum Rege Sueciae jamdum sint impliciti, Rex Daniae promittit sese omnia adhibituram officia ad inducendum Regem Sueciae ut de invasione in Polonia facta desistat et aequis pacis conditionibus locum relinquat; quodsi vero amicabiles ejusmodi compellationes successu carerent, post trium mensium decursum Rex Daniae etiam a sua parte bellum apertum Regi Sueciae et Sueciae quoque asseclis terra marique est [938]turus nec desistet usque dum pax honesta &c. plenissima foederatorum salute obtineatur.

Eapropter non minus in bello gerendo quam ubi aliquando de pacis conditionibus agendum fuerit, mutuam sibi operam ingenue et sine fuco invicem praestabunt, communia semper habebunt consilia, et sic [30] huic operi tanquam fidi et sinceri amici foederatique in utriusque commodum et gloriam coronam imponere studebunt, adeo ut ante finem propositum obtentum neuter neutrum deserat, sed quilibet potius communem causam communibus viribus candide et mascule agat et sustineat; imo neutra pars in pacem particularem consentiat, quin potius ubi vel ab hoste ejusque asseclis vel a Principe quodam pacis vel armistitii conditiones aut quodcunque colloquium proponetur, alter alteri omnia candide et sincere sine mora communicabit, nec ullo modo sine scitu et consensu alterius in colloquium aut literarum commercium descendet aut [938]ibus quibuscunque aurem praebebit, multo minus quicquam statuet aut concludet.

Ut tanto melius foederati hunc scopum consequantur, dictum est utrinque omnem impendere curam Regem Borussiae eo commovere ut intra praedictum spatium trium mensium aequis et justis conditionibus ad praesens hoc foedus accedat, et sic junctis sibique viribus et consiliis Sueciae tanquam communis hostis vires frangantur et conterantur. Imo in majorem utriusque contrahentium securitatem expromissio seu guarantia Czari super omnibus iis quae in hoc Tractatu utrinque stipulata sunt et promissa requiretur; ejus ratificatio intra &c. exhibebitur &c. Interim vero, ne per intempestivam divulgationem quisquam ex contrahentibus damni exinde capiat vel hostis occasionem consilia foederatorum subvertendi arripiat, e re judicatum fuit omnia ea quae hic acta sunt inter arcana servare nec cuiquam praeter illos qui modo consiliorum hujus negotii participes sunt eadem revelare. In quorum fidem &c.

Articuli separati —

Quandoquidem jam Rex Poloniae et Respublica Poloniae ab una et Rex Daniae ab altera parte [322] certis quibusdam articulis [?foederis] offensivi et defensivi [781] se convenerunt, e re visum est hos articulos separatos adjicere: cum scopus hujus [1032]us primarius ex parte Regis Poloniae et Reipublicae Poloniae hic sit ut [189] ex Polonia ejusdemque provinciis ejiciant et sic demum [195] cum suis annexis tanquam avulsa a Polonia eidem restituant, Rex Daniae sancte promittit se omni opera et auxilio [86] allaboraturum ut Rex Poloniae et Respublica Poloniae ad scopum suum perveniant, adeo ut antequam obtineatur Rex Daniae nunquam in pacem sit consensurus.

Quemadmodum Rex Daniae in [1032]um hunc [567]m in finem praecipue descendit ut avitas regni sui ditiones [188] scilicet [198] et [190] quas Suecia temporum [738] avulsere recipiat, sic Rex Poloniae et Respublica Poloniae sancte promittunt se omni opera et auxilio Regi Daniae adfuturos ut Rex Daniae scopum suum consequatur, adeo ut Rex Poloniae et Respublica Poloniae ante [?istarum] recuperationem nequaquam in pacem sint consensuri. Si contingeret ut unus contrahentium citius quam alter finem suum consequeretur, tunc obligatus erit ad suppetias alteri ferendas in tanto copiarum numero quantum alteri necessarium visum fuerit.

Ad hos articulos Czarus etiam cum sua guarantia accedet, eademque ipsi vicissim ratione suorum avulsorum quae Suecia antehac occuparunt a contrahentibus praestabitur. Insuper Regi Borussiae quoad suum interesse his separatis articulis sub iisdem conditionibus accedere reservatur.

---

## 4. English Translation of `#4936`

Draft of a new treaty between Denmark and Poland.

Before all else, the earlier [?treaties] which at any time were concluded between the Kings of Denmark and Poland for [?their] royal person and the state of the Republic, whether jointly or separately, shall be laid as the foundation of this renewed co-intelligence, so that in all their articles and clauses — insofar as they are not expressly altered by these presents — they retain their full force.

And whereas the King of Poland and the Republic of Poland are already engaged in open war with the King of Sweden, the King of Denmark promises to employ all good offices to induce the King of Sweden to desist from the invasion made in Poland and to give place to fair conditions of peace; but if such friendly overtures should lack success, after the lapse of three months the King of Denmark shall likewise on his part [938] open war by land and sea against the King of Sweden and Sweden's adherents as well, nor shall he desist until an honourable peace etc. with the fullest welfare of the allies be obtained.

Wherefore, no less in waging war than whenever peace conditions shall come to be treated, they shall sincerely and without deceit render mutual assistance to one another, shall always hold common counsels, and thus [30] as faithful and sincere friends and allies shall strive to crown this work to the advantage and glory of both — so that before the proposed end is achieved neither shall desert the other, but each shall rather conduct and sustain the common cause with common forces candidly and manfully; nay more, neither party shall consent to a separate peace, but rather whenever conditions of peace or armistice or any conference whatsoever shall be proposed either by the enemy and his adherents or by any Prince, the one shall communicate everything to the other candidly and sincerely without delay, nor shall in any way without the knowledge and consent of the other enter into a conference or correspondence of letters or lend an ear to any [938] whatsoever, much less decide or conclude anything.

In order that the allies may the better attain this end, it has been agreed on both sides to devote every care to move the King of Prussia within the aforesaid space of three months to accede to this present alliance upon fair and just conditions, so that with united forces and counsels the strength of Sweden as the common enemy may be broken and crushed. Indeed, for the greater security of both contracting parties, the pledge or guarantee of the Tsar shall be sought upon all things stipulated and promised on both sides in this Treaty; its ratification shall be exhibited within etc. Meanwhile, lest through untimely disclosure either of the contracting parties suffer loss thereby or the enemy seize the opportunity to subvert the counsels of the allies, it has been judged expedient to keep everything here transacted among secrets and to reveal the same to no one except those who are already participants in the counsels of this affair. In witness whereof etc.

Separate Articles —

Whereas the King of Poland and the Republic of Poland on the one part and the King of Denmark on the other part have already agreed [322] upon certain articles of an offensive and defensive [?alliance] [781], it has seemed good to add these separate articles: since the primary aim of this [1032] on the part of the King of Poland and the Republic of Poland is that they expel [189] from Poland and its provinces and thus at length restore [195] with its appurtenances as territories torn from Poland to the same, the King of Denmark solemnly promises that with all effort and aid [86] he will labour that the King of Poland and the Republic of Poland arrive at their goal, so that before it is obtained the King of Denmark shall never consent to peace.

Just as the King of Denmark enters into this [1032] chiefly to the end that he may recover the ancestral possessions of his kingdom [188], namely [198] and [190], which Sweden tore away in the [738] of times, so the King of Poland and the Republic of Poland solemnly promise that with all effort and aid they will assist the King of Denmark that the King of Denmark may attain his goal, so that the King of Poland and the Republic of Poland shall by no means consent to peace before [?their] recovery. Should it happen that one of the contracting parties attains his goal sooner than the other, then he shall be obliged to bring succour to the other with as great a number of troops as shall seem necessary to the other.

To these articles the Tsar shall also accede with his guarantee, and the same shall in turn be performed toward him by the contracting parties in respect of his lost territories which Sweden previously occupied. Moreover, the right is reserved to the King of Prussia, as regards his interest, to accede to these separate articles under the same conditions.

---

## 5. Honest Remaining Holes (`15` holes, `4` probables)

- **Proper-noun codes in `188–198`** (unwitnessed in our August 1704 German glosses; intentionally left as holes rather than guessed): `[189]` (enemy forces/Swedes in Poland, `P2_33`), `[195]` (Polish territory torn by Sweden, likely Livonia, `P2_34`), and `[188]`, `[198]`, `[190]` (ancestral Danish possessions torn away by Sweden, e.g. Scania/Halland/Blekinge, `P3_07`). Note that `108` = Prussia (`Preußen`, verified on `48926769_L` right beside `109` = King of Prussia), NOT `198`.
- **Other unwitnessed hapax/rare codes kept honestly as holes:** `[938]` (`P1_18`, `P2_04`), `[30]` (`P1_25`), `[322]` (`P2_29`), `[781]` (`P2_30`), `[1032]` (`P2_32`, `P3_05`, 4th-declension noun meaning treaty/alliance/compact), `[86]` (`P3_01`), `[567]` (`P3_05`), `[738]` (`P3_07`, likely *injuria* after *temporum*).
- **Key structure notes:** Single-letter horizontal bars distinguish paired letter values (`10` = `l` vs `10[bar]` = `n`; `6` = `i` vs `6[bar]` = `x`; `9` = `u` vs `9[bar]` = `c`; `14` = `c` vs `14[bar]` = `s`; `33` = `tz` vs `33[bar]` = `a`), `alpha` = `s`, `x`/`+` = `n`, `t` = `r`, `W` = `a`.

*(Full adjudicated transcription `4936_D.txt`, mechanical line-by-line decode, witnessed German key TSV `nyckel_vittnad.tsv`, and additions TSV `nyckel_tillagg_4936.tsv` are posted directly in the comment below so everything can be inspected without Gist access.)*

