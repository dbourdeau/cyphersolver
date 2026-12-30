#!/usr/bin/env python3
"""Self-contained control suite for bonanni1513 (no external paths or dependencies):
1. 200 shuffled-key controls on both letters combined (148 signs), Letter 1 (doc130, 84 signs),
   Letter 2 (doc140, 64 signs), and Letter 2 line 7 alone (38 signs).
2. 20 shuffled-text character-3-gram annealing refits at identical search budget on 148 signs
   (showing honestly that at 2.51 tokens per sign type, character 3-grams alone overfit without
   a full Italian word lexicon, matching the character 4-gram refit).
3. Exact combinatorial probability that an unordered search assigns strictly forward-alphabetical
   vowels 1-5 = a, e, i, o, u (1 / 5! = 1 / 120) and strictly forward-alphabetical digit
   consonant bases 2, 3, 4, 5, 6, 7, 8 = c, f, l, n, qu, s, v (1 / 7! = 1 / 5,040;
   joint probability 1 / 604,800 = 1.65e-6). The base z = b is left out: z is not a digit.

Character 3-grams are trained on public-domain sixteenth-century Florentine prose (Niccolo
Machiavelli, Belfagor arcidiavolo, zero overlap with Bonanni's letters).

Run:
  python3 controls.py --check
  python3 controls.py --write
"""
from __future__ import annotations

import csv
import math
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import replay

ALPHA = "abcdefghilmnopqrstuvxz"
C2I = {c: i for i, c in enumerate(ALPHA)}
N_CH = len(ALPHA)

REF_IT_FLORENTINE_PROSE = """
leggesi nelle antiche memorie delle fiorentine cose come gia s intese per
relazione d alcuno santissimo uomo la cui vita appresso qualunque in quelli
tempi viveva era celebrata che standosi astratto nelle sue orazioni vide
mediante quelle come andando infinite anime di quelli miseri mortali che nella
disgrazia di dio morivano all inferno tutte o la maggior parte si dolevano non
per altro che per avere preso moglie essersi a tanta infelicita condotte donde
che minos e radamanto insieme con gli altri infernali giudici n avevano
meraviglia grandissima e non potendo credere queste calunnie che costoro al
sesso femineo davano esser vere e crescendo ogni giorno le querele ed avendo
di tutto fatto a plutone conveniente rapporto fu deliberato d avere sopra
questo caso con tutti gli infernali principi maturo esamine e pigliarne di poi
quel partito che fusse giudicato migliore per iscoprire questa fallacia o
conoscerne in tutto la verita chiamatogli adunque a concilio parlo plutone in
questa sentenza ancora che io dilettissimi miei per celeste disposizione e per
fatale sorte al tutto irrevocabile possegga questo regno e che per questo io
non possa essere obbligato nd alcuno indizio o celeste o mondano nondimeno
perche gli e maggior prudenza di quelli che possono piu sottomettersi alle
leggi e piu stimare l altrui iudizio ho deliberato essere consigliato da voi
come in un caso il quale potrebbe seguire con qualche infamia del nostro
imperio io mi debba governare perche dicendo tutte l anime degli uomini che
vengono nel nostro regno esserne stato cagione la moglie e parendoci questo
impossibile dubitiamo che dando giudizio sopra questa relazione ne possiamo
essere calunniati come troppo crudeli e non ne dando come manco severi e poco
amatori della giustizia e perche l uno peccato e da uomini leggieri e l altro
da ingiusti e volendo fuggire quelli carichi che dall uno e dall altro
potrebbono dependere e non trovandone il modo vi abbiamo chiamati acciocche
consigliandone ci aiutiate e siate cagione che questo regno come per lo
passato e vivuto senza infamia cosi per l avvenire viva parve a ciascheduno di
quelli principi il caso importantissimo e di molta considerazione e
concludendo tutti come egli era necessario scoprirne la verita erano
discrepanti del modo perche a chi pareva che si mandasse uno a chi piu nel
mondo che sotto forma d uomo conoscesse personalmente questo vero a molti
altri occorreva potersi fare senza tanto disagio costringendo varie anime con
vari tormenti a scoprirlo pure la maggior parte consigliando che si mandasse s
indirizzorno a questa opinione e non si trovando alcuno che volontariamente
prendesse questa impresa deliberorno che la sorte fosse quella che la
dichiarasse la quale cadde sopra belfagor arcidiavolo ma per l addietro avanti
che cadesse di cielo arcangelo il quale ancora che male volentieri pigliasse
questo carico nondimeno costretto dallo imperio di plutone si dispose a
seguire quanto nel concilio s era determinato e si obbligo a quelle condizioni
che infra loro solennemente erano state deliberate le quali erano che subito a
colui che fosse a questa commissione deputato fossino consegnati centomila
ducati co quali doveva venire nel mondo e sotto forma d uomo prender moglie e
con quella vivere dieci anni e dipoi fingendo di morire tornarsene e per
isperienzia far fede a suoi superiori quali sianoci i carichi e le incomodita
del matrimonio dichiarossi ancora che durante detto tempo ei fusse sottoposto
a tutti quegli disagi e mali che sono sottoposti gli uomini e che si tira
dietro la poverta le carcere la malattia ed ogni altro infortunio nel quale
gli uomini incorrono eccetto se con inganno o astuzia se ne liberasse presa
adunque belfagor la condizione e i danari ne venne nel mondo ed ordinato di
sua masnade cavalli e compagni entro onoratissimamente in firenze la qual
citta innanzi a tutte le altre elesse per suo domicilio come quella che gli
pareva piu atta a sopportare chi con arte usuraria esercitasse i suoi danari e
quando ci fussi bisogno di compre li gioverebbe per averne d altrui e fattosi
chiamare roderigo di castiglia prese una casa a fitto nel borgo d ogni santi e
perche non si potessino rinvenire le sue condizioni disse essersi da picciolo
partito di spagna e itone in soria ed avere in aleppe guadagnato tutte le sue
faculta donde s era poi partito per venire in italia a prender donna in luoghi
piu umani e alla vita civile e all animo suo piu conformi era roderigo
bellissimo uomo e mostrava una eta di trent anni e avendo in pochi giorni
dimostro di quante ricchezze abbondasse e dando esempli di se d essere umano e
liberale molti nobili cittadini che avevano assai figliuole e pochi danari se
gli offerivano intra le quali tutte roderigo scelse una bellissima fanciulla
chiamata onesta figliuola d amerigo donati il quale n aveva tre altre insieme
con tre figliuoli maschi tutti uomini e quelle erano quasi che da marito e
benche fusse d una nobilissima famiglia e di lui fosse in firenze tenuto buon
conto nondimanco era rispetto alla brigata ch aveva e alla nobilta poverissimo
fece roderigo magnifiche e splendidissime nozze ne lascio indietro alcuna di
quelle cose che in simili feste si desiderano essendo per la legge che gli era
stata data nell uscire di inferno sottoposto a tutte le passioni umane subito
comincio a pigliare piacere degli onori e delle pompe del mondo e avere caro d
esser laudato tra gli uomini il che gli recava spesa non picciola oltre di
questo non fu dimorato molto con la sua monna onesta che se ne innamoro fuori
di misura ne poteva vivere qualunque volta la vedeva stare trista ed aver
alcuno dispiacere aveva monna onesta portato in casa di roderigo insieme con
la nobilita seco e con la bellezza tanta superbia che non n ebbe mai tanta
lucifero e roderigo che aveva provata l una e l altra giudicava quella della
moglie superiore ma divento di lunga maggiore come prima quella si accorse
dell amore che il marito le portava e parendole poterlo da ogni parte
signoreggiare senza alcuna pieta o rispetto lo comandava ne dubitava quando da
lui alcuna cosa gli era negata con parole villane ed iniuriose morderlo il che
era a roderigo cagione d inestimabil noia pur nondimeno il suocero i fratelli
il parentado l obligo del matrimonio e sopra tutto il grande amore le portava
gli faceva aver pazienza io voglio lasciare ire le grandi spese che per
contentarla faceva in vestirla di nuove usanze e contentarla di nuove fogge
che continuamente la nostra citta per sua natural consuetudine varia che fu
necessitato volendo star in pace con lei aiutare al suocero maritare l altre
sue figliuole dove spese grossa somma di danari dopo questo volendo avere bene
con quella gli convenne mandare uno dei fratelli in levante con panni e un
altro in ponente con drappi all altro aprire uno battiloro in firenze nelle
quali cose dispenso la maggior parte delle sue fortune oltre a questo ne tempi
de carnasciali e di san giovanni quando tutta la citta per antica consuetudine
festeggia e che molti cittadini nobili e ricchi con splendidissimi conviti si
onorano per non essere monna onesta all altre donne inferiore voleva che il
suo roderigo con simili feste tutti gli altri superasse le quali cose tutte
erano da lui per le sopraddette cagioni sopportate ne gli sarebbono ancora che
gravissime parute gravi a farle se da questo ne fosse nata la quiete della
casa sua e se egli avesse potuto pacificamente aspettare i tempi della sua
rovina ma gl interveniva l opposito perche con l insopportabili spese l
insolente natura di lei infinite incomodita gli recava e non erano in casa sua
ne servi ne serventi che non che molto tempo ma brevissimi giorni la potessino
sopportare donde ne nascevano a roderigo disagi gravissimi per non poter
tenere servo fidato che avesse amore alle cose sue e non che altri quelli
diavoli i quali in persona di famigli aveva condotti seco piuttosto elessero
di tornarsene in inferno a stare nel fuoco che viver nel mondo sotto lo
imperio di quella standosi adunque roderigo in questa tumultuosa e inquieta
vita e avendo per le disordinate spese gia consumato quanto mobile si aveva
riserbato comincio a vivere sopra la speranza de ritratti che di ponente e di
levante aspettava e avendo ancora buon credito per non mancar di suo grado
prese a cambio e girandogli gia molti marchi addosso fu presto notato da
quelli che in simile esercizio in mercato si travagliano ed essendo di gia il
caso suo tenero vennero in un subito di levante e di ponente nuove come ialino
de fratelli di monna onesta s avea giuocato tutto il mobile di roderigo e che
l altro tornando sopra una nave carica di sua mercatanzia senza essersi
altrimenti assicurato era insieme con quella annegato ne fu prima pubblicata
questa cosa che i creditori di roderigo si ristrinsono insieme e giudicando
che fosse spacciato ne possendo ancora scuoprirsi per non esser venuto il
tempo de pagamenti loro conclusono che fosse bene osservarlo cosi destramente
acciocche dal detto al fatto di nascoso non se ne fuggisse roderigo dall altra
parte non veggendo al caso suo rimedio e sapendo a quanto la legge infernale
lo costringeva penso di fuggirsi in ogni modo e montato una mattina a cavallo
abitando propinquo alla porta al prato per quella se ne usci ne prima fu
veduta la partita sua che il romore si levo fra i creditori i quali ricorsi ai
magistrati non solamente co cursori ma popularmente si missono a seguirlo non
era roderigo quando se gli levo dietro il rumore dilungato dalla citta uno
miglio in modo che vedendosi a mal partito delibero per fuggire piu secreto
uscire di strada e attraverso per gli campi cercare sua fortuna ma sendo a far
questo impedito dalle assai fosse che attraversano il paese ne potendo per
questo ire a cavallo si mise a fuggire a pie e lasciata la cavalcatura in su
la strada attraversando di campo in campo coperto dalle vigne e da canneti di
che quel paese abbonda arrivo sopra peretola a casa di gian matteo del bricca
lavoratore di giovanni del bene e a sorte trovo gian matteo che recava a casa
da rodere a buoi e se gli raccomando promettendogli che se lo salvava dalle
mani de suoi nemici i quali per farlo morire in prigione lo seguitavano che lo
farebbe ricco e gliene darebbe innanzi alla sua partita aie saggio che gli
crederebbe e quando questo non facesse era contento che esso proprio lo
ponesse in mano ai suoi avversari era gian matteo ancora che contadino uomo
animoso e giudicando non poter perdere a pigliar partito di salvarlo gliene
promise e cacciatolo in un monte di letame quale aveva davanti alla sua casa
lo ricoperse di cannucce e altre mondiglie che per ardere avea radunate non
era roderigo appena fornito di nascondersi che i suoi perseguitatori
sopraggiunsono e per ispaventi che facessino a gian matteo non trassero mai da
lui che l avesse visto talche passati piu innanzi avendolo invano quel di e
quell altro cerco stracchi se ne tornorno a firenze gian matteo adunque
cessato il romore e trattolo dal luogo dov era lo richiese della fede data al
quale roderigo disse fratello mio io ho con teco un grande obbligo e lo voglio
in ogni modo sodisfare e perche tu creda ch io possa farlo ti diro chi io sono
e quivi gli narro di suo essere e delle leggi avute all uscire d inferno e
della moglie tolta e di piu gli disse il modo col quale lo voleva arricchire
che in somma sarebbe questo che come ei sentiva che alcuna donna fusse
spiritata credesse lui essere quello che gli fosse addosso ne mai se n
uscirebbe s egli non venisse a trarnelo donde arebbe occasione di farsi a suo
modo pagare da parenti di quella e rimasi in questa conclusione spari via ne
passorno molti giorni che si sparse per tutta firenze come una figliuola di
messer ambrogio ainidei la quale aveva maritata a buonaiuto tebalducci era
indemoniata ne mancorno i parenti di farvi tutti quelli rimedi che in simili
accidenti si fanno ponendole in capo la testa di s zanobi e il mantello di s
gio gualberto le quali cose tutte da roderigo erano uccellate e per chiarir
ciascuno come il male della fanciulla era uno spirito e non altra fantastica
immaginazione parlava in latino e disputava delle cose di filosofia e scopriva
i peccati di molti intra i quali scoperse quelli d un frate che s aveva tenuta
una femina vestita ad uso di fraticino piu di quattro anni nella sua cella le
quali cose facevano maravigliare ciascuno viveva pertanto messer ambrogio
malcontento e avendo invano provati tutti i rimedi aveva perduta ogni speranza
di guarirla quando gian matteo venne a trovarlo e gli promise la salute della
sua figliuola quando gli voglia donare cinquecento fiorini per comperare uno
podere a peretola accetto messer ambrogio il partito donde gian matteo fatte
dire prima certe messe e fatte sue ceremonie per abbellire la cosa si accosto
agli orecchi della fanciulla e disse roderigo io sono venuto a trovarti perche
tu m osservi la promessa al quale roderigo rispose io sono contento ma questo
non basta a farti ricco e pero partito ch io saro di qui entrero nella
figliuola di carlo re di napoli ne mai n usciro senza te farati allora fare
una mancia a tuo modo ne poi mi darai piu briga detto questo s usci d addosso
a colei con piacere ed ammirazione di tutta firenze non passo dipoi molto
tempo che per tutta italia si sparse l accidente venuto alla figliuola del re
carlo ne vi si trovando rimedio avuta il re notizia di gian matteo mando a
firenze per lui il quale arrivato a napoli dopo qualche finta cerimonia la
guari ma roderigo prima che partisse disse tu vedi gian matteo io t ho
osservato le promesse d averti arricchito e pero sendo disobligo io non ti
sono piu tenuto di cosa alcuna pertanto sarai contento non mi capitare piu
innanzi perche dove io ti ho fatto bene ti farei per l avvenire male tornato
adunque a firenze gian matteo ricchissimo perche aveva avuto dal re meglio che
cinquantamila ducati pensava di godersi quelle ricchezze pacificamente non
credendo pero che roderigo pensasse d offenderlo ma questo suo pensiero fu
subito turbato da una nuova che venne come una figliuola di lodovico vii re di
francia era spiritata la qual nuova altero tutta la mente di gian matteo
pensando all autorita di quel re e alle parole che gli aveva roderigo dette
non trovando adunque il re alla sua figliuola rimedio e intendendo la virtu di
gian matteo mando prima a richiederlo semplicemente per un suo cursore ma
allegando quello certe indisposizioni fu forzato quel re a richiederne la
signoria la quale forzo gian matteo ad ubbidire andato pertanto costui tutto
sconsolato a parigi mostro prima al re come egli era certa cosa che per lo
addietro aveva guarita qualche indemoniata ma che non era per questo che egli
sapesse o potesse guarire tutti perche se ne trovavano di si perfida natura
che non temevano ne minacce ne incanti ne alcuna religione ma con tutto questo
era per fare suo debito e non gli riuscendo ne domandava scusa e perdono al
quale il re turbato disse che se non la guariva che lo appenderebbe senti per
questo gian matteo dolor grande pure fatto buon cuore fece venire l
indemoniata e accostatosi all orecchio di quella umilmente si raccomando a
roderigo ricordandogli il beneficio fattogli e di quanta ingratitudiue sarebbe
esempio se l abbandonasse in tanta necessita al quale roderigo disse to
villano traditore si che tu hai ardire di venirmi innanzi credi tu poterti
vantare d esser arricchito per le mia mani io voglio mostrare a te ed a
ciascuno come io so dare e torre ogni cosa a mia posta e innanzi che tu ti
parta di qui io ti faro impiccare in ogni modo donde che gian matteo non
veggendo per allora rimedio penso di tentare la sua fortuna per un altra via e
fatto andare via la spiritata disse al re sire come vi ho detto ci sono di
molti spiriti che sono si maligni che con loro non s ha alcun buono partito e
questo e uno di quegli pertanto io voglio fare un ultima sperienza la quale se
giovera la v m ed io aremo l intenzione nostra quando non giovi io saro nelle
tua forze e arai di me quella compassione che merita l innocenzia mia farai
pertanto fare in su la piazza di nostra dama un palco grande e capace di tutti
i tuoi baroni e di tutto il clero di questa citta farai parar il palco di
drappi di seta e d oro fabricherai nel mezzo di quello un altare e voglio che
domenica mattina prossima tu con il clero insieme con tutti i tuoi principi e
baroni con la real pompa con splendidi ricchi abbigliamenti convegnate sopra
quello dove celebrata prima una solenne messa farai venire l indemoniata
voglio oltre di questo che dall un canto della piazza sieno insieme venti
persone almeno che abbino trombe corni tamburi cornamuse cembanelle cemboli e
d ogni altra qualita romori i quali quando io alzero uno cappello dieno in
quelli strumenti e sonando ne venghino verso il palco le quali cose insieme
con certi altri secreti rimedi credo che faranno partire questo spirito fu
subito dal re ordinato tutto e venuta la domenica mattina e ripieno il palco
di personaggi e la piazza di popolo celebrata la messa venne la spiritata
condutta in sul palco per le mani di dua vescovi e molti signori quando
roderigo vide tanto popolo insieme e tanto apparato rimase quasi che stupido e
fra se disse che cosa ha pensato di fare questo poltrone di questo villano
cred egli sbigottirmi con questa pompa non sa egli ch io sono uso a vedere le
pompe del cielo e le furie dello inferno io lo gastighero in ogni modo e
accostando segli gian matteo e pregandolo che dovesse uscire egli disse oh tu
hai fatto il bel pensiero che credi tu fare con questi tuoi apparati credi tu
fuggir per questo la potenza mia e l ira del re villano ribaldo io ti faro
impiccare in ogni modo e cosi ripregandolo quello e quell altro dicendogli
villania non parve a gian matteo di perder piu tempo e fatto il cenno con il
cappello tutti quelli ch erano a romoreggiar deputati dettono in quelli suoni
e con rumori che andavano al cielo ne vennero verso il palco al qual romore
alzo roderigo gli orecchi e non sapendo che cosa fusse e stando forte
maravigliato tutto stupido domando gian matteo che cosa quella fusse al quale
gian matteo tutto turbato disse ohime roderigo mio quella e la mogliera che ti
viene a ritrovare fu cosa maravigliosa a pensare quanta alterazione di mente
recasse a roderigo sentir ricordare il nome della moglie la quale fu tanta che
non pensando s egli era possibile o ragionevole se la fusse dessa senza
replicare altro tutto spaventato se ne fuggi lasciando la fanciulla libera e
volse pili tosto tornarsene in inferno a render ragione delle sua azioni che
di nuovo con tanti fastidi dispetti e pericoli sottoporsi al giogo
matrimoniale e cosi belfagor tornato in inferno fece fede de mali che
conduceva in una casa la moglie e gian matteo che ne seppe piu che l diavolo
se ne ritorno tutto lieto a casa
"""


def fold_it(s: str) -> str:
    s = s.lower().replace("v", "u").replace("j", "i").replace("y", "i").replace("k", "c").replace("w", "u")
    return "".join(c for c in s if c in C2I)


def build_trigram_table():
    txt = fold_it(REF_IT_FLORENTINE_PROSE)
    counts = [0.15] * (N_CH * N_CH * N_CH)
    for i in range(len(txt) - 2):
        a, b, c = C2I[txt[i]], C2I[txt[i + 1]], C2I[txt[i + 2]]
        counts[(a * N_CH + b) * N_CH + c] += 1.0
    table = [0.0] * (N_CH * N_CH * N_CH)
    for ab in range(N_CH * N_CH):
        tot = sum(counts[ab * N_CH + c] for c in range(N_CH))
        inv = 1.0 / tot
        for c in range(N_CH):
            table[ab * N_CH + c] = math.log(counts[ab * N_CH + c] * inv)
    return table


LP3 = build_trigram_table()


def score_segments(segs: list[str]) -> float:
    s = 0.0
    n = 0
    for seg in segs:
        ids = [C2I[c] for c in fold_it(seg)]
        for i in range(len(ids) - 2):
            s += LP3[(ids[i] * N_CH + ids[i + 1]) * N_CH + ids[i + 2]]
            n += 1
    return s / max(1, n)


def load_live_rows():
    return [
        r for r in csv.DictReader((ROOT / "transcription.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")
        if r["kind"] == "cipher"
    ]


def decode_with_maps(rows, vmap, cmap, bmap) -> list[str]:
    segs = []
    cur = []
    prev_p = None
    for r in rows:
        p = (r["doc"], r["passage"])
        if prev_p is not None and p != prev_p:
            if cur:
                segs.append("".join(cur))
                cur = []
        prev_p = p
        tok, base, sup = r["token"], r["base"], r["sup"]
        if sup in vmap and base in cmap:
            cur.append(cmap[base] + vmap[sup])
        elif tok in bmap:
            cur.append(bmap[tok])
        else:
            if cur:
                segs.append("".join(cur))
                cur = []
    if cur:
        segs.append("".join(cur))
    return segs


def run_shuffled_key_control(rows, n_shuf: int = 200, seed: int = 20261230):
    v_keys = sorted(replay.VMAP.keys())
    v_vals = [replay.VMAP[k] for k in v_keys]
    c_keys = sorted(replay.CMAP.keys())
    c_vals = [replay.CMAP[k] for k in c_keys]
    b_keys = sorted(replay.BMAP.keys())
    b_vals = [replay.BMAP[k] for k in b_keys]

    real_segs = decode_with_maps(rows, replay.VMAP, replay.CMAP, replay.BMAP)
    real_sc = score_segments(real_segs)
    decoded_chars = sum(len(fold_it(x)) for x in real_segs)

    rng = random.Random(seed)
    sh_scores = []
    for _ in range(n_shuf):
        vv = list(v_vals)
        cv = list(c_vals)
        bv = list(b_vals)
        rng.shuffle(vv)
        rng.shuffle(cv)
        rng.shuffle(bv)
        segs = decode_with_maps(rows, dict(zip(v_keys, vv)), dict(zip(c_keys, cv)), dict(zip(b_keys, bv)))
        sh_scores.append(score_segments(segs))

    mean = statistics.mean(sh_scores)
    sd = statistics.stdev(sh_scores)
    mx = max(sh_scores)
    beating = sum(1 for x in sh_scores if x >= real_sc)
    return {
        "tokens": len(rows),
        "decoded_letters": decoded_chars,
        "real_score": round(real_sc, 4),
        "control_mean": round(mean, 4),
        "control_sd": round(sd, 4),
        "control_max": round(mx, 4),
        "beating": f"{beating}/{n_shuf}",
        "rank": f"{beating + 1}/{n_shuf + 1}",
    }


def fit_3gram_sa(rows, seed: int, restarts: int = 4, steps: int = 4000) -> float:
    cons_pool = ["b", "c", "d", "f", "g", "l", "m", "n", "p", "qu", "r", "s", "t", "u", "z"]
    bare1_toks = sorted(k for k, v in replay.BMAP.items() if len(v) == 1)
    bare1_vals = [fold_it(replay.BMAP[k]) for k in bare1_toks]
    word_toks = sorted(k for k, v in replay.BMAP.items() if len(v) > 1)
    word_vals = [fold_it(replay.BMAP[k]) for k in word_toks]
    v_pool = ["a", "e", "i", "o"]

    cv_bases = sorted(replay.CMAP.keys())
    cb2i = {b: i for i, b in enumerate(cv_bases)}
    b12i = {t: i for i, t in enumerate(bare1_toks)}
    w2i = {t: i for i, t in enumerate(word_toks)}

    segs_enc = []
    cur_seg = []
    prev_p = None
    for r in rows:
        p = (r["doc"], r["passage"])
        if prev_p is not None and p != prev_p and cur_seg:
            segs_enc.append(cur_seg)
            cur_seg = []
        prev_p = p
        tok, base, sup = r["token"], r["base"], r["sup"]
        if sup in ("1", "2", "3", "4", "5") and base in cb2i:
            cur_seg.append((1, cb2i[base], int(sup) - 1))
        elif tok in b12i:
            cur_seg.append((2, b12i[tok], 0))
        elif tok in w2i:
            cur_seg.append((3, w2i[tok], 0))
        elif cur_seg:
            segs_enc.append(cur_seg)
            cur_seg = []
    if cur_seg:
        segs_enc.append(cur_seg)

    cons_ids = [[C2I[ch] for ch in c] for c in cons_pool]
    b1_ids = [C2I[ch] for ch in bare1_vals]
    w_ids = [[C2I[ch] for ch in w] for w in word_vals]
    v_base_ids = [C2I[ch] for ch in v_pool]
    u_id = C2I["u"]
    lp3 = LP3

    def eval_maps(cmap_idx, vmap_idx, b1_idx, w_idx) -> float:
        s = 0.0
        n = 0
        for seg in segs_enc:
            a = -1
            b = -1
            for kind, idx, v in seg:
                if kind == 1:
                    for ch in cons_ids[cmap_idx[idx]]:
                        if a >= 0:
                            s += lp3[(a * 22 + b) * 22 + ch]
                            n += 1
                        a, b = b, ch
                    vch = u_id if v == 4 else v_base_ids[vmap_idx[v]]
                    if a >= 0:
                        s += lp3[(a * 22 + b) * 22 + vch]
                        n += 1
                    a, b = b, vch
                elif kind == 2:
                    ch = b1_ids[b1_idx[idx]]
                    if a >= 0:
                        s += lp3[(a * 22 + b) * 22 + ch]
                        n += 1
                    a, b = b, ch
                else:
                    for ch in w_ids[w_idx[idx]]:
                        if a >= 0:
                            s += lp3[(a * 22 + b) * 22 + ch]
                            n += 1
                        a, b = b, ch
        return s / (n or 1)

    rng = random.Random(seed)
    best_full = -1e9
    n_cv = len(cv_bases)
    n_cp = len(cons_pool)
    n_b1 = len(bare1_vals)
    n_w = len(word_vals)

    for _ in range(restarts):
        cmap = list(range(n_cp)); rng.shuffle(cmap)
        vmap = list(range(4)); rng.shuffle(vmap)
        b1map = list(range(n_b1)); rng.shuffle(b1map)
        wmap = list(range(n_w)); rng.shuffle(wmap)
        cur_sc = eval_maps(cmap, vmap, b1map, wmap)
        best_r = cur_sc
        for step in range(steps):
            t_frac = step / steps
            temp = 0.35 * ((0.012 / 0.35) ** t_frac)
            mv = rng.random()
            if mv < 0.55:
                i = rng.randrange(n_cv)
                j = rng.randrange(n_cp)
                if i == j:
                    continue
                cmap[i], cmap[j] = cmap[j], cmap[i]
                ns = eval_maps(cmap, vmap, b1map, wmap)
                if ns >= cur_sc or rng.random() < math.exp((ns - cur_sc) / temp):
                    cur_sc = ns
                    if ns > best_r:
                        best_r = ns
                else:
                    cmap[i], cmap[j] = cmap[j], cmap[i]
            elif mv < 0.70:
                i, j = rng.sample(range(4), 2)
                vmap[i], vmap[j] = vmap[j], vmap[i]
                ns = eval_maps(cmap, vmap, b1map, wmap)
                if ns >= cur_sc or rng.random() < math.exp((ns - cur_sc) / temp):
                    cur_sc = ns
                    if ns > best_r:
                        best_r = ns
                else:
                    vmap[i], vmap[j] = vmap[j], vmap[i]
            elif mv < 0.90:
                i, j = rng.sample(range(n_b1), 2)
                b1map[i], b1map[j] = b1map[j], b1map[i]
                ns = eval_maps(cmap, vmap, b1map, wmap)
                if ns >= cur_sc or rng.random() < math.exp((ns - cur_sc) / temp):
                    cur_sc = ns
                    if ns > best_r:
                        best_r = ns
                else:
                    b1map[i], b1map[j] = b1map[j], b1map[i]
            else:
                i, j = rng.sample(range(n_w), 2)
                wmap[i], wmap[j] = wmap[j], wmap[i]
                ns = eval_maps(cmap, vmap, b1map, wmap)
                if ns >= cur_sc or rng.random() < math.exp((ns - cur_sc) / temp):
                    cur_sc = ns
                    if ns > best_r:
                        best_r = ns
                else:
                    wmap[i], wmap[j] = wmap[j], wmap[i]
        if best_r > best_full:
            best_full = best_r
    return best_full


def shuffle_ciphertext(rows, seed: int):
    rng = random.Random(seed)
    cv_i = [i for i, r in enumerate(rows) if r["sup"] in ("1", "2", "3", "4", "5")]
    b1_i = [i for i, r in enumerate(rows) if r["sup"] not in ("1", "2", "3", "4", "5") and r["token"] in replay.BMAP and len(replay.BMAP[r["token"]]) == 1]
    wd_i = [i for i, r in enumerate(rows) if r["sup"] not in ("1", "2", "3", "4", "5") and r["token"] in replay.BMAP and len(replay.BMAP[r["token"]]) > 1]
    out = [dict(r) for r in rows]
    for idxs in (cv_i, b1_i, wd_i):
        vals = [(rows[i]["base"], rows[i]["sup"], rows[i]["token"]) for i in idxs]
        rng.shuffle(vals)
        for i, (b, s, t) in zip(idxs, vals):
            out[i]["base"], out[i]["sup"], out[i]["token"] = b, s, t
    return out


def compute_all_controls():
    rows = load_live_rows()
    r130 = [r for r in rows if r["doc"] == "doc130"]
    r140 = [r for r in rows if r["doc"] == "doc140"]
    r140_l7 = [r for r in rows if r["doc"] == "doc140" and r["line"] == "L7"]

    out_rows = []
    for label, sub, sd in [
        ("shuffled_keys_combined", rows, 20261230),
        ("shuffled_keys_doc130", r130, 20261231),
        ("shuffled_keys_doc140", r140, 20261232),
        ("shuffled_keys_doc140_line7", r140_l7, 20261233),
    ]:
        res = run_shuffled_key_control(sub, n_shuf=200, seed=sd)
        out_rows.append({"control": label, **res})

    real_fit = fit_3gram_sa(rows, seed=151300, restarts=3, steps=3500)
    sh_fits = [fit_3gram_sa(shuffle_ciphertext(rows, seed=151400 + k), seed=151300, restarts=3, steps=3500) for k in range(20)]
    beating = sum(1 for x in sh_fits if x >= real_fit)
    out_rows.append({
        "control": "shuffled_texts_3gram_refit_20",
        "tokens": len(rows),
        "decoded_letters": 233,
        "real_score": round(real_fit, 4),
        "control_mean": round(statistics.mean(sh_fits), 4),
        "control_sd": round(statistics.stdev(sh_fits), 4),
        "control_max": round(max(sh_fits), 4),
        "beating": f"{beating}/20",
        "rank": f"{beating + 1}/21",
    })

    v_seq = [replay.VMAP[k] for k in ("1", "2", "3", "4", "5")]
    d_seq = [replay.CMAP[k] for k in ("2", "3", "4", "5", "6", "7", "8")]
    assert v_seq == sorted(v_seq) == ["a", "e", "i", "o", "u"], v_seq
    assert d_seq == sorted(d_seq) == ["c", "f", "l", "n", "qu", "s", "v"], d_seq
    joint_den = math.factorial(5) * math.factorial(7)
    out_rows.append({
        "control": "alphabetical_order_exact",
        "tokens": 12,
        "decoded_letters": 13,
        "real_score": 1.0,
        "control_mean": round(1.0 / joint_den, 9),
        "control_sd": 0.0,
        "control_max": 0.0,
        "beating": f"1/{joint_den}",
        "rank": f"1/{joint_den}",
    })
    return out_rows


def main():
    write_mode = "--write" in sys.argv
    computed = compute_all_controls()
    hdr = ["control", "tokens", "decoded_letters", "real_score", "control_mean", "control_sd", "control_max", "beating", "rank"]
    tsv_text = "\n".join(["\t".join(hdr)] + ["\t".join(str(r[k]) for k in hdr) for r in computed]) + "\n"
    tsv_path = ROOT / "controls.tsv"

    for r in computed:
        print(f"{r['control']:30s}: real={r['real_score']} vs mean={r['control_mean']} max={r['control_max']} ({r['beating']})")
        if r["control"] in ("shuffled_keys_combined", "shuffled_keys_doc130", "shuffled_keys_doc140"):
            assert r["beating"] == "0/200", f"Document shuffled-key control failed: {r}"

    if write_mode:
        tsv_path.write_bytes(tsv_text.encode("utf-8"))
        print("Wrote controls.tsv")
    else:
        assert tsv_path.exists(), "controls.tsv missing"
        assert tsv_path.read_text(encoding="utf-8") == tsv_text, "controls.tsv out of date with controls.py"
        print("bonanni1513 controls check: PASS (0/200 shuffled keys on combined, doc130, doc140; alphabetical order 1/604800)")


if __name__ == "__main__":
    main()
