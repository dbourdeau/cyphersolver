# ff. 264r-264v, cipher passages: re-read sign by sign against the 1824 print (19-20 Dec 2026)

Base: Brice Dudout's transcription and reading of 29 Oct 2026 (`../dudout/transcription_f264r.txt`,
`../dudout/transcription_f264v.txt`, `../dudout/reading.md`), the same line numbers and the same word division.
Images: DECODE R8010 P3 (f. 264r) and P4 (f. 264v), full resolution (7551 x 10147 and 7523 x 9995 px), read in
line crops at 0.6-2.5x. External plaintext: *Mémoires et correspondance de Duplessis-Mornay* II (1824), no. XLIX
(f. 264r) and no. XLVIII (f. 264v), OCR text in `print_xlix.txt` and `print_xlviii.txt`.

Method. Each cipher clause was aligned letter by letter with the print (`align.py`, same folder). Every place where
the key's output and the print disagree, and every sign Dudout had marked doubtful (`a/b?`), was looked up on the
image. A sign is changed only where the image shows the other shape (`corrections_264.tsv`); the print says where to
look, never what to write. Three sign values were corrected or added from the print (key file `key_print.json`,
listed in `corrections_264.tsv`): **F = x** (not t: its three occurrences are "nouueaux" 263r, "executé" 264r,
"exercices" 264v), **Gh = h** (a c-curve on a tall hooked ascender, distinct from G, the 9 with a descender:
"gentilhome" 264r, "seneschaussee" 263v), **bx = c** (a long-stemmed cross, the + family; its one occurrence,
"conseils"; the annealer's s had no support).

Words whose only doubt was between two look-alike shapes (`Eb/d?`, `E3/E?`, `b/T?`, `Br/Pi?` ...) and where the shape
the reader had seen as more likely gives the printed word count as read (grade C, the print as known plaintext):
about forty of them were looked at in close crops and every one showed that shape (for instance `Eb` in "petit",
"et", "s'adressent", "tout"; `E3` then `E` in "s'adressent"; the straight-legged Π of `Br` in "besoing" against the
curved π of `Pi`). About forty more (some 19 on 264r and 21 on 264v) were not
re-examined in that pass. **24 Dec 2026:** words resting on a doubtful or changed shape were put to two blind shape
tests (`../blind_shapes/`); the marks below carry the result: **632 of 663 cipher words** (264r 254/259, 264v 378/404).
**26 Dec 2026** (`../holes_2612/`): the lone bar is s and the two uprights on one foot are x; eleven former holes read, "n'y" (3.27)
opened: 642 of 663. A second reader then confirmed "bagues" (`../second_reader_2612/`): **643 of 663** (264r 255/259, 264v 388/404). "ceus", "eus" and "trauaus" below end in the x sign.
Beyond the tests, emploie[e] and ai[l]leurs (3.46) are marked as holes because one letter is not in the signs.

Marks: plain = read; `[x]` a letter the signs as written do not give (a slip of the writer, a sign lost in the
gutter, or a second value for a look-alike sign); `‹x›` unresolved; `{x}` probable. All three are holes. Code
numbers are left out, as in Dudout's count.

## f. 264r

    2.1 cependant ne laissent d'avoir un ordre et une forme de conduite bien que
    2.2 plus secrete et n'i a petit coin ou il n'i ait quelque gentilhome capable
    2.3 et signalle auquel s'adressent les affaires qui en un besoing seroit
    2.4 suiui et obei des autres
    2.5 ia conseils establis | les
    2.6 quels raportent tout au
    2.7 perple[x]
    2.8 en cest affaire | les causes de deffiance durent
    2.9 encor veu que l'edict n'est executé en un seul article veu que de toutes les
    2.10 contrauentions on se plaint en uain veu les deloiautes qu'on uoit tous les iours
    2.11 pratiquer a l'endroit de ceus de la religion veu aussi les preparatifs et leuees
    2.12 qui ia se font en Suisse et Alemagne les munitions qui s'amassent a Lion pour
    2.13 couler tout a coup par le Rhosne et les troupes qui s'envoient en Gascongne puis
    2.14 doncque les causes de defiance durent et multiplient la raison de les retenir
    2.15 [d]emeure pareillement en son entier
    2.16 de diferer la rendition des dites places si on se uoioit
    2.17 asseure d'une bonne armee de reistres qui peust tenir la campagne et esloigne[r]
    2.18 la guerre du centre de nos provinces vers la circonference de la France
    2.19 a diferer la remise d'iceles et quand nos ennemis
    2.20 s'il ne uoit plus clair au secours de dehors qu'il n'a veu iusques a present il se
    2.21 resoudra | puis qu'il ne
    2.22 la peut retenir par plus fortes et asseurees
    2.23 si les moiens luy sont refuses par ceus pour la conservation desquel[s]
    2.24 il ne trauaille gueres moings que pour la sienne et qui en la siene ne sont
    2.25 gueres moins interesses que luy

## f. 264v

    3.1 soit en leur entretenant e suscitant des exe[r]cices et trauaus qui diuertissent
    3.2 leur esprit et leurs moiens aleurs | comme le
    3.4 et espousera les affections e factions du pape qui doresenauant le fera son bras
    3.5 droict et l'executeur de ses plus perni[c]ieux desseings
    3.7 cest de se rendre
    3.8 ou chef ou instrument principal de la ruine de ceus de la religion come ainsi soit quil ne
    3.9 peut desguiser ce faict danuers autrement
    3.10 de monsieur de {Belieure} il aloit traiter
    3.11 auec le prince de parme pour lui rendre les places qu'il tenoit au[x] estats ce qu'il lui
    3.12 [d]issuada
    3.16 ou sans doute le roy son frere craindra quil ne releue
    3.17 contre lui un party de malcontens
    3.18 quelque desseing en angleterre
    3.19 et escosse
    3.20 italien qui sert dingenieur a lisbone dont
    3.21 les letres me sont uenues es mains
    3.22 pour le reioindre auec ceste maison ennemie de la chrestiente et particulierement
    3.23 de lestat dangleterre a quoi ueu les pratiques ordinaires de ceu[x] de guise en escose
    3.24 doit remedier
    3.25 chef de la guere contre ceus de la religion en le son frere a
    3.26 {defie} tant du roi son frere
    3.27 quil | la charge dune {armee} | a sa deuotion ce qu'il {n'y} a aparence que le
    3.28 roi lui permete
    3.29 scai ie bien | le s[e]ul mariage de
    3.30 cest [au] reste un prince
    3.31 qui
    3.32 sortir de la une armee de reistres pour la ieter et espandre sur le
    3.33 pais de celui qui
    3.34 tandis que le party de ceus de la religion demeurera ferme en et
    3.35 es les auront peu de moien de lui malfaire et pourtant ele a interest a ne les laisser perdre
    3.36 et pour les
    3.37 quand a la france
    3.38 et qu'ele a la verite n'a traites ni selon sa qualite ni selon la leur ele les a abandonnes en leur
    3.39 besoin les a laisses en tant qu'en ele a esté et en risee et en proie a leurs ennemis les a mesmes traites
    3.40 indignement en leurs personnes et des leurs | enuers tous autres et non de tele
    3.41 qualite qu'eus | s'ose[n]t plus atendre a son amitie qu'ils ont tant recherchee en uain et ne
    3.42 sauent s'il lui font plaisir de luy ofrir leur seruice
    3.43 ele n'a pas despende un denier pour eux encor
    3.44 que | moiennant certaines bagues
    3.46 qui peut estre eussent bien este aussi utilement emploie[e] ai[l]leurs si est ce qu'ele a
    3.48 a {sauoir} les moiens qu'ele peut tenir et pour se renforcer daliances
    3.49 et pour diuertir les eforts de ses ennemis sans beaucoup s'i[n]commoder

## What changed against Dudout's reading (29 Oct 2026)

- Read now from the image (sign corrected where the image shows another shape): "tout" 2.6 (`f q dd` is one u-sign
  and `Eb`); "raportent" 2.6 (`d` is `Eb`); "leuees" 2.11 (`U` is 7 and L written together); "puis" 2.13 (top-barred
  X = p, two-bowled ε = s); "uoioit" 2.16 (the long-s with a loop at the top, not φ); "esloigne" 2.17 (`dd` is the
  loop-and-stem n); "qui" 2.24 (`d` is the Latin-d shape); "sont" 2.24 (the β at the edge of the gutter had not been
  transcribed); "gueres" twice 2.24-2.25 (two-bowled ε); "soit" 3.1 (β, not b); "entretenant" 3.1 (`b`, `wf`);
  "trauaus" 3.1 (seven signs re-read: `Eb ϖ̄ Tu f psi T II`); "diuertissent" 3.2 (`wf`); "factions" 3.4 (`E3`);
  "pape" 3.4 (top-barred X); "fera" 3.4 (dots with a bar, the f sign); "droict" 3.5 (+); "et" 3.5 (`Eb`); "chef" 3.8
  (rounded U = h, stem with dots = f); "il" 3.10 (open cup, i); "estats" 3.11 (`dd d/dd?` is one `Eb`); "son" 3.16
  (`E3`, `PiG`); "es" 3.35 is "ès" (en les), not a misreading; "scai ie" 3.29 (two words); "de" 3.29 (721 = e + 21);
  "qu'ele peut", "et pour", "pour", "diuertir", "eforts", "beaucoup" 3.48-3.49 (top-barred X = p, T with its top
  bar where b was read; `I :2` is one f).
- Read with a corrected key value: "executé" 2.9 (F = x), "gentilhome" 2.2 (Gh = h).
- Still holes, each with its reason in `../NOTES.md` ("Remaining gaps").
