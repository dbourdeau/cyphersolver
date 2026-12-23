"""n1_whole_letter.py: join the settled clear text of N1 with the marked cipher reading (Claude Opus 5.5, kirchmann_final, 21 Dec 2026).

python3 -I scripts/n1_whole_letter.py      (from the target folder)

Inputs: transcriptions/n1_clear/settled/<page>.tsv (the clear text, two readings collated and settled under
transcriptions/n1_clear/RULE_N1_CLEAR.md; every run of cipher numbers is '#'), READING_N1_words.md (the cipher words of
each run as counted, with their marks) and transcriptions/<page>_c.tsv (the runs and the transcribers' anchors).
Each run is placed in the next '#' slot whose preceding clear words end with the last word of the run's anchor and
hold its word before among the last four (normalised, cut words joined); '(top of page)' goes into the first slot, '(paragraph start)' into the current one (the numbers run on).
A slot no run is placed in is a code standing in the clear text and not counted as a run (the heading '131', a
catchword): it is written [code]. Writes N1_LETTER.md (French, clear text plain, cipher in ⟦ ⟧). Changes no count.
"""
import csv, re, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent.parent
PAGES = ['0059R', '0060L', '0060R', '0061L', '0061R', '0062L', '0062R']

def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    s = s.replace('-', '').replace('v', 'u').replace('j', 'i')
    return re.findall(r'[a-z]+', s)

def rows(p):
    return list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))

marked = {}
for l in open(H / 'READING_N1_words.md', encoding='utf-8'):
    m = re.match(r'^\| (0\d{3}[LR]) \| (\d+) \| (.*?) \| (.*) \|$', l.rstrip('\n'))
    if m: marked[(m.group(1), m.group(2))] = m.group(4)

def place(page):
    lines = rows(H / 'transcriptions' / 'n1_clear' / 'settled' / f'{page}.tsv')
    toks = []
    for r in lines:
        for t in r['text'].split(): toks.append((r['line'], t))
    # slots: maximal stretches of '#' tokens; text: list of items (clear token or slot index)
    items, slots, before, prev = [], [], [], None
    for ln, t in toks:
        if t.startswith('#'):
            if prev != 'slot':
                slots.append({'before': list(before), 'runs': [], 'line': ln}); items.append(('slot', len(slots) - 1))
            prev = 'slot'; tail = t[1:]
            if tail: items.append(('w', tail)); before.append(tail); prev = 'w'
        else:
            items.append(('w', t)); before.append(t); prev = 'w'
    runs = rows(H / 'transcriptions' / f'{page}_c.tsv')
    def fits(run, k):   # the anchor's last word ends the clear text before the slot, its word before stands among the last few
        a = norm(run['anchor_words'])
        b = norm(' '.join(slots[k]['before']).replace('- ', ''))   # words cut at the line end joined
        if not a or not b or a[-1] != b[-1]: return False
        return len(a) < 2 or a[-2] in b[-5:-1]
    j = -1
    for run in runs:
        anchor = run['anchor_words'].strip()
        if anchor.startswith('(top'): hit = 0
        elif anchor.startswith('(') or not anchor: hit = max(j, 0)   # paragraph start: the slot continues
        else:
            hit = next((k for k in range(j + 1, len(slots)) if fits(run, k)), min(j + 1, len(slots) - 1))
        slots[hit]['runs'].append(run['run_no']); j = hit
    return items, slots

out = ['# Kirchmann ("131") to Manteuffel, The Hague, 3 January 1717 (N1): the whole letter in French', '',
       'HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05, frames 0059R-0062R (copy). Clear text: two readings (the lead',
       'agent and a blind helper, Claude Opus 5.5), collated and settled on the frames under a time-stamped rule',
       '(`transcriptions/n1_clear/`). Cipher: the cipher words as counted (`READING_N1_words.md`, key DECODE R5075), in',
       '⟦ ⟧ with the marks of that file: `[word]` or `[?]` a hole, `wo{+r}d` the one-digit slip rule, `wordᵍ` an interlinear',
       'gloss of the time; `<Name>` a name code. `[code]` = a number standing in the clear text that is not one of the',
       'counted runs (the heading, a catchword). Spelling of the clear text as written; line ends not kept; words cut at a',
       'line end joined. Written by `scripts/n1_whole_letter.py`; no person has checked it. English: `N1_LETTER_en.md`.', '']
log = []
for page in PAGES:
    items, slots = place(page)
    s = []
    for kind, v in items:
        if kind == 'w': s.append(v)
        else:
            sl = slots[v]
            if not sl['runs']: s.append('[code]'); log.append((page, sl['line'], '-', 'no run'))
            else:
                s.append('⟦' + ' '.join(marked.get((page, r), '[run %s not in the ledger]' % r) for r in sl['runs']) + '⟧')
                log.append((page, sl['line'], ','.join(sl['runs']), ''))
    text = ' '.join(s)
    text = re.sub(r'(\w)- (\w)', r'\1\2', text)   # words cut at the line end
    out += [f'**{page}**', '', text, '']
(H / 'N1_LETTER.md').write_text('\n'.join(out), encoding='utf-8')
with open(H / 'transcriptions' / 'n1_clear' / 'PLACEMENT.tsv', 'w', encoding='utf-8') as f:
    f.write('page\tslot_line\truns\tnote\n'); [f.write('\t'.join(x) + '\n') for x in log]
print('written; slots without a run:', sum(1 for x in log if x[2] == '-'))
