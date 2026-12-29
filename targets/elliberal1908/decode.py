"""Apply key.tsv to the transcriptions; compare with slips.tsv. python decode.py [--check]. Standard library only.
Adapted from comprobar_lecturas.py by Carlos Ortega (github.com/coforfe/anuncios-en-clave, MIT).

Marks in the transcriptions: << >> printed in clear; { } a number or word not in cipher inside a cipher passage;
~ after a word: hard to see or doubtful on the page; - at a line end: divided word; / between parts of one line: a new instalment.
Reversed words: ch counts as one letter where the writer kept it whole (echón = noche)."""
import csv,pathlib,re,sys
H=pathlib.Path(__file__).resolve().parent
rd=lambda f:list(csv.DictReader(open(H/f,encoding='utf8'),delimiter='\t'))
K={r['sign']:r['letter'] for r in rd('key.tsv') if len(r['sign'])==1}
RULE={r['sign']:r['letter'] for r in rd('key.tsv') if len(r['sign'])>1}
REV=RULE['words without figures']=='backwards'; ORDER=RULE['word order']=='last to first'
S={}
for r in rd('slips.tsv'): S.setdefault(r['notice'],[]).append([r['printed'],r['read'],r['kind']])
def one(p):
    if any(c in K for c in p): return ''.join(K.get(c,c) for c in p)
    return ''.join(reversed(re.findall('ch|.',p))) if REV else p
def decode(date):
    t=(H/f'transcription_{date}.txt').read_text(encoding='utf8')
    t=re.sub(r'(?m)^#.*\n','',t); seen={}; t=re.sub(r'~?-\n','',t.strip()); t=re.sub(r'\s+',' ',t)
    left=[list(x) for x in S.get(date,[])]; out=[]; n=h=0
    for part in re.split(r'(<<.*?>>)',t):
        if not part.strip(): continue
        if part.startswith('<<'): out.append('{'+part[2:-2].strip()+'}'); continue
        seq=[]
        for f in re.findall(r'\{[^}]*\}|\S+',part):
            if f.startswith('{'): seq.append(f); continue
            q=f.replace('~','').strip('.,;:¡!¿?()—"') if '...' not in f else '...'
            if not q: continue
            if not REV and not any(c.isdigit() for c in q): seq.append('{'+q+'}'); continue
            q=q.lower(); n+=1; seen[q]=seen.get(q,0)+1
            hit=next((x for x in left if x[0] in (q,f'{q}#{seen[q]}')),None)
            if hit:
                left.remove(hit); h+=1
                seq.append('['+(one(q) if q!='...' else '...')+(' = '+hit[1] if hit[1] else '')+']')
            else: seq.append(one(q))
        out+= seq[::-1] if ORDER else seq
    assert not left,(date,left)
    return re.sub(r'\} \{',' ',' '.join(out)),n,h
if __name__=='__main__':
    N=HO=0
    for p in sorted(H.glob('transcription_*.txt')):
        d=p.stem.split('_')[1]; s,n,h=decode(d); N+=n; HO+=h
        body='# Output of key.tsv. { } in clear. [ ] a hole: what the key gives, then the word understood, if any.\n\n'+s+'\n'
        q=H/f'decryption_{d}.txt'
        if '--check' in sys.argv: assert q.read_text(encoding='utf8')==body,d
        else: open(q,'w',encoding='utf8',newline='\n').write(body)
        print(f'{d}: {n} cipher words, {h} holes, {1-h/n:.4f}')
    print(f'all: {N} cipher words, {N-HO} read, {(N-HO)/N:.4f}')
