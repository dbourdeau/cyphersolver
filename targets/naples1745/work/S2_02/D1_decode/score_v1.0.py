# S2-02 strict S/E/N count v1.0 on the first-pass decode (copy of S2-01 score_v1.0.py with this task's word lists). Flagged lone digits 'd!' and illegible '?' groups count as N units. Unit = one cipher group (2-digit, or 4-digit 9xxx); terminators, lone-digit stops and clear words are not units.
# Rules: N = group not in frozen key, or group inside a word judged to give no Italian sense; E = group that gives sense only if one digit is read differently;
# S = the rest. "strict-word" figure: every group of a word that holds any N or E group is counted not-S.
import sys,json
sys.path.insert(0,'.')
import importlib.util
spec=importlib.util.spec_from_file_location('d','decode_v1.0.py'); d=importlib.util.module_from_spec(spec); sys.argv=[sys.argv[0]]+sys.argv[1:]; spec.loader.exec_module(d)
key=d.key
NONSENSE={'R8119':['ame?n','caMENTE','riu','llombchi?rdia'],
 'R8125':['ince','uilila'],
 'R8127':['stescon?non','r','da?e','iononagliano','uffuco?'],
 'R8129':['c','alel','ascrediiti','stralalzo','nel?','de'],
 'R8135':[],
 'R8131':['adi?','a?chiacile','FARQUESTnon','dete','bifnonn']}          # whole word judged no sense as decoded (all groups N). Judged by eye on the first-pass decode.
EMEND={'R8125':{'unga':1,'freca':1,'f?arbottaua':1,'discorrorla':1,'facedosi':1},
 'R8127':{'fombardia':1,'indubitaba?le':1,'mutazioneQUEST?a':1,'maestg?':1,'lene':1},
 'R8129':{'rlcauorono':1,'nuiuo':1,'qualunie':1,'oatario':1,'trafitt':1,'alce':1,'uergog?nosomente':1,'indirizzir':1,'fREtrascurando?':1,'cabila':1,'giacs?':1},
 'R8135':{'rifuiliati':1,'delitt?ti':1,'suggerbrlo':1},
 'R8131':{'siaa?':1}}   # word -> number of groups needing a different digit (E); applies to every occurrence
SUFFIX_ON_UNKNOWN=True                                                   # letter endings glued to an unknown 9xxx stem count N
tS=tE=tN=tU=tSW=0
for h,u in d.parse(sys.argv[2]):
    rec=h[1:].split()[0]; S=E=N=SW=0
    for x in d.words(u):
        if x[0]!='w': continue
        w=x[1]; s=d.dec(w); n=len(w)
        unk=[c for c in w if c[1] not in key]
        if s in NONSENSE.get(rec,[]): N+=n; continue
        e=EMEND.get(rec,{}).get(s,0)
        nn=len(unk)
        if SUFFIX_ON_UNKNOWN and unk and all(len(c[1])==4 or c[1] not in key for c in w if c[1] not in key):
            # endings attached directly after an unknown 4-digit stem
            for i,c in enumerate(w):
                if c[1] in key and len(c[1])==2 and i>0 and w[i-1][1] not in key and len(w[i-1][1])==4 and i==len(w)-1: nn+=1
        N+=nn; E+=e; S+=n-nn-e
        if nn==0 and e==0: SW+=n
    U=S+E+N
    print('%s: units=%d  S=%d  E=%d  N=%d  check S+E+N=%d  per-unit S%%=%d/%d=%.1f%%  strict-word S%%=%d/%d=%.1f%%'%(rec,U,S,E,N,S+E+N,S,U,100*S/U,SW,U,100*SW/U))
    tS+=S;tE+=E;tN+=N;tU+=U;tSW+=SW
print('ALL (not a headline; per-letter figures bind): units=%d S=%d E=%d N=%d per-unit %.1f%% strict-word %.1f%%'%(tU,tS,tE,tN,100*tS/tU,100*tSW/tU))
