"""Spelling variants of the four living creatures (and the numbers with one confused digit letter) against positions 9-12."""
import sys,itertools,collections
sys.stdout.reconfigure(encoding='utf8')
V=dict(zip('αβγδεϛζηθικλμνξοπϙρστυφχψωϡ',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800,900])); 
V['ς']=200
val=lambda w:sum(V[c] for c in w)
def gen(slots): return {''.join(p) for p in itertools.product(*slots)}
P=['π','φ','β','ππ','πε','']; A=['α','ε','η','ο']
S={'paramara':gen([['π','φ','β'],A,['ρ','ρρ'],A,['μ','μμ'],['α','ε','η','ο','ου'],['ρ','ρρ'],['α','ε','η','ας','αν','ατα']]),
 'psourouthion':gen([['ψ','ζ','σ','πσ'],['ου','ο','ω','υ','ε','α'],['ρ','ρρ',''],['ου','ο','ω','υ','ε',''],['θ','τ','δ'],['ι','ει','η','ε',''],['ων','ον','ω','ιων','ος','ουν','αν']]),
 'meliton':gen([['','π','πε'],['μ'],['ε','η','ι','α'],['λ','ρ'],['ι','ει','η','ε'],['τ','δ','θ'],['ων','ον','ω','ιων','ουν','ος']]),
 'akramata':gen([['','πετ','πετρ','τετρ','τετ'],['α','ε',''],['κ','γ','χ','κκ'],['ρ'],['α','ε'],['μ','μμ'],['α','ε','ο'],['τ','ττ','δ','θ'],['α','ε','ων','ος','ας','ου','ω','αν','ον','']])}
for n in (523,502,724,1014,324,2439,2539,1235,1239):
    print(n,{k:sorted(w for w in s if val(w)==n)[:12] for k,s in S.items()})
for k,s in S.items(): 
    v={val(w) for w in s}; print(k,len(s),'spellings',len(v),'values, range',min(v),max(v))
