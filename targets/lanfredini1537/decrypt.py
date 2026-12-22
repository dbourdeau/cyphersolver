"""key.tsv applied to transcription.txt, nothing edited.  python decrypt.py > decryption.txt ; --check compares; --count recounts."""
import re, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8', newline='\n')


def key():
    rows = (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]
    return {r.split('\t')[0]: r.split('\t')[1] for r in rows}


def passages():
    out = {}
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln and ln[0] != '#':
            lab, s = ln.split('\t'); out.setdefault(lab.split('/')[0], []).extend(s.split())
    return out


def decrypt():
    k = key()
    return ''.join('%s\t%s\n' % (lab, ''.join(' %s ' % t if t[0] == '{' else k[t].replace('-', '') for t in s))
                   for lab, s in passages().items())


def count():
    s = [t for p in passages().values() for t in p]
    clear = [t for t in s if t[0] == '{']; cipher = [t for t in s if t[0] != '{']
    print('positions (bb = 2)', len(s) + s.count('bb'), '| cipher signs', len(cipher), '| notation', len(clear),
          '| distinct', len(set(cipher)), '| nulls', cipher.count('o') + cipher.count('i'), '| bb', cipher.count('bb'))
    text = (HERE / 'reading.md').read_text(encoding='utf-8'); total = holes = 0
    for part in text.split('\n## ')[1:]:
        w = re.sub(r'\{[^}]*\}', ' ', part.split('\n', 1)[1]).split()
        w = [x for x in w if re.search(r'\w', x)]; h = [x for x in w if '[' in x]
        print(part.split('\n')[0], len(w), h); total += len(w); holes += len(h)
    print('words', total, 'holes', holes, 'read', total - holes, round((total - holes) / total, 4))


if __name__ == '__main__':
    if '--check' in sys.argv:
        print('same' if decrypt() == (HERE / 'decryption.txt').read_text(encoding='utf-8') else 'DIFFERENT')
    elif '--count' in sys.argv:
        count()
    else:
        sys.stdout.write(decrypt())
