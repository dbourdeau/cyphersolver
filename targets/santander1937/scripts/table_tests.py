import sys
sys.path.insert(0,'.')
from lang import lm
M = lm.load('es-modern', order=4, spaces=False)
S = "49576802987862070497651764978795493076497659407659407621870162548754928187675131495754876951N82N387540978828712981764028307516"
PAIRS = [S[i:i+2] for i in range(0, len(S)-1, 2)]

VIG = {  # AHEA011 CLAVE VIGILANCIA numeric table, transcribed from a011_numeric.png
 'A':'07 31 53 69 82','B':'12 47 73','C':'20 51 98','D':'17 32','E':'02 45 64',
 'F':'26 50 83','G':'19 33 72','H':'09 43 93','CH':'22 60','J':'16 37 85','K':'52 77',
 'L':'08 41 63','LL':'21 71 90','M':'18 30 84','N':'46 57 97','NN':'23 61 74',
 'O':'13 34 89','P':'24 42 99','Q':'59 62 80','R':'05 35 75','S':'11 25 40',
 'T':'00 36 65','U':'54 76 91','W':'38 44','X':'03 15','Y':'29 49','Z':'04 39 55',
 '.':'66 79'}
rev = {}
for L, gs in VIG.items():
    for g in gs.split(): rev[g] = L

def apply(pairs, table, swap=False):
    out = []
    for p in pairs:
        q = p[::-1] if swap else p
        out.append(table.get(q, '?'))
    return ''.join(out)

for name, pairs, swap in [('vig forward', PAIRS, False), ('vig swapped-digits', PAIRS, True),
                          ('vig reversed-stream', PAIRS[::-1], False)]:
    t = apply(pairs, rev, swap)
    print(f"{name:22s} {t}   per-char {M.per_char(t.replace('?','')):.3f}  unknown {t.count('?')}")
print("reference: real Spanish ~ -2.0 per char (order4 nospace)")

SAFO = {'00':'E','01':'D','03':'Z','06':'X','07':'T','08':'O','09':'A','11':'F','12':'U',
'13':'E','17':'R','18':'K','19':'H','20':'V','21':'S','24':'J','25':'A','26':'P','27':'L',
'28':'C','29':'R','30':'E','31':'G','34':'N','35':'T','37':'Y','38':'U','39':'B','41':'O',
'42':'I','43':'S','45':'R','47':'C','48':'N','49':'G','50':'O','51':'D','53':'P','54':'A',
'56':'U','57':'H','58':'N','59':'J','60':'Q','61':'F','62':'L','63':'I','66':'O','67':'S',
'68':'Z','69':'D','70':'F','72':'D','73':'B','76':'H','77':'E','78':'T','80':'I','81':'N',
'82':'V','84':'N','86':'G','87':'O','91':'U','92':'K','94':'L','96':'A','98':'O','99':'F'}
t = apply(PAIRS, SAFO)
print(f"{'SAFO':22s} {t}   unknown {t.count('?')}")
