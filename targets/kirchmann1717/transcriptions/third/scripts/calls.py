"""THIRD_CALLS.tsv: the lead's verdict on every difference between reader H and the transcription in use, from the frames, key not applied."""
import csv
from pathlib import Path
H=Path(__file__).resolve().parent.parent
D=[r for r in csv.DictReader(open(H/'DIFFS.tsv'),delimiter='\t')]
import sys; sys.path.insert(0,str(H/'scripts'))
from strips import ST
S=[r for r in D if r['Hline'] and r['page'] in ST]          # numbering of the strips
G=set('''1 2 4 5 8 9 10 13 15 17 19 21 22 23 24 25 26 29 30 32 33 34 35 36 37 40 41 43 45 46 48 50 51 52 55 56 57 58 60 61 62 64 65 67 70 71 73 74 75 76 77 81
83 90 91 92 93 96 98 101 102 103 105 106 107 108 109 110 111 114 115 116 121 127 129 130 131 132 134 135 140 141 143 146 147 148 149 151 152 153 154 155 156 157 158 161 167
168 169 170 171 172 173 174 176 179 182 183 188 190 194 199 200 201 202 203 204 207 208 210 211 212 213 214 215 216 217 220 221 222 224 225 226 228 229 230 231 232 233 234 235
239 240 241 242 243 245 246 247 249 253 255 258 259 260 261 263 264 266 267 270 271 272 274 277 279 280 281 282 283 284 285 286 287 288 292'''.split())
OV={'77':'x4','61':'x201','244':'x218','289':'19','164':'{x204|x209}','144':None}
N={'6':'first digit without the base stroke of a 2: cannot be told from 7','20':'cut at the margin','63':'open top: 6 as in use','100':'overwritten','104':'cannot tell','112':'stray dash, not a strike','113':'blotted','122':'0','124':'middle digit looks 0','126':'last digit without a base stroke: 7','133':'overwritten','137':'under the crossing line','138':'under the crossing line','142':'under the crossing line','139':'4 or 7','160':'last digit as the 1 beside it','165':'cannot tell 4 from a barred 7','187':'open top: 6','191':'1 or 4','193':'overwritten 2/4','205':'cannot tell 2 from 8','237':'short stem: 6','262':'first digit 7','268':'cannot tell','273':'0 or 1','275':'under the crossing line','295':'under the crossing line','296':'no stem: 0','53':'last digit 6 with a stem; middle digit not a 1','72':'cannot tell','206':'110','209':'under the crossing line','223':'blotted','254':'strike not certain','256':'no strike seen','164':'struck; last digit 4 or 9','244':'no stem: 8','289':'first digit without a stem, partly under the crossing line','61':'','184':'1 or 7','293':'heavy stroke, a name written over it'}
o=[['page','run','group','action','before','H','now','look']]
for n,r in enumerate(S):
    k=str(n)
    if r['kind'] in('missing','extra'): continue
    now=OV.get(k) or (r['H'].split()[0] if k in G else r['ours'])
    if k=='145': now='51'
    o.append([r['page'],r['run'],r['group'],'change' if now!=r['ours'] else 'keep',r['ours'],r['H'],now,N.get(k,'H\'s value on the paper' if now!=r['ours'] else 'cannot tell; value in use stays')])
for r in D:
    if r['page'] not in ST and r['kind'] in('value','stroke'): o.append([r['page'],r['run'],r['group'],'keep',r['ours'],r['H'],r['ours'],'0107R: one long stroke through the last eight groups; as in use'])
for r in csv.DictReader(open(H/'DOUBT.tsv'),delimiter='\t'):
    if any(x[:3]==[r['page'],r['run'],r['group']] for x in o): continue   # already in the list of differences
    keep=(r['page'],r['run'],r['group']) in {('0069R','1','120')}
    o.append([r['page'],r['run'],r['group'],'keep' if keep else 'settle',r['ours'],r['H'],r['ours'] if keep else r['H'],'middle digit is a blot' if keep else 'look does not contradict H'])
# groups on the paper that the transcription lacked, and signs it had taken for numbers. 'after' = inserted after this group
o+=[['0059R','0','-','add run','-','131','131','heading: Copie de la lettre de 131.'],
 ['0059R','7a','-','add run','-','198','198','Le grand point de vue de 198. a ete de'],
 ['0060L','2','15','insert after','-','50 (inserted)','50','above the line, between 49 and 22'],
 ['0056R','1','31','insert after','-','{25|28} 50 60 100 (inserted)','{25|28} 50 60 100','above the line, with a bracket before 30'],
 ['0058L','1','59','insert after','-','6','6','in the line: 86.6.'],
 ['0058L','6','29','insert after','-','53 (inserted)','53','above the line, with a stroke to its place'],
 ['0091R','2','108','remove','55','-','','a flourish (pp.), not a number'],
 ['0084R','4','71','remove','{86|x16|x18|~86}','-','','the sign NB, not a number']]
for i in range(len(o)):   # 0084L run 5: the page has 66. 86 at the line end
    if o[i][:3]==['0084L','5','1']: o[i][5:]=['86','86','8[6] at the line end, cut by the gutter line']; o[i][3]='change'
o.append(['0084L','5','0','change','68','66','66','66 at the line end'])
K={}
for x in o[1:]:
    k=tuple(x[:3])+(x[3] in('insert after','remove','add run'),); assert k not in K,(x,K[k]); K[k]=x
(H/'THIRD_CALLS.tsv').write_text('\n'.join('\t'.join(x) for x in o)+'\n')
import collections; print(collections.Counter(x[3] for x in o[1:]))
