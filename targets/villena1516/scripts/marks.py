"""marks.py : the holes of reading.txt by kind, and the share of the words read.

It counts as the project does (research/reading_audit/v10_relabel.py, clear_markup=*): words in clear (*word*) and the words of the page that the
reading leaves out ({-word}) are not counted; every word in square brackets is a hole, [... 5] is five, and a word with two brackets or a cover of
two parts ([?<faz_quija>]) is two. The last lines give the share if other groups of words were holes too: those printed in another form than the
key (forms.tsv), and the sure values that stand on one or two places (key.json)."""
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, '..')
body = open(os.path.join(UP, 'reading.txt'), encoding='utf-8').read().split('## Reading')[1]
body = '\n'.join(l for l in body.split('\n') if not l.startswith('#'))
left = len(re.findall(r'\{-[^}]*\}', body)); body = re.sub(r'\{-[^}]*\}', ' ', body)
clear = len(re.findall(r'\*[^*\s]+\*', body)); body = re.sub(r'\*[^*\s]+\*', ' ', body)
lost = sum(int(x) for x in re.findall(r'\[\.\.\. (\d+)\]', body)); body = re.sub(r'\[\.\.\. \d+\]', ' ', body)
N = dict.fromkeys(('doubtful [?word]', 'no value yet [?<cover>]', 'supplied [word]', 'letters supplied wo[rd]', 'lost with the paper'), 0); N['lost with the paper'] = lost; read = 0
for w in re.findall(r'(?:\[[^\]]*\]|[^\s\[\]])+', body):                    # a word together with its brackets, also when a bracket holds a space
    b = re.findall(r'\[([^\]]*)\]', w)
    if not b: read += re.search(r'\w', w) is not None; continue
    for c in b:
        k = 'no value yet [?<cover>]' if c.startswith('?<') else 'doubtful [?word]' if c.startswith('?') else 'supplied [word]' if re.fullmatch(r'\W*\[[^\]]*\]\W*', w) else 'letters supplied wo[rd]'
        N[k] += len(re.findall(r'[^\W\d_]+', c))
holes = sum(N.values()); n = read + holes
print(f'{read} words read, {holes} holes: {read / n:.2%} of {n}'); print('   ' + ', '.join(f'{k} {v}' for k, v in N.items()))
print(f'not counted: {clear} words in clear, {left} words of the page that the reading leaves out (as holes {read / (n + left):.1%})')
forms = [l for l in open(os.path.join(UP, 'forms.tsv'), encoding='utf-8') if not l.startswith('#')][1:]
print(f'{len(forms)} words printed in another form than the key (as holes {(read - len(forms)) / n:.1%})')
K = json.load(open(os.path.join(UP, 'key.json'), encoding='utf-8'))['covers']
for m, t in ((1, 'one place'), (2, 'one or two places')):
    c = [e['places'] for e in K.values() if e['grade'] == 'sure' and 0 < e['places'] <= m]
    print(f'{len(c)} sure covers stand on {t}, {sum(c)} places (as holes about {(read - sum(c)) / n:.1%})')
