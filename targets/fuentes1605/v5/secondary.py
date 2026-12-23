"""Figures without a bar (PROTOCOL-4.md): older keys and raw copies on N15. Run from v5/: python3 secondary.py"""
import re
src=open('score.py').read().split("key={l")[0]; exec(src)
T='transcriptions/'
def rd(f): return {l.split('\t')[0]:l.split('\t')[1] for l in open(f) if not l.startswith('group')}
def toks(s): return [t for t in s.split() if t not in('/','?') and t[-1] not in '^@']
def cb(s):
    s=re.sub(r'\{[^}]*\}|\[\.\.\.\]','',s); s=re.sub(r'\bb (7[0-4])',r'b\1',s); return toks(re.sub(r'(\S)\?',r'\1',s))
def cl(s):
    s=re.sub(r'\[\[.*?\]\]|\{ray.*?\}','',s,flags=re.S); s=re.sub(r'-\s*\n','',s)
    s=s.replace('(?)','').replace('Desçifrado',''); return norm(re.sub(r'[()<>+]','',s))
look=lambda t,k:k.get(t) or (k.get(t[:-1]) if t.endswith(':') else None)
def go(n,t,k,ref):
    d=[look(x,k) for x in t]; print(f"{n:44} groups {len(t)} coverage {sum(x is not None for x in d)/len(t):.3f} similarity {sim(norm(''.join(x or '' for x in d)),ref):.3f}")
F=lambda f:open(T+f).read()
main=toks(F('N15_cipher.txt')); ref=norm(F('N15_clear.txt')); k4=rd('key.tsv')
for v in(1,2,3): go(f'key v{v}, settled texts',main,rd({1:'../v2/key_v1.tsv',2:'../v2/key_v2.tsv',3:'../key.tsv'}[v]),ref)
go('key v4, agent cipher copy B',cb(F('N15_cipher_B.txt')),k4,ref)
go('key v4, author cipher copy A',toks(F('N15_cipher_A.txt')),k4,ref)
go('key v4, clear copy A',main,k4,cl(F('N15_clear_A.txt')))
go('key v4, clear copy B',main,k4,cl(F('N15_clear_B.txt')))
