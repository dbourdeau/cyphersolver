"""Build the fixed Latin and Italian word lists for the Carpi test (28 Nov 2026, before any decoding).
Normalization (also used by the scorer): lowercase; j->i; v->u; y->i; ae, oe -> e; k->c; letters a-z only.
Latin: archive.org OCR text of Petrarch, Epistolae de rebus familiaribus II (1859) and Veress, Acta et epistolae
relationum Transylvaniae I (1914, documents 1468-1540); Italian: Manzoni, I promessi sposi, and the plain text of
morosini1588 (both in sources/raw/italian_lm_2026-11-13). A word enters a list when it occurs at least 3 times in its
corpus and has 2 or more letters; single letters a, e, o are added to both. Plus the fixed list EXTRA below (names and
chancery words of the period, written before testing).
usage: build_lexicon.py out_dir"""
import re, sys, os, collections
ROOT = '/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/'
LAT = [ROOT + 'latin_wordlist_2026-11-28/epistolaederebus02petr.txt', ROOT + 'latin_wordlist_2026-11-28/actaetepistolaer01vereuoft.txt']
ITA = [ROOT + 'italian_lm_2026-11-13/manzoni_promessi_sposi.txt', ROOT + 'italian_lm_2026-11-13/morosini1588_plain.txt']
EXTRA = """maiestas maiestatis maiestati maiestatem maiestate cesar cesaris cesari cesarem cesarea cesaree caesar
sanctitas sanctitatis sanctitati sanctitatem sanctitate pontifex pontificis pontifici pontificem papa pape leo leonis
rex regis regi regem rege reges regum francie francia gallia gallie galli gallorum gallis hispania hispanie hispani
hispanorum anglia anglie angli anglorum venetus veneti venetorum venetis venetos venetias venetiarum mediolanum
mediolani mediolanensis mediolanenses mediolanensibus helvetii helvetiorum helvetiis heluetii sforcia sforcie dux
ducis duci ducem duce ducatus ducatum cardinalis cardinales cardinalium orator oratoris oratorem oratores oratorum
foedus federis fedus federe liga lige confederati confederatorum carpi carpensis alberti albertus imperium imperii
imperatoris imperator caesaree vestra vestre vestram nostra nostri sanctissimus beatissimus parma placentia placentie
verona verone brixia brixie tarvisium tarvisii florentia florentie florentini ferraria ferrarie mantua mantue
neapolis neapolitani sedunensis gurcensis aragonia aragonie milites militum equites equitum pedites peditum exercitus
copie copias bombarde bombardis""".split()
def norm(w):
    w = w.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('k', 'c').replace('ae', 'e').replace('oe', 'e')
    return re.sub('[^a-z]', '', w)
def build(files):
    c = collections.Counter()
    for f in files:
        for w in re.findall(r"[A-Za-zÀ-ÿ]+", open(f, encoding='utf8', errors='ignore').read()):
            n = norm(w)
            if n: c[n] += 1
    return {w for w, k in c.items() if k >= 3 and len(w) >= 2} | {'a', 'e', 'o'}
out = sys.argv[1]
lat = build(LAT) | {norm(w) for w in EXTRA}; ita = build(ITA)
for name, s in (('lex_latin.txt', lat), ('lex_italian.txt', ita)):
    open(os.path.join(out, name), 'w').write('\n'.join(sorted(s)) + '\n')
print('latin', len(lat), 'italian', len(ita))
