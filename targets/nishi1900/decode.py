"""Mechanical decoder for Japanese Legation Peking 1900 Code 1 (Nishi to Aoki).

Applies targets/nishi1900/key.tsv to transcription_img597.txt and transcription_img604.txt,
writing decryption_img597.txt and decryption_img604.txt. Every unmapped codeword is emitted
as [...] with no guessing.
"""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key():
    key = {}
    with open(HERE / 'key.tsv', encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            key[row['codeword'].strip()] = row['value'].strip()
    return key


def read_lines(path):
    lines = []
    for raw in pathlib.Path(path).read_text(encoding='utf-8').splitlines():
        s = raw.strip()
        if not s or s.startswith('#'):
            continue
        lines.append(s.split())
    return lines


def decode_doc(key, doc_id):
    src = HERE / f'transcription_{doc_id}.txt'
    lines = read_lines(src)
    out = [f'# Mechanical decryption of {doc_id} using key.tsv (unmapped codewords marked [...])']
    total = 0
    known = 0
    for idx, toks in enumerate(lines, 1):
        vals = []
        for t in toks:
            total += 1
            if t in key:
                known += 1
                vals.append(key[t])
            else:
                vals.append('[...]')
        out.append(f'L{idx:02d}: ' + ' '.join(vals))
    out.append(f'# Coverage: {known}/{total} ({100.0 * known / total:.1f}%) codewords directly mapped by key.tsv')
    dest = HERE / f'decryption_{doc_id}.txt'
    dest.write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    return known, total


def main():
    key = load_key()
    tot_k = tot_n = 0
    for doc_id in ('img597', 'img604'):
        k, n = decode_doc(key, doc_id)
        tot_k += k
        tot_n += n
        print(f'{doc_id}: {k}/{n} ({100.0 * k / n:.1f}%)')
    print(f'total: {tot_k}/{tot_n} ({100.0 * tot_k / tot_n:.1f}%)')


if __name__ == '__main__':
    main()
