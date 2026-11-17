import random, re, sys
sys.path.insert(0, sys.argv[1])
from wordlist import is_word
txt = """Sir I have the honour to acquaint your Excellency that the Indians of this country are much displeased with the
arrival of the troops and that the French traders have used every means to incite them against us. The chiefs of the
Kickapous and Mascoutens came to me yesterday and told me they would not suffer any English to pass the river until
they had heard from their father at New Orleans. I have been obliged to keep my men within the fort and we have but
little provisions left. Pontiac is expected here every day and if he should declare against us I do not know what may
become of us. I shall send this letter by an Indian whom I can trust and beg that you will order a supply of goods
and presents as soon as possible for without them nothing can be done with these nations. I am with great respect your
most obedient humble servant"""
words=[w.lower() for w in re.findall(r"[A-Za-z]+",txt)]
L='abcdefghiklmnopqrstuvwxy'
def randinv(rng):
    l=list(L); rng.shuffle(l); m={}
    for i in range(0,24,2): m[l[i]]=l[i+1]; m[l[i+1]]=l[i]
    return m
rng=random.Random(1)
true=randinv(rng)
ct=[''.join(true.get(c,c) for c in w) for w in words]
print('true share', sum(is_word(''.join(true.get(c,c) for c in w)) for w in ct)/len(ct))
sc=[]
for k in range(1000):
    m=randinv(rng); sc.append(sum(is_word(''.join(m.get(c,'?') for c in w)) for w in ct)/len(ct))
sc.sort(); print('n',len(ct),'mean',sum(sc)/len(sc),'p99',sc[989],'max',sc[-1])
