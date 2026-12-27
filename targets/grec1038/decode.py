"""Apply key.tsv to cipher.txt: prints the reading, writes decrypt.txt and validation.tsv."""
import pathlib, re, collections
H = pathlib.Path(__file__).resolve().parent
key = {l.split('\t')[0]: l.split('\t')[1] for l in (H/'key.tsv').read_text(encoding='utf8').splitlines() if l and l[0] != '#'}
vow = set('a3ncgd'); out = []; val = []; groups = []; signs = collections.Counter(); bad = []
for l in (H/'cipher.txt').read_text(encoding='utf8').splitlines():
    if not l or l[0] == '#': continue
    ref, *gs = l.split(); r = []
    for g in gs:
        s = ''
        for part in re.findall(r'\{.*?\}|.', g):
            if part[0] == '{': s += part; val.append('{}\t?'); continue   # clear letters: a gap for the test
            s += key.get(part, '?'); signs[part] += 1; val.append(f"{part}\t{key.get(part, '?')}")
        body = re.sub(r'\{.*?\}', '', g)
        if body and '{' not in g and '?' not in g:
            groups.append(body)
            if not re.fullmatch(r'[^a3ncgd]{0,2}[a3ncgd][^a3ncgd]?', body): bad.append((ref, body))
        r.append(s)
    out.append(ref + ' ' + ' '.join(r))
(H/'decrypt.txt').write_text('\n'.join(out) + '\n', encoding='utf8')
(H/'validation.tsv').write_text('# model: el-phonetic\n# source: cipher.txt with key.tsv (decode.py)\n# note: token {} = ordinary Greek letters standing inside a cipher passage, left out of the test as a gap\n' + '\n'.join(val) + '\n', encoding='utf8')
print('\n'.join(out)); n = sum(signs.values())
print('signs', n, 'types', len(signs) - ('?' in signs), 'unread', signs['?'], 'groups', len(groups), 'not C(C)V(C):', bad)
