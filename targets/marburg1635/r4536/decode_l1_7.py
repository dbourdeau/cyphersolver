"""Decode R4500 cipher lines 1-7 (targets/marburg1635/cipher_tokens.txt) with the repository key and with the period
alphabet of HStAM 4 d Nr. 1218 image 0248; print beside the period decipherment. usage: python -I decode_l1_7.py <cipher_tokens.txt>"""
import sys, re
REPO = {'5':'a','8':'o','A':'a','6':'e','0':'n','1':'d','2':'s','3':'g','4':'h','7':'i','9':'u','F':'s','W':'t','T':'c','D':'l','q':'m','X':'b','M':'w','j':'d','s':'s'}
PERIOD = dict(REPO); PERIOD.update({'A':'l','2':'r','X':'p'})   # A = l, 2 = r, crossed t = p (period alphabet, image 0248)
lines = {}
for ln in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'(L\d\d): (.*)', ln)
    if m: lines[m.group(1)] = m.group(2)
for lab in ['L01','L02','L03','L04','L05','L06','L07']:
    raw = lines[lab]
    def dec(key, joined12):
        out = []
        for w in raw.split(' / '):
            t = w.split(); s = ''; i = 0
            while i < len(t):
                if joined12 and t[i] == '1' and i+1 < len(t) and t[i+1] == '2': s += 'r'; i += 2; continue
                s += key.get(t[i], '?'); i += 1
            out.append(s)
        return ' / '.join(out)
    print(lab, 'tokens :', raw)
    print(lab, 'repo   :', dec(REPO, True))
    print(lab, 'period :', dec(PERIOD, False), ' (1 kept as d; the decipherer strikes most of these d)')
