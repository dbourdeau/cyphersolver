"""Mismatch table for Craig Vander Galien's 9 March (4027) and 21 June (4028) 1675 letters (issues #1479, #1480).

    python targets/ronquillo1675/mismatch/mismatch.py      -> mismatch_4027.tsv, mismatch_4028.tsv, summary on stdout

For every word his ledger (`words.tsv`) classes MISMATCH, the signs are looked up in his key (`key.json`, layers A
and B; the TT and 23/20 rules are his and are not re-applied here, so his alignment_output is taken as the key
output) and the word is put in one class, first match wins:

  unread-sign   a sign is ? in the transcription, or has no value in the key (a key gap)
  glyph-ledger  a sign sits at a position of TRANSCRIPTION_DOUBTS.md, and one of the readings recorded there
                (Gemini, Claude, Codex) gives the draft word under the key
  glyph-pair    swapping one sign for its partner in a pair the target's NOTES lists as not told apart
                (39/79/99, g/gp/y, F/FI/Fn, s/S, X/Xo, 68/88, 51/59, 89/84, plus Qb/gp from the doubt ledger)
                gives the draft word
  glyph-likely  a sign is a tentative (likely) call in the doubt ledger; no alternative gives the word
  one-value     the word differs from the key output in the value of one sign only: that sign would need another
                value (listed; a key question, not adopted here)
  spill         the key output is right but letters are left over or borrowed across the word boundary
                (unassigned_output_after set, or the output is a prefix of the word)
  no-signs      the ledger row has no sign (a draft word with no cipher under it)
  other         anything else (several signs, or a draft word the signs cannot give)

Comparison folds case and accents, v = u, j = i, y = i, ç = z, and doubled letters (ss, ll in the draft
spellings are compared single); ~ in the output is one unknown letter run. Nothing is decided from sense here:
this sorts the mismatches so that a reader can take them in order.
"""
import os, re, json, unicodedata, collections, itertools

HERE = os.path.dirname(os.path.abspath(__file__))
TGT = os.path.dirname(HERE)
PAIRS = [{'39', '79', '99'}, {'g', 'gp', 'y'}, {'F', 'FI', 'Fn'}, {'s', 'S'}, {'X', 'Xo'}, {'68', '88'},
         {'51', '59'}, {'89', '84'}, {'Qb', 'gp'}]


def fold(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if c.isalpha() or c == '~')
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('ç', 'z')
    return re.sub(r'([a-z])\1', r'\1', s)


def load(folder):
    d = os.path.join(TGT, folder)
    k = json.load(open(os.path.join(d, 'key.json'), encoding='utf-8'))
    key = dict(k['layer_A_frozen'])
    for s, v in k.get('layer_B_sibling_attested', {}).items():
        key[s] = v['value'] if isinstance(v, dict) else v
    for s in k.get('nulls', []):
        key[s] = ''
    doubts = {}
    for l in open(os.path.join(d, 'TRANSCRIPTION_DOUBTS.md'), encoding='utf-8'):
        m = re.match(r'\| `C\d+` \| `(f\d+_L\d+):(\d+)` \| `([^`]*)` \| `([^`]*)` \| `([^`]*)` \| `([^`(]*)`[^|]*\| `[^`]*` \(`(\w[\w ]*)`', l)
        if m:
            line, pos, final, old, new, codex, conf = m.groups()
            doubts[(line, int(pos))] = dict(final=final, alts={old, new, codex.strip()} - {final, '?', ''}, conf=conf)
    rows = []
    with open(os.path.join(d, 'words.tsv'), encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for l in f:
            rows.append(dict(zip(head, l.rstrip('\n').split('\t'))))
    return key, doubts, rows


def positions(where, n):
    """-> list of (line, pos) for the n signs of a word."""
    a, _, b = where.partition('..')
    la, pa = a.split(':'); pa = int(pa)
    if not b:
        return [(la, pa)]
    lb, pb = b.split(':'); pb = int(pb)
    if la == lb:
        return [(la, p) for p in range(pa, pb + 1)]
    tail = pb  # signs on the second line: 1..pb
    head = n - tail
    return [(la, pa + i) for i in range(head)] + [(lb, i + 1) for i in range(tail)]


def out(signs, key):
    return ''.join(key.get(s, '?') for s in signs)


def classify(r, key, doubts):
    signs = r['signs'].split()
    if not signs:
        return 'no-signs', 'the ledger gives no sign for this word (a word of the draft with no cipher under it)'
    draft = fold(r['draft_word']); kout = fold(r['alignment_output'])
    pos = positions(r['where'], len(signs))
    if len(pos) != len(signs):
        pos = [None] * len(signs)
    if any(s == '?' or s not in key for s in signs):
        miss = [s for s in signs if s == '?' or s not in key]
        return 'unread-sign', 'no value: ' + ' '.join(miss)
    for i, p in enumerate(pos):
        if p in doubts:
            for alt in sorted(doubts[p]['alts']):
                if alt in key and fold(out(signs[:i] + [alt] + signs[i + 1:], key)) == draft:
                    return 'glyph-ledger', f'{signs[i]} at {p[0]}:{p[1]} read {alt} ({doubts[p]["conf"]}) gives the word'
    for i, s in enumerate(signs):
        for pr in PAIRS:
            if s in pr:
                for alt in sorted(pr - {s}):
                    if alt in key and fold(out(signs[:i] + [alt] + signs[i + 1:], key)) == draft:
                        return 'glyph-pair', f'{s} read {alt} gives the word'
    lik = [f'{signs[i]} at {p[0]}:{p[1]}' for i, p in enumerate(pos) if p in doubts and doubts[p]['conf'] in ('likely', 'cannot tell')]
    if lik:
        return 'glyph-likely', 'tentative: ' + ', '.join(lik)
    if r.get('unassigned_output_after') or (draft.startswith(fold(out(signs, key))) and fold(out(signs, key))):
        return 'spill', ('left over: ' + r['unassigned_output_after']) if r.get('unassigned_output_after') else 'output is a prefix of the word'
    vals = [fold(key[s]) for s in signs]
    for i in range(len(signs)):
        pre = ''.join(vals[:i]); suf = ''.join(vals[i + 1:])
        if draft.startswith(pre) and draft.endswith(suf) and len(draft) >= len(pre) + len(suf):
            want = draft[len(pre):len(draft) - len(suf)]
            return 'one-value', f'{signs[i]} = {key[signs[i]] or "(null)"} in the key; the word wants {want or "(nothing)"}'
    return 'other', ''


def main():
    for folder, tag in (('contributor_vandergalien_4027', '4027'), ('contributor_vandergalien_4028', '4028')):
        key, doubts, rows = load(folder)
        mm = [r for r in rows if r['classification'] == 'MISMATCH']
        C = collections.Counter(); per_sign = collections.defaultdict(collections.Counter)
        lines = ['n\tdraft_word\tkey_output\tsigns\twhere\tclass\tdetail']
        for r in mm:
            c, det = classify(r, key, doubts)
            C[c] += 1
            if c == 'one-value':
                m = re.match(r'(\S+) = .* wants (.*)$', det)
                per_sign[m.group(1)][m.group(2)] += 1
            lines.append('\t'.join([r['n'], r['draft_word'], r['alignment_output'], r['signs'], r['where'], c, det]))
        open(os.path.join(HERE, f'mismatch_{tag}.tsv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
        print(f'{tag}: {len(mm)} MISMATCH words of {len(rows)}; doubt-ledger positions {len(doubts)}')
        for c in ('no-signs', 'unread-sign', 'glyph-ledger', 'glyph-pair', 'glyph-likely', 'one-value', 'spill', 'other'):
            print(f'  {c:13s} {C[c]}')
        rep = {s: dict(v) for s, v in per_sign.items() if sum(v.values()) >= 2}
        print('  one-value signs wanting another value twice or more:', json.dumps(rep, ensure_ascii=False))


if __name__ == '__main__':
    main()
