# S2-03a strict S/E/N count for the v1.1 HELD-OUT pass (not the figure of record). Same logic as D1_decode/score_v1.0.py; decoder = decode_v1.1.py; word lists from lists_v1.1.json (argv 3), judged by eye on the v1.1 decode.
# Flagged lone digits 'd!' and illegible '?' groups count as N units. Unit = one cipher group (2-digit, or 4-digit 9xxx); terminators, lone-digit stops and clear words are not units.
# Rules: N = group not in frozen key, or group inside a word judged to give no Italian sense; E = group that gives sense only if one group is read differently;
# S = the rest. "strict-word" figure: every group of a word that holds any N or E group is counted not-S.
# usage: python3 -I score_v1.0.py KEY TRANSCRIPTION [LISTS.json]   (LISTS.json overrides the lists below; used for the v1.1 held-out pass)
import sys,json
import importlib.util
spec=importlib.util.spec_from_file_location('d','decode_v1.1.py'); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
key=d.key
NONSENSE={'R8133':['<??>?si<71>daigna','n','ane<64><41><40><4!>','lomba<71><45>chi<7!>','<05>nerte','<11><41>fper<30>tro'],
 'R8136':['<05>a<71><40>pdil<41>a','tosoez','simichee','z','cona<31>mainzaPAPAsente','ma?be'],
 'R8139':['cheQUELau<60>ocala?<7!>','sintoola<41><40>','dimostnondela?<7!>'],
 'R8138':['<69>z<40><40>chine<??>?i','cst','sudperti<9156>i','ab<31>rugli<85>sii<71><40><4!>','stilno','uerzino','alanon<61>da<0!>','sinelnode<49>pmi<3!>'],
 'R8134':['notifdeia','a<71>pnodn<1!>','aachi<31>neil<5!>','finma?','af?<83>silanocon<83>no<4!>','c','t','mifsi<71>de<7!>','arma?sei','<31>nela<61>de<7!>','bi','nonnneg<7!>','<9306>aenne','n','<9005>di?al?<85>non<61><41><40><41><4!>'],
 'R8132':[]}     # whole word judged no sense as decoded (all groups N). Judged by eye on the first-pass decode.
EMEND={'R8133':{'cost':1,'snccedano':1},
 'R8136':{'troseguira':1,'<05>ua':1,'sanaglia<7!>':1},
 'R8139':{'f<10>gliaui':1,'gliformato':1,'gmua<41><40>':1},
 'R8138':{'occ<61>rmo':1,'megli':1,'fesi<40>ro':1},
 'R8134':{'s?irca':1,'ma?i?masta':1},
 'R8132':{'uiu':1}}   # word -> number of groups needing a different reading (E); applies to every occurrence
if len(sys.argv)>3:
    L=json.load(open(sys.argv[3],encoding='utf-8')); NONSENSE=L['NONSENSE']; EMEND=L['EMEND']
SUFFIX_ON_UNKNOWN=True
order=[];R={}
for h,u in d.parse(sys.argv[2]):
    rec=h[1:].split()[0]
    if rec not in R: R[rec]=[0,0,0,0,0]; order.append(rec)
    S=E=N=SW=NK=0
    for x in d.words(u):
        if x[0]!='w': continue
        w=x[1]; s=d.dec(w); n=len(w)
        unk=[c for c in w if c[1] not in key]; NK+=len(unk)
        if s in NONSENSE.get(rec,[]): N+=n; continue
        e=EMEND.get(rec,{}).get(s,0)
        nn=len(unk)
        if SUFFIX_ON_UNKNOWN and unk:
            for i,c in enumerate(w):
                if c[1] in key and len(c[1])==2 and i>0 and w[i-1][1] not in key and len(w[i-1][1])==4 and i==len(w)-1: nn+=1
        N+=nn; E+=e; S+=n-nn-e
        if nn==0 and e==0: SW+=n
    for i,v in enumerate((S,E,N,SW,NK)): R[rec][i]+=v
tS=tE=tN=tU=tSW=0
for rec in order:
    S,E,N,SW,NK=R[rec]; U=S+E+N
    print('%s: units=%d  S=%d  E=%d  N=%d (not in key %d + other %d)  check S+E+N=%d  per-unit S%%=%d/%d=%.1f%%  strict-word S%%=%d/%d=%.1f%%'%(rec,U,S,E,N,NK,N-NK,S+E+N,S,U,100*S/U,SW,U,100*SW/U))
    tS+=S;tE+=E;tN+=N;tU+=U;tSW+=SW
print('ALL (not a headline; per-letter figures bind): units=%d S=%d E=%d N=%d per-unit %d/%d=%.1f%% strict-word %d/%d=%.1f%%'%(tU,tS,tE,tN,tS,tU,100*tS/tU,tSW,tU,100*tSW/tU))
