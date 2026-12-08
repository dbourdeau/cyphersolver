"""Build the la-recipes corpus: Latin-only blocks from recipe/antidotarium OCR texts.

python -I work/build_la_recipes.py <out.txt> <src1.txt>[*weight] ...
A block (paragraph between blank lines, after joining hyphenated line ends) is kept when Latin function words
outnumber Italian, English, Dutch, German and French ones and make up at least 12% of its tokens.
"""
import sys, re, collections

LA = set('et in ad cum de est ex vel uel ana recipe accipe fiat da detur contra item quod ut si non sed per qui quae que '
         'eius aut enim autem super cum uino vino aqua aquam tere misce coque bibat unc uncia dragma drachma partes '
         'pulvis puluis fac fiant ita sic ab sunt etiam valet ualet datur dentur pondus omnia his eo ea id'.split())
IT = set('il la di che e il lo gli della delle nel per non sono una uno degli del alla al si come piu anche questo '
         'questa quale'.split())
EN = set('the of and to is was which that with from by this be are his her it as on for an at or'.split())
NL = set('de het een ende van te met dat dit die is ende ofte men sal wort vore'.split())
DE = set('der die das und ist mit von zu den dem des ein eine nicht auch im auf'.split())
FR = set('le les des du et la un une est dans pour que qui sur au aux par pas'.split())
OTHER = [IT, EN, NL, DE, FR]


def blocks(text):
    text = re.sub(r'-\s*\n\s*', '', text)
    for b in re.split(r'\n\s*\n', text):
        b = ' '.join(b.split())
        if len(b) >= 40:
            yield b


def keep(b):
    toks = re.findall(r'[a-zA-Z]+', b.lower())
    if len(toks) < 6:
        return False
    la = sum(t in LA for t in toks)
    # 'et', 'in', 'de' are shared; count only words that are not shared with the rival list
    for other in OTHER:
        o = sum((t in other) and (t not in LA) for t in toks)
        if o >= la * 0.6 and o >= 2:
            return False
    if la / len(toks) < 0.12:
        return False
    junk = sum(1 for t in re.findall(r'\S+', b) if re.search(r'[^A-Za-z.,;:()\'\-]', t))
    return junk / max(1, len(toks)) < 0.25


def main():
    out = sys.argv[1]
    stats = []
    with open(out, 'w', encoding='utf-8') as fo:
        for spec in sys.argv[2:]:
            path, _, w = spec.partition('*')
            w = int(w or 1)
            txt = open(path, encoding='utf-8', errors='ignore').read()
            kept = [b for b in blocks(txt) if keep(b)]
            s = '\n'.join(kept) + '\n'
            for _ in range(w):
                fo.write(s)
            stats.append((path, len(txt), len(s), w))
    for p, a, b, w in stats:
        print('%-70s in %8d  kept %8d  x%d' % (p[-70:], a, b, w))


if __name__ == '__main__':
    main()
