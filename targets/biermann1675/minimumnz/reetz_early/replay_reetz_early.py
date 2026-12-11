"""replay_reetz_early.py: replay minimumnz's February-March evidence for the Reetz key (issue #1303, 5 Dec 2026 comment)
with this project's own decoder (../decode_reetz.py), and check what the comment says against the files.

Run from this folder: python replay_reetz_early.py   (writes nothing; the output is kept in replay_results.txt)

1. builds the March table (key-development.tsv + march-increments.tsv) and the June table (+ june-increments.tsv) and
   compares the June table with the integrated key ../1675-06-24_reetz_key.tsv;
2. decodes 13 Feb, 20 Feb and 13 Mar with the table of their date and compares with the contributor's literal output;
3. decodes 8 May and 25 May with the June table and counts the lines that differ from the contributor's literal output
   (those literals use values that are in no table supplied: listed);
4. checks the concordance of 201, 435 and 547 against the six transcriptions;
5. reports how much of each letter each table values (a coverage figure, not a sense measure).
"""
import re, subprocess, sys, os, collections
D = os.path.dirname(os.path.abspath(__file__)) + '/'
def rd(p):
    return [l.rstrip('\n').split('\t', 1) for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')]
def table(*files):
    t = {}; repl = []
    for f in files:
        for k, v in rd(D + f):
            if k in t and t[k] != v: repl.append((k, t[k], v))
            t[k] = v
    return t, repl
def write(t, name):
    p = '/tmp/_reetz_' + name + '.tsv'
    open(p, 'w', encoding='utf-8').write(''.join(f'{k}\t{v}\n' for k, v in t.items())); return p
feb, _ = table('key-development.tsv')
mar, r1 = table('key-development.tsv', 'march-increments.tsv')
jun, r2 = table('key-development.tsv', 'march-increments.tsv', 'june-increments.tsv')
ours = dict(rd(D + '../1675-06-24_reetz_key.tsv'))
print(f'February table {len(feb)} entries; March {len(mar)} (replacements: {r1}); June {len(jun)} (replacements: {r2})')
print('June table equals the integrated key:', jun == ours, '(%d entries)' % len(ours))
P = {'feb': write(feb, 'feb'), 'mar': write(mar, 'mar'), 'jun': write(jun, 'jun')}
T = {'13 Feb': ('feb13-transcription.tsv', 'feb', 'feb13-literal.tsv'), '20 Feb': ('feb20-transcription.tsv', 'feb', 'feb20-literal.tsv'),
     '13 Mar': ('march-transcription.tsv', 'mar', 'march-literal.tsv'),
     '8 May': ('may08_transcription.tsv', 'jun', 'may08_literal_contributor_tentative.tsv'),
     '25 May': ('may25_transcription.tsv', 'jun', 'may25_literal_contributor_tentative.tsv')}
for n, (tr, k, lit) in T.items():
    out = subprocess.run([sys.executable, D + '../decode_reetz.py', P[k], D + tr], capture_output=True, text=True).stdout
    mine = [l.rstrip() for l in out.split('\n') if l.strip() and not l.startswith('#')]
    his = [l.rstrip() for l in open(D + lit, encoding='utf-8') if l.strip()]
    # decode_reetz prints lines as 'ref<TAB>text' like the contributor's literal; compare after normalising spaces
    norm = lambda s: re.sub(r'\[([^\]]*)\?\]', r'[\1]', re.sub(r'\s+', ' ', s)).strip()  # an unvalued doubtful group prints [x?] in the contributor literal and [x] here
    bad = [(a, b) for a, b in zip(mine, his) if norm(a) != norm(b)]
    print(f'{n}: {len(mine)} lines decoded with the {k} table, {len(his)} in the contributor literal, {len(bad)} differ')
    if n in ('8 May', '25 May'):
        extra = collections.Counter()
        for a, b in bad:
            for x, y in zip(re.findall(r'<[^>]*>|\[[^\]]*\]|\S+', a), re.findall(r'<[^>]*>|\S+', b)):
                if x.startswith('[') and not y.startswith('[') and not y.startswith('<'): extra[x.strip('[]') + '=' + y] += 1
        print('   values in the contributor literal that no supplied table gives (code=value, times):', dict(extra))
def toks(f):
    return [t for _, b in rd(D + f) for t in re.findall(r'<[^>]*>|\S+', b) if not t.startswith('<')]
files = {'13 February': 'feb13-transcription.tsv', '13 March': 'march-transcription.tsv', '8 May': 'may08_transcription.tsv',
         '25 May': 'may25_transcription.tsv', '24 June': '../1675-06-24_reetz_transcription.txt'}
cnt = collections.Counter(); found = collections.Counter(); bad = 0
for ln in open(D + 'concordance.tsv', encoding='utf-8'):
    if ln.startswith('date'): continue
    d, g = ln.split('\t')[:2]; cnt[(d, g)] += 1
for d, f in files.items():
    for g in ('201', '435', '547'): found[(d, g)] = sum(1 for t in toks(f) if t.rstrip('?') == g)
for k in sorted(set(cnt) | set(found)):
    if cnt[k] != found[k]: bad += 1; print('concordance mismatch', k, cnt[k], found[k])
print('concordance rows agree with the transcriptions:', bad == 0)
for g in ('201', '435', '547'):
    print(f'  {g}: ' + ', '.join(f'{d} {found[(d, g)]}' for d in files if found[(d, g)]) + f' = {sum(found[(d, g)] for d in files)}')
print('coverage (groups with a value and no ? / groups), by table:')
tk = {'13 Feb': toks('feb13-transcription.tsv'), '20 Feb': toks('feb20-transcription.tsv'), '13 Mar': toks('march-transcription.tsv'),
      '8 May': toks('may08_transcription.tsv'), '25 May': toks('may25_transcription.tsv'), '24 Jun': toks('../1675-06-24_reetz_transcription.txt')}
for kn, k in [('blind 73 (13+20 Feb)', dict(rd(D + 'key-blind.tsv'))), ('Feb 83', feb), ('Mar 106', mar), ('Jun 124', jun)]:
    print('  %-20s' % kn + '  '.join('%s %d/%d=%.3f' % (n, sum(1 for x in t if x.rstrip('?') in k and not x.endswith('?')), len(t),
          sum(1 for x in t if x.rstrip('?') in k and not x.endswith('?')) / len(t)) for n, t in tk.items()))
