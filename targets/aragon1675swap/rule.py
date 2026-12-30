"""The rule of the cipher, in one function."""
S = {}
for a, b in ('tl', 'rf', 'mb', 'dp', 'cn', 'sg'): S[a] = b; S[b] = a
WHOLE = {'q3': 'que', '23i': 'vos', '231': 'vos', 'bo': '[the Cardinal]', '218': "[the King's teacher]", '74': '74', '28': '28', 's9': 's9'}
def dec(w):
    """2 = i (y, and v before e in a2er); 3 = os. A consonant is exchanged with its partner when a vowel follows; d and p also before f (= r).
    Every other consonant stays: at the end of a syllable, t or f before f, c in ch. tt = ll."""
    w = w.replace('?', '').replace('~', '').replace('[fold]', '').replace('[blot]', '').replace('[]', '')
    if w in WHOLE: return WHOLE[w]
    if w == 'a2er': return 'aver'
    w = w.replace('3', 'os'); o = ''
    for i, c in enumerate(w):
        n = w[i + 1] if i + 1 < len(w) else ''
        if c == '2': o += 'i'
        elif w[i:i + 2] == 'tt' or (c == 't' and w[i - 1:i] == 't'): o += 'l'
        elif c in S and n and (n in 'aeiou2' or (c in 'dp' and n == 'f')): o += S[c]
        else: o += c
    return o
