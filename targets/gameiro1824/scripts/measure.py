"""Run ONCE after the freeze. Test 1: p.3 key vs pencil on p.4 of 4298. Test 2: full 4298 key on 4316, 4296, 4297."""
import json, random, settled, lexicon
random.seed(18251825)
def toks(s): return [t for t in s.split() if t not in (',',';')]
N = 1000
# ---------- Test 1 ----------
Kp3 = json.load(open('key_p3.json'))['key']
pairs = []   # (sign, truth) for p.4 groups with agreed pencil letter
for L,s in settled.CIPHER['4298'][9:]:
    for sign,a,b in zip(toks(s), settled.G1[L], settled.G2[L]):
        if a==b and a.isalpha() and a!='X': pairs.append((sign,a))
def acc(K):
    cov = [(s,t) for s,t in pairs if s in K]
    return (sum(K[s]==t for s,t in cov)/len(cov) if cov else 0.0), len(cov)/len(pairs)
a1, c1 = acc(Kp3)
signs, vals = list(Kp3), list(Kp3.values())
null1 = []
for _ in range(N):
    v = vals[:]; random.shuffle(v); null1.append(acc(dict(zip(signs, v)))[0])
null1.sort()
T1 = dict(truth_groups=len(pairs), accuracy=round(a1,4), coverage=round(c1,4),
          null_p99=round(null1[int(0.99*N)-1],4), null_max=round(null1[-1],4),
          passed=(a1>=0.85 and c1>=0.70 and a1>null1[int(0.99*N)-1]))
# ---------- Test 2 ----------
K0 = json.load(open('key_K0.json'))['key']
LEX = lexicon.load()
def decode(K, letter):
    out, unk, n = [], 0, 0
    for L,s in settled.CIPHER[letter]:
        for t in s.split():
            if t in (',',';'): out.append(' '); continue
            n += 1
            if t in K: out.append(K[t])
            else: unk += 1          # no value in the 4298 key: dropped as a null
        out.append('')
    return ''.join(out), unk, n
def wordshare(text):
    s = text.replace(' ', '')        # the clerk's commas are only partial word breaks: segment freely
    n = len(s); best = [0]*(n+1)
    for i in range(1, n+1):
        best[i] = best[i-1]
        for j in range(max(0,i-20), i-1):
            w = s[j:i]
            if w in LEX:
                best[i] = max(best[i], best[j] + (len(w) if len(w)>=4 else 0))
    return best[n]/n if n else 0.0
res = {}
pooled_text, pooled_unk, pooled_n = '', 0, 0
for letter in ('4316','4296','4297'):
    txt, unk, n = decode(K0, letter)
    res[letter] = dict(groups=n, no_value=unk, coverage=round(1-unk/n,4), wordshare=round(wordshare(txt),4), decode=txt)
    pooled_text += txt; pooled_unk += unk; pooled_n += n
B = wordshare(pooled_text); A = 1-pooled_unk/pooled_n
signs, vals = list(K0), list(K0.values())
null2 = []
for _ in range(N):
    v = vals[:]; random.shuffle(v); K = dict(zip(signs, v))
    null2.append(wordshare(''.join(decode(K,l)[0] for l in ('4316','4296','4297'))))
null2.sort()
T2 = dict(pooled_groups=pooled_n, coverage=round(A,4), wordshare=round(B,4),
          null_p99=round(null2[int(0.99*N)-1],4), null_max=round(null2[-1],4),
          passed=(A>=0.85 and B>=0.70 and B>null2[int(0.99*N)-1]), per_letter=res)
json.dump(dict(test1=T1, test2=T2), open('RESULT_v1.json','w'), indent=1, ensure_ascii=False)
print(json.dumps(dict(test1=T1, test2={k:v for k,v in T2.items() if k!='per_letter'}), indent=1))
for l,r in res.items(): print(l, {k:v for k,v in r.items()})
