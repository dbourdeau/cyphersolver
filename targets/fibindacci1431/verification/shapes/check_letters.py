"""Take each reading back to letters and compare it with the unedited decryption: the only differences must be holes.
usage (from the target folder): python -I verification/shapes/check_letters.py"""
import re,unicodedata,difflib
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() and not unicodedata.combining(c)); return s.replace('u','v').replace('j','i')
for d in('R3764','R3767','R3768'):
    R=''.join(l[6:].rstrip('\n')+' ' for l in open(f'reading_{d}.md',encoding='utf-8') if re.match(r'P\dL\d\d ',l))
    R=re.sub(r'\{(?!\+)[^}]*\}','',R); R=R.replace('{+per}','l'); R=re.sub(r'\{\+[a-z]+\}','',R); R=norm(R)
    D=''.join(l[6:].rstrip('\n') for l in open(f'decryption_{d}.txt',encoding='utf-8') if re.match(r'P\dL\d\d ',l) and not l.startswith(('P2L27','P2L28','P2L29','P2L30')))
    D=re.sub(r'<[^>]*>','',D).replace('[tra]',''); D=norm(D)
    print(d,len(R),len(D))
    for op,a,b,c,e in difflib.SequenceMatcher(None,R,D,autojunk=False).get_opcodes():
        if op!='equal': print('  ',op,'reading',R[max(0,a-8):a]+'['+R[a:b]+']'+R[b:b+6],'| cipher',D[max(0,c-4):c]+'['+D[c:e]+']'+D[e:e+4])
