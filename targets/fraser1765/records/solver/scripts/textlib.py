"""Shared parsing for the settled transcription."""
import re
def load(path):
    lines={}
    for ln in open(path, encoding='utf-8'):
        m=re.match(r'(P\dL\d\d):\s*(.*)', ln.strip())
        if m: lines[m.group(1)]=m.group(2)
    return lines
def words(line):
    s=re.sub(r'\{struck:[^}]*\}','',line)
    s=re.sub(r'\[[^\]]*\]','',s)                 # first reading only
    s=re.sub(r'\((\w)\)',r'\1',s)                # inserted letter in place
    s=s.replace('—',' ')
    toks=[]
    for t in s.split():
        lead_colon=t.startswith(':')
        w=re.sub(r'[^A-Za-z]','',t).lower()
        if w: toks.append((w,lead_colon))
    return toks
def wordlist_by_line(path):
    """Returns ordered list of (line_id, word). A word that begins a line with a colon is joined to the last
    word of the previous line (plan rule J) and assigned to the previous line."""
    L=load(path); out=[]
    for k in sorted(L, key=lambda x:(x[1],x[3:])):
        for i,(w,lc) in enumerate(words(L[k])):
            if i==0 and lc and out:
                pk,pw=out[-1]; out[-1]=(pk,pw+w)
            else: out.append((k,w))
    return out
