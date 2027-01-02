"""Spell out the letter-name groups of transcription.txt with key.txt. A group is a run of letter names between
two words in clear or between ፤/። marks; each name gives the consonant of key.txt (first order, vowel 'ä'). Prints
the groups, their consonants and the unknown names. Reads only; writes nothing."""
import re,sys,os
sys.stdout.reconfigure(encoding='utf-8')
here=os.path.dirname(os.path.abspath(__file__))
key={}
for l in open(os.path.join(here,'key.txt'),encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        a,b=l.split('\t'); key[a]=b.strip()
lines=[re.sub(r'^\s*\d+\s*','',l.split('#')[0].rstrip('\n')) for l in open(os.path.join(here,'transcription.txt'),encoding='utf-8')]
text=''
for l in lines:
    l=l.replace('|',' ').strip()
    if not l: continue
    text+=l[:-1] if l.endswith('-') else l+' '
toks=re.findall(r'[^\s፡፤።]+|[፤።]',text)
# a name-like token that is not in the list would stay in its group as unknown (none since ሳሜድ was corrected to ላሜድ, 2 Jan 2027)
UNK=set()
groups=[];cur=[]
for t in toks:
    t2=re.sub(r'[\[\]\(\)\?]','',t)
    if t2 in key or t2 in UNK or t.startswith('['):
        cur.append(t)
    else:
        if cur: groups.append(cur); cur=[]
if cur: groups.append(cur)
names=sum(len(g) for g in groups); known=0
for g in groups:
    out=[]
    for t in g:
        t2=re.sub(r'[\[\]\(\)\?]','',t)
        if t2 in key: out.append(key[t2]); known+=1
        else: out.append('?')
    print(' '.join(g),'=>',''.join(out))
print('groups',len(groups),'names',names,'known',known)
