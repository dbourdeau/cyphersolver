"""python decode.py  -  applies key.tsv to transcription.txt and writes decryption.txt; prints the word count of reading.md."""
import os,re
H=os.path.dirname(os.path.abspath(__file__)); P=lambda f:open(os.path.join(H,f),encoding='utf8').read()
KEY={l.split('\t')[0]:l.split('\t')[1] for l in P('key.tsv').splitlines() if l and l[0]!='#'}
def lines(f='transcription.txt'):
    return {l.split(':',1)[0]:l.split(':',1)[1].split() for l in P(f).splitlines() if l and l[0]!='#'}
def decode(toks): return ' '.join(t if t in '#∴' else KEY[t.rstrip('?')]+('?' if t.endswith('?') else '') for t in toks)
def words():
    t=re.search(r'<!-- text -->(.*?)<!-- /text -->',P('reading.md'),re.S).group(1)
    t=re.sub(r'\[[^\]]*\]',lambda m:m.group(0).replace('\n','').replace(' ','_'),re.sub(r'\n+',' ',t)).replace('\u200c|','\u200c').replace('|','')
    out=[]
    for w in t.split():
        if w=='∴': continue
        # a bracket that spans words: each lost word counts
        n=w.count('_') if '[' in w else 0
        out+= [(w,'[' in w)]+[('(part of the same bracket)',True)]*n
    return out
if __name__=='__main__':
    L=lines(); open(os.path.join(H,'decryption.txt'),'w',encoding='utf8',newline='\n').write('# Output of decode.py: the value of every sign in key.tsv, unspaced and uncorrected. # = trace, ? = doubtful sign, ∴ = three dots.\n'+''.join(f'{k}: {decode(v)}\n' for k,v in L.items()))
    s=[t for v in L.values() for t in v if t not in '#∴']; w=words()
    print('signs',len(s),'distinct',len({t.rstrip("?") for t in s}),'doubtful',sum(t.endswith('?') for t in s),'traces',sum(t=='#' for v in L.values() for t in v))
    D=['سمان','پادشاه','فرمان','محرز','آثار','بندگان','که','بر'] # complete words that hold a sign marked ? (B, 1, 2, 5, 15, 16, 17, 18)
    print('complete words with a doubtful sign',len(D),'- sure words',len(w)-sum(b for _,b in w)-len(D))
    print('words',len(w),'with a lost or changed letter',sum(b for _,b in w)); print(' '.join(a for a,b in w if b))
