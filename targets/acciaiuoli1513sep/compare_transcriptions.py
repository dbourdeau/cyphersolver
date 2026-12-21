"""Agreement of aligned.txt with (a) blind_check.txt and (b) transcription.txt (PRs #2791 and #2994). --list prints (b)'s differences."""
import sys, difflib, re
from pathlib import Path
from score_aligned import data
H = Path(__file__).resolve().parent
EQ = {'α': 'Qx', 'Qp': 'Q', 'A*': 'A', 'T^s': 'T^5', 'Ⱶ': 't', 'g#': 'r#', '#20': '20', '#2': 'z', '#4': '4', '#6': '6', 'b°': '9', 'L': 'l', 'L#': 'H', 'c#': '0#', 'z,': 'z', '4,': '4', '20,': '20', 'b': '9', 'r': 'Γ', 'δ': 'Γ', 'V^0': 'Y^0', 'n#': '5#', 'ϕ#': '0#'}


def norm(t):
    t = t.rstrip('?'); t = EQ.get(t, t)
    t = re.sub(r'^σ\^', '6^', t); t = re.sub(r'^b\^', 'z^', t)
    return re.sub(r'^S\^', '5^', t)          # large S / flat 5 are one shape for this purpose


def load(name):
    return {l.split()[0]: [norm(x) for x in l.split()[1:]] for l in (H / name).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')}


mine = {l: [norm(x) for x in t] for l, t in data()[1]}
for name in ('blind_check.txt', 'transcription.txt'):
    other = load(name); same = tot = bs = 0; diffs = []
    for l, o in other.items():
        m = mine[l]; tot += max(len(m), len(o))
        for op, a, b, c, d in difflib.SequenceMatcher(None, m, o, autojunk=False).get_opcodes():
            if op == 'equal': same += b - a
            else: diffs.append(f"{l}: {' '.join(m[a:b]) or '-'} | {' '.join(o[c:d]) or '-'}")
    print(f'{name}: {same}/{tot} signs agree ({same/tot:.1%}), {len(diffs)} places differ')
    if name.startswith('blind') or '--list' in sys.argv: print('\n'.join(diffs))
