"""One count for every Clave E document of servin1923, from the per-document results each line of work already made.

python3 verification/combined_2026-12-27/count.py            print the table and the totals
python3 verification/combined_2026-12-27/count.py --md       print COUNTS.md (written by hand from this output)

Nothing is recounted here. Each document is taken from its own line:
  A  the letters of the top folder (13 contributed in PRs #3299 and #3407, 28 added on 24-25 Dec 2026):
     the output of scripts/decrypt.py (read only, without --write), with the state from the NOTES.md table;
     since 28 Dec 2026 its transcription and readings carry the collation with the blind copy D
     (verification/blind_copy_d_2026-12-28/collate_d.py), and since the same day the collation with the blind copies C, D
     and E together (verification/blind_copy_e_2026-12-28/collate_e.py), which supersedes it; line_a() first checks
     that they carry the result of collate_e.py (check_e());
  B  letters_1924-1927/ (PR #4004 and plate 228): verification/result_words.txt, both columns (the key as it stood
     on main, and with 48, 52 and 72), with the state from letters_1924-1927/profile.json;
  C  letters_1922/ (PR #4427) and D  diaz_letters_1921_1922/ (PR #4432): outcome.texts of their profile.json
     (cipher_words, holes, state), checked against the output of their scripts/decrypt.py.
A document is counted once. The README word rule (Conventions, 19 Nov 2026) is each line's: a word is clean when
the key gives it letter for letter; a document "decoded, not read" is left out of the counted figure (Conventions,
9 Dec 2026, "read in part, open avenues", condition 2). The papers of 6df8095add9 read in other keys (DCXXI.3.304.1,
3.320.1, 3.324.2 in charles1922; 3.272.2 in mina1922) are not servin1923 documents and are not counted.
Since 28 Dec 2026 (verification/value_test_2026-12-28): 84 = ENVIADO passed its pre-registered sibling test and is in
key.tsv, so line A counts it directly. Lines B and D were counted with keys without 84; v84() adds, document by
document, the words of those lines whose one hole is 84 = enviado (B: "<84>=enviado" in result_words.txt; D:
"{·/enviado}" in readings.tsv over a run that has 84). Their own profiles and notes keep their own figures."""
import json, pathlib, re, subprocess, sys
T = pathlib.Path(__file__).resolve().parents[2]
EXCLUDED = {'DCXXI.3.304.1': 'charles1922', 'DCXXI.3.320.1': 'charles1922', 'DCXXI.3.324.2': 'charles1922',
            'DCXXI.3.272.2': 'mina1922/junta_minutes_1921'}
run = lambda script: subprocess.run([sys.executable, str(T / script)], capture_output=True, text=True,
                                    encoding='utf-8', cwd=T).stdout

def check_d():
    """The settled groups and words of collate_d.py are those in transcription.txt and texts/*_reading.md."""
    sys.path.insert(0, str(T / 'verification/blind_copy_d_2026-12-28'))
    import collate_d as CD
    R, B = CD.keyaware(), CD.load_before()
    tx = {tuple(l.split('\t')[:2]): l.split('\t')[2] for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines()
          if l and l[0] != '#'}
    for q in CD.THREE + [CD.TWO]:
        runs, reads, _ = CD.apply(q, R, B, CD.collate(q, R, B)[2])
        have = dict(re.findall(r'^\| (p\S+) \|.*?⟦(.*?)⟧', (T / f'texts/{q}_reading.md').read_text(encoding='utf-8'), re.M))
        for r, gs in R[q]: assert tx[(q, r)] == '-'.join(runs.get(r, gs)), (q, r, 'transcription.txt is not collated with copy D')
        for r, s in reads.items(): assert have[r] == s, (q, r, 'reading is not collated with copy D')

def check_e():
    """The settled groups and words of collate_e.py (copies K, C, D and E) are those in transcription.txt and
    texts/*_reading.md. It supersedes check_d(), kept as the record of the collation with copy D alone."""
    sys.path.insert(0, str(T / 'verification/blind_copy_e_2026-12-28'))
    import collate_e as CE
    CD = CE.CD; R, B = CD.keyaware(), CD.load_before()
    tx = {tuple(l.split('\t')[:2]): l.split('\t')[2] for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines()
          if l and l[0] != '#'}
    for q in CE.THREE + [CE.TWO]:
        runs, reads, _ = CD.apply(q, R, B, CE.collate(q, R)[2])
        have = dict(re.findall(r'^\| (p\S+) \|.*?⟦(.*?)⟧', (T / f'texts/{q}_reading.md').read_text(encoding='utf-8'), re.M))
        for r, gs in R[q]: assert tx[(q, r)] == '-'.join(runs.get(r, gs)), (q, r, 'transcription.txt is not collated with copy E')
        for r, s in reads.items(): assert have[r] == s, (q, r, 'reading is not collated with copy E')

def line_a():
    check_e()
    states = dict(re.findall(r'^\| \[(DCXXI[\d.]+)\]\([^)]*\) \|.*\| ([^|]+?) \|\s*$',
                             (T / 'NOTES.md').read_text(encoding='utf-8'), re.M))
    for q, c, n in re.findall(r'^(DCXXI[\d.]+): (\d+) of (\d+) words clean', run('scripts/decrypt.py'), re.M):
        yield dict(doc=q, line='A', clean=int(c), words=int(n), clean_b=int(c), state=states[q])

def line_b():
    prof = {t['doc']: t for t in json.loads((T / 'letters_1924-1927/profile.json').read_text(encoding='utf-8'))['outcome']['texts']}
    txt = (T / 'letters_1924-1927/verification/result_words.txt').read_text(encoding='utf-8')
    for s, c, n, c2 in re.findall(r'^([\d.]+) (\d+)/(\d+) [\d.]+ \| with 48,52,72: (\d+)/\d+', txt, re.M):
        q = 'DCXXI.' + s; p = prof[q]
        assert (p['cipher_words'], p['cipher_words'] - p['holes']) == (int(n), int(c)), q
        yield dict(doc=q, line='B', clean=int(c), words=int(n), clean_b=int(c2), state=p['state'])

def line_cd(folder, tag):
    out = run(f'{folder}/scripts/decrypt.py')
    got = {q: (int(c), int(n)) for q, c, n in re.findall(r'^(DCXXI[\d.]+) clean words (\d+) of (\d+)', out, re.M)}
    for t in json.loads((T / folder / 'profile.json').read_text(encoding='utf-8'))['outcome']['texts']:
        c = t['cipher_words'] - t['holes']; assert got[t['doc']] == (c, t['cipher_words']), t['doc']
        yield dict(doc=t['doc'], line=tag, clean=c, words=t['cipher_words'], clean_b=c, state=t['state'])

def v84(rows):
    """Words that were holes only for want of 84 = ENVIADO, in lines B and D (value test of 28 Dec 2026)."""
    txt = (T / 'letters_1924-1927/verification/result_words.txt').read_text(encoding='utf-8')
    gain = {'DCXXI.' + s: h.split().count('<84>=enviado') for s, h in re.findall(r'^([\d.]+) .*?\| holes:(.*)$', txt, re.M)}
    tx = {tuple(l.split('\t')[:2]): l.split('\t')[2] for l in (T / 'diaz_letters_1921_1922/transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#'}
    for l in (T / 'diaz_letters_1921_1922/readings.tsv').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#' and '{·/enviado}' in l:
            q, r, rd = l.split('\t'); assert '84' in tx[(q, f'p1.{int(r):02d}')].split('-'), (q, r); gain[q] = gain.get(q, 0) + rd.count('{·/enviado}')
    for r in rows:
        if r['line'] in 'BD' and gain.get(r['doc']): r['clean'] += gain[r['doc']]; r['clean_b'] += gain[r['doc']]; r['v84'] = gain[r['doc']]
    return rows

rows = v84([*line_a(), *line_b(), *line_cd('letters_1922', 'C'), *line_cd('diaz_letters_1921_1922', 'D')])
ids = [r['doc'] for r in rows]
dup = sorted({d for d in ids if ids.count(d) > 1})
assert not dup, f'counted twice: {dup}'
assert not set(ids) & set(EXCLUDED), 'a paper of another key is counted'
NAME = {'A': 'top folder, 41 letters (PRs #3299, #3407; 24-25 Dec 2026)', 'B': 'letters_1924-1927 (PR #4004)',
        'C': 'letters_1922 (PR #4427)', 'D': 'diaz_letters_1921_1922 (PR #4432)'}
fmt = lambda c, n: f'{c:,} of {n:,} ({c / n:.3f})'
def total(rs, key='clean'): return sum(r[key] for r in rs), sum(r['words'] for r in rs)
counted = lambda rs: [r for r in rs if not r['state'].startswith('decoded')]
md = '--md' in sys.argv
if md: print('| Set | Documents | All documents | Counted (without "decoded, not read") | Lowest counted |\n|---|---|---|---|---|')
for s in 'ABCD':
    rs = [r for r in rows if r['line'] == s]; cr = counted(rs); lo = min(cr, key=lambda r: r['clean'] / r['words'])
    cells = (NAME[s], f'{len(rs)} ({len(cr)} counted)', fmt(*total(rs)), fmt(*total(cr)),
             f"{lo['doc']}, {lo['clean']} of {lo['words']} ({lo['clean'] / lo['words']:.3f})")
    print('| ' + ' | '.join(cells) + ' |' if md else ' / '.join(cells))
cr = counted(rows); lo = min(cr, key=lambda r: r['clean'] / r['words'])
cells = ('all Clave E documents', f'{len(rows)} ({len(cr)} counted)', fmt(*total(rows)), fmt(*total(cr)),
         f"{lo['doc']}, {lo['clean']} of {lo['words']} ({lo['clean'] / lo['words']:.3f})")
print('| **' + '** | **'.join(cells) + '** |' if md else ' / '.join(cells))
print()
print('With 48, 52 and 72 also in set B (its second column):', 'all', fmt(*total(rows, 'clean_b')),
      '; counted', fmt(*total(cr, 'clean_b')))
under = [r['doc'] for r in cr if r['clean'] * 100 < r['words'] * 60]
c, n = total(cr)
print('Tier check: counted', fmt(c, n), '>= 0.80:', c * 100 >= n * 80, '; counted documents under 0.60:', under or 'none')
print('84 = ENVIADO added in lines B and D (value test of 28 Dec 2026):', ', '.join(f"{r['doc']} +{r['v84']}" for r in rows if r.get('v84')))
print('Decoded, not read (left out):', ', '.join(f"{r['doc']} ({r['clean']} of {r['words']})" for r in rows if r not in cr))
if not md:
    print(); [print(r['line'], r['doc'], r['clean'], r['words'], r['clean_b'], r['state'], sep='\t') for r in rows]
