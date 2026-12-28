# Apply each held key to the frozen copy of Barocci 115 f. 181v lines 7-8 (data/barocci115_f181v_lines.tsv).
# Each key is given as: sign code -> letters whose key shape matches that sign by eye (judged sign by sign on the native crops,
# AFTER the copy was frozen). '?' = no shape in that key matches; a value with '?' is a loose match. For the alphabets made of
# plain letters (B, Latin C) a line letter is also read as that letter's form in the alphabet (Latin P = π, X = ξ).
# Output: data/barocci115_key_trials.txt
import csv, sys, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
F = os.path.join(D, 'barocci115_f181v_lines.tsv')
rows = [r for r in csv.reader(open(F, encoding='utf-8'), delimiter='\t') if r and not r[0].startswith('#') and r[0] != 'line']
signs = [(r[0], int(r[1]), r[2]) for r in rows if r[3].startswith('sign')]

# The four alphabets of f. 181v (own reading of the native crops, label taken as preceding its alphabet):
# A (no label on the page; 'Ellenika' in Coxe): ꙍ ɵ L ∂ ϶ ≈ G ⊚ ı ꝁ λ ⁜ ʌ ≡ o ⊥⊥ ꞩ ɔ ~ ɤ c )( ‡ 6ð
# B ('σμυριν(ά)?'): ɑ h δ ε Z h ϴ ч ʟ ∠ m h ʒ o q ꞃ Σ ϭ u F χ ‡ ⌒  (23 signs; one of β/γ missing)
# C ('Ῥωμαϊκά', Latin letters): Λ b ʎ δ̄ E ч h σ ι C L m h(N) χ(X) o ρ(P) R S T V F Ж ~ o
# D ('Ἱερογλυφικά'): Ѧ ℯ ∠ б ε ʒ Γ σ ⊖ ‡ √ | ε ⋈ ɤ c шш R б ϭ λ ¢ χ ‡ ω
KEYS = {
 'A_181v': {'PI':'π?(A π=⊥⊥, not plain π)','ANG':'?','KDIAM':'?','EPSCAP':'?','GAMV':'υ','XI':'ξ?(≡ no)','LAMH':'λ/ν','OMEGA':'?',
            'RHOARC':'ρ?','NINE':'ρ(ꞩ)?','BSIX':'ω(6ð)?','REVC':'σ','PHI':'?','CHILOOP':'χ?','CROSS2':'ψ','O8':'ω(6ð)',
            'LOOPLAM':'λ','CHIBAR':'?','DELTA':'δ(∂)','EPS':'?','RHO':'?','TWOLOOP':'α(ꙍ)',
            'DOPEN':'δ(∂)','GAMR':'γ?(L turned)','SLASH':'?','OSTEM':'?','ARCHIN':'?','HOOK':'?','CIRC':'θ(⊚)','OMEGAL':'?',
            'XITALL':'?','DUNC':'δ?','ETA':'η?(G)','PI3':'π(⊥⊥)?','DLOOP':'δ','CURLX':'ψ?','ZSTROKE':'?','QOPPA':'?','DELTAL':'δ','THREE':'ε(϶)'},
 'B_181v': {'PI':'?','ANG':'κ','KDIAM':'?','EPSCAP':'ε','GAMV':'?','XI':'ν(ʒ)','LAMH':'?','OMEGA':'?','RHOARC':'ρ','NINE':'π(q)',
            'BSIX':'τ(ϭ)','REVC':'?','PHI':'?','CHILOOP':'χ','CROSS2':'ψ','O8':'?','LOOPLAM':'?','CHIBAR':'χ','DELTA':'δ','EPS':'ε','RHO':'ρ',
            'TWOLOOP':'?','DOPEN':'δ?','GAMR':'?','SLASH':'?','OSTEM':'?','ARCHIN':'ω(⌒)?','HOOK':'?','CIRC':'θ(ϴ)?','OMEGAL':'?',
            'XITALL':'ξ(ʒ)','DUNC':'α?','ETA':'η/ζ/μ/β (h)','PI3':'λ(m)?','DLOOP':'δ','CURLX':'ψ(‡)?','ZSTROKE':'?','QOPPA':'?','DELTAL':'δ','THREE':'ξ?'},
 'C_181v': {'PI':'?','ANG':'?','KDIAM':'?','EPSCAP':'ε(E)','GAMV':'γ(ʎ)?','XI':'?','LAMH':'α(Λ)?','OMEGA':'?','RHOARC':'π(P)?','NINE':'?',
            'BSIX':'β(b)?','REVC':'?','PHI':'φ(F)?','CHILOOP':'ξ(X)','CROSS2':'?','O8':'?','LOOPLAM':'α(Λ)?','CHIBAR':'ξ(X)','DELTA':'δ','EPS':'ε',
            'RHO':'π(P)','TWOLOOP':'?','DOPEN':'δ?','GAMR':'?','SLASH':'?','OSTEM':'?','ARCHIN':'?','HOOK':'?','CIRC':'?','OMEGAL':'?',
            'XITALL':'σ(S)?','DUNC':'δ?','ETA':'η/ν (h)','PI3':'μ(m)?','DLOOP':'δ','CURLX':'?','ZSTROKE':'?','QOPPA':'?','DELTAL':'δ','THREE':'?'},
 'D_181v': {'PI':'π?(шш)','ANG':'γ','KDIAM':'ν','EPSCAP':'ε/μ','GAMV':'ξ','XI':'ζ','LAMH':'υ','OMEGA':'ω','RHOARC':'ρ','NINE':'σ(6 turned)?',
            'BSIX':'δ/σ(б) or τ(ϭ)','REVC':'ο(c mirrored)?','PHI':'φ','CHILOOP':'χ','CROSS2':'κ/ψ','O8':'ω?','LOOPLAM':'υ?','CHIBAR':'χ','DELTA':'?',
            'EPS':'ε/μ','RHO':'?','TWOLOOP':'?','DOPEN':'?','GAMR':'η(Γ)','SLASH':'?','OSTEM':'?','ARCHIN':'π?(шш)','HOOK':'?','CIRC':'?',
            'OMEGAL':'ω','XITALL':'ζ','DUNC':'τ(ϭ)?','ETA':'?','PI3':'π(шш)','DLOOP':'τ(ϭ)?','CURLX':'κ/ψ(‡)','ZSTROKE':'?','QOPPA':'?','DELTAL':'?','THREE':'ζ?'},
 'Barocci118': {'PI':'?','ANG':'κ(<)','KDIAM':'?','EPSCAP':'?','GAMV':'?','XI':'?','LAMH':'χ(λ)','OMEGA':'?','RHOARC':'?','NINE':'?',
            'BSIX':'ρ(6)/β','REVC':'?','PHI':'φ','CHILOOP':'λ(X)','CROSS2':'?','O8':'?','LOOPLAM':'χ(λ)?','CHIBAR':'λ(X)','DELTA':'?','EPS':'?',
            'RHO':'?','TWOLOOP':'?','DOPEN':'β(ϭ)?','GAMR':'γ(7)?','SLASH':'?','OSTEM':'ρ(6)','ARCHIN':'υ(∩)','HOOK':'ν?','CIRC':'θ(ʘ)?','OMEGAL':'μ(ɯ)?',
            'XITALL':'δ(S)','DUNC':'?','ETA':'?','PI3':'?','DLOOP':'?','CURLX':'ζ(ǂ)?','ZSTROKE':'?','QOPPA':'?','DELTAL':'?','THREE':'?'},
 'barocci122': {'PI':'?','ANG':'γ(L)?','KDIAM':'?','EPSCAP':'?','GAMV':'?','XI':'?','LAMH':'?','OMEGA':'?','RHOARC':'?','NINE':'ε(q)',
            'BSIX':'β(8)/ρ(b)','REVC':'σ(C mirrored)?','PHI':'?','CHILOOP':'χ','CROSS2':'?','O8':'β(8)','LOOPLAM':'?','CHIBAR':'χ','DELTA':'?','EPS':'?',
            'RHO':'?','TWOLOOP':'?','DOPEN':'?','GAMR':'?','SLASH':'?','OSTEM':'ρ(b)?','ARCHIN':'υ(n)','HOOK':'?','CIRC':'?','OMEGAL':'μ(M)?',
            'XITALL':'ι(S)','DUNC':'?','ETA':'υ(n)?','PI3':'?','DLOOP':'?','CURLX':'?','ZSTROKE':'?','QOPPA':'?','DELTAL':'?','THREE':'?'},
 'Barocci50': {'PI':'ψ(⊓⊓)?','ANG':'?','KDIAM':'?','EPSCAP':'?','GAMV':'?','XI':'?','LAMH':'υ(ʌ)?','OMEGA':'ω/β(ш)','RHOARC':'?','NINE':'?',
            'BSIX':'?','REVC':'ο(ɔ)','PHI':'?','CHILOOP':'λ(X)','CROSS2':'η(+)','O8':'ζ(8)?','LOOPLAM':'?','CHIBAR':'λ(X)','DELTA':'φ(δ)','EPS':'?',
            'RHO':'?','TWOLOOP':'?','DOPEN':'θ(Ə)?','GAMR':'π(Ր)?','SLASH':'?','OSTEM':'?','ARCHIN':'σ(∩)','HOOK':'?','CIRC':'?','OMEGAL':'ω(ш)?',
            'XITALL':'?','DUNC':'ρ(ɒ|)?','ETA':'α(h)','PI3':'ψ(⊓⊓)?','DLOOP':'φ(δ)','CURLX':'η(+)?','ZSTROKE':'?','QOPPA':'?','DELTAL':'φ(δ)','THREE':'ξ(ə)?'},
 'Grec1038': {'PI':'π(⊥⊥)?','ANG':'?','KDIAM':'?','EPSCAP':'?','GAMV':'?','XI':'?','LAMH':'?','OMEGA':'?','RHOARC':'?','NINE':'?',
            'BSIX':'β/ρ(b)','REVC':'ο(c)?','PHI':'φ?','CHILOOP':'?','CROSS2':'τ?','O8':'σ(ring+bar)?','LOOPLAM':'?','CHIBAR':'?','DELTA':'?','EPS':'ε(3)?',
            'RHO':'?','TWOLOOP':'α(ring+arch)?','DOPEN':'?','GAMR':'λ(upright+bar)?','SLASH':'?','OSTEM':'?','ARCHIN':'ι(n)?','HOOK':'?','CIRC':'?','OMEGAL':'?',
            'XITALL':'ζ(long zeta)','DUNC':'?','ETA':'?','PI3':'μ(mu+stroke)?','DLOOP':'?','CURLX':'τ?','ZSTROKE':'ε(3)?','QOPPA':'?','DELTAL':'?','THREE':'ε(3)'},
}
# ΑΘΒΗ exchange and the numeral-doubling code apply to plain Greek letters: read the plain-letter shapes.
PLAIN = {'PI':'π','LOOPLAM':'λ','CHIBAR':'χ','DELTA':'δ','CHILOOP':'χ','EPS':'ε','RHO':'ρ','TWOLOOP':'σο','EPSCAP':'ε','GAMV':'γ','XI':'ξ',
         'LAMH':'λ','OMEGA':'ω','RHOARC':'ρ','NINE':'ϙ','BSIX':'β','REVC':'?','PHI':'φ','CROSS2':'+','O8':'ου','ANG':'?','KDIAM':'?',
         'DOPEN':'δ','GAMR':'γ','SLASH':'/','OSTEM':'?','ARCHIN':'?','HOOK':'ϛ','CIRC':'?','OMEGAL':'ω','XITALL':'ξ','DUNC':'δ','ETA':'η',
         'PI3':'π','DLOOP':'δ','CURLX':'?','ZSTROKE':'ϡ','QOPPA':'ϙ','DELTAL':'δ','THREE':'?'}
ATHBH = {}
for grp in ('αβγδεϛζηθ','ικλμνξοπϙ','ρστυφχψωϡ'):
    for i,c in enumerate(grp): ATHBH[c] = grp[8-i]
out = []
for name, k in list(KEYS.items()):
    for L in '78':
        seq = [k.get(code,'?') for (l,n,code) in signs if l==L]
        hit = sum(1 for s in seq if not s.startswith('?'))
        out.append(f'{name:11s} L{L} [{hit}/{len(seq)} signs have a matching shape]: ' + ' '.join(seq))
for L in '78':
    pl = [PLAIN[code] for (l,n,code) in signs if l==L]
    out.append(f'plain       L{L}: ' + ' '.join(pl))
    out.append(f'ΑΘΒΗ        L{L}: ' + ' '.join(''.join(ATHBH.get(c,c) for c in p) for p in pl))
open(os.path.join(D, 'barocci115_key_trials.txt'),'w',encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join(out))
