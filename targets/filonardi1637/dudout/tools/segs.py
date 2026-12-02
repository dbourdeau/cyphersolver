import re
import os; NOSIX=os.environ.get("NOSIX")=="1"
T='/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/carpentras-inguimbertine/ms437/transcription/CLAIR-f93r-v1.txt'
def norm(x):
    x=re.sub(r'\[[^\]]*\]','',x).replace('(?)','').lower()
    x=x.replace('j','i').replace('v','u')
    return re.sub(r'[^a-z]','',x)
def slip():
    return ' '.join(l.split('\t',1)[1].strip() for l in open(T,encoding='utf-8') if l.startswith('93r'))
def segments():
    s=open('/private/tmp/claude-502/-Users-bdudout-Documents-CyberRisk-CyberRisk/48b5b555-43ba-4dab-b206-39e14df98bcc/scratchpad/carp/stream.txt').read()
    c=s.split('|')
    t=slip(); a=t.index('del 1592'); b=t.index('come avvisai'); cc=t.index('con la recusatione'); d=t.index('del 1572')
    p=[t[:a],t[a+8:b],t[cc+6:d]]   # KEY PORTION ONLY (holdout = c[3], t[d+8:])
    return [((c[i].replace('6','') if NOSIX else c[i]),norm(p[i])) for i in range(3)]
