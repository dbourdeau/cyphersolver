"""Key applied to transcription.txt: decryption.txt (every letter a digit allows, and the letter chosen)."""
K = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1].split() for l in open('key.tsv', encoding='utf8') if l[0] != '#'}
W = {'formula': ['وعلي', 'النبيل', 'نفس', 'الله'], 'signature': ['رضوان', 'علي', 'صبح', 'ازل']}
S = {l.split()[0]: ''.join(g[::-1] for g in l.split()[1:]) for l in open('transcription.txt', encoding='utf8') if l[0] != '#' and l.strip()}
with open('decryption.txt', 'w', encoding='utf8', newline='\n') as f:
    f.write('# Digits in reading order (right to left on the page). digit: letters it can stand for > letter chosen. y stands for final alif maqsura.\n')
    for n, w in W.items():
        f.write(f'\n{n}\n'); s = iter(S[n])
        for x in w:
            r = []
            for c in x: d = next(s); assert c in K[d], (n, x, c, d); r.append(f'{d}:{"".join(K[d])}>{c}')
            f.write('  '.join(r) + f'   = {x}\n')
        assert next(s, None) is None
