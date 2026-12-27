"""Find printed Coptic lines that score better as the reversed-nines cipher than as plain Coptic.
Usage: python ocr_cipher_score.py <folder with nt.zip> <OCR .txt files>. OCR capitals are mapped to Coptic letters; ambiguous ones get the best of two."""
import re,sys,os,html,unicodedata,zipfile,math,collections
A='αβγδεϛζηθικλμνξοπϥρστυφχψωϡϣϩϫϭϯ'
COP=dict(zip('ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡϥⲣⲥⲧⲩⲫⲭⲯⲱⳁϣϩϫϭϯ',A)); norm=lambda t:''.join(COP.get(c,'') for c in unicodedata.normalize('NFD',t.lower()))
txt=[]; z=zipfile.ZipFile(sys.argv[1]+'/nt.zip')
for n in z.namelist():
    if n.endswith('.tt'): txt+= [norm(w) for w in re.findall(r'<norm_group [^>]*?norm_group="([^"]*)"',html.unescape(z.read(n).decode('utf8')))]
S=''.join(txt); c3=collections.Counter(S[i:i+3] for i in range(len(S)-2)); c2=collections.Counter(S[i:i+2] for i in range(len(S)-1)); c1=collections.Counter(S); N=len(S)
def lp(a,b,c): return math.log(.7*(c3[a+b+c]/c2[a+b] if c2[a+b] else 0)+.2*(c2[b+c]/c1[b] if c1[b] else 0)+.09*c1[c]/N+.0003)
K={c:c for c in A}
for r in range(3): row=A[r*9:r*9+9]; K.update(zip(row,row[::-1]))
M={'A':'αλ','X':'λχα','a':'αλ','b':'β','B':'β','K':'κ','k':'κ','N':'ν','n':'πν','M':'μ','m':'μ','O':'οθ','0':'θο','o':'οθ','e':'εθ','E':'ε','6':'εθ','G':'ε','p':'ρ','P':'ρ','C':'σ','c':'σ','T':'τ','t':'τ','Y':'υ','y':'υ','H':'η','I':'ι','i':'ι','Ï':'ι','ï':'ι','J':'ι','Î':'ι','x':'χλ','q':'ϥ','Q':'θ','4':'ϥ','2':'ϩ','z':'ζϩ','Z':'ζ','D':'ω','W':'ω','w':'ω','U':'ω','S':'ξ','r':'γ','F':'γ','V':'υψ','R':'π','L':'λ','j':'χλ','f':'φψ','$':'φ','&':'θ','T':'τ','d':'ω','X.':'χ'}
def best(seq,key):
    st={('ν','ν'):0.}
    for opts in seq:
        ns={}
        for (a,b),v in st.items():
            for o in opts:
                c=key[o]; x=v+lp(a,b,c)
                if x>ns.get((b,c),-1e9): ns[(b,c)]=x
        st=ns
    return max(st.values())/len(seq)
I={c:c for c in A}; out=[]
for f in sys.argv[2:]:
    for i,l in enumerate(open(f,encoding='utf8',errors='replace').read().split('\n')):
        s=re.sub(r'\s+','',l); s=s.replace('CD','D').replace('II','n').replace('TT','n')
        if not 7<=len(s)<=60: continue
        ok=sum(ch in M for ch in s)/len(s); up=sum(ch.isupper() or ch.isdigit() or ch in 'enopqx' for ch in s)/len(s)
        if ok<.8 or up<.8: continue
        q=[M[ch] for ch in s if ch in M]
        a,b=best(q,I),best(q,K)
        if b>a+.12: b>-2.75 and len(q)>8 and out.append((round(b-a,2),round(b,2),os.path.basename(f)[:24],i+1,l.strip()[:75]))
for o in sorted(out,reverse=True)[:2500]: print(*o)
