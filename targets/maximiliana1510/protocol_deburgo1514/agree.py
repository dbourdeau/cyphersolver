"""Step 4 of the de Burgo 1514 blind-pack protocol (PROTOCOL.md): map each reader's transcription through the
mapper's frozen crosswalk and keep what at least two readers agree on.

usage: python agree.py out_mapped.txt reader1.txt:crosswalk1.tsv reader2.txt:crosswalk2.tsv [reader3 ...]

Reader files are in the pack's TEMPLATE.txt form ("=== C01 ===", then "L01: tokens"). A reader's label is split into
signs by the longest labels of that reader's crosswalk (greedy, left to right); a label not in the crosswalk, a row
mapped to ?, or a row of low confidence becomes '?'. Clear-script letters (CLEAR) are kept in ⟨⟩, PUNCT rows dropped.
Per crop and line, the readers' mapped groups are aligned on the first reader (difflib); a group is kept when at
least two readers give the same mapped group, else it is written as '?' signs, as many as the first reader has.
Nothing here opens key_values.tsv."""
import csv, difflib, re, sys

SEP = '·'


def load_cw(p):
    M = {}
    for r in csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'):
        k = r['key_sign'].strip()
        if r.get('confidence', '').strip() == 'low':
            k = '?'
        M[r['reader_label']] = k
    return M


def split_group(g, M):
    labs = sorted(M, key=len, reverse=True)
    out, i = [], 0
    while i < len(g):
        for L in labs:
            if L and g.startswith(L, i):
                k = M[L]
                if k == 'CLEAR':
                    out.append('⟨' + L + '⟩')
                elif k != 'PUNCT':
                    out.append(k if k else '?')
                i += len(L)
                break
        else:
            out.append('?'); i += 1
    return out


def load_reader(p, M):
    D, crop = {}, None
    for l in open(p, encoding='utf-8'):
        m = re.match(r'===\s*(C\d+)\s*===', l)
        if m:
            crop = m.group(1); continue
        m = re.match(r'(L\d+):\s*(.*)', l)
        if m and crop:
            toks = [t.rstrip('?') for t in m.group(2).split() if t not in ('[mask]', '[...]')]
            D[(crop, m.group(1))] = [SEP.join(split_group(t, M)) for t in toks if t]
    return D


def main():
    out, pairs = sys.argv[1], [a.split(':') for a in sys.argv[2:]]
    if len(pairs) < 2:
        sys.exit('need at least two readers')
    R = [load_reader(t, load_cw(c)) for t, c in pairs]
    lines = []
    for key in sorted(R[0]):
        base = R[0][key]
        votes = [[g] for g in base]
        for other in R[1:]:
            o = other.get(key, [])
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, base, o, autojunk=False).get_opcodes():
                if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
                    for i, j in zip(range(i1, i2), range(j1, j2)):
                        votes[i].append(o[j])
        kept = []
        for g, v in zip(base, votes):
            best = max(set(v), key=v.count)
            kept.append(best if v.count(best) >= 2 else SEP.join('?' for _ in g.split(SEP)))
        lines.append(f'{key[0]} {key[1]}\t' + ' '.join(kept))
    open(out, 'w', encoding='utf-8').write('# agree.py output, %d readers\n' % len(R) + '\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
