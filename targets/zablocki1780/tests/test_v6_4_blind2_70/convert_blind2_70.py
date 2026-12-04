import re,sys
sys.path.insert(0,'<workdir>/zablocki_scorer')
from zcommon import parse_cipher_file
notes=[]
def conv_tok(n,lab,g):
    o=g
    if '_+' in g:
        g=g.replace('_+',''); notes.append(f'{n} {lab} {o}->{g} (non-letter under-mark + dropped)')
    g=g.replace('~','≈').replace('^','~').replace('_','')
    if g.endswith('.'): g=g[:-1]; notes.append(f'{n} {lab} {o}->{g} (written dot after group dropped)')
    if g in ('-',''): notes.append(f'{n} {lab} dropped {o!r}'); return None
    core=g.lstrip('~≈')
    if '?' in core[:-1] or (core.count('?')>1):
        pre=g[:len(g)-len(core)]
        m=re.match(r'^([0-9?]+)([a-z]?)\??$',core)
        new=pre+m.group(1).replace('?','')+m.group(2)+'?'
        notes.append(f'{n} {lab} {o}->{new} (inner doubt mark moved to the end, digits kept as read; scored as no value per A13)'); g=new
    return g
for n in ['70']:
    out=[]
    for l in open(f'<workdir>/zab_b2r_70/CIPHER2_No{n}.txt',encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        l=l.split(' #')[0]
        b=re.findall(r'\{[^}]*\}',l)
        for x in b: notes.append(f'{n} {l.split()[0]} clear insert {x} dropped')
        l=re.sub(r'\{[^}]*\}',' ',l)
        t=l.split(); lab=t[0]
        if lab.endswith('CW'): continue
        gs=[x for x in (conv_tok(n,lab,g) for g in t[1:]) if x]
        out.append(lab+' | '+' '.join(gs))
    p=f'<workdir>/zablocki_test_v6_4_blind2_70/in/cipher_No{n}.txt'
    open(p,'w',encoding='utf-8').write('\n'.join(out)+'\n')
    print(n,'cipher groups',len(parse_cipher_file(p)))
for n,src in [('70','CLEAR_No70')]:
    out=[];page=None
    for l in open(f'<workdir>/zab_ho5_70_clear/{src}.txt',encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        l=l.rstrip('\n').split(' #')[0]
        lab,_,txt=l.partition(' ')
        m=re.match(r'z(\d+)_s(\d+)([LR])',lab); pg=f'[s{m.group(2)}]'
        if pg!=page: out.append(pg); page=pg
        txt=txt.strip()
        if txt.startswith('['):
            nt=re.sub(r'^\[[^\]]*\]\s*','',txt); notes.append(f'{n} {lab} leading bracketed doubt {txt[:len(txt)-len(nt)].strip()} removed (would read as page marker)'); txt=nt
        out.append(txt)
    open(f'<workdir>/zablocki_test_v6_4_blind2_70/in/clear_No{n}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
open('<workdir>/zablocki_test_v6_4_blind2_70/CONVERSION_NOTES_blind2_70.txt','w').write('Mechanical conversion of the BLIND SECOND transcription of No 70 (key v6.4), same rules as test 1 (zablocki_test_v6_1/CONVERSION_NOTES.txt). No reading changed. Made before any scoring output existed.\n'+'\n'.join(notes)+'\n')
print(len(notes),'notes')
