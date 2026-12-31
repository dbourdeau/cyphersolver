# Decode the notice "R." of Le Journal, 6 May 1899, p. 4.
# Run from the folder that holds cipher.txt:  python scripts/decode.py
import re
KEY = {'1': 'a', '2': 'e', '3': 'i', '4': 'o', '5': 'u', '6': 'l', '7': 'm', '8': 'n', '9': 'r'}
text = open('cipher.txt', encoding='utf-8').read()
body = text.split('—', 1)[1]
toks = re.findall(r'[A-Za-z0-9]+', body)
print('tokens:', len(toks))
for t in toks:
    lit = ''.join(KEY.get(c, c) for c in t.lower())
    alt = ''.join(KEY.get(c, c) if c != '3' else '(i|s)' for c in t.lower())
    print(f'{t:14} {lit:14} {alt}')
