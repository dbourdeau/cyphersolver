"""Yerevan 1028 (1296): read ../yerevan1028_1296.json, undo the two-line reading, check the plaintext and run the shuffle control."""
import json,random,os
from arm_tables import fence
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','yerevan1028_1296.json')))
for l in d['lines']:
    s=l['ciphertext_letters']; assert fence(s)==l['decoded_as_printed'],l; print(l['line'],len(s),fence(s))
assert ''.join(l['ciphertext_letters'] for l in d['lines'])==d['ciphertext_as_printed'].translate({ord(c):None for c in ' -՞'})
s=d['lines'][0]['ciphertext_letters']; random.seed(7); N=200000; a=b=0
for _ in range(N):
    x=list(s); random.shuffle(x); f=fence(''.join(x)); a+='իշխան' in f; b+='իշխանսարկաւա' in f
print(f'shuffles of line 1 with իշխան {a}, with իշխանսարկաւա {b}, of {N}')
