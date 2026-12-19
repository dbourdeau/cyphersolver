"""Verify the two 15 March copies independently of the repository vig function."""
from pathlib import Path
from re import findall

KEY = 'COMERETRIBUTION'
texts = Path(__file__).with_name('lee.md').read_text().split('## Transcription')[1:3]


def groups(section):
    # Only indented manuscript lines, ignoring isolated capital initials.
    return [word for line in section.splitlines() if line.startswith('    ')
            for word in findall(r'\b[A-Z]{3,}\b', line) if word != 'AAG']


def apply(s, key=KEY, phase=0, direction=-1):
    return ''.join(chr(65 + (ord(c)-65 + direction*(ord(key[(i+phase)%len(key)])-65)) % 26)
                   for i, c in enumerate(s))


def verify(words, plain):
    cipher = ''.join(words)
    assert apply(cipher) == plain
    assert apply(plain, direction=1) == cipher
    print(len(cipher), 'letters')
    i = 0
    for word in words:
        print(i, word, apply(word, phase=i))
        i += len(word)
    for k in (KEY, 'COMPLETEVICTORY', 'MANCHESTERBLUFF', 'THENAVYOURPRIDE', 'RALLYTOTHEFRONT'):
        print(k, [sum(a == b for a, b in zip(apply(cipher, k, offset), plain)) for offset in range(len(k))])
    return cipher


if __name__ == '__main__':
    shared = 'GARRISONFULLTENFOURTOSIXMONTHSSUPPLIES'
    lower = verify(groups(texts[0]), shared + 'SEVENTHOUSAND')
    upper = verify(groups(texts[1]), shared)
    assert lower[:38] == upper and len(lower) == 51
    print('E/E alternative', apply('NVEEBSA', phase=8))
