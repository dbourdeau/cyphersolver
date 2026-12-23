"""make_lexicon.py: word list from the published Warsaw clear copies of 1790-1793 (targets/zablocki1780), for the lex control.
python3 -I -B make_lexicon.py CLEAR_DIR OUT [skip-substring]. Words of >= 4 letters (accents and case dropped) seen >= 2 times."""
import sys,glob,re,collections,unicodedata,os
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae'))
    return re.sub('[^a-z]','',''.join(c for c in s if unicodedata.category(c)!='Mn'))
c=collections.Counter();n=0
for f in sorted(glob.glob(sys.argv[1]+'/transcription*CLEAR_No*.txt')):
    if len(sys.argv)>3 and sys.argv[3] in os.path.basename(f): continue
    n+=1
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        t=l.split(' ',1)[-1].rstrip('\n')
        for w in re.split(r"[^\w]+",t):
            w=norm(w)
            if len(w)>=4: c[w]+=1
ws=sorted(w for w,k in c.items() if k>=2)
open(sys.argv[2],'w').write('\n'.join(ws)+'\n'); print(n,'files',len(ws),'words')
