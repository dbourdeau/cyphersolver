"""Tokenise a blind transcription: a dotted figure is a one-figure symbol; undotted figures pair up.
Uncertain [x/y] -> first reading. Returns list of lines, each a list of tokens (str)."""
import re,sys
def clean(line):
    s=line.split(':',1)[1] if re.match(r'^L\d+:',line) else line
    s=re.sub(r'\{[^}]*\}',' | ',s)            # clear words act as a break
    s=re.sub(r'\[del:[^\]]*\]','',s)
    s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
    s=re.sub(r'\[([0-9?yu])/[^\]]*\]',r'\1',s)
    s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s)
    s=s.replace('^','').replace('~','').replace(',','')
    return s
def tokens(line):
    s=clean(line); out=[]; run=''
    i=0
    while i<len(s):
        c=s[i]
        if c in '0123456789?yu':
            dotted = i+1<len(s) and s[i+1] in '.:'
            if dotted:
                # pair any odd leftover run first
                while len(run)>=2: out.append(run[:2]); run=run[2:]
                if run: out.append(run+'*'); run=''   # odd leftover: flag
                out.append(c+('.' if s[i+1]=='.' else ':')); i+=2; continue
            run+=c
        elif c in ' |':
            while len(run)>=2: out.append(run[:2]); run=run[2:]
            if run: out.append(run+'*'); run=''
            if c=='|': out.append('|')
        i+=1
    while len(run)>=2: out.append(run[:2]); run=run[2:]
    if run: out.append(run+'*')
    return out
def page(path):
    return [tokens(l) for l in open(path) if re.match(r'^L\d+:',l)]
if __name__=='__main__':
    for ln in page(sys.argv[1]): print(' '.join(ln))
