#!/usr/bin/env python3
"""Write the name for its five signs in the eleven places of Elias Mann's diary, 1798.

    python targets/mann1798/decode.py            write decryption/ and reading/
    python targets/mann1798/decode.py --check    fail if those files differ from what the key gives
"""
import csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
KEY = {r['sign']: r['letter'] for r in csv.DictReader(open(D / 'key.tsv', encoding='utf-8'), delimiter='\t')}
HEAD = '''# 1798: reading

<!-- ‹...› in code; the rest is in clear, in his spelling. For five entries only the date and the name are given. -->
<!-- "to many": too many. "videre": Latin, to see. "P. et Virginia": the novel Paul and Virginia. -->

'''


def main():
    lines = [l.rstrip('\n') for l in open(D / 'ct' / '1798.txt', encoding='utf-8') if l[0] != '#']
    dec = [re.sub(r'\{([^}]*)\}', lambda m: '<' + ''.join(KEY[t] for t in m[1].split()) + '>', l) for l in lines]
    names = re.findall(r'<(\w+)>', '\n'.join(dec))
    read = []
    for l in dec:
        when, text = l.split(': ', 1)
        text = re.sub(r'<(\w)(\w+)>', lambda m: f'‹{m[1]}{m[2].lower()}›', text)
        read.append(f'### {when.split(",")[0]}\n\n' + text.replace(' [...]', '.') + '\n')
    out = {'decryption/1798.txt': '# 1798: decryption. The unedited output of key.tsv. <...> = from the signs; the rest is in clear.\n\n' + '\n'.join(dec) + '\n',
           'reading/1798.md': HEAD + '\n'.join(read)}
    bad = []
    for f, t in out.items():
        p = D / f
        if '--check' in sys.argv: bad += [f] if not p.exists() or p.read_text(encoding='utf-8') != t else []
        else: p.write_text(t, encoding='utf-8')
    print(f'{len(names)} places, {names.count("KEZIA")} read; {sum(map(len, names))} signs, {len(KEY)} different')
    if bad: sys.exit('differs: ' + ', '.join(bad))


if __name__ == '__main__': main()
