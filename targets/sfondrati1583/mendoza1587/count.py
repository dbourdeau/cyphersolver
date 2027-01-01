"""Counts the cipher words of reading_5.md and reading_7.md: clear words (..) are left out, words in [..] are holes. Usage: python count.py"""
import re
from pathlib import Path
H=Path(__file__).resolve().parent
for n in '57':
    t='\n'.join(l.split(' ',1)[1].rstrip() for l in (H/f'reading_{n}.md').read_text(encoding='utf-8').splitlines() if re.match(r'\d\w?\.\d\d ',l) and ' ' in l)
    t=re.sub(r'\([^)]*\)',' ',t);t=re.sub(r'(\w+)- *\n *\[',r'[\1',t);t=re.sub(r'- *\n *','',t)
    W=re.findall(r'\[[^\]]*\]|\S+',t);h=[x for x in W if x[0]=='[']
    print(f'1419,{n}: {len(W)-len(h)} of {len(W)} cipher words ({(len(W)-len(h))/len(W):.1%}); holes: '+' '.join(h))
