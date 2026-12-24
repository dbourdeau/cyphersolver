# S2_SENSE_B strict S/E/N count v1.0 on the decode of the BLIND transcription (rule of S2_01 RESULT_v1.0.md section 6):
# Unit = one cipher group (2-digit or 9xxx); terminators, stops, clear words not units.
# S = group in key and inside a word that reads as Italian in context; E = reads only if ONE digit is taken differently;
# N = group not in key, or inside a word that gives no sense, or a letter ending stuck on an unread stem.
# Judgements below were made by reading decode_blind_v1.0.txt only (first-pass ledger of S2_01 not opened).
# python3 -I sense_v1.0.py KEY NOTATION_FILE  -> per-unit labels + per-letter counts
import sys,json,re,importlib.util
spec=importlib.util.spec_from_file_location('d','decode_v1.0.py'); d=importlib.util.module_from_spec(spec)
argv=sys.argv; spec.loader.exec_module(d)
d.key=json.load(open(argv[1],encoding='utf-8'))['values']; key=d.key
# word (as decoded) -> rule for its units
NONSENSE={'R8137':{'tosques','gior<11>?d<61><7>'},
          'R8102':None}   # None: judged word by word below for the fragment only
EMEND={'R8140':{'chi?i':{0:'37->47 gives dei'}},           # unit index in word -> E
       'R8137':{'guar<41>?r?si':{4:'41->44 gives guardarsi'}}}
def label_word(rec,w):
    s=d.dec(w); n=len(w); lab=['S']*n; why=['']*n
    if rec in NONSENSE and NONSENSE[rec] and s in NONSENSE[rec]:
        return s,['N']*n,['word gives no sense']*n
    em=EMEND.get(rec,{}).get(s,{})
    for i,c in enumerate(w):
        if i in em: lab[i]='E'; why[i]=em[i]; continue
        if c[1] not in key: lab[i]='N'; why[i]='not in key'
    # endings stuck on an unread 9xxx stem: key groups directly after an unknown 4-digit stem, up to the next key word start
    for i in ENDINGS.get(rec,{}).get(s,[]):
        i=i if i>=0 else n+i
        lab[i]='N'; why[i]='ending on unread stem'
    return s,lab,why
# explicit list of endings judged stuck on an unread stem (by reading): word -> unit indexes
ENDINGS={'R8140':{'<9313>a':[1],'<9075>o':[1]},
         'R8130':{'codesti<9485>i':[-1],'<9434>non':[1],'<9181>in<9307>':[1],'per<9434>e':[-1]}}
def run(path,only=None,ranges=None):
    res={}
    for h,u in d.parse(path):
        rec=h[1:].split()[0]
        if only and rec not in only: continue
        units=[]
        for x in d.words(u):
            if x[0]!='w': continue
            s,lab,why=label_word(rec,x[1])
            for c,l,y in zip(x[1],lab,why): units.append((c[1],l,s,y))
        res[rec]=units
    return res
if __name__=='__main__':
    res=run(argv[2])
    for rec,units in res.items():
        S=sum(1 for u in units if u[1]=='S');E=sum(1 for u in units if u[1]=='E');N=sum(1 for u in units if u[1]=='N');U=len(units)
        print('%s: units=%d S=%d E=%d N=%d check S+E+N=%d+%d+%d=%d  per-unit S%%=%d/%d=%.1f%%'%(rec,U,S,E,N,S,E,N,S+E+N,S,U,100*S/U))
        for u in units:
            if u[1]!='S': print('    %s %s  in "%s"  (%s)'%(u[1],u[0],u[2],u[3]))
