"""python couplet.py - lines 7-10 of the scroll against the printed couplet of Mujir al-Din Baylaqani, ode 83 (Ganjoor, /beylaghani/divan/ghaside/sh83, read 24 Dec 2026)."""
from difflib import SequenceMatcher
from decode import KEY,lines
P='فلک سیر ملک سیرت که بر درگاه او زیبد ملک را آستان بوسی فلک را بنده فرمانی'
n=str.maketrans({'ی':'ي','ک':'ك','گ':'ك','آ':'ا',' ':None}); L=lines()
s=''.join(KEY[t.rstrip('?')] for k in ('7','8','9','10') for t in L[k] if t not in '#∴')[4:]   # after علیا
p=P.translate(n)
for name,a,b in (('whole couplet',s,p),('from "ke bar dargah" on',s[s.index('كهبر'):],p[p.index('كهبر'):])):
    m=SequenceMatcher(None,a,b,autojunk=False); same=sum(x.size for x in m.get_matching_blocks())
    print(f'{name}: scroll {len(a)} signs, print {len(b)} letters, {same} the same in order;',[(o[0],a[o[1]:o[2]],b[o[3]:o[4]]) for o in m.get_opcodes() if o[0]!='equal'])
