# MIT licence. Run from the target folder: python scripts/dec1121.py transcription/R1121_alignment_v1.0.txt scripts
# Apply the frozen key to the R1121 alignment's cipher lines (training text of the key). MIT.
import re,sys
sys.path.insert(0,sys.argv[2]); from decode import KEY
out=[]
for ln in open(sys.argv[1],encoding='utf-8'):
    m=re.match(r'^(\d+)\s*\|\s*(.*)$',ln.rstrip('\n'))
    if not m: continue
    no,body=m.groups()
    # keep [..] groups and clear runs as they are
    parts=re.split(r'(\[[^\]]*\]|clear:[^|]*?(?=\|\||$)|\|\||"[^"]*")',body)
    s=''
    for p in parts:
        if not p: continue
        if p.startswith('[') or p.startswith('"'): s+=' '+p+' '
        elif p.startswith('clear:'): s+=' {'+p.strip()+'} '
        elif p=='||': s+=' / '
        else:
            for w in p.split('  '):
                toks=w.split()
                s+=' '+''.join(KEY.get(t, '' if t in('.',':') else '['+t+']') for t in toks)
    out.append(no+': '+' '.join(s.split()))
print('\n'.join(out))
