"""Apply key_code75.tsv to transcription_tel205.txt .. transcription_tel209.txt and write decryption_telNNN.txt.

Unedited key output: a group in the key takes its value; a run of groups listed together in the key (e.g. the four
groups of Chengchiatung) takes that entry; a five-figure group not in the key is prefix figure + four-figure base
(0 plural, 1-6 der die das dem den des, 7 zu, 8 past participle, 9 und); anything else stays [group].
Standard library only:  python decode_code75.py
"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
PRE = {'0': '(plural)', '1': 'der', '2': 'die', '3': 'das', '4': 'dem', '5': 'den', '6': 'des', '7': 'zu',
       '8': '(participle)', '9': 'und'}
SPAN = {205: 0, 206: 147, 207: 277, 208: 339, 209: 425}


def load_key():
    key = {}
    for line in (HERE / 'key_code75.tsv').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or line.startswith('group\t') or not line.strip(): continue
        g, v = line.split('\t')[:2]
        key[g] = v
    return key


def decode(groups, key):
    multi = [k for k in key if ' ' in k]
    out, i = [], 0
    while i < len(groups):
        hit = next((k for k in multi if groups[i:i + len(k.split())] == k.split()), None)
        if hit:
            n = len(hit.split())
            out += [f'{key[hit]} ({j + 1}/{n})' for j in range(n)]
            i += n; continue
        g = groups[i]
        out.append(key[g] if g in key else f'{PRE[g[0]]}+{key[g[1:]]}' if len(g) == 5 and g[1:] in key else f'[{g}]')
        i += 1
    return out


def main():
    key = load_key()
    for n, a in SPAN.items():
        g = [w for l in (HERE / f'transcription_tel{n}.txt').read_text(encoding='utf-8').splitlines()
             if not l.startswith('#') for w in l.split()]
        v = decode(g, key)
        lines = [f'# Telegram No. {n}: decryption line by line, the unedited output of key_code75.tsv applied to transcription_tel{n}.txt.',
                 '# Each line: group numbers | groups | value of each group. A five-figure group not in the key is read as prefix + base group',
                 '# (0 plural, 1-6 der die das dem den des, 7 zu, 8 past participle, 9 und). [nnnn] = no value in the key.']
        for i in range(0, len(g), 10):
            lines.append(f'{a + i:3d}-{a + min(i + 10, len(g)) - 1:3d} | {" ".join(g[i:i + 10])} | {"; ".join(v[i:i + 10])}')
        (HERE / f'decryption_tel{n}.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
        print(n, len(g), 'groups,', sum(x.startswith('[') for x in v), 'without a value')


if __name__ == '__main__':
    main()
