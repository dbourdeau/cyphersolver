"""Nucci figure cipher: reading transcriptions and slips, alignment by hard EM. Claude Opus 5.5, 28 Nov 2026."""
import re,os,math,collections,random
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
def cipher(page, keep_lines=False):
    out=[]
    for l in open(os.path.join(ROOT,'transcripts',page+'.txt')):
        if not re.match(r'^L\d+:',l): continue
        s=l.split(':',1)[1]
        s=re.sub(r'\{[^}]*\}','',s); s=re.sub(r'\[([0-9?])/[^\]]*\]',r'\1',s); s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
        s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s)
        s=re.sub('[^0-9?]','',s)
        if s: out.append(s)
    return out if keep_lines else ''.join(out)
def slip(name):
    t=''.join(l for l in open(os.path.join(ROOT,name)) if not l.startswith('#'))
    t=re.sub(r'\(\?\)','',t); t=t.replace('[','').replace(']','')
    t=t.lower().replace('j','i').replace('v','u').replace('y','i').replace('k','c')
    return re.sub('[^a-z]','',t)

WORDS={'che':'CHE','per':'PER'}
def slip_units(name):
    """Slip as a list of units: letters, plus whole words che/per and the titles V.S. / S. Ex. as single units."""
    t=''.join(l for l in open(os.path.join(ROOT,name)) if not l.startswith('#'))
    t=re.sub(r'\(\?\)','',t); t=t.replace('[','').replace(']','')
    t=re.sub(r'\bV\.\s?S\.','\x01',t); t=re.sub(r'\bS\.\s?Ex\w*','\x02',t)
    t=t.lower().replace('j','i').replace('v','u').replace('y','i').replace('k','c')
    out=[]
    for w in re.findall(r"[a-z]+|[\x01\x02]",t):
        if w=='\x01': out.append('VS')
        elif w=='\x02': out.append('SEX')
        elif w in WORDS: out.append(WORDS[w])
        else: out.extend(w)
    return out
def tokens(page):
    """Tokenise a settled transcription: [138] + next figure = one symbol; others alone; a dot above (^) stays on the symbol."""
    out=[]
    for l in open(os.path.join(ROOT,'transcripts',page+'.txt')):
        if not re.match(r'^L\d+:',l): continue
        s=l.split(':',1)[1]
        s=re.sub(r'\{[^}]*\}','',s); s=re.sub(r'\[([0-9?])/[^\]]*\]',r'\1',s); s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
        s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s)
        s=re.sub('[^0-9?^]','',s)
        for m in re.finditer(r'[138]\^?[0-9?]\^?|[0-9?]\^?',s):
            t=m.group(0); out.append(t.replace('^','')+('^' if '^' in t else ''))
    return out
