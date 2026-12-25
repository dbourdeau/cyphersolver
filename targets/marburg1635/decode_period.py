"""Apply the period alphabet of HStAM 4 d Nr. 1218 image 0248 (DECODE R4536; texts/key.md) sign by sign, unedited,
to a token file (texts/R4500_ctts_tokens.txt or r4536/blind/cipher_R1.txt). Escalation pass, 24 Dec 2026.
Conventions of the output: (d) = a 1 before 2, the null of the margin note; [2] = a 2, r or f (small 2 = f);
capital B = marked 9 (b or k); S = long-s / crossed-d variants (s or ss); L = triangle with bar or dots (ll);
[x] = a sign with no value in the key; ' = hook (abbreviation mark). Nothing is corrected.
usage: python -I decode_period.py <tokens> [r4500]   (r4500: X is the crossed t = p; in R4536's notation X = b)"""
import re, sys
K = {'5':'a','X':'b','T':'c','1':'d','6':'e','3':'g','4':'h','7':'i','A':'l','D':'l','Q':'m','q':'m','0':'n','8':'o',
     't':'p','R':'q','F':'s','W':'t','9':'u','M_':'w','M':'w','M‾':'w','j':'d','2':'[2]',
     '9^':'B','9~':'B','0^':'z','0^:':'z','0¨':'z','0~':'z','D^':'L','D^:':'L','D‾':'L',
     'E':'S','G':'S','S':'S','F-':'S','4^':'h','5^':'a~','3_':'g','3^':'g','A?':'l','[hook]':"'"}
if len(sys.argv) > 2 and sys.argv[2] == 'r4500': K['X'] = 'p'
def dec(toks):
    o = ''
    for i, t in enumerate(toks):
        if t == '/': o += ' '; continue
        if t in ('.', ':'): o += '.'; continue
        b = t.strip('?')
        if b == '1' and i + 1 < len(toks) and toks[i + 1].strip('?') == '2': o += '(d)'; continue
        o += K.get(b, K.get(t, '[' + t + ']'))
    return o
for ln in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'([CL]\d\d): (.*)', ln)
    if m: print(m.group(1), dec(m.group(2).split()))
