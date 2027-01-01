"""mnemonic.py BASE FASTSCAN TEXT...: the third key of CUL Or.1080 J277 (27-letter sentence against the alphabet), both directions,
final letters after tav or beside their letter, forwards and backwards. Counts good windows against the untouched text."""
import sys,subprocess,os
K='הקץעצלדיךמנוםכזבגרשפןתסףחטא'; assert len(set(K))==27
A1='אבגדהוזחטיכלמנסעפצקרשתךםןףץ'; A2='אבגדהוזחטיךכלםמןנסעףפץצקרשת'
base,exe=sys.argv[1:3]
import re
T={}
for n,A in (('finals_last',A1),('finals_beside',A2)):
    for r,B in (('',A),('_rev',A[::-1])): T[n+r+'_dec']=str.maketrans(K,B); T[n+r+'_enc']=str.maketrans(B,K)
for n,t in T.items():
    tot=0
    for f in sys.argv[3:]:
        o='/tmp/mn.txt'
        with open(o,'w',encoding='utf-8') as g:
            for l in open(f,encoding='utf-8'): g.write(l if l.startswith('==> ') else l.translate(t))
        for x in subprocess.run([exe,base,o,'good'],capture_output=True,text=True).stdout.splitlines(): print(n,x,sep='\t')
