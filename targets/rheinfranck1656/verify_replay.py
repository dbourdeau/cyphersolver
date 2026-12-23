#!/usr/bin/env python3
"""Deterministic replay and verification for targets/rheinfranck1656/ (catalogue #5502)."""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent

def load_key(path):
    letters = {}
    openers = {}
    codes = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split('\t')
        if parts[0] == 'section':
            continue
        sec, cip, val = parts[0], parts[1], parts[2]
        if sec == 'N':
            letters[int(cip)] = val
        elif sec == 'opener':
            openers[int(cip)] = int(val.split('=')[1])
        elif sec == 'C':
            codes[int(cip)] = val
    return letters, openers, codes

def decode_line(line, letters, openers, codes):
    stats = {'spelled_words': 0, 'spelled_tokens': 0, 'codes_total': 0, 'codes_decoded': 0}
    def repl_word(m):
        op = int(m.group(1))
        nums = [int(x) for x in m.group(2).split()]
        k = openers[op]
        out = []
        for n in nums:
            rank = n - k
            assert rank in letters, f"Out-of-range rank {rank} (op={op}, n={n})"
            out.append(letters[rank])
        stats['spelled_words'] += 1
        stats['spelled_tokens'] += 1 + len(nums)
        return ''.join(out)
    def repl_code(m):
        c = int(m.group(1))
        stats['codes_total'] += 1
        if c in codes:
            stats['codes_decoded'] += 1
            return f'<{codes[c]}>'
        return f'[?{c}]'
    res = re.sub(r'\{(\d+):\s*([0-9\s]+)\}', repl_word, line)
    res = re.sub(r'\[(\d+)\]', repl_code, res)
    return res, stats

def replay_file(src_path, dst_path, letters, openers, codes, write=False):
    out_lines = []
    tot = {'spelled_words': 0, 'spelled_tokens': 0, 'codes_total': 0, 'codes_decoded': 0}
    for line in src_path.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            out_lines.append(line)
            continue
        # split leading line tag like [L02]
        m = re.match(r'^(\[[^\]]+\]\s*)(.*)$', line)
        if m:
            prefix, body = m.group(1), m.group(2)
            dec, st = decode_line(body, letters, openers, codes)
            out_lines.append(prefix + dec)
            for k in tot:
                tot[k] += st[k]
        else:
            out_lines.append(line)
    text = '\n'.join(out_lines) + '\n'
    if write:
        dst_path.write_text(text, encoding='utf-8')
    else:
        existing = dst_path.read_text(encoding='utf-8')
        assert existing == text, f"Mismatch in {dst_path.name}"
    return tot

def verify_crib_48902534(letters, openers):
    cribs = [
        (6, [10,15,23,11,9,25,11,26,23,24], 'directeurs'),
        (6, [11,22,26,15,21,15,23,11,19], 'equipiren'),
        (6, [8,23,7,19,10,11,19,8,26,23,13], 'brandenburg'),
        (6, [12,26,23,19,15,23,11,25], 'furniret'),
        (6, [27,11,23,8,11,19], 'werben'),
        (6, [18,7,19], 'man'),
        (6, [12,20,19,10], 'fond'),
        (6, [27,15,19,25,11,23], 'winter'),
        (6, [7,24,24,15,24,25,15,23,11,19], 'assistiren'),
    ]
    for op, nums, expected in cribs:
        k = openers[op]
        got = ''.join(letters[n - k] for n in nums)
        assert got == expected, f"Crib mismatch: {got} != {expected}"
    return len(cribs)

def main():
    write = '--write' in sys.argv
    letters, openers, codes = load_key(HERE / 'key.tsv')
    n_crib = verify_crib_48902534(letters, openers)
    s1 = replay_file(HERE / 'transcription_5502.txt', HERE / 'decryption_5502.txt', letters, openers, codes, write=write)
    s2 = replay_file(HERE / 'transcription_ps_1656_04_04.txt', HERE / 'decryption_ps_1656_04_04.txt', letters, openers, codes, write=write)
    print(f"verify_replay.py PASS: crib_48902534={n_crib}/9; "
          f"#5502_7Mar: {s1['codes_decoded']}/{s1['codes_total']} codes; "
          f"PS_4Apr: {s2['spelled_words']}/11 spelled words ({s2['spelled_tokens']} tokens) + {s2['codes_decoded']}/{s2['codes_total']} codes.")

if __name__ == '__main__':
    main()
