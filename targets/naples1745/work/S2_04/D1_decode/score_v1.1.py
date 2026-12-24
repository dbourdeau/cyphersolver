# S2-04 score_v1.1.py: strict S/E/N count on the first-pass decode with key v1.1 (figure-of-record key for letters not yet transcribed) and its lone-digit rule.
# Unit = one cipher group (2-digit, or 4-digit 9xxx). Terminators, stop marks, lone-digit marks and clear words are not units. An illegible group is one N unit.
# N = group not in the key, or EVERY group of a word judged by eye to give no sense as decoded, or a letter ending stuck on an unread 4-digit stem.
# E = one unit per word that reads only if one group is taken differently. S = the rest. Whole-word S: every group of a word holding any N or E group counts not-S.
# The word lists below were judged by one reader on the first-pass decode. python3 -I score_v1.1.py KEY TRANSCRIPTION
import sys,importlib.util
spec=importlib.util.spec_from_file_location('d','decode_v1.1.py'); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
key=d.key
def short(s): return s.replace('e/ed (the word "and")','ET').replace('VS (Vostra Signoria)','VS').replace('da (before l: dall)','DA').replace('a capital; VIENNA?','VIENNA')
NONSENSE={
 'R8107':['<??>?g?<9314>i?','e<??>?si?la?<30>?<??>?del?nelz?<97>?','<64>?','<57>','id?gli','<11>?r','dil?','r?','r?glise','per<90><??>?z?<90>','TUTT?<??>?','aCOMEu','uuu','b','u','giordnon?'],
 'R8092':['cap','QUANTO?aET?ququriu<??>?','qu?<30>?','cuaCIFRAe','b?ma?dildemi<30>','demi?<??>?<??>?','nelara','reo?u<??>?','au<00><64>uinadee','diratpa?','pubchi?mi?aco','poritilsi?','che<85>noneulo<56>bsi','<30>bde','moudaqu'],
 'R8091':['f<9131><11>?','ue','rsi','ane','lacon','une?rrebchi?e','aONDE<79>bp<39>qu','rrcii','p','r','rir<00>','problemmatflbfnonnneg','temere<00>bde?ugliu','<??>?ETl?t','pr','quunendohET','<69>alrio','<??>?ne<64>i?de<79>h','qu?enta','trauconsima<10>','lo<9454>?p?but','sto','tocarechi<00>?<00>?','al<85>sineina','nlene','diminhlaalqu?'],
 'R8090':[]}
EMEND={
 'R8107':{'sopma?a':1,'somi?e':1,'diFATT?':1,'per?agione<9010>':1},
 'R8092':{'perhc<10>pire':1,'grazit?':1,'nonio':1},
 'R8091':{'asquauiua':1,'dama?e':1,'e?a':1,'lorg?<9440>i?':1,'a?u?darsi':1,'dourebbe<??>?aiie':1},
 'R8090':{}}
tS=tE=tN=tU=tSW=0
for h,u in d.parse(sys.argv[2]):
    rec=h[1:].split()[0]; S=E=N=SW=0; seen=set()
    for x in d.words(u):
        if x[0]!='w': continue
        w=x[1]; s=short(d.dec(w)); n=len(w); seen.add(s)
        if s in NONSENSE[rec]: N+=n; continue
        e=EMEND[rec].get(s,0)
        nn=sum(1 for c in w if c[1] not in key)
        if n>1 and w[-1][1] in key and len(w[-1][1])==2 and w[-2][1] not in key and len(w[-2][1])==4: nn+=1   # ending stuck on an unread 4-digit stem
        N+=nn; E+=e; S+=n-nn-e
        if nn==0 and e==0: SW+=n
    miss=[z for z in NONSENSE[rec]+list(EMEND[rec]) if z not in seen]
    assert not miss,(rec,miss)
    U=S+E+N
    print('%s: units=%d  S=%d  E=%d  N=%d  check %d + %d + %d = %d  per-unit S=%d/%d=%.1f%%  whole-word S=%d/%d=%.1f%%'%(rec,U,S,E,N,S,E,N,S+E+N,S,U,100*S/U,SW,U,100*SW/U))
    tS+=S;tE+=E;tN+=N;tU+=U;tSW+=SW
print('ALL (not a headline; per-letter figures bind): units=%d S=%d E=%d N=%d per-unit %.1f%% whole-word %.1f%%'%(tU,tS,tE,tN,100*tS/tU,100*tSW/tU))
