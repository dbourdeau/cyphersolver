"""Slide the partial reading of 1r.2 (f. 1r) over known texts: the casebook's other plaintexts and the Arabic corpora.

python targets/ljs51corpus/red_1r_match.py <transcription.tsv> [--alif]

The cipher is a run of slots: a sign with a read gloss (sure or probable), a sign whose type has a letter elsewhere,
or an unknown sign; the alif-with-three-dots marks are word spaces (dropped), or alif with --alif. Slots of one type
must take one letter. A text matches at a position when its letters agree with the sure glosses; the score counts
sure (3), probable (1) and type (1) agreements, minus disagreements, and requires type consistency.
"""
import argparse, csv, collections, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lang import lm

TEETH = set('بتثني')


def letters(s):
    return re.sub(r'[^ابتثجحخدذرزسشصضطظعغفقكلمنهوية]', '', lm.norm(s, 'arabic'))


def agree(g, ch):
    if g in ('ٮ', 'ں'):
        return ch in TEETH
    return lm.norm(g, 'arabic') == ch


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('tsv'); ap.add_argument('--alif', action='store_true'); a = ap.parse_args()
    rows = [r for r in csv.DictReader((l for l in open(a.tsv, encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    bytype = collections.defaultdict(collections.Counter)
    for r in rows:
        if r['gloss'] not in ('', '?') and r['type'] not in ('X',):
            bytype[r['type']][r['gloss']] += 1
    TRUST = {'B', 'C4', 'N', 'E', 'D2'}        # groups whose read glosses all agree
    slots = []
    for r in rows:
        if a.alif and r['div_before'] == '1':
            slots.append(('ا', 'sure', None, 'div'))
        g = r['gloss'] if r['gloss'] not in ('', '?') else None
        t = r['type'] if r['type'] in TRUST else None
        slots.append((g, r.get('conf', ''), t, r['sign']))
    n = len(slots)
    texts = {}
    for c in json.loads((ROOT / 'targets/ljs51corpus/chains_all.json').read_text(encoding='utf-8')):
        pt = c.get('plaintext') or {}
        t = pt.get('text') if isinstance(pt, dict) else pt
        if t and t != 'not read' and len(letters(t)) >= 20:
            texts['chain ' + c['chain_id']] = letters(t)
    for f in sorted((ROOT / 'lang/corpora').glob('ar-*.txt')):
        texts[f.stem] = letters(f.read_text(encoding='utf-8', errors='ignore'))
    best = []
    for name, T in texts.items():
        for p in range(0, max(1, len(T) - n + 1)):
            sc = 0; tl = {}; bad = False; sure_hit = 0
            for i, (g, conf, t, sid) in enumerate(slots):
                ch = T[p + i]
                if g:
                    if agree(g, ch):
                        sc += 3 if conf == 'sure' else 1; sure_hit += conf == 'sure'
                    else:
                        sc -= 3 if conf == 'sure' else 1
                if t:
                    if t in tl and tl[t] != ch:
                        bad = True; break
                    tl[t] = ch
            if not bad and sc > 0:
                best.append((sc, sure_hit, name, p, T[p:p + n]))
        best.sort(reverse=True); best = best[:15]
    nsure = sum(1 for s in slots if s[1] == 'sure' and s[0])
    print('slots', n, 'sure glosses', nsure, 'texts', len(texts), 'letters', sum(len(t) for t in texts.values()))
    for b in best[:12]:
        print(b[0], f'{b[1]}/{nsure} sure', b[2], b[3], b[4])


if __name__ == '__main__':
    main()
