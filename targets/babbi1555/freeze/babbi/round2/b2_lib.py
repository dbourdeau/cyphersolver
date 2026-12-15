"""Babbi round 2: extend the round-1 table with the 444 cc. 127/126 pair. Claude Opus 5.5, 28 Nov 2026. No language model."""
import sys,os,re,json,collections,random
H=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(H); ROOT=os.path.dirname(BR)
sys.path.insert(0,os.path.join(ROOT,'scripts')); sys.path.insert(0,os.path.join(ROOT,'nucci','scripts'))
import babbi_lib as B, nucci_em as M
WORDS={'che':'che','di':'di','questo':'questo','per':'per','non':'non'}
def units(path):
    t=''.join(l for l in open(path) if not l.startswith('#'))
    t=re.sub(r'\[del:[^\]]*\]','',t); t=re.sub(r'\[\?\]','',t).replace('[','').replace(']','')
    t=t.lower().replace('j','i').replace('v','u')
    out=[]
    for w in re.findall('[a-z]+',t):
        if w in WORDS: out.append(w)
        else: out.extend(w)
    return out
def page_keys(page,table):
    ks=[]
    for l in B.page_lines(os.path.join(ROOT,'transcripts',page+'.txt')):
        txt,keys=B.decode_items(B.parse_line(l),table); ks+=keys
    return ks
