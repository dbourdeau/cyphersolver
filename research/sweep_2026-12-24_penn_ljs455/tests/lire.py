# lecture et normalisation des copies ; n'ouvre que les vues passees en argument
import re,csv,sys,os
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__))
# regroupement FIXE avant tout essai : codes des deux copistes -> classe de forme commune
MAP={}
def grp(c,*xs):
    for x in xs: MAP[x]=c
grp('H','ح','ح2','ح3','ح_o'); grp('A','ا','ا.','ا?',"ا'")
grp('<','<','<h','<.','ے','mhook','angL','Z')
grp('>','>','>b','>c','>h','Rbig','7c')
grp('BS','BS','\\','TICKS2'); grp('T','T','Tb'); grp('B','ٮ','ب','DASH','DASH.','-',"-'")
grp('9','٩','9','٩c','9tail','loopL'); grp('8','٨'); grp('7','٧','V'); grp('3','٣','PSI','3','3m')
grp('2','٢','2','2h','CANE','STEMt','٢-','٢.','٢..'); grp('O','O','o','O-')
grp('ARC','ARC','ARC.','RC.big','arch','arch.','ن.'); grp('RC','RC','Jhook'); grp('HK','HK','6','S5','k<')
grp('TRAP','TRAP','box'); grp('FISH','FISH','loopTri'); grp('LAM','LAMBDA','λ')
grp('K','ك','ك.','ك<','kz','ك2'); grp('J','ر','ر//','ر"','رL'); grp('D','د'); grp('DD','ذ','د.')
grp('L','ل','ل~','LH'); grp('F','ڡ','و') ; grp('Y','ى','ي'); grp('S','س'); grp('SAD','ص'); grp('TA','ط','+_ط','ط+')
grp('<','ے.'); grp('3','٣.'); grp('K','كz'); grp('L','و-'); grp('+','+'); grp('AY','ع'); grp('M','م'); grp('HA','ه'); grp('LA','لا'); grp('E8','EIGHT','8')
SKIP=re.compile(r'^(EH|DROP|fin|drop|\{|•|/|\.+|\[|O\.+|rm|Mz|ring|O\.:|laLoop|LOOPm|SLASH|slash|DOTS|CARET)')
def toks(copie,vue,garde=lambda l,p:True):
    out=[]
    for r in csv.reader(open(f'{D}/copie{copie}/{vue}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if len(r)<3 or r[0]=='line' or r[1]!='main': continue
        s=re.sub(r'\{[^}]*\}',' ',r[2]); L=[]
        for t in s.split():
            t=t.split(':')[0].rstrip('?')
            if not t or SKIP.match(t): continue
            if t in MAP: L.append(MAP[t]); continue
            for p in t.split('_'):
                p=p.strip('?')
                if p in('',"3'"): p='3' if p else p
                if p: L.append(MAP.get(p,p))
        if L: out.append((r[0],L))
    return out
if __name__=='__main__':
    import difflib
    a=dict(toks('A',sys.argv[1])); b=dict(toks('B',sys.argv[1])); eq=tot=0
    for k in a:
        x,y=a[k],b.get(k,[]); m=sum(z.size for z in difflib.SequenceMatcher(None,x,y,False).get_matching_blocks())
        eq+=m; tot+=max(len(x),len(y)); print(k,m,len(x),len(y)); 
        if x!=y: print('  A',*x); print('  B',*y)
    print('accord',eq,tot,round(eq/tot,3)); c=Counter(s for k in a for s in a[k]); print(len(c),sum(c.values()),c.most_common())
    S=[s for k in a for s in a[k]]; print('apres A',Counter(y for x,y in zip(S,S[1:]) if x=='A').most_common())
