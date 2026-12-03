import re, unicodedata, glob, os
SK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z]','',s)
def tok(t):
    t=t.strip('[]').rstrip('~')
    if t.startswith('x:'): return None
    if t in ('L','λ'): return 'L'
    if t in ('W','w'): return 'W'
    if t=='#' : return '#'
    if '?' in t: return 'X'
    return t
def read_numbers(d):
    out={}
    for f in sorted(glob.glob(f'{SK}/{d}/v*.txt')):
        for line in open(f):
            if line.startswith('#') or '\t' not in line: continue
            lid,toks=line.rstrip('\n').split('\t',1)
            out[lid]=[x for x in (tok(t) for t in toks.split()) if x]
    return out
def read_gloss(d):
    out={}
    for f in sorted(glob.glob(f'{SK}/{d}/v*.txt')):
        for line in open(f):
            if line.startswith('#') or '\t' not in line: continue
            lid,rest=line.rstrip('\n').split('\t',1)
            segs=[]
            for s in rest.split(' | '):
                s=s.strip()
                if s.startswith('«'): segs.append(('CLEAR',s)); continue
                if '=' not in s: continue
                c,g=s.split('=',1)
                codes=[x for x in (tok(t) for t in c.split()) if x and x!='#']
                g=g.strip()
                gl = None if g in ('?','') else re.sub(r'[?…\[\]]','',g)
                segs.append((codes,gl))
            out[lid]=segs
    return out
def page(lid): return lid.split('.')[0]
