"""make_table.py: the No. 10 table from the BUILD telegrams only. Meanings below were set from build_pairs.tsv; proofs, counts and dates are found by script.
One printed line (left/right word) = one meaning. A telegram and its copy in the other ledger count once (same place in print)."""
import sys,csv,re,collections; sys.path.insert(0,'output/cipher_no10_2026-12-22')
from ledger import *; import align; from verify_table import segs,R,TT,EX
O='output/cipher_no10_2026-12-22/'
PAIRS=[p.lower().split('/') for l in open(O+'printed_pairs.txt') if not l.startswith('#') for p in l.split()]
PRINTED={w for p in PAIRS for w in p}; MATE={a:b for p in PAIRS for a,b in (p,p[::-1])}
# misspellings and misreadings in the volunteers' transcripts (or by the clerk), each seen in the build set
VAR=dict(able='abel',asian='asia',abverb='adverb',argle='argyle',adom='adorn',parse='parson',abbott='abbot',ordances='ordnance',quarrell='quarrel',ouorum='quorum',paulina='pauline',
 rabbitt='rabbit',palestina='palestine',danl='daniel',rudder='udder',pastor='paxton',parton='paxton',lack='lock',volcanoes='volcano',soapie='soap',quincyo='quincy',ramparts='rampant',rampants='rampant',
 wreath='wreathe',whiskeys='whisky',quinly='queenly',vistas='vista',udders='udder',aarons='aaron',rambling='ramble',tableting='tablet',rodneying='rodney',tannered='tanner',tinkered='tinker',vernoning='vernon',wafering='wafer')
# printed words that are also ordinary words or names in these letters: never counted as code unless the print shows it
PLAIN=set("""washington winchester white young question guns ridge battle bear black pocket hero eagle john hotel williamsport weakness wells squadron quick review_ mud boston florida georgia ireland india_ italy
 virgin spoon spur star_ chart color college girls battle bender bridle carbon feather filter fork gem globe growl happy history husband hammer image_ king knell lady lamb lark music milk pine plum polk raleigh reading
 rose richland rome silver smoky snake snow spruce sugar summer summit supper swallow temple tower village virtue vienna wedding weigh whip wick wilson wilkes wedge web warp walker walnut waltz watchman woodbury yellow yoke youth
 france europe empire egypt germany genoa geneva harmony honey hug hunger hunter jackson ark bengal brandy bravo beach burton baptism berth bargain basket battle canary cherry cherry chicken children china clam comb comet cherub
 drill drum duke essex farmer finland flora fortune frog fool fox galena garden glasgow goose grapes gallon tartar tracy wall wean wilcox owl oil oats onset preston pickets planter quaker queen seneca shelter shelby shady sidney sylvan stanley
 berlin_ valley_ boston carroll chester columbia california cuba cedar century climax granada gilead holland homer hampden harvard humble lehigh liberia magnolia merlin_ naples niagara milan panama pacific nose opal patent pilot plato portage prescott princess""".split())
M="""abel General Halleck|hall?e|\\bw h
adam General McClellan|cl[ae]ll|cll?ellan
argyle General Burnside|burns|bubns|bunts|buens|urnside|bueh|uexs
blanchard The President (Lincoln)|president|lincoln|likcolk|lmcolk
bishop Secretary of War (Stanton)|secretary of war|stanto|stakto
animal General Hooker|hooke
agate General Schenck|sc.enc
apple General Curtis|curt
optic General Couch|couch
parson General Meade|meade
argus General Franklin|frankl
adonis General Heintzelman|heintz
abbot General Sigel|sigel|sigcl|si gel|sige\\b
aurora General Sumner|sumner
avon General Porter|porter
anvil General Reynolds|e.nolds
atlas General Slocum|slocum
oxide General Slocum|slocum
america General Dix|dix
alba General Banks|banks
alpha General Wool|wool
arabia General Pope|pope
alps General Parke|par?ke|paeke|pakke
amen General Stahel|stah
baden General Steinwehr|stein
berlin General Schurz|schurz
belgium General Bayard|bayard
pilgrim (General) Bayard's|bayard
belgrade General (A. S.) Williams|williams
armada General (J. D.) Cox|\\bcox
bremen General Milroy|mil.o|milrby
banjo Secretary of the Navy (Welles)|welles
buffet Commodore Wilkes|wilkes
bible Assistant Secretary Tucker|tucker
andes General Reno|reno
nabob General (W. F.) Smith|smith
niggard General Sedgwick|sedgwick
nurse General Morell|morell
palate General Stoneman|stonem
negro General Sickles|sickles
nestor General Butterfield|butte|butterf|dakl
bogus Adjutant General (L. Thomas)|adjutant|thomas
jargon Goldsborough|goldsb
quarrel General|gener|genl|gen
pauline Brigadier|brig
relay Major|major
penfield Colonel|col|ingalls
pelham Captain|capt
review Quartermaster|quarterm
wedlock General R. E. Lee|\\blee\\b
wherry General (Stonewall) Jackson|jackson
whiff General Longstreet|longst
whisky General Ewell|ewell|swell
wrangle General Hill|\\bhill|hilps
world General Price|price
tappan army|army
udder enemy|enem|eneiny
salem rebel(s)|rebel
stanhope troops|troop|froop
pike cavalry|caval
palermo artillery|artill
rabbit infantry|infan
pandora battery, batteries|batter
palmetto ammunition|ammun
salmon regiment(s)|egiment
pearl brigade(s)|brigad
trinity division(s)|division
tremont division(s)|division
raymond gunboats|gunb
quadroon flotilla|flotilla
sandy river|river|kiver|biver|eiver
grub Potomac|potomac|poto
mohawk Washington|wash
ink Baltimore|balt
dalton and Ohio|ohio
saginaw railroad(s)|rail|roads|eailr|bailr
pekin bridge(s)|bridge
moon Alexandria|alex
kennebec Manassas|manas
mentor Winchester|winch
hastings Shenandoah|shenan
hamlet Rappahannock|appahan
hebrew Rapidan|rapidan
huron Aquia (Creek)|aquia|aqnia
japan Fredericksburg|fred
jamaica Gordonsville|gordons
india Culpeper|culp
madrid Sperryville|sperry
lock Richmond|i.hmon|richm
luna Suffolk|suffol
monster Yorktown|yorkt
lonesome Staunton|staunt
kiss Lynchburg|lynch
knapsack Memphis|memph
griffin Mississippi|mississ
dragon Missouri|missou
durham Tennessee|tenness
denmark Virginia|vir|\\bva\\b
daniel Maryland|maryl|mary
harp Louisville|louisv
infant Charleston|charlest
logan Savannah|vannah
knight Orange Court House|orange
horace James (River)|james
tablet attack|attack
taylor battle|battle
talbot advance|advanc
stephen re-enforcements, re-enforce|enfor|reenf|en forc
torrent cut off|cut o|cut captain off
vista movement(s)|movem|volcan
walden reconnaissance|reconn
saddle scout(s)|scout
shark scouting parties|scouting part
sharon scouting|scouting
star spies|spies
poplar deserters|desert
ramble picket(s)|picket
rodney guard(ing)|guard
quincy ford(s)|ford
princeton intrenchments, intrenched|intrench
queenly fortifications, intrenchments|fortif|intrench
soap telegraph, telegram|telegr
spartan transportation|transportation
spencer transports|transports
sutton front|front
squash rear|rear
upton flank(s)|flank
unity fall back|fall
vernon fight|fight
trade defense|defen
wafer retreat|retre
warner subsistence|subsist
watkins surrounded|surround
wayne threaten|threat
wesley wounded|wounded
tinker captured|captur
valley feint|feint
windpipe headquarters|headq|head
swindle thousand|000|thousand
raven hundred|hundred|\\d00|2 894
reptile point|point
tarquin camp|camp"""
MEAN={};RX={}
for l in M.split('\n'):
    a,rx=l.split('|',1); w,m=a.split(' ',1)
    for x in (w,MATE[w]):
        MEAN[x]=m; RX[x]=re.compile(rx)
def base(w):
    if w in PRINTED: return w
    if w in VAR: return VAR[w]
    for x in (w[:-1] if w.endswith('s') else '', w[:-2] if w.endswith(('es','ed')) else '', w[:-3] if w.endswith('ing') else '', w[:-1] if w.endswith('d') else ''):
        if x in PRINTED: return x
HOMO={'berlin','valley','world','star','madrid','harp','king'}  # in the table, but also seen as plain words or names: need the print
if __name__=='__main__':
    PR=collections.defaultdict(dict); AG=collections.defaultdict(list); FORM=collections.defaultdict(set)
    from verify_table import date
    for i,r in R.items():
        if r['book']!='10' or r['set']=='held' or i in EX or float(r['coverage'])<.35: continue
        w=align.norm(TT[i]['text']); f=align.find(w)[0]; key=(f[1],round(f[2]/80))
        for p,s in enumerate(segs(w,f[3])):
            b=base(w[p])
            if b not in MEAN or s is None or s[0]=='same': continue
            if RX[b].search(s[1]):
                k=next((k for k in PR[b] if k[0]==key[0] and abs(k[1]-key[1])<=1),key); PR[b].setdefault(k,[]); 
                if i not in PR[b][k]: PR[b][k].append(i)
                FORM[b].add(w[p])
            elif s[0]=='mid' and s[1]: AG[b].append(f"{i}: {' '.join(w[max(0,p-1):p+2])} > {s[1][:50]}")
    rows=[]
    for b in sorted(MEAN):
        n=len(PR[b]); ids=[' = '.join(v) for v in PR[b].values()]
        ds=[date(TT[v[0]]) for v in PR[b].values()]
        cls='two or more telegrams' if n>=2 else 'one telegram' if n==1 else 'by the printed pair only'
        if cls.startswith('by') and not PR[MATE[b]]: continue
        def pg(i): return ('mssEC %s p. %s'%(i[:2],TT[i]['pages'][0][5:].strip('[]')))
        rows.append([b,MEAN[b],cls,n,MATE[b],len(PR[MATE[b]]),'; '.join(' = '.join(pg(x) for x in v) for v in PR[b].values()),'; '.join(ds),' '.join(sorted(FORM[b]-{b})),' | '.join(AG[b]),'yes' if b in HOMO else ''])
    csv.writer(open(O+'no10_table.tsv','w'),delimiter='\t',lineterminator='\n').writerows([['word','meaning','class','independent_telegrams','printed_pair','telegrams_for_pair','proof','headings','other_forms','against','also_a_plain_word']]+rows)
    c=collections.Counter(r[2] for r in rows); print(len(rows),c, 'lines',len({frozenset((r[0],r[4])) for r in rows}))
    for r in rows:
        if r[2]!='two or more telegrams': print(r[0],'|',r[1],'|',r[3],'| pair',r[4],r[5])
    print('AGAINST'); [print(r[0],r[9][:200]) for r in rows if r[9]]
