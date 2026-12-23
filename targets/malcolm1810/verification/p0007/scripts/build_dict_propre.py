"""PHASE 0 (c) : DICTIONNAIRE PROPRE de la réplication P0007. SANS le lexique de Daniel (lang/lexicons/en.json.gz).
Règle (figée avant tout décodage de P0007) :
  COMMUN = mots (>=3 lettres) apparaissant >= 3 fois au total ET dans >= 2 des 6 textes anglais d'époque (<= 1830) de Project Gutenberg :
           Austen P&P #1342 et Emma #158, Defoe Crusoe #521, Scott Waverley #5998, Federalist #1404, Burke vol.3 #15679.
  CORPUS = mots (>=3 lettres) du corpus figé de la mesure (Malcolm #52189, Morier #51819, lectures Morier 1808) avec >= 2 occurrences,
           retenus seulement s'ils sont aussi dans COMMUN ou s'ils ont >= 10 occurrences dans le corpus (élimine translittérations et bruit).
  D = (CORPUS retenu) UNION COMMUN, MOINS la liste d'exclusion explicite (fragments, abréviations, bruit).
Normalisation : minuscules, v->u, j->i, hors a-z -> espace."""
import sys, collections
sys.path.insert(0, '/Users/bdudout/Documents/cypher/dechiffrements-europe/malcolm-1810-ior-ps-9-67-88/replication-P0007/scripts')
import mlib
REP = mlib.REP
BOOKS = [1342, 158, 521, 5998, 1404, 15679]
EXCLUDE = set('''ure ures tould hould dis disc ily prin ful tothe ould ing ion ions ment ments ity ous ive ness less able ible ent ant ally ley
mis pre pro con com imp sub int ter ial ical ically ially ings ers est ere ard ors ors ced cal tion tions sion sions ence ances ance
abb abd afr aga ali arz aub bon ces cum des dee ebn eue fiz hib iot iug ket kih lah les lex lib lim lla lui mrs nec nou oct ood ool oor oos pas pis que qui res rey riz roi ser ses sui sur tes tre uer uet uex uiz uol uow xli
auec auow cela caue coue dans faut rien bien ndly rdly ueil uent uera uous ouen sunt mons uure moue leuy nauy iure shan
xii xiii xiv xxi xxii xxiii iii viii ibid etc www html http org txt gutenberg project'''.split())
cnt_c = collections.Counter(open(REP + '/sorties/lm_corpus.txt').read().split())
com = collections.Counter()
nbooks = collections.Counter()
for b in BOOKS:
    t = mlib.norm_en(mlib.strip_pg(open('%s/corpus-en-commun/pg%d/pg%d.txt' % (REP, b, b), encoding='utf8', errors='replace').read()))
    ws = t.split()
    com.update(ws)
    nbooks.update(set(ws))
COMMUN = set(w for w, c in com.items() if len(w) >= 3 and c >= 3 and nbooks[w] >= 2)
CORP = set(w for w, c in cnt_c.items() if len(w) >= 3 and c >= 2 and (w in COMMUN or c >= 10))
import re
D = set(w for w in (CORP | COMMUN) - EXCLUDE if not re.fullmatch(r'[ixu]+', w))   # chiffres romains/bruit
open(REP + '/sorties/dictionnaire_propre.txt', 'w').write('\n'.join(sorted(D)) + '\n')
open(REP + '/sorties/exclusion.txt', 'w').write('\n'.join(sorted(EXCLUDE)) + '\n')
print('COMMUN', len(COMMUN), 'CORPUS retenu', len(CORP), 'D', len(D))
print('sha', mlib.sha(REP + '/sorties/dictionnaire_propre.txt'))
