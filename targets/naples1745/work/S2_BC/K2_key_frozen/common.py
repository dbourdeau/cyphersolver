# shared helpers for S2-BC (structure only): read raw files, tokenise with terminator 5.
import re,os,glob
RAW=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','T1_transcription','raw')
TRAIN=['R8106','R8100','R8112','R8093','R8097']   # R8093 page 2 (gutter-damaged) is left out of training
HELD=['R8121','R8141','R8126']
def sections(rec):
    """-> list of (header, [lines]) ; lines keep {g} marks"""
    out=[]
    for l in open(os.path.join(RAW,rec+'.txt'),encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('['): out.append((l,[])); continue
        if l.strip(): out[-1][1].append(l)
    return out
def digits(l): return re.sub(r'[^0-9]','',re.sub(r'\{[^}]*\}','',l))
def parse(s,t='5'):
    words=[];w=[];i=0
    while i<len(s):
        if s[i]==t:
            if w: words.append(w); w=[]
            i+=1; continue
        if i+1>=len(s) or s[i+1]==t: w.append(s[i]+'!'); i+=1; continue
        w.append(s[i:i+2]); i+=2
    if w: words.append(w)
    return words
def words_of(rec,skip_damaged=True):
    W=[]
    for h,ls in sections(rec):
        dam='gutter' in h and rec=='R8093'
        if dam:
            if skip_damaged: continue
            for l in ls: W+=parse(digits(l))      # per line: a lost line end must not shift the next line
        else: W+=parse(''.join(digits(l) for l in ls))
    return W
