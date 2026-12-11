"""prep_reference.py - normalise the held-out clear text (reference) to the key's spelling conventions:
'V.E.' / 'V[uestra] E[xcelencia]' / 'vuestra excelencia' -> 'ue'; editorial brackets and '?' removed (letters kept);
'[..]' (unread) removed; lower case; v->u, j->i, ç->c, ñ->n; accents dropped; letters only, one line.
Usage: python3 -I prep_reference.py IN.txt > OUT.txt"""
import re, sys, unicodedata
s = open(sys.argv[1], encoding='utf-8').read()
s = '\n'.join(l for l in s.splitlines() if not l.startswith('#'))
s = re.sub(r'\[\.\.+\]', '', s)
s = re.sub(r'V\s*\[?u?e?s?t?r?a?\]?\s*\.?\s*E\s*\[?x?c?e?l?e?n?c?i?a?\]?\.?(?=\W|$)', ' ue ', s)
s = re.sub(r'(?i)vuestra\s+excelencia', ' ue ', s)
s = s.replace('[', '').replace(']', '').replace('?', '')
s = s.lower().replace('ç', 'c').replace('ñ', 'n')
s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
s = s.replace('v', 'u').replace('j', 'i')
print(re.sub(r'[^a-z]', '', s))
