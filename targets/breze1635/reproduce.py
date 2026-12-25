#!/usr/bin/env python3
"""Louis XIII jargon letters (6 Apr 1635, 7 Dec 1636), CodeHunt 25 Dec 2026, self-contained (key and transcriptions embedded). MIT licence.
Apply KEY.txt to both letters mechanically, count coverage, list the code words the two letters share,
and test the grammar words against controls.
  Letter A: CIPHERTEXT.txt (6 Apr 1635).  Letter B: CIPHERTEXT_1636.txt (7 Dec 1636, Christie's 2007 lot 410).
Usage: python3 reproduce.py [french_corpus.txt]   (the controls need a French text; ours was Dumas, Les trois mousquetaires)"""
import re, sys, math, random, unicodedata
from collections import Counter
from pathlib import Path
H = Path(__file__).parent
DATA = {'KEY.txt': '# Jargon key: whole word for whole word, French endings kept. Merged key for both letters, 25 Dec 2026.\n# Letter A: Louis XIII to "Mon Cousin" [Brézé], St Germain, 6 Apr 1635 (CIPHERTEXT.txt).\n# Letter B: Louis XIII to the maréchal de Brézé, Noisy, 7 Dec 1636 (CIPHERTEXT_1636.txt; Christie\'s 2007 lot 410).\n# Recovered by CodeHunt from the letters alone; checked by a blind second reader (CHECK.md). No outside key exists.\n# The transposition ferré = frere was first proposed by Thomas Ernst (Cipherbrain comment, 22 Nov 2022).\n# One root, one code root: brancher/branchoit/brancheray, raclé/racleté, citro/citronne, hagart/hagardement,\n# fauche/faucheront. Each written form has its own line so that the decoder needs no guessing.\n# grade A = fits every place it occurs (two or more, in one or both letters) with at least one place the grammar or a\n#           fixed phrase leaves little choice, or a single place where the grammar forces it\n# grade B = chosen by sense (another French word of the same kind could stand there)\n# grade C = not read (a candidate may be given in the 4th column; it is NOT used by the decoder)\n# grade N = name; grade - = clear French word left as it is (~ means the word itself)\n# code<TAB>value<TAB>grade<TAB>note\nzest\tje\tA\nnono\tje\tA\twas vous: letter B "fon nono sourdray" needs a first-person -ray verb\nfon\tque\tA\nvol\tle|la\tA\talso là, and les in B "vol manlans"\nsol\til\tA\nher\tde\tA\nhers\tdes\tA\tB twice: des lettres, des [solines]\nbasco\tvous\tA\nrabo\tvous\tA\nsuroast\tvous\tA\tnew: A "j\'ay voulu vous faire sçavoir"; B "je vous diray que"\nsuroest\tvous\tA\tletter B\'s spelling of suroast\nbac\tj\'ay\tA\nlos\tluy\tA\nsiron\tpour\tA\nseron\tpour\tA\tletter B\'s spelling\ntor\tpas|point\tA\nrip\tpar\tA\ngo\tce|se\tA\tB "à ce qui se ..."\ngoelle\tceste\tA\nmargot\tquand\tA\npinson\tplus\tA\nduc\tgrand\tA\ntaf\tsi\tB\ncirco\tmais\tB\nlily\tautre\tA\nlili\tautre\tA\nser\tchose\tA\nbrancher\tfaire\tA\nbranchér\tfaire\tA\nbranchoit\tfaisoit\tA\nbrancheray\tferay\tA\npincer\tparler\tA\npencer\tparler\tA\tletter B\'s spelling\nrideray\tdiray\tA\nridant\tdisant\tA\nride\tdire\tA\npouserois\tserois\tA\npousera\tsera\tA\nmare\tvoye\tA\nmarer\tvoir\tA\narmera\tpourra\tA\nharpe\tlettre\tA\tconfirmed by B "des lettres qui iront et viendront"\nharpes\tlettres\tA\nsemsom\tmesme\tA\nracle\tvoulu\tA\tnew; the image has raclé\nraclé\tvoulu\tA\nracleté\tvolonté\tA\tsame code root as raclé: "vostre bonne volonté"\nhagardement\tcontentement\tA\tsame root as B hagart\nhagart\tcontent\tA\tB "content de vostre bonne volonté"\nroguette\tplaist\tA\tA "ne me plaist pas"; B "qui ne me plaisent point"\nroguettent\tplaisent\tA\ncroche\tgarde\tA\tA "en sa garde"; B "prendre garde à"\nfauche\tvienne\tA\tnew; same root as B faucheront ("iront et viendront")\nfaucheront\tviendront\tA\nsaugrer\tprendre\tA\tB twice: "à prendre garde", "prendre des lettres"\nsaugrér\tprendre\tA\ntour\tqui\tA\twas Dieu: B three times "qui"; in A "qu\'il", which the period wrote and said as qui\nferré\tfrere\tB\nbobe\treceu\tB\nprofété\tosé\tB\twas voulu (raclé is voulu): "je n\'en ay pas osé parler"\ngorion\tpeur\tB\nsoter\tfascher\tB\nChatou\tennemy\tB\niverne\tlongue\tB\nvenant\tesperant\tB\nsou\tbien\tB\nrodilleray\tprieray\tB\twas finiray: B closes with lotitray (finiray); A\'s formula is "je prieray le bon Dieu qu\'il..."\noctro\tbon\tB\twas presente; the word may be ocitro (compare citro)\nexhalt\tDieu\tB\tnew, closing formula\nbrosse\ttienne\tB\nguignauocher\tsçavoir\tB\tnew: "j\'ay voulu vous faire sçavoir par ceste lettre"\nmiclot\ticy\tB\tnew: "vienne icy", "de vous voir icy"\ncitro\tbon\tB\tnew; B citronne\ncitronne\tbonne\tB\t"vostre bonne volonté"\nrubi\tvostre\tB\nvitre\theure\tB\t"à ceste heure"\nbroderont\tiront\tB\t"qui iront et viendront"\nlotitray\tfiniray\tB\nbarbonnant\tasseurant\tB\t"je finiray en vous asseurant de mon affection"\ngrifon\taffection\tB\njouté\t?\tC\tmust now follow je: croy, sçay, voy?\nficher\t?\tC\twas aller; B gives broderont = iront. plaire or parler?\nflaih\t?\tC\tin both letters; no one value fits both\npoignart\t?\tC\ntigre\t?\tC\nadarmé\t?\tC\tin both letters (B adarmér); escrit / mandé?\nadarmér\t?\tC\nbroche\t?\tC\nramu\t?\tC\tquand? (margot is quand)\ntrepont\t?\tC\tpartit?\ninquiet\t?\tC\tvolonté is now racleté; service?\nmenin\t?\tC\nabonast\t?\tC\tin both letters (B abonnér + infinitive); envoyast?\nabonnér\t?\tC\nholta\t?\tC\nhillot\t?\tC\tin both letters\nracke\t?\tC\tfirst-person verb before dire\npellera\t?\tC\nverie\t?\tC\npoudreray\t?\tC\nbulte\t?\tC\tparle? (pincer is parler)\ntarespant\t?\tC\nyouc\t?\tC\nbaratre\t?\tC\tin both letters: noun in A (en la B. de Spire), verb in B (vous me baratrerez grand ...)\nbaratrerez\t?\tC\npernal\t?\tC\ndignera\t?\tC\tpassera?\nblereau\t?\tC\nmanlans\t?\tC\nsolines\t?\tC\tgens?\nsourdray\t?\tC\tfirst person future\ngama\t?\tC\ntristan\t?\tC\nnuoi\t?\tC\nteiha\t?\tC\nlisde\t?\tC\tplaisir?\ntracer\t?\tC\ntracér\t?\tC\ndaubri\t?\tC\nCapitulo\t[Capitulo]\tN\nAstolfe\t[Astolfe]\tN\nStercol\t[Stercol]\tN\nStellée\t[Stellee]\tN\nSpir\t[Spire]\tN\tSpire (Speyer), taken by Brézé in March 1635\nMon\t~\t-\nCousin\t~\t-\nmon\t~\t-\nen\t~\t-\na\tà\t-\nson\t~\t-\nsa\t~\t-\nne\t~\t-\nny\t~\t-\nnen\tn\'en\t-\nnia\tn\'y a\t-\nay\t~\t-\nme\t~\t-\net\t~\t-\nmoins\t~\t-\ntost\t~\t-\ntacher\ttascher\t-\nadroitement\t~\t-\n', 'CIPHERTEXT.txt': '# Louis XIII to "Mon Cousin", Saint-Germain-en-Laye, 6 April 1635. Our reading, line by line, of the two page\n# images in Klaus Schmeh\'s post of 21 Nov 2022 (credited there to the dealer David Chelli). Not copied from Tomokiyo\'s\n# transcription. {x} = struck out by the writer; ? = doubtful letter. u/v and the accents are kept as they look.\nMon Cousin bac raclé suroast? brancher\nguignauocher rip goelle harpe vol duc\nhagardement fon bac bobe her rabo\nen vol baratre her Spir , siron pincer\nher lily ser , zest basco rideray fon sol\n{flate?} flaih? poignart fon vol tigre Capitulo\nfauche miclot siron ficher a vol Stellée\nbac adarmé a son broche ramu sol trepont\nlos ridant fon taf sol branchoit lily ser\nfon vol inquiet her menin citro Capitulo\net fon sol abonast? holta hillot , zest pouserois\nson pinson duc Chatou , nono los racke? ride\na los semsom margot sol me pellera , zest\nnen ay tor profété{r} pincer a Astolfe her\ngorion her vol soter , circo margot vol\nCapitulo pousera verie , zest vol poudreray\nfon sol ne bulte a son ferré , ny ne vol\nmare fon vol moins fon sol armera\nrip go fon nono jouté fon go Stercol vol\nne me roguette tor , zest ne rabo vol\nbrancheray tor pinson iverne venant\nsou tost her basco {avoir?} marer? miclot\ntarespant youc zest rodilleray vol octro\nexhalt? tour basco brosse en sa croche\n# 25 Dec 2026: "racle" corrected to "raclé" after the second reader\'s image check (CHECK.md section 5).\n# signature and date, in clear: Louis / a St germain en laye / ce 6me Auril 1635 (last digit could also be read 9)\n', 'CIPHERTEXT_1636.txt': '# Louis XIII to "Mon Cousin" (the address leaf reads "A Mon Cousin le Mar[ech]al de Breze"), Noisy, 7 December 1636.\n# Christie\'s London, 3 July 2007, sale 7411 (Albin Schram collection), lot 410: https://www.christies.com.cn/lot/lot-4940033\n# Our own reading, 25 Dec 2026, from the single lot image in Christie\'s gallery viewer (low resolution, about 600 px\n# across the letter at full zoom). Read line by line as on the page. Checked afterwards against the 24 words Christie\'s\n# quotes in its lot note and against the blind second reader\'s reading in CHECK.md; differences are noted below.\n# {x} = struck out by the writer; ? = doubtful word or letter; [above: ...] words written above the line are put\n# where the caret puts them. u/v and accents as they look.\nMon Cousin , zest {struck, illegible} pernal flaih hagart?\nher rubi citronne racleté , a goelle vitre\nsol nia {soin} lili ser a branchér fon a saugrér\ncroche a go tour go dignera blereau\nvol? manlans? et {struck, illegible}\ntacher adroitement her abonnér saugrer\nhers harpes tour broderont? et faucheront\nhers solines? tour ne me roguettent tor , seron\npencer her lily ser , zest suroest? rideray\nfon nono sourdray gama sou tristan? her\nadarmér en? nuoi? teiha? , et rabo me baratrerez?\nduc? lisde her me tracér hillot? daubri , zest\nlotitray? en basco barbonnant her mon grifon?\n# signature: Louis. Left margin, in clear, written sideways: "a Noisy ce 7me Decembre 1636" and a postscript that,\n# in Christie\'s words, acknowledges receipt of the recipient\'s letter of the 5th delivered by Monsieur de Chavigny\'s\n# courier (not transcribed here: too small in this image). Address leaf in clear, recipient\'s docket.\n# Notes on the reading:\n# - line 1: "pernal flaih hagart" is written above a struck phrase; hagart could be hagert (a/e).\n# - line 3: "lili ser" is written above "soin", which is struck: the King began a clear word and replaced it.\n# - line 5: the first word is overwritten (s or v); Christie\'s and the second reader read vol. manlans could be marlans.\n# - line 7: broderont is Christie\'s and the second reader\'s reading; the image allows brederont or breleront.\n# - line 8: solines could be soluces. roguettent has a correction under the g; Christie\'s prints "raquettent".\n#   seron: Christie\'s also reads seron (letter A has siron).\n# - line 9: Christie\'s reads pencer; the image shows suronest or suroaest, the same word as suroast in letter A.\n# - lines 6, 9, 12: her may be hor in places (e/o); read her throughout, as in letter A.\n# - line 11: baratrerez: last letters at the edge, -ero(z/s).\n# - line 12: duc could be dne. hillot could be hilot.\n# - line 13: lotitray could be sotitray; grifon is cut by the edge of the image.\n'}  # KEY.txt and the two transcriptions, embedded so this file runs alone

def plain(w):  # accent-free form, used only when the exact written form is not in the key
    return ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')

key = {}
for l in DATA['KEY.txt'].splitlines():
    if l and l[0] != '#':
        c, v, g, *_ = l.split('\t'); key[c] = (v, g)
plainkey = {}
for c, vg in key.items():
    plainkey.setdefault(plain(c), vg)
def look(w):
    if w in key: return key[w]
    return plainkey.get(plain(w), (f'<{w}>', 'C'))

def read(name):
    return [re.sub(r'\{[^}]*\}', '', l).replace('?', '').split()
            for l in DATA[name].splitlines() if l and l[0] != '#']
LET = {'A': read('CIPHERTEXT.txt'), 'B': read('CIPHERTEXT_1636.txt')}
TITLE = {'A': 'Letter A, St Germain, 6 April 1635', 'B': 'Letter B, Noisy, 7 December 1636'}

total = Counter()
for L, lines in LET.items():
    print(f'== {TITLE[L]} ==')
    cnt = Counter()
    for l in lines:
        out = []
        for w in l:
            if w == ',': out.append(','); continue
            v, g = look(w)
            if g == 'C' and v == '?': v = f'<{w}>'
            cnt[g] += 1
            if v == '~': v = w
            out.append(v + '*' if g == 'B' else v)
        print(' '.join(out))
    n = sum(cnt.values()); j = n - cnt['-']; total += cnt
    print(f"words {n}; clear {cnt['-']}; code words {j}: A {cnt['A']} ({cnt['A']/j:.0%}), B {cnt['B']} ({cnt['B']/j:.0%}), "
          f"names {cnt['N']}, unread {cnt['C']} ({cnt['C']/j:.0%})\n")
n = sum(total.values()); j = n - total['-']
print(f"BOTH: words {n}; clear {total['-']}; code words {j}: A {total['A']} ({total['A']/j:.0%}), B {total['B']} ({total['B']/j:.0%}), "
      f"names {total['N']}, unread {total['C']} ({total['C']/j:.0%})")

# ---- code roots found in both letters (forms of one root grouped)
ROOT = {'suroest': 'suroast', 'seron': 'siron', 'pencer': 'pincer', 'lili': 'lily', 'harpes': 'harpe', 'hers': 'her',
        'roguettent': 'roguette', 'faucheront': 'fauche', 'citronne': 'citro', 'hagart': 'hagardement',
        'racleté': 'raclé', 'racle': 'raclé', 'branchér': 'brancher', 'branchoit': 'brancher', 'brancheray': 'brancher',
        'adarmér': 'adarmé', 'abonnér': 'abonast', 'baratrerez': 'baratre', 'saugrér': 'saugrer', 'tracér': 'tracer',
        'rideray': 'ride', 'ridant': 'ride', 'pouserois': 'pousera', 'marer': 'mare'}
def root(w): return ROOT.get(w, ROOT.get(plain(w), w))
seen = {L: Counter(root(w) for l in lines for w in l if w != ',' and look(w)[1] not in '-') for L, lines in LET.items()}
shared = sorted(set(seen['A']) & set(seen['B']), key=lambda r: (-seen['A'][r]-seen['B'][r], r))
print(f'\ncode roots in both letters: {len(shared)} (uses A+B)')
print('  ' + '; '.join(f"{r}={look(r)[0]}[{look(r)[1]}] {seen['A'][r]}+{seen['B'][r]}" for r in shared))
if len(sys.argv) < 2: sys.exit()

# ---- controls: only grammar words get a value; every other word is reduced to a class by its ENDING, as it looks
def cls(w):
    for e, c in (('eray','F1'),('erai','F1'),('rai','F1'),('erois','CO'),('rais','CO'),('era','F3'),('ra','F3'),('oit','IM'),('ait','IM'),('ant','PA'),('ér','IN'),('er','IN'),('ir','IN'),('é','PP')):
        if w.endswith(e) and len(w) > len(e)+1: return '#'+c
    return '#X'
FW = 'je tu il elle nous vous ils on que qui le un de à en pour par pas plus lui se me ne ni et mais si quand ce cette son sa sur dans avec comme où dont tout bien moins autre au y leur mon grand'.split() + ["j'ai"]
FWS = set(FW)
def norm(t):
    t = t.lower().replace('’', "'").replace('ay ', 'ai ')
    t = re.sub(r"\bj'ai\b", 'J_AI', t); t = re.sub(r"\bqu'", 'que ', t); t = re.sub(r"\bl'", 'le ', t); t = re.sub(r"\bd'", 'de ', t)
    t = re.sub(r"\bj'", 'je ', t); t = re.sub(r"\bn'", 'ne ', t); t = re.sub(r"\bs'il", 'si il', t); t = re.sub(r"\bs'", 'se ', t); t = re.sub(r"\bm'", 'me ', t); t = re.sub(r"\bc'", 'ce ', t)
    r = []
    for w in re.findall(r"J_AI|[a-zàâäçéèêëîïôöùûüœæ]+|[,.;:!?]", t):
        w = {'J_AI': "j'ai", 'la': 'le', 'les': 'le', 'une': 'un'}.get(w, w)
        r.append(',' if w in ',.;:!?' else w if w in FWS else cls(w))
    return r
T = norm(Path(sys.argv[1]).read_text(encoding='utf-8', errors='ignore'))
u, b, t3 = Counter(T), Counter(zip(T, T[1:])), Counter(zip(T, T[1:], T[2:])); N = len(T); V = len(u)
def lp(x, y, z):
    p1 = (u[z]+.5)/(N+.5*V); p2 = (b[y, z]+3*p1)/(u[y]+3); return math.log((t3[x, y, z]+3*p2)/(b[x, y]+3))
CL = {'nen': ['ne', 'en'], 'ay': ['#X'], 'a': ['à'], 'ny': ['ni'], 'nia': ['ne', 'y', '#X'], 'hers': ['de']}
def build(lines, mine):
    seq = []
    for l in lines:
        for w in l:
            seq += [w] if w in mine or w == ',' else CL.get(w) or [w if w in FWS else cls(w)]
    return seq
def score(m, s):
    q = [',', ','] + [m.get(w, w) for w in s]; return sum(lp(*q[i-2:i+1]) for i in range(2, len(q)))
def shuffles(mine, seq, rnd, k=20000):
    C = list(mine); base = score(mine, seq); perm = []
    for _ in range(k):
        v = list(mine.values()); rnd.shuffle(v); perm.append(score(dict(zip(C, v)), seq))
    mu = sum(perm)/len(perm); sd = (sum((x-mu)**2 for x in perm)/len(perm))**.5
    return base, mu, sd, max(perm), sum(x >= base for x in perm)
rnd = random.Random(1635)

# Control 1 (letter A): our 16 grammar values against 20,000 shuffles of the same values
MINE = {'zest':'je','fon':'que','vol':'le','sol':'il','her':'de','basco':'vous','rabo':'vous','nono':'je','bac':"j'ai",'los':'lui','siron':'pour','tor':'pas','rip':'par','go':'ce','margot':'quand','pinson':'plus'}
seq = build(LET['A'], MINE); C = list(MINE)
base, mu, sd, best, ge = shuffles(MINE, seq, rnd)
print(f'\ncorpus {N} tokens.\nControl 1, letter A: {len(C)} grammar code words, {sum(w in MINE for w in seq)} places; our values score {base:.1f}')
print(f'  20000 shuffles of the same values: mean {mu:.1f}, sd {sd:.1f}, best {best:.1f}; as good as ours: {ge}; z {(base-mu)/sd:.1f}')

# Control 2 (letter A): a blind search over 48 French words, then the same search on shuffled word order
def climb(s, starts):
    best = (-1e9, None)
    for _ in range(starts):
        m = {c: rnd.choice(FW) for c in C}; cur = score(m, s); T0 = 6.
        for it in range(2500):
            c = rnd.choice(C); o = m[c]; m[c] = rnd.choice(FW); nw = score(m, s)
            if nw >= cur or rnd.random() < math.exp((nw-cur)/T0): cur = nw
            else: m[c] = o
            T0 = max(.05, T0*.9975)
        if cur > best[0]: best = (cur, dict(m))
    return best
sc, m = climb(seq, 12)
print(f'Control 2, letter A: blind search over {len(FW)} French words, true order: best {sc:.1f}; agrees with ours on '
      f'{sum(m[c]==MINE[c] for c in C)} of {len(C)}, {sum(m[w]==MINE[w] for w in seq if w in MINE)} of {sum(w in MINE for w in seq)} places')
print('  ', ' '.join(f'{c}={m[c]}' + ('' if m[c]==MINE[c] else f'(ours {MINE[c]})') for c in C))
ctl = []
for _ in range(6):
    s = seq[:]; rnd.shuffle(s); ctl.append(climb(s, 4)[0])
print('  same search on 6 copies with the word order shuffled, best scores:', ' '.join(f'{x:.1f}' for x in ctl))

# Control 3 (letter B, out of sample): only values fixed from letter A BEFORE letter B was seen
# (nono and tour were changed after reading B, so they are left out), applied to B and scored the same way.
PRE = {'zest':'je','fon':'que','vol':'le','sol':'il','her':'de','basco':'vous','rabo':'vous','siron':'pour','seron':'pour','tor':'pas','go':'ce'}
seqB = build(LET['B'], PRE)
places = Counter(w for w in seqB if w in PRE)
used = {c: v for c, v in PRE.items() if places[c]}
base, mu, sd, best, ge = shuffles(used, seqB, rnd)
print(f'Control 3, letter B: {len(used)} grammar code words fixed from letter A, {sum(places.values())} places in B; score {base:.1f}')
print(f'  20000 shuffles of the same values: mean {mu:.1f}, sd {sd:.1f}, best {best:.1f}; as good as ours: {ge}; z {(base-mu)/sd:.1f}')
