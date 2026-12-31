"""usage: python3 compare_tables.py   (compares values.tsv with the key.tsv of the neighbouring targets)"""
import pathlib
H=pathlib.Path(__file__).resolve().parent; T=H.parents[2]
def table(p):
    r=[l.split('\t') for l in p.read_text(encoding='utf8').splitlines()]
    return {c[0].zfill(2):c[1].strip() for c in r if len(c)>1 and c[0].isdigit() and c[1].strip()}
v=table(H/'values.tsv')
for n in ('berriozabal1896 trevino1910 gomez1910 ahumada1910 aznar1910 bravo1910 castello1910 dehesa1910 delvalle1910 '
          'luque1910 martinez1910 mier1910 pimentel1910 ruiz1910 zuniga1910 hernandez1910 diaz1911').split():
    k=table(T/n/'key.tsv'); c=[x for x in v if x in k]; s=[x+'='+v[x] for x in c if k[x]==v[x]]
    print(f'{n}: {len(c)} numbers in common, {len(s)} with the same letter {s}, {len(c)-len(s)} with another; {len(v)-len(c)} absent')
