"""Checks that reading_134r.txt spells exactly what George Lasry's key (../rest/key.tsv) gives on
transcription_134r_v2.txt, and counts the words. Prints; writes nothing."""
import os,re,sys,unicodedata
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../rest')
import decode as d
K=d.key(H+'/../rest/key.tsv')
def norm(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if not unicodedata.combining(c)).replace('v','u').replace('j','i')
    return re.sub('[^a-z0-9]','',s)
if __name__=='__main__':
    T={n:t for n,t in d.lines(H+'/transcription_134r_v2.txt')}
    bad=0;text='';skipped=[]
    for l in open(H+'/reading_134r.txt',encoding='utf-8'):
        m=re.match(r'(L\d+): (.*)',l)
        if not m: continue
        n,r=m.groups();cip=''
        for t in T[n]:
            b=t.rstrip('?')
            if t[0]=='<': continue
            if re.match(r'n\d',b): cip+=b[1:]
            elif b.startswith('*bold-B'): pass          # sentence mark, no letter
            elif n=='L14' and t=='C1?': skipped.append(n+' last sign, torn') # not counted as read
            else: cip+='' if K[b]=='NULL' else K[b]
        r2=re.sub(r'<[^>]*>','',r)
        got=norm(re.sub(r'\[[^\]]*\]','',r2))
        if got!=cip: bad+=1;print('DIFFERS',n,'\n  cipher ',cip,'\n  reading',got)
        r2=r2.strip();text+=r2[:-1] if r2.endswith('-') else r2+' '
    w=text.split();codes=[x for x in w if x.startswith('{')]
    prob=[x for x in w if '?' in x]
    print('lines that differ from the decoded letters:',bad,'; signs left out:',skipped)
    print(f'cipher words {len(w)}: sure {len(w)-len(codes)-len(prob)}, probable {len(prob)} {prob}, unread 0, code numbers {len(codes)}')
