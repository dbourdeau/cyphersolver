# Read share of the cipher words of c. 215 in decryption.txt: CAPITAL words = read (ending ? = doubtful),
# [..] / [rc] = unread, <19> <3z> = identified codes, <66> = unidentified code.
import re
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','decryption.txt')
read=doubt=unread=codes_ok=codes_open=0
for l in open(D,encoding='utf-8'):
    if not re.match(r'215\.\d+ ',l): continue
    for t in re.findall(r"\[\.\.\]|\[rc\]|<[0-9a-z]+>|[A-Z][A-Z']*\??(?=[\s,;.\-]|$)|-[A-Z]+",l.split(' ',1)[1]):
        if t in ('[..]','[rc]'): unread+=1
        elif t.startswith('<'): 
            if t in ('<19>','<3z>'): codes_ok+=1
            else: codes_open+=1
        elif t.endswith('?'): doubt+=1
        else: read+=1
tot=read+doubt+unread+codes_ok+codes_open
print(f'cipher tokens {tot}: read {read}, doubtful {doubt}, codes identified {codes_ok}, code open {codes_open}, unread {unread}')
print(f'read share (read + identified codes) {(read+codes_ok)/tot:.1%}; with doubtful {(read+doubt+codes_ok)/tot:.1%}')
