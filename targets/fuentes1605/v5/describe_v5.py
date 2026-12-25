"""Descriptive only, NOT a test: key v5 was read off these letters. Run from the target folder: python3 v5/describe_v5.py"""
import re
exec(open('score.py').read().split("key={l")[0])
def rk(f): return {l.split('\t')[0]:l.split('\t')[1] for l in open(f) if not l.startswith('group')}
def cb(f):
    s=re.sub(r'\{[^}]*\}|\[\.\.\.\]','',open(f).read()); s=re.sub(r'\bb (7[0-4])',r'b\1',s)
    return [t for t in s.split() if t not in('/','?') and not t.endswith('?') and t[-1] not in '^@']
def cl(f):
    s=open(f).read(); s=re.sub(r'\[\[.*?\]\]|\{ray.*?\}','',s,flags=re.S); s=re.sub(r'-[ \t]*\n\s*','',s)
    s=s.replace('(?)','').replace('[...]',''); return norm(re.sub(r'[()<>+¶]','',s))
L=[('N15','v5/transcriptions/N15_cipher.txt',None),('N21','v5/copies/N21_cipher.txt','v5/copies/N21_clear_A.txt'),
   ('N22','v5/copies/N22_cipher.txt','v5/copies/N22_clear_A.txt'),('N24','v5/copies/N24_cipher.txt','v5/copies/N24_clear_A.txt'),
   ('N10','v5/copies/N10_cipher.txt','v5/copies/N10_clear_A.txt')]
for v,kf in (('v4','v4/key_v4.tsv'),('v5','v5/key_v5.tsv')):
    k=rk(kf); look=lambda t:k.get(t) or (k.get(t[:-1]) if t.endswith(':') else None)
    for n,c,r in L:
        t=cb(c) if r else [x for x in open(c).read().split() if x not in('/','?') and x[-1] not in '^@']
        ref=norm(open('v5/transcriptions/N15_clear.txt').read()) if not r else cl(r)
        d=[look(x) for x in t]
        print(v,n,'groups',len(t),'coverage %.3f'%(sum(x is not None for x in d)/len(t)),'similarity %.3f'%sim(norm(''.join(x or '' for x in d)),ref))
