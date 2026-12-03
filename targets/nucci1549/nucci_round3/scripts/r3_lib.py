"""Round-3 helpers for the Nucci cipher: read round-3 transcriptions and slips with the round-2 rules. Claude Opus 5.5, 28 Nov 2026."""
import os,sys,re
R3=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R2=os.path.join(R3,'..','nucci')
sys.path.insert(0,os.path.join(R2,'scripts')); import nucci_lib as N
def path(name):
    for d in (os.path.join(R3,'transcripts'),R3,os.path.join(R2,'transcripts'),R2):
        p=os.path.join(d,name if '.' in name else name+'.txt')
        if os.path.exists(p): return p
    raise FileNotFoundError(name)
def _withroot(fn,name):
    p=path(name); old=N.ROOT; N.ROOT=os.path.dirname(p) if 'transcripts' not in p else os.path.dirname(os.path.dirname(p))
    try: return fn(os.path.basename(p)[:-4] if fn is N.tokens else os.path.basename(p))
    finally: N.ROOT=old
def tokens(page): return _withroot(N.tokens,page)
def slip_units(name): return _withroot(N.slip_units,name)
def slip_lines(name):
    return [l.rstrip('\n') for l in open(path(name)) if not l.startswith('#')]
