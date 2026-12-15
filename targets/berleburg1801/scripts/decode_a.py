"""Unedited decode of system A, line by line: python3 scripts/decode_a.py ciphertext.txt key.tsv > decryption.txt

Numbers 110-320 are letters (key.tsv, rows of kind "letter"). Every other number is a code number: triplets a,b,c
(word code, source unknown) and the bare numbers 81 and 91. Code numbers are printed as they stand, in angle quotes
<<a,b,c>>; no value from context (13,4,3 = zu, 4,13,4 = ich) is applied here: that is done, and marked, in reading.md.
143, 144, 153 and 158 are the first number of a triplet (page > 100), never letters.
"""
import re, sys

HEADS = {143, 144, 153, 158}


def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        f = line.rstrip('\n').split('\t')
        if f[0] == 'code': continue
        if len(f) > 2 and f[2] == 'letter': key[int(f[0])] = f[1]
    return key


def decode_line(s, key):
    out, code = [], []
    def flush():
        if code: out.append('‹' + ','.join(code) + '›'); code.clear()
    for m in re.finditer(r'~~\d+~~\.?|(\d+)(\?)?\s*([.,]?)', s):
        if m.group(1) is None: continue          # struck-through number: not decoded
        n, doubt, sep = int(m.group(1)), m.group(2) or '', m.group(3)
        if n >= 100 and n not in HEADS and not code:
            out.append(key.get(n, '?') + doubt)
        elif n >= 100 and n not in HEADS and code and len(code) % 3 == 0:
            flush(); out.append(key.get(n, '?') + doubt)
        else:
            code.append(str(n) + doubt)
        if sep == '.':
            flush(); out.append(' ')
    flush()
    return ''.join(out).strip()


def main(ct, kf):
    key = load_key(kf)
    print('# Unedited output of scripts/decode_a.py on ciphertext.txt with key.tsv (letters only).')
    print('# One line per cipher line; a space marks a "." of the cipher (end of word in 006-008; on 009 every number')
    print('# has a dot, so the dots are dropped there). ‹a,b,c› = code number left as written. ui = ü, u = u/v/w, i = i/j, c = c/k.')
    for line in open(ct, encoding='utf-8'):
        if line.startswith('#'):
            print(line.rstrip('\n')); continue
        if ':' not in line: continue
        lid, s = line.split(':', 1)
        if lid.startswith('009'):
            s = s.replace('.', ',')                 # 009: a dot after every number, no word division
        print(f'{lid}: {decode_line(s, key)}')


if __name__ == '__main__':
    main(*sys.argv[1:3])
