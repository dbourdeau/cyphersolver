"""Key v1: every sign's value taken from the full reading of all four letters (settled.py + reading.py), with the
number of occurrences, the letters it occurs in, and any occurrence that disagrees. Writes key_v1.tsv and decode_v1.txt."""
import collections, settled, reading
def toks(s): return [t for t in s.split() if t not in (',',';')]
occ = collections.defaultdict(list)
for let, lines in settled.CIPHER.items():
    for L,s in lines:
        for i,(sign,ch) in enumerate(zip(toks(s), reading.R[let][L])):
            occ[sign].append((let, L, i+1, ch))
K0 = __import__('json').load(open('key_K0.json'))['key']
rows = []
for sign, lst in occ.items():
    c = collections.Counter(ch for *_, ch in lst)
    val, n = c.most_common(1)[0]
    name = {'0':'null','~':'- (nasal mark after -ao: adds no letter)','?':'unread'}.get(val, val)
    other = [f"{l} {L} g{i}={ch}" for l,L,i,ch in lst if ch!=val]
    rows.append((sign, name, len(lst), ' '.join(sorted({l for l,*_ in lst})), K0.get(sign,''), '; '.join(other)))
rows.sort(key=lambda r:(r[1], r[0]))
with open('key_v1.tsv','w') as f:
    f.write('sign\tvalue\toccurrences\tletters\tvalue_in_frozen_4298_key\texceptions\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
K1 = {r[0]:r[1] for r in rows}
with open('decode_v1.txt','w') as f:
    for let, lines in settled.CIPHER.items():
        f.write(f'# {let}\n')
        for L,s in lines:
            out=[]
            for t in s.split():
                if t in (',',';'): out.append(t); continue
                v = K1[t]; out.append({'null':'·','- (nasal mark after -ao: adds no letter)':'~','unread':'?'}.get(v, v))
            f.write(f'{L}: '+' '.join(out).replace(' ,',',').replace(' ;',';')+'\n')
print(len(rows),'signs'); 
