"""Write proposed.tsv: one row per unread occurrence. Usage: propose.py <targets/kasuga1904> <out.tsv>.
Proposals are hand-made (table below); the script adds the neighbours in the key and the kana check."""
import sys,pathlib,bisect,collections
K=pathlib.Path(sys.argv[1])
IROHA='イロハニホヘトチリヌルヲワカヨタレソツネナラムウヰノオクヤマケフコエテアサキユメミシヱヒモセス'
def rank(k): return IROHA.index('ヲ' if k=='オ' else k)
# message word | proposed meaning | first kana | basis | strength
# basis: slot = place in the clear text of the time; form = close to a key entry; both
P='''
LO09 ithacos|-|-|none|none
LO09 fantyn|-|-|none|none
LO22b tallage|-|-|none|none
LO22b rete|セシム(ル)|セ|slot|weak
LO22b poda|シタ|シ|slot|weak
LO22b beigeleit|-|-|none|none
LO22b paanda|見ル|ミ|slot|weak
LO25 coptideru|カシムル|カ|slot|medium
GE25 heyano|-|-|none|none
GE25 eonibus|装飾|ソ|slot|strong
GE25 elnera|-|-|none|none
GE25 paniers|シタシ|シ|slot|strong
LO29 dississi|-|-|none|none
LO29 koudjes|送ラレタシ|コ|slot|weak
TK30b burrada|長官|チ|context|weak
LO30b scequioye|スペシヤ|ス|slot|strong
LO30b astello|本件(右ノ趣)|ホ|slot|medium
LO01 floecke|事実|シ|slot|weak
LO01 afetera|-|-|none|none
LO31a gelletz|回航中|ク|form|weak
LO04 exululetto|ナルベシ|ナ|both|strong
LO04 cetweti|凡|オ|slot|strong
GE07d erograssi|付テハ|ツ|slot|strong
GE07d beening|出来難|テ|slot|weak
GE28 journaleiro|残工事|サ|slot|medium
GE28 engollado|乗組|シ|both|strong
GE28 espadoa|マセ|マ|slot|medium
GE28 perpetua|セ|セ|slot|medium
GE28 casinho|-|-|none|none
GE28 lauran|記載|キ|slot|weak
GE28 matapal|-|-|none|none
GE28 marmanjo|右|ミ|slot|strong
GE28 precatab|全部|セ|slot|strong
GE28 cronular|-|-|none|none
GE28 presenca|スルニハ|ス|slot|medium
GE28 prosapia|少ナカラ(ズ)|ス|slot|strong
GE28 infortuna|ザル|サ|slot|medium
GE28 aturdir|時|ト|slot|strong
GE28 comichoso|要スル|ヨ|slot|strong
GE28 desvao|ニ付|ツ|slot|medium
GE28 tantagal|-|-|none|none
GE28 chicharo|限(リ)|カ|both|medium
GE28 ostricto|-|-|none|none
GE28 iraderia|際|サ|slot|weak
GE28 combanir|要|ヨ|slot|weak
GE28 combetear|用|ヨ|slot|medium
GE28 jemata|岩田|-|slot|medium
GE28 nodo|野田|-|slot|medium
GE28 apogar|-|-|none|none
GE28 desatino|造船監督|ソ|slot|medium
GE28 atgalia|-|-|none|none
GE28 astuto|当分(暫ク)|ト|slot|weak
GE28 respontado|セシメ|-|slot|weak
GE28 contribuir|度|タ|slot|medium
GE28 amadigo|認可|ニ|slot|strong
GE28 marmanio|右|ミ|both|strong
GE30 psaldo|Ansaldo (plain name, garbled)|-|slot|strong
GE30 alfonsin|ニ要スル|ニ|slot|strong
GE30 amidigo|-|-|none|none
GE30 sognomento|-|-|none|none
GE01 cancho|款|カ|slot|weak
GE04 barba|地|チ|slot|strong
GE04 alleamente|ペルニヤ (place name)|-|slot|weak
GE04 tamar|玉利 (Tamari, plain name)|-|both|strong
GE04 nimpha|-|-|none|none
GE04 porometro|セシ|セ|slot|weak
GE04 castamente|-|-|none|none
GE04 apara|殆ント|ホ|slot|strong
GE04 belracha|-|-|none|none
GE07a joejo|-|-|none|none
GE05b pdvar|石炭|セ|slot|weak
GE08 dricao|ラレ|ラ|slot|medium
GE08 contundir|-|-|none|none
GE08 sonrador|-|-|none|none
GE08 enoetdrar|ノ見込|ノ|form|weak
GE09a desgrlar|積込|ツ|both|medium
GE09a trapacear|ポートサイドヘ向ケ|-|slot|medium
LO18 grudadura|テ|テ|slot|strong
LO18 kalendas|-|-|none|none
LO18 ferrolho|-|-|none|none
LO18 maternal|シタル|シ|slot|medium
LO18 copote|シ|シ|slot|weak
'''
T={}
for l in P.split('\n'):
    if l: f=l.split('|'); m,w=f[0].split(); T[(m,w)]=f[1:]
rows=['book\tmessage\tposition\tword\tproposed\tfirst_kana\tbasis\tstrength\tprevious_in_key\tnext_in_key\tkana_check']
used=collections.Counter()
for bk,mf,kf in (('1','messages.txt','key.tsv'),('2','messages2.txt','key2.tsv')):
    key=[l.split('\t') for l in (K/kf).read_text(encoding='utf-8').splitlines()[1:]]; words=[r[0] for r in key]; mid=None; n=0
    for l in (K/mf).read_text(encoding='utf-8').splitlines():
        if not l.strip() or l[0]=='#': continue
        if l[0]=='@': mid=l[1:].split('|')[0].strip(); n=0; continue
        n+=1; f=[x.strip() for x in l.split('|')]
        if f[3]!='U': continue
        w=f[0].split('>')[-1].lower(); t=T[(mid,f[0])]; used[(mid,f[0])]+=1
        j=bisect.bisect_left(words,w); a=key[j-1] if j else None; b=key[j] if j<len(key) else None
        k=t[1]
        if k=='-': chk='-'
        elif not a or not b or a[3] not in IROHA or b[3] not in IROHA: chk='n/a (no kana order here)'
        else:
            lo,hi=sorted((rank(a[3]),rank(b[3]))); chk='fits' if lo<=rank(k)<=hi else 'conflict'
        s=t[3]
        if chk=='conflict' and s in ('strong','medium'): s='weak'
        nb=lambda r:f'{r[0]}={r[1]} [{r[3]}]' if r else '-'
        rows.append('\t'.join([bk,mid,str(n),f[0],t[0],k,t[2],s,nb(a),nb(b),chk]))
assert set(used)==set(T), set(T)^set(used)
pathlib.Path(sys.argv[2]).write_text('\n'.join(rows)+'\n',encoding='utf-8')
R=[r.split('\t') for r in rows[1:]]
print(len(R),'occurrences;',len({(r[0],r[3]) for r in R}),'distinct forms')
for i,n in ((7,'strength'),(10,'kana_check'),(6,'basis')): print(n,dict(collections.Counter(r[i] for r in R)))
for b in '12': print('book',b,dict(collections.Counter(r[7] for r in R if r[0]==b)))
for r in R:
    if r[10]=='conflict': print('conflict',r[1],r[3],r[4],r[5],r[8],'||',r[9])
