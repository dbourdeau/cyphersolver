"""Counts the cipher words of reading.md: {..} is clear, a word with [..] is a hole. Usage: python count.py"""
import re
from pathlib import Path
t='\n'.join(l.split(' ',1)[1].rstrip() for l in (Path(__file__).resolve().parent/'reading.md').read_text(encoding='utf-8').splitlines() if re.match(r'p\d\.\d\d ',l))
t=re.sub(r'\{[^}]*\}|/',' ',t);t=re.sub(r'(\w)- *\n *',r'\1',t);W=t.split();h=[x for x in W if '[' in x]
print(f'{len(W)-len(h)} of {len(W)} cipher words ({(len(W)-len(h))/len(W):.1%}); holes: '+' '.join(h))
