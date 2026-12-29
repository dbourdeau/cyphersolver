"""Apply the rule in key.json to the transcriptions and compare with the readings. python decode.py [--check]. Standard library only.
<< >> printed in clear. A word with [ ] in a reading differs from what the key gives and is a hole."""
import json,pathlib,re,sys
H=pathlib.Path(__file__).resolve().parent; K=json.loads((H/'key.json').read_text(encoding='utf8'))['cipher to plain']
def words(t): return re.findall(r"[A-Za-z\[\]]+",re.sub(r'<<.*?>>|\{.*?\}','',re.sub(r'(?m)^#.*$','',t)))
def key(w): return ''.join(K[c.lower()] for c in w)
N=T=0
for p in sorted(H.glob('transcription_*.txt')):
    d=p.stem.split('_')[1]; w=words(p.read_text(encoding='utf8')); r=words((H/f'reading_{d}.md').read_text(encoding='utf8'))
    out='# Output of key.json, not corrected.\n\n'+' '.join(map(key,w))+'\n'; q=H/f'decryption_{d}.txt'
    if '--check' in sys.argv: assert q.read_text(encoding='utf8')==out
    else: open(q,'w',encoding='utf8',newline='\n').write(out)
    assert len(w)==len(r),(d,len(w),len(r))
    bad=[(a,key(a),b) for a,b in zip(w,r) if '[' in b]
    assert all('[' in b or key(a)==b.lower() for a,b in zip(w,r)),[(a,key(a),b) for a,b in zip(w,r) if '[' not in b and key(a)!=b.lower()]
    N+=len(w); T+=len(bad); print(f'{d}: {len(w)} cipher words, {len(bad)} holes, {1-len(bad)/len(w):.4f}',bad)
print(f'all: {N} cipher words, {N-T} as the key gives them, {(N-T)/N:.4f}')
