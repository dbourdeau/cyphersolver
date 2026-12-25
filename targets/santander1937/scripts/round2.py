import sys
sys.path.insert(0,'.')
from lang import lm
M5 = lm.load('es-modern', order=5, spaces=False)
M4 = lm.load('es-modern', order=4, spaces=False)
S = "49576802987862070497651764978795493076497659407659407621870162548754928187675131495754876951É82É387540978828712981764028307516"
PAIRS = [S[i:i+2] for i in range(0, len(S)-1, 2)]

LEALTAD = {'08':'A','09':'E','04':'I','07':'L','05':'O','06':'U','01':'X','02':'Y','03':'Z',
'11':'B','10':'D','16':'F','19':'H','17':'I','14':'L','13':'M','12':'P','15':'T',
'28':'A','20':'C','24':'E','29':'G','25':'I','27':'K','21':'S','23':'V',
'32':'C','36':'E','31':'F','37':'G','33':'I','30':'N','34':'O','35':'P','39':'T','38':'U',
'44':'A','41':'C','48':'E','46':'G','47':'M','42':'N','43':'O','49':'R','40':'U','45':'X',
'50':'A','55':'D','53':'F','51':'I','54':'J','52':'K','58':'M','57':'N','59':'S','56':'V',
'64':'B','61':'C','65':'E','66':'G','69':'J','62':'L','63':'P','60':'U','67':'Y',
'70':'A','77':'C','73':'F','71':'G','76':'I','72':'K','75':'O','78':'P','79':'S','74':'T',
'83':'C','89':'E','84':'H','86':'I','85':'J','87':'M','88':'N','82':'R','80':'U','81':'Z',
'92':'A','91':'B','90':'E','99':'G','96':'H','93':'M','98':'N','95':'S','97':'U','94':'V'}
F = {'01':'A','08':'C','04':'E','02':'G','05':'I','03':'L','09':'Y','07':'R','06':'S',
'15':'B','18':'H','13':'D','19':'F','10':'K','11':'Y','12':'M','14':'N','16':'Q','17':'V',
'28':'A','21':'C','24':'E','27':'G','25':'I','23':'Y','29':'O','22':'S','26':'V','20':'Y',
'30':'D','31':'G','34':'I','33':'L','39':'Y','32':'N','38':'P','35':'T','37':'X','36':'Z',
'48':'A','41':'B','44':'C','47':'E','40':'G','49':'N','43':'P','45':'Q','42':'U','46':'Y',
'54':'B','59':'D','50':'G','53':'I','57':'M','51':'N','58':'S','52':'U','56':'V','55':'Z',
'61':'A','64':'B','69':'E','63':'I','66':'I','60':'Y','62':'O','67':'Q','65':'T','68':'V',
'75':'A','77':'E','70':'G','71':'K','78':'Y','73':'P','72':'Q','74':'S','76':'T','79':'Y',
'84':'A','80':'C','89':'E','81':'F','83':'I','85':'K','82':'M','86':'Q','87':'T','88':'X',
'95':'B','98':'H','96':'D','90':'F','91':'M','99':'N','92':'O','97':'Q','93':'R','94':'X'}
# note: F uses 'Y' here for the LL/CH digraph columns collapsed to one letter-slot; good enough for falsification

def apply(pairs, table, swap=False):
    out=[]
    for p in pairs:
        q = p[::-1] if swap else p
        out.append(table.get(q,'?'))
    return ''.join(out)

for name, tab in [('LEALTAD', LEALTAD), ('CLAVE F', F)]:
    for label, pairs, swap in [('forward', PAIRS, False), ('digit-swapped', PAIRS, True), ('reversed', PAIRS[::-1], False)]:
        t = apply(pairs, tab, swap)
        print(f"{name} {label}: unk {t.count('?'):2d}  {t}")

# offset pairing: shift the symbol stream by one, then pair
OFF = [S[i:i+2] for i in range(1, len(S)-1, 2)]
print("offset pairs:", len(OFF))
for name, tab in [('LEALTAD', LEALTAD), ('CLAVE F', F)]:
    t = apply(OFF, tab)
    print(f"{name} offset: unk {t.count('?'):2d}  {t}")

# key diagnostic: LM5 score of the TRUE control plaintext vs annealer's best wrong texts
pt = 'dadnocursabantodoselmismoanoyaunquesereunianenlacatedradecamuss'
wrong = ['lapmaternadasdepanaytantealavueltandoenelcasolasmanoerapatatant',
         'iapbaronlamayorpalacallarasandosellaenloshayestabadeunaparaalli',
         'laclasestababuscatamentesalaquelosdiasdelcaballegaraysacasaesta']
print("TRUE control plaintext LM5 score:", M5.score(pt), " per-char", M5.per_char(pt))
for w in wrong: print("wrong text LM5 score:", M5.score(w))
# and a genuine telegram-style Spanish sample of 63 letters
tg = 'participoqueaparatosanemigosbombardearonestamananaelcampodealbericia'
print("telegram-style 63ch sample:", M5.score(tg[:63]), tg[:63])
