"""Round 37 (10 Dec 2026, item N8): running text of the six pages R0003636 90L-92R from Viktor Kvant's marked reading
(r31_2026-12-09/reading_10pages_marked.tsv) with the clear words of his transcription (bare_10pages_D.tsv, [PLAIN: ...])
put back in their places in angle brackets. Marks: a word he marks sure is plain; a word read here by the round 32 rule or
by the round 37 gloss test (Persien, guarantie) is plain; every other word keeps or gets [?...]; a hole stays [group].
Writes reading_00090L-00092R.txt next to this script.
Run from the repository root:  python -I targets/hopken1740/kvant_1741sep/r37_2026-12-10/make_running_90L-92R.py"""
import csv, re, pathlib
H = pathlib.Path('targets/hopken1740/kvant_1741sep')
R = H / 'r31_2026-12-09'
OUT = pathlib.Path(__file__).resolve().parent / 'reading_00090L-00092R.txt'
# words read by the round 32 rule (count_r31.py: context-only groups confirmed in key_1741.tsv) on these pages
R32 = {'tilrustningar', '[?feck]', '[?underrättelse]', 'ordres', '[?slut]', '[?sluta]', '[?uti]', '[?sluten]', '[?tyckte]',
       '[?upskiuta]', 'huru', 'andre', 'contribuera'}
words = [r for r in csv.DictReader(open(R / 'reading_10pages_marked.tsv', encoding='utf8'), delimiter='\t')
         if r['section'][9:14] in ('00090', '00091', '00092')]
def show(r):
    w = r['word']
    if r['status'] == 'sure' or w in R32: return w.replace('[?', '').replace(']', '') if w.startswith('[?') and w.endswith(']') else w
    if r['groups'].split()[0] == '1055': return 'guarantie'      # round 37: 1055 = gua (key_1741), the period spelling
    if '[' in w: return w
    return '[?%s]' % w
# map each group position on the pages to the word that starts there
starts, gi = {}, 0
for r in words:
    starts[gi] = show(r); gi += len(r['groups'].split())
lines, pos, cur = [], 0, None
for r in csv.DictReader(open(R / 'bare_10pages_D.tsv', encoding='utf8'), delimiter='\t'):
    if r['page'][9:14] not in ('00090', '00091', '00092'): continue
    out = []
    for piece in re.split(r'(\[PLAIN:[^\]]*\])', r['text']):
        if piece.startswith('[PLAIN:'):
            out.append('⟨%s⟩' % piece[7:-1].strip()); continue
        for t in piece.split():
            if t.isdigit():
                if pos in starts: out.append(starts[pos])
                pos += 1
    lines.append('%s %s  %s' % (r['page'][9:], r['line_id'], ' '.join(out)))
assert pos == gi, (pos, gi)
with open(OUT, 'w', encoding='utf8') as f:
    f.write('<!-- measure: clear_markup=⟨⟩ -->\n# Running text of the bare dispatch on R0003636 images 90L-92R (Höpken and Carlson, 1/12 Sep 1741, the part before 93L),\n'
            '# from Viktor Kvant\'s marked reading (PR #1636), one line per cipher line; a word broken over two lines is given on the line\n'
            '# where it starts. Clear words in ⟨ ⟩ (his transcription, not counted). [?word] = not read by the read bar (context-only,\n'
            '# probable or supplied in his marking); [nnnn] = a hole. Built by make_running_90L-92R.py, 10 Dec 2026.\n\n')
    f.write('\n'.join(lines) + '\n')
print(len(lines), 'lines,', gi, 'groups,', len(words), 'words')
