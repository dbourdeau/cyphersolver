# S2-03b strict S/E/N count v1.0 (copy of S2-02 score_v1.0.py with this task's word lists)
# S2-02 header follows: on the first-pass decode (copy of S2-01 score_v1.0.py with this task's word lists). Flagged lone digits 'd!' and illegible '?' groups count as N units. Unit = one cipher group (2-digit, or 4-digit 9xxx); terminators, lone-digit stops and clear words are not units.
# Rules: N = group not in frozen key, or group inside a word judged to give no Italian sense; E = group that gives sense only if one digit is read differently;
# S = the rest. "strict-word" figure: every group of a word that holds any N or E group is counted not-S.
import sys,json
sys.path.insert(0,'.')
import importlib.util
spec=importlib.util.spec_from_file_location('d','decode_v1.0.py'); d=importlib.util.module_from_spec(spec); sys.argv=[sys.argv[0]]+sys.argv[1:]; spec.loader.exec_module(d)
key=d.key
NONSENSE={'R8111':['chi?lsiazione','decondsi?','info'],
 'R8110':[], 'R8109':[],
 'R8108':['QUESTche'],
 'R8105':['dnza','sediznsa'],
 'R8104':['quartglina'],
 'R8103':['adMINISTRche','diQUESTche','faccn','gliosti','sein?alzioso'],
 'R8102':[],
 'R8101':['corsiui','stas'],
 'R8099':['diaper?e','dourtstpsto','sasseoia'],
 'R8098':[], 'R8096':[],
 'R8095':['panati','poa','tantumm'],
 'R8094':[]}   # whole word judged no sense as decoded (all groups N). Method: every fully-in-key word not found in the corpus vocabulary (vocab_help.py) was judged by eye on the first-pass decode; words in the vocabulary were taken as S.
EMEND={'R8111':{'ggni':1},
 'R8109':{'a?uori':1},
 'R8108':{'simi?lli':1},
 'R8105':{'commanddenti':1,'zorte':1,'zua':1},
 'R8104':{'franci?MENTE':1,'sicilii':1},
 'R8103':{'chia?razione':1},
 'R8099':{'pirte':1,'posssaESSERE':1,'rissiuarda':1},
 'R8098':{'difalicile':1},
 'R8096':{'amba?guita':1,'lusi?na':1,'troutoarlo':1},
 'R8095':{'cooraggio':1,'dounti':1},
 'R8094':{'aatti':1,'distrattto':1,'qurgli':1}}   # word -> number of groups needing a different digit (E); applies to every occurrence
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
