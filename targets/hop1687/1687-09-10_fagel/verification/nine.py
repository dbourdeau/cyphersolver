import re,test as t
S={'A':'aeinrw','D':'dhmquz','C':'cglpty','B':'bfkosx'}
def row(turn): return ''.join(S[g][-int(n):]+S[g][:-int(n)] if int(n) else S[g] for g,n in re.findall(r'([ADCB])(\d)',turn))
R=[r for r in t.rows[1:] if r[3]!='-']
print('rows of key.tsv not rebuilt from their turn:',sum(row(r[2])!=''.join(r[3:]) for r in R))
print('used, start B:',sorted(r[2] for r in R if r[2][0]=='B'),' start A:',sorted(r[2] for r in R if r[2][0]=='A'))
for f in('B2A2D2C2','B4A4D4C4','A1D2C1B1'): print('free',f,''.join(row(f)[p-25] for a,p in t.segs if a==9),'+',t.runs(t.KEY)[1])
