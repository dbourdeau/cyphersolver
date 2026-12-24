import sys
sys.path.insert(0,'.')
from lang import lm
M = lm.load('es-modern', order=4, spaces=False)
S = "49576802987862070497651764978795493076497659407659407621870162548754928187675131495754876951N82N387540978828712981764028307516"
PAIRS = [S[i:i+2] for i in range(0, len(S)-1, 2)]
LUNA = {'00':'I','01':'G','03':'Z','06':'Y','07':'S','08':'M','09':'B','11':'C','12':'V',
'13':'I','17':'Q','18':'H','19':'K','20':'V','21':'U','24':'J','25':'A','26':'P','27':'N',
'28':'E','29':'Q','30':'H','31':'D','34':'N','35':'U','37':'Y','38':'X','39':'A','41':'O',
'42':'L','43':'R','45':'P','47':'E','48':'N','49':'D','50':'L','51':'H','53':'P','54':'B',
'56':'V','57':'G','58':'O','59':'K','60':'R','61':'I','62':'H','63':'M','66':'N','67':'T',
'68':'Z','69':'E','70':'B','72':'G','73':'A','76':'F','77':'I','78':'T','80':'L','81':'N',
'82':'U','84':'N','85':'*','86':'D','87':'O','92':'H','94':'N','96':'B','98':'M','99':'C'}
PHRASE = {'02':'[Avanzo sin encontrar resistencia]','04':'[Avanzo venciendo resistencia]',
'10':'[Me encuentro detenido en]','22':'[He conseguido el objetivo]','32':'[Me repliego sobre]',
'33':'[Me encuentro en situacion comprometida en]','40':'[El enemigo se hace fuerte en]',
'44':'[El enemigo contraataca sobre]','46':'[El enemigo se retira a]','71':'[Necesito refuerzos]',
'74':'[Necesito municiones]','79':'[Necesito tiro de artilleria sobre]','83':'[Recibo fuego de artilleria propia]'}
out=[]; unk=0
for p in PAIRS:
    if p in PHRASE: out.append(PHRASE[p])
    elif p in LUNA: out.append(LUNA[p])
    else: out.append('?'); unk+=1
print('LUNA decode:', ' '.join(out))
print('unknown pairs:', unk, 'of', len(PAIRS))
