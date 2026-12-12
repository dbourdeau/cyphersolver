"""Parse a transcription file (plate v2 format) into {line_id: [word_tokens,...]}. Clear words <...> are kept as ('CLEAR', text)."""
import re
def parse(path, merge=None):
    out={}
    for raw in open(path, encoding='utf-8'):
        raw=raw.rstrip('\n')
        if not raw or raw.startswith('#'): continue
        m=re.match(r'^(P\d\w? ?\w+):\s*(.*)$', raw)
        if not m: continue
        lid=m.group(1).replace(' ','')
        body=re.sub(r'<[^>]*>', ' ', m.group(2))
        words=[]
        for w in body.split():
            w=w.strip('^=-_,')
            if not w or w in ('_','-','='): continue
            toks=[t for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|[^.]', w) if t not in ('.','^','=','-','_',',')]
            toks=[t for t in toks if t.strip()]
            if merge: toks=[merge.get(t,t) for t in toks]
            if toks: words.append(toks)
        out[lid]=words
    return out
