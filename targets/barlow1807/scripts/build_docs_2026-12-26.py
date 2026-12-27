"""Write the full texts of 26 Dec 2026 from trans_final/, the two corrections layers, the key and reading_2026-12-26/.
Three files with the same line numbers: transcription_2026-12-26.txt (numbers), decryption_2026-12-26.txt (the key applied, nothing
edited) and reading_2026-12-26_marked.txt (every letter that the key does not give is marked). Then it reads the transcription file back,
applies the key and fails if the decryption differs.   usage (from targets/barlow1807): python scripts/build_docs_2026-12-26.py"""
import importlib.util, re, sys
sp = importlib.util.spec_from_file_location('c', 'scripts/check_2026-12-26.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
N = 8   # words per line
def clear_fixes(p, it):
    """three clear words corrected from the image (NOTES.md, 26 Dec 2026)"""
    ps = [i for i, x in enumerate(it) if x[0] == 'P']; w = [it[i][1] for i in ps]
    if p == '18': assert w.count('come') == 1; k = w.index('come'); it[ps[k]] = ['P', 'some']
    if p == '13': assert w.count('d') == 1; k = w.index('d'); it[ps[k]] = ['P', 'of']
    if p == '08': i = next(i for i in ps if it[i][1] == 'that' and it[i + 1][0] == 'C' and m.decode(it[i + 1][1]) == 'main'); it.insert(i, ['P', 'and'])
    return it
LINES = ('Lines are numbered image.line, in reading order (images 15-18, 1-14, 19, 20), the same in transcription_2026-12-26.txt, decryption_2026-12-26.txt and\n'
         'reading_2026-12-26_marked.txt; they are not the lines of the paper. Clear words are in small letters here; as written: transcription_12feb1807.txt.\n')
HEAD = 'Sir George Barlow to Thomas Grenville, Fort William, 12 February 1807. '
T = [HEAD + 'Transcription, state of 26 Dec 2026.', LINES + 'WAINUT\'s transcription with corrections_2026-12-01.tsv and corrections_2026-12-26.tsv. A run of numbers with '
     'commas is one word, closed by a stop.\nNumbers that the clerk cancelled are left out (listed in the corrections file).', '']
D = [HEAD + 'Decryption, 26 Dec 2026.', LINES + 'Unedited output of key_2026-12-26.tsv, sign by sign. <..> = cipher word, ? = sign with no value, [NNNN] = code group, <> = nulls only.', '']
R = [HEAD + 'Marked reading, 26 Dec 2026.', LINES + '<..> = cipher word. [abc] = letters that the clerk left out, supplied; {x>y} = the sign gives x, read as y; {x>} = sign left out; [NNNN=word] = code group\n'
     '(values and their sources: codes_2026-12-26.tsv); _ = two words written as one; <-> = nulls only. Running text: reading_2026-12-26.md.', '']
CODES = {c[0]: c[1] for c in m.rows('codes_2026-12-26.tsv') if c[0] != 'code'}
for p in m.PAGES + ['20']:
    it = clear_fixes(p, m.load(p))
    rd = iter(open(f'reading_2026-12-26/r{p}.txt', encoding='utf8').read().split() if p != '20' else [])
    row = []
    for k, v in it:
        if k == 'P': row.append((v, v, v)); continue
        r = next(rd); c = re.fullmatch(r'\[(\d{4})\]', r)
        row.append((','.join(v) + '.', f'<{m.decode(v)}>', f'<[{c[1]}={CODES[c[1]]}]>' if c else f'<{r}>'))
    assert next(rd, None) is None, p
    for n in range(0, len(row), N):
        for X, i in ((T, 0), (D, 1), (R, 2)): X.append(f'{p}.{n // N + 1:02d}  ' + ' '.join(x[i] for x in row[n:n + N]))
for f, X in (('transcription_2026-12-26.txt', T), ('decryption_2026-12-26.txt', D), ('reading_2026-12-26_marked.txt', R)):
    open(f, 'w', encoding='utf8').write('\n'.join(X) + '\n')
# round trip from the written files only
body = lambda f: [l.split('  ', 1) for l in open(f, encoding='utf8') if re.match(r'\d\d\.\d\d  ', l)]
t, d = body('transcription_2026-12-26.txt'), body('decryption_2026-12-26.txt'); n = 0
for (a, x), (b, y) in zip(t, d, strict=True):
    z = ' '.join(f'<{m.decode(w[:-1].split(","))}>' if w[0].isdigit() else w for w in x.split()); n += x.count('.')
    assert a == b and z == y.strip(), (a, z, y)
print(f'{len(t)} lines, {n} number runs: the key applied to the transcription gives the decryption')
