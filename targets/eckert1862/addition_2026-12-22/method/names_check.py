"""names_check.py: flags a proof telegram whose names contradict No. 10's own names, a sign that it is written in another code book.
For every telegram found in print, each word that the No. 10 table gives as a person (or an office held by one person) is compared with the print at its place;
at the start and the end of a telegram the heading and signature of the print are taken together (about 30 words on each side).
 AGREES   the print has that person there
 OTHER    the print has another person of the table there, and not this one
 NO NAME  the word after "for" at the start of the telegram means no person, rank or place in No. 10, although the print names a person there
A telegram is flagged when it has one OTHER or NO NAME that a reader has not settled in SETTLED (telegram -> what was seen).
Run with argument control: the same check on ledger telegrams of Cipher No. 9 that are in print, which it ought to flag."""
import sys,re,difflib,collections
sys.path[:0]=['output/cipher_no10_2026-12-22','output/cipher_no10_2026-12-22/round2']
import recount as RC  # the table and the telegrams' text
from recount import *
PERSON=re.compile(r'^General \(?[A-Z]|^The President|^Secretary of')
RANK=re.compile(r'^General$|Major|Brigadier|Colonel|Captain|Lieutenant|Quartermaster|^General ?\(')
PEOPLE={b for b in MEAN if PERSON.match(MEAN[b])}
def ends(w,win):
    b=[x for x in difflib.SequenceMatcher(None,w,win,autojunk=False).get_matching_blocks() if x.size>=2]
    if not b: return '',''
    return ' '.join(win[max(0,b[0].b-34):b[0].b+4]),' '.join(win[max(0,b[-1].b+b[-1].size-2):b[-1].b+b[-1].size+32])
def check(i,PL):
    w=align.norm(TT[i]['text']); ok=[];other=[];noname=[]
    F=w.index('for') if 'for' in w[:14] else None
    for p,x in enumerate(w):
        b=base(x)
        if b not in MEAN: continue
        states=[]
        for pl in PL:
            s=segs(w,pl[3])[p]
            if s is None or s[0]=='same': continue
            h,t=ends(w,pl[3]); txt=(h+' '+t) if s[0] in('head','tail') else s[1]
            if b in PEOPLE:
                if RX[b].search(txt): states.append('ok')
                else:
                    o=sorted({MEAN[q] for q in PEOPLE if RX[q].search(s[1] if s[0]=='mid' else (h if s[0]=='head' else t))})
                    if o: states.append((x,MEAN[b],s[0],o))
            elif F is not None and p==F+1 and not RANK.search(MEAN[b]) and s[0] in('head','mid'):
                h=h if s[0]=='head' else s[1]; o=sorted({MEAN[q] for q in PEOPLE if RX[q].search(h)})
                if o or re.search(r'general|colonel|major|governor|hon',h): states.append(('NONAME',x,MEAN[b],o))
        if 'ok' in states: ok.append(x)
        elif states: (noname if states[0][0]=='NONAME' else other).append(states[0])
    return ok,other,noname
if __name__=='__main__':
    import table2 as T
    ctl='control' in sys.argv
    if ctl:
        C=[i for i,t in TT.items() if i[:2]!='19' and book(t['text'])=='9' and i not in IDS]
        BB=best({('r',i):align.norm(TT[i]['text']) for i in C},.35); S={i:BB[('r',i)][:2] for i in C if BB.get(('r',i))}
    else: S={i:(T.P[i]+([T.P1[i]] if i in T.P1 else [])) for i in T.found}
    n=f=0
    for i,PL in S.items():
        ok,o,nn=check(i,PL); n+=1
        if o or nn:
            f+=1; print(('settled ' if i in getattr(T,'SETTLED',{}) else 'FLAG ')+i,TT[i]['pages'][0],'agrees',ok,'| OTHER',o,'| NO NAME',nn) if not ctl or f<=6 else None
    print(n,'telegrams;',f,'flagged')
