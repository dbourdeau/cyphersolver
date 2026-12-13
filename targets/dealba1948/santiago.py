"""Compare the Santiago sheets with the graded text, keeping telegram 127 separate."""
from collections import Counter, defaultdict
import re


def collate(source, rows):
    # Positions inclusive. Each row is (first, last, code, key output, grade).
    parts = re.split(r'^\[(271|272|273a|273b|274|Form)\] ', source, flags=re.M)
    pages = dict(zip(parts[1::2], parts[2::2]))
    cipher = []
    for page, n in [('271', 103), ('272', 16)]:
        stream = [g.rstrip('?') for line in pages[page].splitlines()
                  if re.fullmatch(r'[A-Z]{5}\??(?: [A-Z]{5}\??)+', line)
                  for g in line.split()]
        assert len(stream) == n, page
        cipher.extend(stream)
    assert 'TEXTO DEL TELEGRAMA Nº 50161' in pages['273a']
    assert '\n127\n' in pages['273b'] and '\n126\n' in pages['273a']
    assert '\nMOKER.\n' in pages['273b'] and '\nMOKER\n' in pages['274']
    # Compare the lower worksheet to the separately numbered 127 on PDF p. 434.
    reply = ('PARUY PEDUS TAFUR LITAM JUKAN BECOX TAXEF RIPUK MADUN GAYAR KUROP ROTUD '
             'CAZAK CIFOS SAJUT DACIP KUROP JULUZ SIREL LUMIL FACIY FABIL LOLOR BARAP '
             'CAZAK MOKER')
    lower = [line.split(' | ')[1].replace('-', ' ') for line in pages['273b'].splitlines()
             if ' | ' in line]
    assert ' '.join(lower + ['MOKER']) == reply

    # Retain whole glosses. Abbreviations and punctuation expand as in the key.
    expand = {'SECR/REL/EXT/': 'SECRETARIA DE RELACIONES',
              'DOS PUNTOS COMILLAS': ':"', 'PUNTO': '.'}
    refs = defaultdict(dict)
    direct = {}
    for page in ('273a', '273b', '274'):
        pos = {'273a': 1, '273b': None, '274': 105}[page]
        for line in pages[page].splitlines():
            if ' | ' not in line:
                continue
            left, right = line.split(' | ')
            code = right.replace('-', '+')
            value = expand.get(left.upper(), left.upper())
            earlier = refs[code].setdefault(page, value)
            assert earlier == value
            if pos is not None:
                direct[pos] = code
                pos += 1 + code.count('+')
        assert pos == {'273a': 4, '273b': None, '274': 119}[page]

    report = ['first\tlast\tgroup\tgrade\tproposal_or_key\tfolio\tgloss\tcomparison']
    coverage = Counter()
    grades = defaultdict(Counter)
    expected = 1
    for a, b, code, value, grade in rows:
        assert a == expected and code == '+'.join(cipher[a-1:b]), (a, code)
        expected = b + 1
        if a in direct:
            at_position = direct.pop(a)
            assert at_position == code, (a, code)
            kind = 'direct'
        elif code in refs:
            kind = 'repeated code'
        elif code == 'MOKER':
            kind = 'copied without gloss'
        else:
            kind = 'no gloss'
        evidence = refs.get(code, {})
        assert len(set(evidence.values())) <= 1
        gloss = next(iter(evidence.values()), '')
        folios = ','.join(evidence) if code != 'MOKER' else '273b,274'
        n = b - a + 1
        coverage[kind] += n
        if grade != 'read':
            if not gloss:
                result = 'untested'
            elif grade == 'unread':
                result = 'new gloss'
            else:
                result = 'confirmed' if gloss == value else 'contradicted'
            grades[grade][result] += n
            kind += ' / ' + result
        if gloss and grade == 'read':
            assert value == gloss, (a, code, value, gloss)
        if grade != 'read' or gloss:
            report.append(f'{a}\t{b}\t{code}\t{grade}\t{value}\t{folios}\t{gloss}\t{kind}')
    assert expected == len(cipher) + 1 and not direct
    print('Santiago, positions in 126:', dict(coverage))
    for grade, results in grades.items():
        if grade == 'unread':
            print(grade, 'new glosses', results['new gloss'], 'unresolved', results['untested'])
        else:
            print(grade, 'confirmed', results['confirmed'], 'contradicted', results['contradicted'],
                  'untested', results['untested'])
    return '\n'.join(report) + '\n'
