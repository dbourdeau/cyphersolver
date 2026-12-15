"""Count strict words, words with a departure and unread stretches in a reading.md (lines starting with **).
A word broken at a line end counts once per half, as in targets/monterrey1674."""
import sys, re
s = '\n'.join(l.split('** ', 1)[1] for l in open(sys.argv[1]) if l.startswith('**') and '** ' in l)
s = re.sub(r'\{[^}]*\}', ' ', s)
dep = re.findall(r'«[^»]*»(\[[^\]]*\])?', s); s2 = re.sub(r'«[^»]*»(\[[^\]]*\])?', ' ', s)
unread = re.findall(r'\[\?[^\]]*\]', s2); s3 = re.sub(r'\[\?[^\]]*\]', ' ', s2)
words = [w for w in re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ.]+", s3) if w.strip('.')]
print(f'strict words {len(words)}; words with a departure {sum(len(re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]+", d)) for d in re.findall(r"«([^»]*)»", s))} ({len(dep)} marked items); unread stretches {len(unread)}')
