"""Running Spanish text of a reading.md: departures keep their word (in «»), unread stretches become [...], line-end
halves are joined. Usage: python3 -I scripts/running_text.py reading/X.md"""
import sys, re
L = [l.split('** ', 1)[1] for l in open(sys.argv[1], encoding='utf-8') if l.startswith('**') and '** ' in l]
s = ' '.join(L)
s = re.sub(r'«([^»]*)»\[[^\]]*\]', r'«\1»', s); s = re.sub(r'\[\?[^\]]*\]', '[...]', s); s = s.replace('†', '')
s = re.sub(r'\{[^}]*\}', '', s)
s = re.sub(r'-»?\s+«?-', '', s); s = re.sub(r'-\s+-', '', s); s = re.sub(r'(\w)-\s+(\w)', r'\1\2', s); s = re.sub(r'(\w)\s+-(\w)', r'\1\2', s)
print(re.sub(r'\s+', ' ', s).strip())
