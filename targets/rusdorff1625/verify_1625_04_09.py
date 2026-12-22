#!/usr/bin/env python3
"""Deterministic replay and verification for R0002224 00090R-00091L (London, 9/19 April 1625) using key_bellin_1625.tsv."""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent

def load_key(path):
    letters, codes = {}, {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#') or line.startswith('section\t'):
            continue
        sec, cip, val = line.split('\t')[:3]
        if sec == 'L':
            letters[int(cip)] = val
        elif sec == 'C':
            codes[int(cip)] = val
    return letters, codes

def decode_line(line, letters, codes, stats):
    def repl_word(m):
        nums = [int(x) for x in m.group(1).split()]
        out = []
        for n in nums:
            stats['letter_tokens'] += 1
            if n in letters:
                out.append(letters[n])
                stats['letter_decoded'] += 1
            else:
                out.append(f'[?{n}]')
        stats['spelled_words'] += 1
        return ''.join(out)
    def repl_code(m):
        c = int(m.group(1))
        stats['code_tokens'] += 1
        if c in codes:
            stats['code_decoded'] += 1
            return f'<{codes[c]}>'
        return f'[?{c}]'
    res = re.sub(r'\{([0-9\s]+)\}', repl_word, line)
    res = re.sub(r'\[(\d+)\]', repl_code, res)
    return res

def verify_bellin_sample(letters):
    checks = [
        ([20,32,33,57,25,66], 'bellin'),
        ([22,36,60,34,32,38], 'offres'),
        ([27,32,38,80,82], 'weser'),
        ([50,16,59,86], 'pays'),
        ([30,47,16,19,22,34,39,32], 'quatorze'),
        ([34,22,35,62], 'roys'),
        ([40,19,43,64,30,47,80,82], 'attaquer'),
    ]
    for nums, exp in checks:
        got = ''.join(letters[n] for n in nums)
        assert got == exp, f"{got} != {exp}"

def main():
    write = '--write' in sys.argv
    letters, codes = load_key(HERE / 'key_bellin_1625.tsv')
    verify_bellin_sample(letters)
    src = HERE / 'transcription_1625_04_09.txt'
    dst = HERE / 'decryption_1625_04_09.txt'
    stats = {'spelled_words': 0, 'letter_tokens': 0, 'letter_decoded': 0, 'code_tokens': 0, 'code_decoded': 0}
    out_lines = []
    for line in src.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            out_lines.append(line)
            continue
        m = re.match(r'^(\[[^\]]+\]\s*)(.*)$', line)
        if m:
            out_lines.append(m.group(1) + decode_line(m.group(2), letters, codes, stats))
        else:
            out_lines.append(line)
    text = '\n'.join(out_lines) + '\n'
    if write:
        dst.write_text(text, encoding='utf-8')
    else:
        assert dst.read_text(encoding='utf-8') == text, "decryption_1625_04_09.txt out of sync!"
    print(f"verify_1625_04_09.py PASS: {stats['spelled_words']} spelled words ({stats['letter_decoded']}/{stats['letter_tokens']} letter tokens), "
          f"{stats['code_decoded']}/{stats['code_tokens']} nomenclator tokens decoded; 72 letters + {len(codes)} glossed codes.")

if __name__ == '__main__':
    main()
