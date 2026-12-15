# JUDGE REPORT: judge_ogrodzki4 (blind, strict)

Judged 4 Dec 2026. Only the files in in/ were read. No web search, no other folder opened. Scoring by scripts/score.py (python3 -I) from per-line judgments in scripts/judgments.py; the script checks that every line's judged groups equal its group count.

## Counts and arithmetic

| Page | Groups shown | SENSE | NOT | Share SENSE |
|---|---|---|---|---|
| A | 349 | 240 | 109 | 240 / 349 = 68.77% |
| B | 352 | 218 | 134 | 218 / 352 = 61.93% |
| C | 605 | 389 | 216 | 389 / 605 = 64.30% |
| D | 289 | 195 | 94 | 195 / 289 = 67.47% |
| Pooled | 349+352+605+289 = 1595 | 240+218+389+195 = 1042 | 553 | 1042 / 1595 = 65.33% |

Group totals match the headers (349, 352, 605, 289).

## Rules applied

- SENSE only if the group is part of a word or phrase that reads as 1770s Polish or French in context. Period spellings allowed (y for i/j, c for ć, e for ę, l for ł, u for v in French, -ey endings, mięszkanie, iasność, kraiem).
- A word that needs a letter added, removed or changed (Królwic, Pruki, twiedzą, odrosiła, enerał, publicum as puzalicum, d'Aguguillo, wszystkJego, trzeeba, sofistyznemi ...) has all its groups marked NOT, and so do groups with no reading.
- ∅ groups (A 4, B 3, C 7, D 1 = 15): all marked NOT. None sat where the text reads perfectly without it. Each ∅ falls inside or next to a word that is missing a letter (twie∅dzą, od∅rosiła, ∅raktat, ∅iadamość, equ∅uiualens, na mie∅scu) or at a line start with no reading. The words around those ∅ were also marked NOT. One borderline case: C L24 "jest ∅ mówione": ∅ NOT, "mówione" credited as a real word.
- No [number] (valueless) groups occur. Shown numbers that do not fit were marked NOT (A L13 "50", D L08 "2"). "na 500" (A L09) reads and was credited.
- Punctuation groups (; . :) and [a capite] were credited where they fall at a sensible clause, sentence or paragraph boundary. All of them did.
- Proper names were credited where they read as names in context: Henryk, Monet, Wielhorskiego, Rewicki, Benoit, Ogiński, Kwilecki, Hrabia de Vergennes.
- Judgement calls credited (lenient side, flagged): forteczki, gotowośc, sposób+ność, urządy, czystey iasność, Ministrze, Królpruską, ziadą, doniesę, mówione, chodzi, dobra (C L27). Groups in these calls: forteczki 3 + gotowośc 4 + sposobność 4 + urządy 5 + miał czystey iasność 10 + Ministrze 3 + Królpruską 2 + ziadą 3 + doniesę 3 + mówione 3 + chodzi 1 + dobra 1 = 42. Marking all NOT gives pooled (1042 - 42) / 1595 = 1000 / 1595 = 62.70%.

## Words and phrases credited (main runs)

- A: Henryk nie pojedzie do Petersburga; jedni / że Imperatorowa Rossyiska lubo go sama zapraszała potym / drudzy że on się wymówił / zdrowia y złą porą do drogi; to / że iuż na niego czekały po stacyach / forteczki w Prusach wyznaczenie mieysca niby a obóz gotowość woysk / z Berlina / po kilku / iuż się znaydować na 500 to wszystko musi mieć / jaki zamysł. jest też / że / ma przybyć z znaczną częścią woyska do / y że to jest dla pokazania Król Pruski / nie pozwolą mu rozciągać. / tego jednak dawać za rzecz pewną lubo ostrzegają y może mieć dobrą wiadomość / są jeszcze wydane w Stambule / ale się utrzyma chodzi że Moskwa nie wielką się / dla Porty wolnością.
- B: może dać lepszego / uczynić mięszkanie w Paryżu / et pouuant compter que ce / de uotre / tout / jeżeli WPan nie masz / sekretnego zlecenia do Dworu Jego; a jako iest dobrym Pana Przyjacielem Hrabia de Vergennes, zaś jemu życzliwym / spodziewać się że da to / dla WPana przed nim świadectwo / że możesz naylepiey informować onego / rzeczy w Polszcze. jest w Paryżu monsieur Monet który tu był w domu xięcia / ruskiego a podobno / miał od Króla Jego Mości zlecone interessa / List kredencyalny do xięcia / po oddaleniu / lubo nie akkredytowany / Hrabia de Vergennes jednak / korrespondencyą; z nim się WPan.
- C: y sposobność do Ministra spraw / który gdyby chciał / rzeczy naszych jak był ciekawym zaraz / urządy zasięgał ie y od JmPana Wielhorskiego tak zaś musiała być duchem barskim tchnąca będzie / w czym by / miał czystey iasność a przy tym / możesz jakie są Dworu / w teraźnieyszym rządzie względem zagranicznych / i względem nas mianowicie / i do / dążyć / celu / jednak mów / od siebie / partykularna / y unikay / Ministrze naszych / co nam kray. / treść / którą tu / Rewicki y Benoit na uwagi / austryacką y Królpruską granice swoye / jest: utrzymywanie / y / argumentami że nic nie wzięli nad opis / tłumaczenie tych / kraiem zawisło y do nich. Król Pruski powiedział staroście / : że Cesarz zabrał więcey niż / y on musiał wziąść dla siebie / ; ale y to nie jest wielka rzecz; ma / RPlita dosyć kraiu; przydał na ostatek że wszystko jest mówione z Dworem Petersburskim / rezolucya którą / hetman / z wielkiemi / y ochronie / drugich / dobra naymnieyszym słowem nie narazić ich.
- D: sobie. JmPan Ogiński czeka jeszcze w Wiedniu powrotu Cesarza z obozu / razem u niego y u / wziął / . nie jest on odwołany / Kwilecki y / Sekretarzow na swoim / austryacki y Król Pruski Ministerium / oświadczy / że mają / względem granic nie zostawuiąc Kommissarzom / ziadą / tylko exekucyą co tu / będzie; / był z niemi / ale że niepodobna zgodzić się na to czego ich Dyssydenci / że koniecznie / weryfikacyi / podane / noty z deklaracyą / wysłać naszych / odwłoczy nie żądaiąc / z ich strony także / . jaką dadzą / doniesę w czasie.

## Groups marked NOT

### page_A: groups marked NOT (by line)

- L01: [Król | wi | c] (3; Królwic: Królewic needs e); [Pru | ki] (2; Pruki: Pruski needs s); [t | wie] (2; twie+∅+dzą: twierdzą needs r)
- L02: [∅ | d | zą] (3; ∅ dzą: end of twierdzą, word needs r); [od] (1; od+∅+rosiła: odprosiła needs p)
- L03: [∅ | ro | si | ł | a] (5; ∅ rosiła: odprosiła needs p); [s | ł | a] (3; sła+ścią: słabością needs bo)
- L04: [ści | ą] (2; ścią: słabością needs bo); [za | y] (2; zay+ewna: no word (pewna needs p, zay unexplained))
- L05: [ewn | a] (2; ewna: see above); [dzie] (1; dzie: no word fits)
- L07: [w] (1; w: stray before woysk); [w | do | ru | s | ze] (5; w do rusze..: word needs letters); [dla | a | prze | chod] (4; dla a przechod: przechodu needs letters, a stray)
- L08: [a | no | nie | ro | w] (5; a no nie row: no reading); [ku | zy | la | wie] (4; kuzy la wie: no reading); [nie | z | na | czą | nie] (5; nie z na czą nie: no sure reading)
- L09: [tóry] (1; tóry: który needs k); [cha] (1; cha); [m] (1; m: ma needs a)
- L10: [sobliw | y] (2; sobliwy: osobliwy needs o); [os | t | r | za | ze | nie] (6; ostrzazenie: ostrzeżenie needs vowel change, 2+ doubtful); [Sekret | y] (2; Sekrety: phrase does not read)
- L11: [enera | ł] (2; enerał: Generał needs G); [l | m | t] (3; l m t: no reading)
- L12: [Litwa | y] (2; Litwa y: Litwy needs a removed); [mu | ze] (2; muże: not może); [z | ta] (2; z ta..: no reading)
- L13: [∅ | tę | y | s | t | ro | gą] (7; ∅ tę y strogą: no reading (strogą not a word)); [50] (1; 50: number does not fit); [nie | mo] (2; nie mo+ę: mogę needs g)
- L14: [ę] (1; ę: mogę needs g)
- L15: [dz | dy | cy] (3; dz dy cy: no reading); [nie | po | ko | i | ty] (5; nie po ko i ty: no sure reading)
- L16: [ie] (1; ie: no reading); [in | pu | za | li | cu | m] (6; in puzalicum: publicum needs b for za)
- L17: [∅ | ra | k | ta | t] (5; ∅ raktat: traktat needs t); [o | ka | zu] (3; okazue: okazuie needs i)
- L18: [e] (1; e: end of okazue)

### page_B: groups marked NOT (by line)

- L02: [woy | ey] (2; woyey: needs a letter (swoyey/twoyey)); [przy | ia | z | ni | ni | em] (6; przyiazninim: needs e); [ie | y] (2; ie y: no reading); [do | wo | du | y] (4; doweduy: not dowody)
- L03: [rzy | Je | m | nie | y | s | zy | m] (8; rzyjemnieyszym: przyjemnieyszym needs p); [Jak | za] (2; jak za+ecając: zalecając needs l)
- L04: [e | ca | ią | c | go] (5; zaecając go: needs l); [Hrabi | de | Prusacy] (3; Hrabi de Prusacy: does not read)
- L05: [inist | re] (2; inistre: ministre needs m); [f | em | ra] (3; femra: fera has extra em); [zy | r | so | n | ne] (5; zyrsonne: personne needs pe); [l | ca | iz | h | iw] (5; l ca iz h iw: no reading)
- L06: [i | b | le] (3; ible: needs letters); [chciał | wie] (2; chciał wie: does not read here); [Kommissya Woysko] (1; Kommissya Woysko: does not fit); [c | du | ra | n | d] (5; c du ra n d: no reading); [Jaki | e | oc] (3; Jakieoc: not jakiego)
- L08: [Takż] (1; Takż: także needs e)
- L09: [zy] (1; zy: no reading); [z | cze | re] (3; zczere: szczerze needs letters); [myśl] (1; myśl+∅+c: no reading)
- L10: [∅ | c] (2; ∅ c: no reading); [o | Praw | Kommissya Woysk | wy | m] (5; o Praw Kommissya Woysk wym: does not read); [starać | nie] (2; starać nie: does not read)
- L11: [szystk | i | c | h] (4; szystkich: wszystkich needs w)
- L12: [wo | ie | wo | wyraźnie] (4; woiewo wyraźnie: truncated, stray word)
- L13: [czas | bez] (2; czas bez: does not read); [Król | e | w | ia] (4; Królewia: no word); [przy | s | la | gą] (4; przysla gą: no word); [do | poda | Moskwa | e | gu | de] (6; do poda Moskwa e gu de: no reading)
- L14: [pa | u | l | my | te | n] (6; pa u l my te n: no reading)
- L15: [∅] (1; ∅ at line start, no reading); [d | a | gu | g | u | il | l | o] (8; daguguillo: d'Aiguillon needs letters changed)
- L16: [∅] (1; ∅ at line start); [któr | Jego] (2; którJego: extra J); [da] (1; da: no reading)
- L17: [iakim kolw] (1; iakimkolw: truncated); [ty | nu | u | ie] (4; ty nu u ie: no reading); [po | z | ną | y] (4; poznąy: not poznay); [dobra | mu | po | nu | za | l] (6; dobra mu ponuzal: no reading)

### page_C: groups marked NOT (by line)

- L01: [ę] (1; ę: no reading); [Cudzoziem | ki | cz] (3; Cudzoziemkicz: needs s/h); [miesi | c] (2; miesic: no word)
- L02: [∅ | ia | da | mo | s | c] (6; ∅ iadamosc: wiadomość needs w); [ob] (1; ob+ąwszy: objąwszy needs j)
- L03: [ą | w | s | zy] (4; obąwszy: needs j)
- L05: [∅ | z | WPan | u | miał | o | rą | w | ie | ci | c] (11; ∅ z WPanu miało rąwiecic: no reading); [∅ | g] (2; ∅ g: no reading)
- L06: [po | ro | pą] (3; po ro pą: no reading); [miesi | c] (2; miesic: no word); [Francuski | e] (2; Francuskie: Francuskiego needs go)
- L07: [od] (1; od: no reading)
- L08: [nteress] (1; nteress: needs i); [ze] (1; ze: no reading); [stwo] (1; stwo: no reading); [Jaki | e | oc] (3; Jakieoc: not jakiego); [mo | ny] (2; mony: not mogą)
- L09: [∅ | za | wszys | e] (4; ∅ za wszyse: no word); [to | l | ko] (3; tolko: tylko needs y); [sa | me | oc | Jaki] (4; same oc Jaki: does not read)
- L10: [osobli | a] (2; osoblia: osobliwa needs w); [wszys | e | l | ki | e | go] (6; wszyselkiego: wszelkiego has extra ys); [podobno | ey | y | r | ze] (5; podobno ey y rze: does not read)
- L11: [i | a | u] (3; i a u: no reading); [są | s | ia | d | ze] (5; sąsiadze: doubtful form)
- L12: [o | ze | zu | wa | li] (5; ozezuwali: no word); [od | po | w | ie | d | p] (6; odpowiedp: odpowiedzi needs letters); [November | da] (2; November da: does not read)
- L13: [i] (1; i: no reading); [z | ną | s | ze | y | s | t | ro | gą] (9; znąszey strogą: no reading)
- L14: [a | d | ma | p | pa | mi] (6; a d ma p pa mi: no reading); [o | z | na] (3; oznazaiącemi: needs c)
- L15: [za | ią | ce | mi] (4; (oz)nazaiącemi: needs c); [b | c | he | mi] (4; b c he mi: no reading); [so | fi | s | ty] (4; sofistyznemi: sofistycznemi needs c)
- L16: [z | ne | mi] (3; (sofisty)znemi: needs c); [t] (1; t+aktat: traktat needs r)
- L17: [a | k | ta | t] (4; taktat: needs r); [ze | a | na | Berlin | ze] (5; że a na Berlin że: does not read); [s] (1; s: stray); [ze | od | po | t] (4; że od pot∅ncyi: potencyi needs e)
- L18: [∅ | n | cy | i] (4; ∅ ncyi: needs e); [Kommissya Woysko | lą | cy | c | h] (5; Kommissya Woysko lących: no reading); [się] (1; się: phrase broken)
- L19: [a | le | zy] (3; ależy: należy needs n); [w | s | c | h | zą | s | k | ie | mu] (9; wschząskiemu: wschowskiemu needs o for zą); [na] (1; na udyency: audyencyi needs a)
- L20: [udyency | i] (2; udyencyi: needs a); [po | ze | nie | na | ni | a] (6; pozenienania: no word); [powiedzi | nie | n] (3; powiedzi nie n: no reading)
- L21: [rze | to] (2; rze to: no reading); [e | q | u] (3; equ+∅+uiualens: extra u)
- L22: [∅ | u | i | u | a | le | n | s] (8; ∅ uiualens: extra u)
- L23: [eszcze] (1; eszcze: jeszcze needs j)
- L24: [∅] (1; ∅: text is not perfect without it (umówione)); [przy | w] (2; przywozl: przywiózł needs i)
- L25: [o | z | l] (3; przywozl: needs i); [jeste] (1; jeste: not a word); [o | s | t | ro | z | no | y | c | ia] (9; ostroznoycia: no word)
- L26: [i] (1; i: no reading); [g | m] (2; g m: no reading); [s | przy | mi | e | r | ze | n | c] (8; sprzymierzenc: needs ó)
- L27: [w] (1; (sprzymierzenc)w: needs ó)

### page_D: groups marked NOT (by line)

- L02: [dobra] (1; dobra: does not fit); [Cesarzowa Królow | y] (2; Cesarzowa Królowy: case wrong); [po | ze | no | ną | nie] (5; pozenonąnie: no word)
- L03: [dostać] (1; dostać: does not fit); [zo | s | ta | wu] (4; zostawuą: needs i)
- L04: [ą] (1; ą: end of zostawuą); [miesiąc | y | s | cu] (4; miesiącyscu: not mieyscu)
- L05: [ro | w | ie] (3; rowie: no reading); [w | s | zy] (3; wszy: no reading); [z | le] (2; zle+enie: zlecenie needs c)
- L06: [e | nie] (2; (zl)eenie: needs c); [tu | t | k | to | wa | c] (6; tu t k towac: no reading)
- L07: [dy] (1; dy: no reading); [na | miesiąc | y | s | ce] (5; na miesiącysce: not mieysce); [u | lo] (2; ulo+one: ułożone needs ż)
- L08: [o | ne] (2; (ul)oone: needs ż); [2 | wę | zy] (3; 2 wę zy: no reading); [Konfedera | re | n | cy | e] (5; Konfedera rencye: no word)
- L09: [y | y] (2; y y: doubled)
- L10: [t | r | ze | e | ba] (5; trzeeba: extra e); [wszystk | Jego] (2; wszystkJego: extra J); [na | m | ie] (3; na mie+∅+scu: mieyscu needs y)
- L11: [∅ | s | cu] (3; ∅ scu: needs y); [ią | si] (2; ią si: no reading); [oc | to | wo | s] (4; oc towos: no reading)
- L12: [ci] (1; ci: end of oc towos); [de | ma | r | ka | to | r | ze] (7; demarkatorze: doubtful form)
- L13: [cha] (1; cha: no reading); [wy | s | la] (3; wysla+i: wysłali needs l)
- L14: [i | by | li] (3; (wysla)i byli: needs l); [od | h | w | ie | d | z] (6; odhwiedz: odpowiedź needs letters)

## Short English gist (holes as [...])

- A: Prince Henry of Prussia is not going to Petersburg. Some say [...] that the Russian Empress, though she invited him herself, later [put him off]; others that he excused himself on [grounds of health] and the bad season for travel. It is [certain?] that [...] they were already waiting for him at the post stations. [New paragraph] Small forts in Prussia, the marking out of a site as if for a camp, readiness of the troops [...] from Berlin [...] a few days [...] already to be at 500; all this must have some particular design. There is also [a warning ...] that [General ...] is to come with a large part of the army to [Lithuania], and that this is for show; the King of Prussia [...] will not let him extend [...]. I cannot give this as certain, though they warn [...] and may have good news. [New paragraph] [...] are still published in Constantinople [...], but the [treaty] will hold; the point is that Russia will not prove [...] great for the Porte's liberty.
- B: [...] can give better [...] make a residence in Paris [...] (French:) and being able to count that this [minister will make] of your [person] every [...]. If you have no [...] secret commission to his Court, and as the Comte de Vergennes is a good friend of yours and well disposed to you, you may also expect that he will give [...] for you a testimony before him. [...] you can best inform him [...] matters in Poland. In Paris there is Monsieur Monet, who was here in the house of the Prince [Palatine] of Ruthenia, and reportedly [...] had business entrusted to him by His Majesty the King. [...] letter of credence to the Duc [d'Aiguillon] [...] after whose removal, though not accredited, the Comte de Vergennes nevertheless [...] correspondence; get acquainted with him [...].
- C: [...] and the opportunity to the Minister of [foreign] affairs, who, if he wished [...] our affairs, as he was curious, at once [...] offices; he sought them also from Mr Wielhorski. So it must be breathing the spirit of Bar [...] in what he would have clear [knowledge], and at the same time [...] you can [learn] what the French Court's [views are] in the present government on foreign affairs and on us, namely what aim it means to pursue. Yet speak only for yourself [...] particular [...] and avoid [...] the ministers of our neighbours who [...] our country. [New paragraph] The content of the [reply] which here [...] Rewicki and Benoit [gave] to the remarks [from our side] [...] the Austrian and Prussian borders [...] is: holding with sophistical arguments that they took nothing beyond the description of the [treaty] [...] explanation of these [...] the country hung on them. The King of Prussia told the starost [of Wschowa] at an [audience] that the Emperor took more than [...], and he had to take for himself an [equivalent]; but even that is no great thing; the Republic still has land enough. He added at the end that everything has been [agreed] with the Petersburg Court. [New paragraph] The resolution which [...] the hetman [...] with great [caution] and protection of the other [allies] [...] by the least word not to offend them.
- D: [...] himself. Mr Ogiński is still waiting in Vienna for the Emperor's return from camp [...] at his and the Empress-Queen's he took [leave]. He is not recalled [...] Kwilecki and [...] secretaries in his place. [New paragraph] The Austrian and Prussian ministries [...] declare that they have [orders] [...] about the borders, leaving the commissioners, when they arrive on the [spot], only execution of what is [settled] here. [...] he was with them [...] but that it is impossible to agree to what the Dissidents [want] [...] and that verification is absolutely [needed] [...] on the [spot] notes were presented with a declaration [...] to send our [demarcators] [...] delays, not demanding [...] from their side; they also [had sent] [...]. What [answer] they give I shall report in due course.
