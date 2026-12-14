"""Read scans 53 and 64. Preserve every disputed digit and flag each change."""
import csv
from pathlib import Path
p = Path(__file__).resolve().parent
with (p.parent/'sunyatsen'/'tw.csv').open(encoding='utf-8') as handle:
    table = {r['code']:r['character'] for r in csv.DictReader(handle)}
def tel(n):
    return (p/('scan%d.txt'%n)).read_text(encoding='utf-8').split()
def lookup(n, groups, notes):
    out = ['position\tcode\tlookup\tnote']
    for j,g in enumerate(groups,1):
        out.append(f'{j}\t{g}\t{table[g]}\t{notes.get(j,"")}')
    print(n, ''.join(table[g] for g in groups))
    (p/('lookup%d.tsv'%n)).write_bytes(('\n'.join(out)+'\n').encode('utf-8'))
g=tel(53)
assert len(g)==17 and g[13]=='3688'
lookup(53,g,{14:'Typewritten. Pencilled 6 gives 6688 '+table['6688']})
r=''.join(tel(64))
assert len(r)==139 and r[:3]=='117' and r[27]=='?' and r[56:59]=='001'
# This reading uses two editorial adjustments. Both are exposed in the ledger.
s=r[3:27]+r[28:56]+'0'+r[56:]
assert len(s)==136 and s[124:128]=='8694'
lookup(64,[s[i:i+4] for i in range(0,len(s),4)],{
  1:'117 outside grouping, unexplained',2:'meaning unclear',3:'sense unclear',
  7:'marked raw digit 28 omitted, affecting groups 7 to 13',
  14:'zero supplied before 001, count conjectural',
  32:'literal lookup only. Changing 8694 to 0694 would give '+table['0694']})
