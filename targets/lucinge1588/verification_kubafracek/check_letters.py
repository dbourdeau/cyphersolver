"""Checks that a reading file spells exactly what George Lasry's key (../rest/key.tsv) gives on the v2 transcriptions it names,
and counts the cipher words. Prints; writes nothing.
usage: python check_letters.py reading_139r-139v.txt
Reading lines are 'page Lnn: words'. Marks: word? probable; reading~letters (letters are what the cipher gives) probable;
??letters unread; [..] supplied letters, not in the cipher; {nn} code number; <..> clear text; '-' at a line end joins."""
import os,re,sys,unicodedata
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../rest')
import decode as d
K=d.key(H+'/../rest/key.tsv')
def norm(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if not unicodedata.combining(c)).replace('v','u').replace('j','i')
    return re.sub('[^a-z0-9]','',s)
def cipher(toks):
    c=''
    for t in toks:
        b=t.rstrip('?')
        if t[0]=='<' or b in('(',')','[x]') or b.startswith('*'): continue   # clear text, brackets, struck, marks
        c+=b[1:] if re.match(r'n\d',b) else ('' if K[b]=='NULL' else K[b])
    return c
if __name__=='__main__':
    T={}
    for p in('139r','139v'):
        for n,t in d.lines(H+f'/transcription_{p}_v2.txt'): T[(p,n)]=t
    bad=0;text=''
    for l in open(H+'/'+sys.argv[1],encoding='utf-8'):
        m=re.match(r'(\d+[rv]) (L\d+): (.*)',l)
        if not m: continue
        p,n,r=m.groups();r=re.sub(r'<[^>]*>','',r).strip()
        letters=' '.join(w.split('~',1)[1] if '~' in w else w for w in r.split())
        got=norm(re.sub(r'\[[^\]]*\]','',letters));cip=cipher(T[(p,n)])
        if got!=cip: bad+=1;print('DIFFERS',p,n,'\n  cipher ',cip,'\n  reading',got)
        text+=r[:-1] if r.endswith('-') else r+' '
    w=text.split();codes=[x for x in w if x.startswith('{')];unread=[x for x in w if x.startswith('??')]
    prob=[x for x in w if x not in codes and x not in unread and ('?' in x or '~' in x)]
    print('lines that differ from the decoded letters:',bad)
    print(f'cipher words {len(w)}: sure {len(w)-len(codes)-len(prob)-len(unread)}, probable {len(prob)}, unread {len(unread)}, code numbers {len(codes)}')
    print('probable:',' '.join(prob));print('unread:',' '.join(unread))
