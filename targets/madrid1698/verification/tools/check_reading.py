# Compares the italic words of reading/letter.md with the key output, letter by letter.
import re,sys,unicodedata,difflib
T=sys.argv[1]
d=''.join(''.join(re.findall(r'\{([^}]*)\}',l)) for l in open(T+'/decryption/letter.txt',encoding='utf-8') if l[0]!='#').replace('-','')
r=open(T+'/reading/letter.md',encoding='utf-8').read().split('A Madrid',1)[1]
it=''.join(re.sub(r'\{\+.\}','',x) for x in re.findall(r'\*([^*]*)\*',r))
it=re.sub('[^a-z?]','',''.join(c for c in unicodedata.normalize('NFD',it.lower()) if not unicodedata.combining(c)))
print(len(d),len(it))
for o,i,j,p,q in difflib.SequenceMatcher(None,d,it,autojunk=False).get_opcodes():
    if o!='equal':print(o,repr(d[max(0,i-12):i]),'key',repr(d[i:j]),'reading',repr(it[p:q]))
