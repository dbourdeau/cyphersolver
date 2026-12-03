# Reading of DECODE R4339 (Johan Adler Salvius to Axel Oxenstierna, Lubeck, 27 June 1633 OS)

**State:** decoded, not read (see exact cipher-word and hole counts below; `decode_r4339.txt` holds the separate unedited mechanical output of `scripts/decode_r4339.py` applying `key.tsv` to `transcription_r4339.txt`).

**Coverage:** Complete text of all local scan crops of `DECODE R4339` (Page 1 from salutation line 2 to bottom, Page 2 complete with slight right-margin trim of 1 to 3 letters on some clear words marked in brackets, and Page 3 full Latin Postscriptum). The top salutation line of Page 1, the upper Swedish closing of Page 3 (continuing from catchword `motte` to the dateline "Datum Lubeck den 27. Junij Stil. vet. Ao 1633" and `JAS` monogram), and Page 4 (wrapper/address or blank leaf) are not present in the local scan crops and are not transcribed here.

## Markup and departure conventions

- `**word**`: cipher word decoded from `key.tsv` (two-digit homophonic run, glossed nomenclator code, or glossed function code).
- `[?code]`: unvalued cipher group left open (every `[?code]` is counted as a hole).
- Every departure from the unedited mechanical output of `decode_r4339.txt` is explicitly marked inline and listed in the Departure Register below.

## Automated counts across all cipher words in R4339

Produced directly by `python3 targets/oxenstierna1633/scripts/decode_r4339.py`:

| Measure | Count | Share |
| --- | --- | --- |
| Total cipher words / groups in scanned pages (P1, P2, P3 Postscriptum) | 106 | 100.0% |
| Two-digit alphabetical runs decoded cleanly by `key.tsv` | 14 of 15 | 13.2% |
| Two-digit alphabetical runs with unvalued token / departure (`73.62.32.26.19.20.18`) | 1 of 15 | 0.9% |
| Glossed nomenclator occurrences resolved from `R4338`/`R4340` (7 distinct codes) | 16 | 15.1% |
| Glossed function-code occurrences resolved from `R4338`/`R4340` (8 distinct codes) | 32 | 30.2% |
| Unvalued nomenclator / letter-code occurrences (37 distinct codes) | 43 | 40.6% |
| **Sure cipher words (mechanical full key, zero `[?...]` in group)** | **62 / 106** | **58.5%** |
| **Holes (mechanical full key: 43 unvalued codes + 1 partial run)** | **44 / 106** | **41.5%** |
| **Strict sure cipher words (also flagging 3 syntactically uncertain `tt.` occurrences)** | **59 / 106** | **55.7%** |
| **Strict holes/uncertainties (43 unvalued + 1 partial run + 3 `tt.`)** | **47 / 106** | **44.3%** |
| Directly glossed-only subset (zero `R4339` letter/null inference: `gener` + 16 nom. + 32 func.) | 49 / 106 | 46.2% |
| Two-digit tokens inside the 15 runs (glossed / inferred / unvalued) | 93 / 45 / 1 (of 139) | 66.9% glossed |
| All individual cipher tokens across R4339 (valued / total) | 186 / 230 | 80.9% |

Because 44 of 106 cipher groups (47 counting the 3 syntactically uncertain `tt.` occurrences) are holes distributed across nearly every cipher-bearing sentence on Pages 1 to 3, `R4339` does not meet the CypherSolver read bar (0.95) and stays filed as **decoded, not read**.

## Full reading in manuscript order

### Page 1

[cropped: Hoghwelborne Herre,] gunstige patron:

Aff den 21/31. Junij malte E. Exc: Jagh korteligen, hwadh Jagh har i Lubeck muntligh proponerade, och hwadh the migh muntligen swarade, och att iagh sadant skrifftligh begarandes worde. Sadana Radsens skrifftlige resolution hafwer Jagh nu sedhan bekommet, sasom den lydher sub lit. A. Aff hwilken oachtadt Jagh ringa hopp sagh, replicerade iagh lijkwist ther opa (icke uthan betanckiande) skrifftligen, at bekomma nagot mehr **liws** [mech: `li(v/w)s`] **i** desse, ut mihi videtur, **obscure** **och** **ambigue** saker, sasom Copian aff mijn replica sub lit. B. uthwijser. Hwaropa iagh fuller ingen wijdare skrifftligh swar begarede, Lijkwist brachte the migh effter twa dagars efterblifwande, innelagde andtlige resolution sub litt. C. och onskede migh thermedh lycka pa reesan.

Hwadh nu ther at ar, warder E. E. alrabast domendes. The syne fuller theruthinnan hafwa en godh meningh, att the skiuta saken pa een general, dett Heilbrunniske Beslutet lijkmatigh, Creissverfassung. **Men** Jagh hafwer theruthinnan desse betanckiande,

1. forlata the oss nu dessemellan aldeles, och Hamburg follier theres Exempell.
2. **videntur** [mech: `(v/w)identur`] mehr sokia denne **dilation** att skona sigh, winna tidh, see, hwart uth saken hwalfwer, pa thet the kunna sigh desto batter och tijt lanckia: an att the holla thz sa bast wara for oss och caa [causa] communi. Ty **Salvius** [?2082]^r nu fuller tammeligen desse [?298]^r **gemuther**: **de/dem** [?2792] altidh [?232] orsaker, an **de/dem** **i** [?1823] hafwa.
3. Ty the [?2365] [?q.] [?752] ther **medh** an **Swerige**. Ty [?O.] **ar** ofwer **war** [?tt. syntax uncertain] machtog jaloux, **och** arnar giora [?Oo.] **Holsten** **och** desse [?880] **och** [?881] tillijka medh **sigh** till een **balance** [?b.7.] **Swerige**.
4. ar iagh adverterat forr an iagh hijt kom, att [?2888] hafwer [?936]^t om **de/dem** skulle widh **Salvius** [?250] **condolera** H. Kon. M^ts salige [?3376]: **och** ar [?794]^erat quod **intet** att the **intet** **denigrera** **sigh** wijdare hoos [?2066 1/2] thet **Salvius** och sedhan befann, ty ther offwer giordes icke den ringeste signification.
5. wele **de/dem** **intet** saja [?r.] [?2031] **af** the har till [del: och] efter H. K. M^ts dodh forde consilier och anstalte Verfassung.
6. Saja the sigh icke wele undraga sigh thz algemaine Evangelische welwasende och den tydske frijheten: **Men** det **ar** **ambiguum** **och** sa snart emot [?b.7.] **war** [?tt. syntax uncertain] som **medh** **Swerige**. Ty the sprangia denne

### Page 2

maximen uth, Man moste sa undflij den [?2633] [?3180] att [?2320] **intet** rak[a] [?55] den [?3144]^e. Hwilke allestads are **Lebzelters** [?3841].

Effter som (pro. 7.) E. E. icke skole mangestade[s] finna, at the nambna [?849] **Swerige** eller att the **medh** **war** [?tt. syntax uncertain] **och** **Swerige** myk[et] hafwa till att gore: uthan blifwa allenast in terminis generalissim[is] och nampna sa myket then Fransosische ambassadeurn (snart sagt) som E. E. och doch alle badhe, efter the tydske Standerne.

8. hafwer iagh aff fornambe mans mun, at fornemlige [?2887] [?1807] **har** hafwer sagt till them **i** [?3162] the holla aldeles ther fore at keijsaren larer beholla offwerhanden: pa hwilket fall the meena, at hwadh the hartill dags hafwa oss contribuerat, thet kun[ne] the fuller excusera, sigh hafwa giordt praesente exercitu coacti, ut Indi Diabolo, ne noceat: Men har effter moste the sij huru the keijs[a]ren icke wijdare offendera.
9. Ser E. E. huru hogt the exmutza the licent gravamina i Ostersion: Och hwadh mehra sadant wore, thz fuller particularius opteknas kunde, om nodigt wore. E. E. warder alrabast sielf ther aff besinnande, quam vim sada[nt] betanckiande hafwer. Skall iagh for min person inter duo mala uthwalia ettdera, Sa will iagh heller hoos E. E. i denne saken synes formyket [?304]... an **incuriosus**. Gudh gifwe, iagh funne migh andtligen theruthinnan bedragen.

Doch hoppas Jagh, om E. E. kunde sielff komma hijt i Creissen, hol[la] conventen, och personligen drijfwa warcket, (hwilket iagh de[t] endeste och baste remedium holler) att thz annu fuller in commun[i] skall ga for sigh; Doch ar tidhen thet fornembste, i acht till att taga, Gudh gifwe E. E. sa wist affkomma kunde, att [?2320] m[a] **prevenire** [mech: `pre(v/w)enire`] [?Oo.] **och** [?O.]. Jagh holler intz rads[amt] nagot skrifftligen mehr medh dem at communicera, uthan warder them personligen besokiande, och rycker thermedh, pa H. Gabriel Oxenstiernas begaran, i dagh genom Mechelburg at Wolgast. Hwadh medell iagh nu i medler tidh hafwer att contentera the manga wexslar pa migh dragna are, thz later iagh E. E[xc.] gunsteligen besinna, Koparmyntet ar mast obligerat, och guarnisonerna, sa wal som Magazinerna fordra inthz lijtet. Beder fordenskuldh pa det hogste, om nagon antsatt aff th[e] Fransosische, Englische eller Hollandische subsidierna komma [catchword: motte]

### Page 3 (Postscriptum)

Illustrissime Domine, si videor fortasse nimium indulsisse [?304]: obsecro, tribuat id benigne [?3218] meae. Si sincere sentiunt quod scribunt; tolerari forte poterunt. Sin minus; vel pacem interim sperant, vel rerum conversionem, vel certe Electorem Saxoniae foederi Heilbrunnensi non accessurum: atq[ue] ita se quoq[ue] excusatos fore. Conventus universalis animos intentionesq[ue] propius aperiet. Rex Daniae nondum e Dania redijt. Hamela hic tandem pactis capta creditur. Kniphusius lentam obsidionem, bono Evangelicoru[m] hostiumq[ue] damno, excusat. Loquaculum vulgus non ita hic intelligit. Quod negocia mea non parum remoratur.

Lebzelter hodie Hamburgo huc venit; **gener** hujus melioris [?828]^is **i** **aurem** [mech: `auremm[?18]`; trailing `20.18` open] mihi dixit, petere pecuniam, suadere totalem **af** **Swerige** **separationem** vel saltem [?2523]^m sed ex ore [?828]^is **intet** obtenturum certo putavit. Potissima arg[umen]ta persuadentia hoc loco sunt [?1545] **och** [?1548] tam pro me, quam illo.

## All 15 two-digit alphabetical runs in R4339

| Place | Cipher sequence | Mechanical decode (`key.tsv`) | Reading | Status |
| --- | --- | --- | --- | --- |
| `P1_L07` | `29.51.59.16.93` | `li(v/w)s` | `liws` (*ljus*, light) | complete (uses inferred `93=null`) |
| `P1_L08` | `64.71.15.50.60.30.25` | `obscure` | `obscure` | complete (uses inferred `15=s`) |
| `P1_L08` | `73.19.69.52.75.62.26.86` | `ambigue` | `ambigue` | complete (uses inferred `52=i, 62=u, 86=null`) |
| `P1_L17-18` | `57.51.47.26.80.82.62.31` | `(v/w)identur` | `videntur` | complete (uses inferred `57=v/w, 47=d, 62=u`) |
| `P1_L18` | `47.53.28.73.81.51.65.79.87.95` | `dilation` | `dilation` | complete (uses inferred `47=d, 53=i, 28=l, 65=o`) |
| `P1_L25` | `71.72.27.73.78.49.25.93.85.87` | `balance` | `balance` | complete (uses inferred `27=l, 78=n, 49=c, 93/85=null`) |
| `P1_L27` | `50.64.80.45.63.29.25.32.74` | `condolera` | `condolera` | complete (uses inferred `45=d, 63=o, 74=a`) |
| `P1_L28-29` | `46.24.79.53.76.30.26.31.73.86` | `denigrera` | `denigrera` | complete (uses inferred `46=d, 53=i, 86=null`) |
| `P1_L34` | `73.20.89.70.51.77.60.62.19.89` | `ambiguum` | `ambiguum` | complete (uses inferred `20=m, 70=b, 77=g, 62=u, 89=null`) |
| `P2_L02-03` | `87.27.26.69.12.24.28.82.25.30.95.15.84` | `lebzelters` | `Lebzelters` | complete (uses inferred `27/28=l, 12=z, 15=s, 84=null`) |
| `P2_L20` | `90.51.80.50.60.30.53.64.16.62.16.86` | `incuriosus` | `incuriosus` | complete (uses inferred `53=i, 62=u, 90/86=null`) |
| `P2_L27` | `92.56.32.25.58.24.79.51.32.26` | `pre(v/w)enire` | `prevenire` | complete (uses inferred `58=v/w, 92=null`) |
| `P3_L11` | `75.25.80.24.30` | `gener` | `gener` | complete (100% glossed letters) |
| `P3_L12` | `73.62.32.26.19.20.18` | `auremm[?18]` | `aurem` + `[?20.18]` | **hole/departure** (`18` unvalued; extra `20=m` after `19=m`) |
| `P3_L13` | `16.26.56.73.30.74.95.81.51.64.87.80.24.20.88` | `separationem` | `separationem` | complete (uses inferred `74=a, 20=m, 88=null`) |

## Departure register (every difference between mechanical `decode_r4339.txt` and this reading)

1. **`P3_L12` (`73.62.32.26.19.20.18`):** Mechanical output is `auremm[?18]` because `key.tsv` maps `19=m`, `20=m`, and has no entry for `18`. The Latin context (`i ... mihi dixit`, matching Salvius's own clear phrase `sadhe migh in aurem` on `R4338 P2 l. 31`) strongly indicates `aurem` for `73.62.32.26.19`, leaving trailing `20.18` unexplained (possible scribal slip or separate two-code group). Counted as a hole in all tallies.
2. **Allograph selection `(v/w)` on `P1_L07`, `P1_L17`, `P2_L27`:** `key.tsv` encodes the `57-59` block as `v/w` (`59` is glossed `w` in `Bulow`). The reading selects `w` in Swedish `liws` (`P1_L07`) and `v` in Latin `videntur` (`P1_L17`) and `prevenire` (`P2_L27`).
3. **Capitalization on `P2_L02` (`lebzelters` -> `Lebzelters`):** Proper name of Saxon envoy Friedrich Lebzelter (named in clear on `P3_L11`).
4. **Syntactic flag on `tt.` (`P1_L24`, `P1_L35`, `P2_L04`):** `key.tsv` carries the literal `R4340 P3 l. 13` gloss `war` (`them tt. 2103:` = `them war Drottning`). In `R4339`, `tt.` stands in standalone noun-phrase slots (`ofwer tt. machtog jaloux`, `emot [?b.7.] tt. som medh Swerige`, `medh tt. och Swerige`), suggesting a first-person plural / Swedish-side pronoun or title rather than simple possessive `war`. Flagged in the strict count (`59/106`, `47` holes/uncertainties).
5. **Unvalued nomenclator and letter codes (43 occurrences across 37 distinct codes):** Every one is left bracketed as `[?code]` without guessing, even where German alphabetical order in the 1633 nomenclator suggests a semantic neighborhood (for example `2082^r` near `2080 kein`/`2086 Kindt`, `2523^m` next to `2522 Neustadt`, `3376` in the `T`-band after `M^ts salige`, `828^is` in the `C`-band).

## Summary of partial content recovered (with holes marked)

Seven months after King Gustavus Adolphus's death at Lutzen, Salvius writes from Lubeck on 27 June 1633 (OS) summarizing his written exchanges (enclosures A, B, and C) with the Lubeck council, which seeks to defer action to a general circle assembly. He lists nine numbered reservations (with many nomenclator codes still open): Lubeck and Hamburg appear to seek **delay** (`dilation`) to watch how the war turns; `[?O.]` is intensely jealous and aims to draw **Holstein** and `[?880]`, `[?881]` into a **balance** against **Sweden**; an insider tip warned Salvius that `[?2888]` debated whether to **condole** (`condolera`) with **Salvius** on the King's late `[?3376]` and voted **no** so as not to **compromise/blacken** (`denigrera`) themselves with `[?2066 1/2]`; their pledge to the Evangelical cause is **ambiguous** (`ambiguum`); everywhere are **Lebzelters** `[?3841]`; Salvius would rather appear too `[?304]` than **negligent** (`incuriosus`) and urges Oxenstierna to come personally to **forestall** (`prevenire`) `[?Oo.]` and `[?O.]`. In the Latin Postscriptum, Salvius reports that Hameln is believed taken on terms (with Kniphausen defending the slow siege) and that Friedrich Lebzelter arrived that day from Hamburg; the **son-in-law** (`gener`) of this better `[?828]^is` told him in his **ear** (`aurem [?20.18]`) that Lebzelter is seeking money and urging a total **separation** (`separationem`) from **Sweden** or at least `[?2523]^m`, though he judged from `[?828]^is`'s mouth that he would **not** obtain it.
