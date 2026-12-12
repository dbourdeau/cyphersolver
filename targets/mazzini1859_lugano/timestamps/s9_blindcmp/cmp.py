import re
def toks(s): return [t.rstrip('.').rstrip('?').rstrip('.') for t in s.split() if t not in ('—',)]
def load_ours(p):
    return ' '.join(l for l in open(p) if not l.startswith('#'))
def load_blind(page):
    L=open('/home/claude/blindread_R3-019_v1_0/READING_blind.txt').read().split('\n')
    i=L.index(page+' passage 1'); return L[i+2]
import difflib
for page,ours in [('page_A','/home/claude/r3_R3-019_v1_0/s4_keyfreeze/CT_bare_v65_p216.txt'),('page_B','/home/claude/r3_R3-019_v1_0/s4_keyfreeze/CT_heldout_v65_p192.txt')]:
    a=toks(load_ours(ours)); b=toks(load_blind(page))
    sm=difflib.SequenceMatcher(a=a,b=b,autojunk=False)
    eq=sum(x.size for x in sm.get_matching_blocks())
    print(page,'ours',len(a),'blind',len(b),'matching tokens',eq)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': print(' ',op,a[i1:i2],'->',b[j1:j2])
