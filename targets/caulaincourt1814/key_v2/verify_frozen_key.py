#!/usr/bin/env python3
"""Check and apply the frozen key v2 for AN AF/IV/1676 no. 131 (Caulaincourt to Napoleon, 25 Feb 1814).

Run from anywhere: `python targets/caulaincourt1814/key_v2/verify_frozen_key.py`
Paths are relative to this file; nothing is read from outside the target folder and nothing is written except
`n131_frozen_decode.txt` next to this script.

Checks:
1. Every code in key_frozen_v2.tsv is a firm group of n131_consensus.txt, with the right frequency.
2. Active codes (T1, T2-single, T3) occur in the sibling documents (n130, n170): no n131-only value is active.
   T1 and T2-single must occur in key/alignment.txt; T3 may rest on an n170 ?[a|b] candidate.
3. OPEN, AMBIG and DISPUTED codes carry no value. CONTESTED codes keep a proposed value that is not applied.
Then it writes the decode of no. 131 with the active key: [NNN] = no active value, [?value] = CONTESTED proposal,
[?->value] = an ?[a|b] group whose only candidate with an active value is that one, (null) = a null code.

Tiers (key_v2 from Gemini's v2, reviewed 13 Dec 2026):
  T1         two or more sibling attestations, most of them agreeing
  T2-single  one sibling attestation only (single attestations in no. 170 were judged unreliable at integration)
  T3         settled by an ?[a|b] reading in no. 170 against no. 171
  CONTESTED  more sibling attestations disagree than agree (demoted from T1 in the review)
"""
import collections
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
ACTIVE = ('T1', 'T2-single', 'T3')
NULLS = ('(nulle)', '∅')


def lines(path):
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(f\S+\s+L\d+):\s*(.*)$', line.strip())
        if m:
            yield m.group(1), re.findall(r'\{[^}]+\}|\?\[[^\]]+\]|\S+', m.group(2))


def main():
    n131 = TARGET / 'transcriptions' / 'n131_consensus.txt'
    firm = collections.Counter(t for _, toks in lines(n131) for t in toks if t.isdigit())
    firm = collections.Counter({str(int(k)): v for k, v in firm.items()})

    sib_firm = set()
    for line in (TARGET / 'key' / 'alignment.txt').read_text(encoding='utf-8').splitlines():
        for m in re.finditer(r'(?<!\d)(\d+)(?:<[^>]+>)?=(\S+)', line):
            sib_firm.add(str(int(m.group(1))))
    sib_all = set(sib_firm)
    for fn in ('n170_consensus.txt', 'n130_merged.txt'):
        for _, toks in lines(TARGET / 'transcriptions' / fn):
            for t in toks:
                sib_all.update(str(int(n)) for n in re.findall(r'\d+', t))

    rows = list(csv.DictReader((HERE / 'key_frozen_v2.tsv').open(encoding='utf-8'), delimiter='\t'))
    assert len(rows) == len(firm), f'{len(rows)} key rows for {len(firm)} firm codes'
    tiers, toks, bad = collections.Counter(), collections.Counter(), []
    key, proposal = {}, {}
    for r in rows:
        c, v, t = r['code'], r['value'].strip(), r['tier'].strip()
        assert int(r['n131_firm_freq']) == firm[c], f'frequency of {c}'
        tiers[t] += 1
        toks[t] += firm[c]
        if t in ('T1', 'T2-single'):
            if not v or c not in sib_firm: bad.append((c, t))
            key[c] = v
        elif t == 'T3':
            if not v or c not in sib_all: bad.append((c, t))
            key[c] = v
        elif t == 'CONTESTED':
            if not v: bad.append((c, t))
            proposal[c] = v
        elif v:
            bad.append((c, t))
    assert not bad, f'tier violations: {bad}'

    total_types, total_toks = len(rows), sum(firm.values())
    print('PASS')
    for t in ('T1', 'T2-single', 'T3', 'CONTESTED', 'DISPUTED', 'AMBIG', 'OPEN'):
        print(f'  {t:10s} {tiers[t]:3d} codes ({tiers[t]/total_types:6.1%}) | {toks[t]:3d} groups ({toks[t]/total_toks:6.1%})')
    at, ag = sum(tiers[t] for t in ACTIVE), sum(toks[t] for t in ACTIVE)
    print(f'ACTIVE (T1, T2-single, T3): {at}/{total_types} codes ({at/total_types:.1%}) | '
          f'{ag}/{total_toks} firm groups ({ag/total_toks:.1%})')

    def val(c):
        v = key[c]
        return '(null)' if v in NULLS else v

    out = ['# AN AF/IV/1676 no. 131 (25 Feb 1814): decode with key_frozen_v2.tsv, written by verify_frozen_key.py',
           '# [NNN] no active value; [?v] CONTESTED proposal (not applied); [?->v] ?[a|b] group whose only candidate',
           '# with an active value is v; {A:..|B:..} the two readings disagree. Status: decoded, not read.',
           '# Transcription: contributor Jean-Loko\'s phone photos of a microfilm screen, not checked against an image.', '']
    for lab, tk in lines(n131):
        words = []
        for t in tk:
            if t.isdigit():
                c = str(int(t))
                words.append(val(c) if c in key else f'[?{proposal[c]}]' if c in proposal else f'[{c}]')
            elif t.startswith('?['):
                cands = [str(int(n)) for n in re.findall(r'\d+', t[2:-1])]
                hits = sorted({val(c) for c in cands if c in key})
                words.append(f'[?->{hits[0]}]' if len(hits) == 1 else t)
            else:
                words.append(t)
        out.append(f'{lab}: ' + ' '.join(words))
    (HERE / 'n131_frozen_decode.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
