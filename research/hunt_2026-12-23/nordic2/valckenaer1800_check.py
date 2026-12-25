"""Valckenaer, Aranjuez, no. 19, 19 March 1800 (Nationaal Archief 2.01.08 inv. 326 scan 143 right; clear copy scan 144 right).
Tries the marked-number tables rebuilt in targets/ on it. Marks in the letter: + cross, : two dots, ~ wave, = bar, none.
Prints the values each table gives and how many occur in the clear copy, for every way of naming the marks; the control is
the same count for the letter's numbers with each number moved by k (1-60). One reader; the clear copy is cut at the margin."""
import itertools, re, statistics, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'targets'))
C = """716+ 117: 706: 832~ 152 655~ 618: 438= 603~ 508~ 503= 866+ 86+ 144+ 213 21~ 82+ 291: 246: 12~ 288~ 556~ 935+
143~ 43: 830~ 684: 5: 214: 417= 371= 440~ 594~ 656~ 706: 122: 761~ 659~ 660~ 584~ 892~ 469~ 643+ 946+ 540~
309: 603~ 162 982= 173: 101: 371: 864: 220+ 592+ 629: 180~ 365: 630= 330= 90: 991= 619: 619~ 220~
730~ 972~ 43: 622~ 947~ 152 660= 213 768~ 889: 816~ 948~ 786: 647: 613 12~ 622~ 684: 847: 490~
257~ 553= 723: 897: 486+ 979: 166 69 730~ 556~ 164= 120: 90~ 576: 965+ 2+ 951: 633= 769: 842~
520~ 678~ 1000~ 568+ 621+ 333= 190: 201: 341=""".split()
T = ("men zendt aan mazaredo thans order om de franschen tot op de hoogte van cadix te vergezellen en dan binnen te vallen "
     "wilende men geenzins de spaansche vloot riskeeren tot eene zo hazardeuse expeditie te minder om dat men vreest dat de beide "
     "esquaders eenmaal zo ver in de middellandsche zee gezeild door de franschen zouden genoodzaakt worden om met hun naar "
     "egypte te zeilen ik vrees dat na het retour der spaansche vloot in cadix andere gebeurtenissen onvermydelyk zullen worden")
def load(p, col, vcol, tr):
    k = {}
    for l in open(os.path.join(R, p), encoding='utf8'):
        if l[0] == '#': continue
        f = l.rstrip('\n').split('\t')
        if len(f) <= max(col, vcol): continue
        m = re.match(r'(\d+)(\D*)$', f[col].strip())
        if m and f[vcol].strip(): k[(int(m[1]), tr.get(m[2], m[2]))] = f[vcol].strip().lower().strip('-')
    return k
K = {'toulon1803': load('toulon1803/key_item34313_stpetersburg.tsv', 1, 2, {}), 'bourdeaux1799': load('bourdeaux1799/key.tsv', 0, 1, {}),
     'dedem1799': load('dedem1799/key_constantinople_1799.tsv', 0, 3, {}), 'vanhaeften1798': load('vanhaeften1798/key.tsv', 0, 1, {}),
     'buys1800': load('buys1800/key/TABLE-BUYS-v4.tsv', 0, 1, {})}
def run(k, mp, d=0):
    n = h = 0; out = []
    L = len(C)
    for i, c in enumerate(C):
        m = re.match(r'(\d+)(\D*)$', c); v = k.get((int(m[1]) + d, mp[m[2]]))
        if v and v.isalpha() :
            n += 1; a = int(i / L * len(T)); w = T[max(0, a - 70):a + 70]; ok = v in w; h += ok * len(v); out.append(c + '=' + v + ('*' if ok else ''))
    return h, n, out
for name, k in K.items():
    marks = sorted({m for _, m in k}); best = None
    for p in itertools.permutations([m for m in marks if m] , min(4, len([m for m in marks if m]))):
        mp = dict(zip('+:~=', p)); mp.setdefault('=', '#'); mp.setdefault('~', '#'); mp[''] = ''
        r = run(k, mp)
        if best is None or r[0] > best[0][0]: best = (r, mp)
    ctl = []
    for d in range(1, 61):
        b = 0
        for p in itertools.permutations([m for m in marks if m], min(4, len([m for m in marks if m]))):
            mp = dict(zip('+:~=', p)); mp.setdefault('=', '#'); mp.setdefault('~', '#'); mp[''] = ''; b = max(b, run(k, mp, d)[0])
        ctl.append(b)
    print(name, 'rows', len(k), 'marks', marks, '| letters placed', best[0][0], 'of', best[0][1], 'groups with a value | control mean %.1f max %d' % (statistics.mean(ctl), max(ctl)), best[1]); print('   ', ' '.join(best[0][2])[:600])
