# Collate the blind copy with transcription.txt (labels mapped by shape to key.tsv).
# Usage (from this folder): python compare_blind.py blind_transcription.tsv ../../transcription.txt > compare_blind_output.txt
import sys, difflib, re
blind_f, repo_f = sys.argv[1], sys.argv[2]
M = {'A4':'4','EC':'Cb','B':'Cb','C7':'7','PI':'pi','PHI':'Qe','DL':'sig','ZE':'Hg','TH':'th','I8':'ell','KH':'Kk',
     'BETA':'beta','M9':'phi','NJ':'En','ALPHA':'Fo','O9X':'phi','S8':'Kk','R2':'2','S5':'5','T9':'9','U3':'3',
     'VD':'Delta','WXI':'xi','ZC':'Hz','CDOT':'CDOT'}
groups = {'R01':[1],'R02':[2,3],'R03':[4],'R04':[5],'R05':[6],'R06':[7,8],'R07':[9],'R08':[10],'R09':[11],'R10':[12],
          'R11':[13,14],'R12':[15],'R13':[16,17],'R14':[18],'R15':[19],'R16':[20,21],'R17':[22],'R18':[23,24],'R19':[25]}
b = {}
for l in open(blind_f, encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if not p[0].strip().isdigit(): continue
    b[int(p[0])] = p[-1]
def toks(s, m=None):
    out=[]
    for t in re.split(r'\s+', s.strip()):
        if t in ('/','|','/?','') : continue
        unc = t.endswith('?'); t=t.rstrip('?')
        out.append((m.get(t,t) if m else t, unc))
    return out
r = {}
for l in open(repo_f, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    p = l.rstrip('\n').split('\t'); r[p[0]] = p[-1]
tot=same=0
for run, ids in groups.items():
    bt = sum((toks(b[i], M) for i in ids), []); rt = toks(r[run])
    bs=[x for x,_ in bt]; rs=[x for x,_ in rt]
    sm = difflib.SequenceMatcher(None, rs, bs, autojunk=False)
    m = sum(bl.size for bl in sm.get_matching_blocks()); tot += len(rs); same += m
    diffs=[(op, rs[i1:i2], bs[j1:j2]) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
    unc=[x for x,u in bt if u]
    print(f'{run}: repo {len(rs)} signs, blind {len(bs)}, matched {m}' + (f'  DIFF {diffs}' if diffs else '') + (f'  blind-doubtful {unc}' if unc else ''))
print(f'TOTAL matched {same}/{tot} = {same/tot:.3f} of repo signs')
