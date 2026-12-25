# S2-04: S2-03b score_v1.1.py with two list edits for the R8111 v1.1 re-read: 'sutra' leaves NONSENSE; 'sup?ra' and 'moneti' join EMEND (one E unit each). Nothing else changed.
# S2-03b score_v1.1.py: the S2-03b strict count applied to the HELD-OUT v1.1 decode (key v1.1 proposal + lone-digit rule). Not a figure of record.
# S2-03b strict S/E/N count v1.0 (copy of S2-02 score_v1.0.py with this task's word lists)
# S2-02 header follows: on the first-pass decode (copy of S2-01 score_v1.0.py with this task's word lists). Flagged lone digits 'd!' and illegible '?' groups count as N units. Unit = one cipher group (2-digit, or 4-digit 9xxx); terminators, lone-digit stops and clear words are not units.
# Rules: N = group not in frozen key, or group inside a word judged to give no Italian sense; E = group that gives sense only if one digit is read differently;
# S = the rest. "strict-word" figure: every group of a word that holds any N or E group is counted not-S.
import sys,json
sys.path.insert(0,'.')
import importlib.util
spec=importlib.util.spec_from_file_location('d','decode_v1.1.py'); d=importlib.util.module_from_spec(spec); sys.argv=[sys.argv[0]]+sys.argv[1:]; spec.loader.exec_module(d)
key=d.key
def short(s): return s.replace('e/ed (the word "and")','ET').replace('VS (Vostra Signoria)','VS').replace('da (before l: dall)','DA').replace('a capital; VIENNA?','VIENNA')
NONSENSE={'R8111':['alauida','chi?lsiazione','chittenzione','decondsi?','difiminonopba','info','saide','soheerri','sassonchi?i'],
 'R8110':['aialordel','impossessaidel','pairneai','spoioe','congiega','puoCOMEunicaida'],
 'R8109':['ami?nonsilaoneto'],
 'R8108':['QUESTche','aialii','cheANCHEnelnonDAechi','cnilb','saidea','cogli?ncb?ato'],
 'R8105':['dnza','giste','sediznsa','uideta'],
 'R8104':['alde?i','ialnelnonmib','imoarab?daei','inminoodstlachi','partui','quartglina','ritod?oa','dETh','imbuss?oeti','gaiampoli'],
 'R8103':['adMINISTRche','diQUESTche','faccn','gliosti','sein?alzioso','stilasila','pennon'],
 'R8102':['alauzuubmisii?','deueFARouono','noomaco'],
 'R8101':['corsiui','creoe','lafbETt','pacaliei','petconr','realibritelli','stas','unellachi','DAa'],
 'R8099':['abilst','ama?lr','concorei','diaper?e','dourtstpsto','flada?ma?r','sasseoia','prussinel','risaarda','edico'],
 'R8098':['apgliuunto','prussinel'],
 'R8096':['scionon?pba','seunolda','posssequ','perORAng?','sassonseoa'],
 'R8095':['VIENNAstnel','alnoo','chichiirp','panati','poa','rztatuudii','uoln?ublarr','anguc?sir?','partecapaziola'],
 'R8094':['fnonio','mETtesstor','precimihlachiie','s?orprecheo','totz','tranqunbllachi','asstmisturarsi']}   # v1.1 decode: every fully-in-key word not in the corpus vocabulary was judged by eye; these gave no sense as decoded (all groups N).
EMEND={'R8111':{'signra':1,'conseguent?r?a':1,'consoll?':1,'ggni':1,'sup?ra':1,'moneti':1},
 'R8110':{'pabsti':1,'grazai':1,'uerissia':1},
 'R8109':{'assa':1,'burlah?':1,'f?ac?cai':1,'gliFRANCESburlpo':1,'lomiardia':1,'a?uori':1},
 'R8108':{'simi?lli':1},
 'R8105':{'nonmpre':1,'commanddenti':1,'zorte':1,'zua':1,'ampadroniscono':1,'admETto':1},
 'R8104':{'conseruazmne':1,'sicilii':1,'franci?MENTE':1,'ggnuno':1,'sapeil?ano':1,'cheTANTr?':1},
 'R8103':{'accorinere':1,'racerche':1,'sparsoa?':1},
 'R8102':{'pruz?sii?':1,'DAcordato':1},
 'R8101':{'conGRANaplausne':1},
 'R8099':{'pareuaf':1,'pirte':1,'posssaESSERE':1,'rissiuarda':1,'tranquulita':1,'uomina':1,'abbaiFATTse':1},
 'R8098':{'difalicile':1,'notizae':1},
 'R8096':{'fianb?':1,'adossse':1,'amba?guita':1,'darrsene':1,'lusi?na':1,'mETtterre':1,'stuupisco':1,'troutoarlo':1},
 'R8095':{'tantumm':1,'anun?a':1,'concorrto?':1,'cooraggio':1,'dounti':1,'inTANTVStengma':1,'trouei?':1,'aluuigi':1},
 'R8094':{'aatti':1,'distrattto':1,'qurgli':1,'popp?ar':1,'riducesst?':1,'uoorra':1,'uu?ento':1}}
SUFFIX_ON_UNKNOWN=True                                                   # letter endings glued to an unknown 9xxx stem count N
tS=tE=tN=tU=tSW=0
for h,u in d.parse(sys.argv[2]):
    rec=h[1:].split()[0]; S=E=N=SW=0
    for x in d.words(u):
        if x[0]!='w': continue
        w=x[1]; s=short(d.dec(w)); n=len(w)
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
