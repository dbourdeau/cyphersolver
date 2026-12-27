"""Checks that reading_126r-127r.txt spells exactly what George Lasry's key (../rest/key.tsv) gives on
transcription_<page>_v2.txt, and counts the cipher words. Prints; writes nothing.
Marks as in check_letters.py (word? probable; reading~letters probable; ??letters unread; [..] supplied; {nn} code;
<..> clear text; '-' at a line end joins). In addition a word is counted probable when one of its letters comes from a sign
marked '?' in the v2 file (a difference between the two copies not settled on the image).
usage: python check_letters_126r-127r.py reading_126r-127r.txt [reading_127v.txt ...]
(25 Dec 2026, second session: takes several reading files and every page of the letter that has a v2 file; the counts are
for all files given together.)"""
import os,re,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../rest')
import decode as d
from check_letters import norm,K
def cipher(toks):
    c='';f=[]
    for t in toks:
        b=t.rstrip('?')
        if t[0]=='<' or b.startswith('*') or not (b in K or re.match(r'n\d',b)): continue   # clear text, brackets, struck, marks, unknown
        v=b[1:] if re.match(r'n\d',b) else ('' if K[b]=='NULL' else K[b])
        c+=v;f+=[t.endswith('?')]*len(v)
    return c,f
if __name__=='__main__':
    T={}
    for p in('126r','126v','127r','127v','128r','128v','129r','129v','130r'):
        if os.path.exists(H+f'/transcription_{p}_v2.txt'):
            for n,t in d.lines(H+f'/transcription_{p}_v2.txt'): T[(p,n)]=t
    bad=0;words=[]
    for l in (l for f in sys.argv[1:] for l in open(H+'/'+f,encoding='utf-8')):
        m=re.match(r'(\d+[rv]) (L\d+): (.*)',l)
        if not m: continue
        p,n,r=m.groups();r=re.sub(r'<[^>]*>','',r).strip();cip,fl=cipher(T[(p,n)]);pos=0;got=''
        for w in r.split():
            let=norm(re.sub(r'\[[^\]]*\]','',w.split('~',1)[1] if '~' in w else w));got+=let
            q=any(fl[pos:pos+len(let)]);pos+=len(let)
            if words and words[-1][2]: words[-1]=(words[-1][0]+w,words[-1][1] or q,w.endswith('-'))
            else: words.append((w,q,w.endswith('-')))
        if got!=cip: bad+=1;print('DIFFERS',p,n,'\n  cipher ',cip,'\n  reading',got)
    codes=[w for w,q,_ in words if w.startswith('{')];unread=[w for w,q,_ in words if w.startswith('??')]
    prob=[w for w,q,_ in words if w not in codes and w not in unread and ('?' in w or '~' in w or q)]
    print('lines that differ from the decoded letters:',bad)
    print(f'cipher words {len(words)}: sure {len(words)-len(codes)-len(prob)-len(unread)}, probable {len(prob)}, unread {len(unread)}, code numbers {len(codes)}')
    print('probable:',' '.join(prob));print('unread:',' '.join(unread))
