"""Apply key.tsv to transcription.txt letter by letter, nothing corrected.

    python targets/roncho1546/decode.py            # print the decryption
    python targets/roncho1546/decode.py --write    # also write decryption.txt

Case is kept; u/v and i/j are one letter each (a cipher v is read as u, a cipher j as i).
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key():
    key = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        c, p = line.split('\t')[:2]
        key[c.strip()] = p.strip()
    return key


def passages():
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        lab, rest = line.split(None, 1)
        out.append((lab, rest.split()))
    return out


def letter(ch, key):
    low = ch.lower()
    low = {'v': 'u', 'j': 'i'}.get(low, low)
    val = key.get(low, low)
    return val.upper() if ch.isupper() else val


def word(w, key):
    return ''.join(letter(ch, key) for ch in w)


def main():
    key = load_key()
    lines = ['# roncho1546 decryption: key.tsv applied to transcription.txt by decode.py, letter by letter, nothing corrected.',
             '# Cipher words only, in the order of transcription.txt; the clear words between them are in reading_la.md.']
    for lab, words in passages():
        lines.append(lab + ' ' + ' '.join(word(w, key) for w in words))
    text = '\n'.join(lines) + '\n'
    sys.stdout.write(text)
    if '--write' in sys.argv:
        open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8', newline='\n').write(text)


if __name__ == '__main__':
    main()
