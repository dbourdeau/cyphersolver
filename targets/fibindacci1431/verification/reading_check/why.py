"""Why docs/_check_reading.py does not call these readings "readable": the same score after one cause at a time is taken away.
Control: the clear text of R3764, page 1, lines 3-19 (same writer and day), scored in the same way.
usage (from the repository root): python -B targets/fibindacci1431/verification/reading_check/why.py"""
import importlib.util, pathlib, re, sys
ROOT = pathlib.Path.cwd(); T = ROOT / 'targets' / 'fibindacci1431'; sys.path.insert(0, str(ROOT / 'docs'))
sp = importlib.util.spec_from_file_location('cr', ROOT / 'docs' / '_check_reading.py'); c = importlib.util.module_from_spec(sp); sp.loader.exec_module(c)
# old spellings in the list-unknown words -> a spelling the list may know (only for the last step)
MODERN = {'dugiento': 'dugento', 'pregiovi': 'pregovi', 'provedeso': 'provvedesse', 'anderebe': 'anderebbe', 'nicisità': 'necessità', 'doveresto': 'dovreste', 'mandianlo': 'mandiamolo', 'conpagno': 'compagno', 'mencione': 'menzione', 'intencione': 'intenzione', 'quele': 'quelle', 'queli': 'quelli', 'ricomando': 'raccomando', 'Fosdinvo': 'Fosdinovo'}
def lines(d): return [(l[:5], l[6:].rstrip('\n')) for l in open(T / f'reading_{d}.md', encoding='utf-8') if re.match(r'P\dL\d\d ', l)]
def line(name, txt):
    s = c.score_text(txt); print(f"  {name:52} {s['clean']:>2}/{s['sentences']:<2} {s['clean_share']:<6} {c.verdict(s['clean_share'], s['shape'])}"); return s
def unknown(txt):
    t = c.CODE.sub(' CODEWORD ', c.clean_text(txt)); lex = c.lexicon('it')
    return sorted({w for q in c.sentences(t) for tok in q for w, g in c.words_of(tok) if not g and w not in lex and w != 'codeword'})
R = {'control: clear text, R3764 P1L03-19': [(a, b.strip('{}').replace('(?)', '')) for a, b in lines('R3764') if 'P1L03' <= a <= 'P1L19']}
R['control: clear words, R3768 P1L01'] = [(a, re.search(r'\{\.\.\. ([^}]*)\}', b)[1]) for a, b in lines('R3768') if a == 'P1L01']
R.update({d: lines(d) for d in ('R3764', 'R3767', 'R3768')})
for name, L in R.items():
    print(name); line('as the checker reads the file', '\n'.join(a + ' ' + b for a, b in L))
    t = re.sub(r'-\s*\n\s*-', '', '\n'.join(b for _, b in L)); line('line labels off, split words joined', t)
    if name.startswith('control'): print('    not in the word list:', ', '.join(unknown(t))); continue
    m = t
    for a, b in MODERN.items(): m = re.sub(rf'\b{a}\b', b, m)
    line('and old spellings made modern, holes left', m)
    f = re.sub(r'\{\+([a-z]+)\}', r'\1', t); f = re.sub(r'\[\?([^\]]*)\]', r'\1', f); line('or every hole filled as proposed, spelling left', f)
    m = f
    for a, b in MODERN.items(): m = re.sub(rf'\b{a}\b', b, m)
    line('both', m); print('    not in the word list with the holes filled:', ', '.join(unknown(f)))
    # holes by the reading's own sentences (stops only)
    S = [s for s in re.split(r'[.;:](?=\s|$)', re.sub(r'\{(?!\+)[^}]*\}', ' ', t)) if len(s.split()) >= 3]
    h = [len(re.findall(r"[\w']*\{\+[a-z]+\}[\w']*|\[\?[^\]]*\]|\[\.\.\.\]", s)) for s in S]
    print(f'    sentences by our own stops: {len(S)}, with a hole: {sum(x > 0 for x in h)}, with two or more: {sum(x > 1 for x in h)}')
