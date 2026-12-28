import re,collections,glob,unicodedata,os
# run in a folder that holds frange_conv.txt (O. Frange vol. 1 as text, Coptic letters restored) and pdf/*.txt (about 30 editions as text)
v={}
for r,b in (('ⲁⲃⲅⲇⲉⲋⲍⲏⲑ',1),('ⲓⲕⲗⲙⲛⲝⲟⲡϥ',10),('ⲣⲥⲧⲩⲫⲭⲯⲱ',100)):
    for i,c in enumerate(r): v[c]=(i+1)*b
def norm(t): return ''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)).lower()
N=collections.Counter();W=collections.Counter()
for f in ['frange_conv.txt']+glob.glob('pdf/*.txt'):
    if 'halshs-03328994' in f: continue
    t=norm(open(f,encoding='utf8',errors='replace').read())
    if 'ⲛⲟⲩⲧⲉ' not in t: continue
    for m in re.finditer(r'(?:ⲁⲛⲟⲕ|ⲁⲡⲁ|ⲥⲟⲛ|ϩⲓⲧⲛ|ϩⲓⲧⲟⲟⲧϥ ⲛ|ⲡϣⲉ ⲛ?|ⲡϣⲉⲛ|ϣⲏⲣⲉ ⲛ|ⲙⲁⲕⲁⲣⲓⲟⲥ|ⲡⲣⲉⲥⲃ\S*|ⲇⲓⲁⲕ\S*|ⲙⲟⲛⲟⲭ\S*|ϣⲓⲛⲉ ⲉ|ⲙⲛ ⲡⲁⲥⲟⲛ|ⲙⲡⲁⲥⲟⲛ)\s*([ⲁ-ⲱϣ-ϯϥ]{3,})',t): N[m.group(1)]+=1
    for m in re.finditer(r'^\s*([ⲁ-ⲱϣ-ϯϥ]{3,})\s*(?:\(.*?\))?\s+\d+[ab]?\.\d',t,re.M): N[m.group(1)]+=1
s=lambda x:sum(v[c] for c in x)
C=[x for x in N if all(c in v for c in x)]
print(sum(N.values()),'places',len(N),'distinct',len(C),'with a value')
print('671:',[x for x in C if s(x)==671])
h=collections.Counter(s(x) for x in C);print('names per value 500-900',round(sum(h[i] for i in range(500,901))/401,3))
print('3-5 letters:',len([x for x in C if len(x)<=5]),'near',[(x,s(x)) for x in C if len(x)<=5 and 660<s(x)<685])
print(' '.join(f'{x}:{n}' for x,n in N.most_common(60)))
