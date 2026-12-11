"""Line-level decode and attested-word alignment for this historical witness."""
from collections import Counter
from pathlib import Path
import csv, hashlib, json, re, unicodedata



def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_tx(p: Path):
    lines = []
    for l in p.read_text(encoding='utf-8').splitlines():
        if not l or l.startswith('#'):
            continue
        loc, body = l.split('\t', 1)
        toks = re.findall(r'CLEAR\{[^}]*\}|\S+', body)
        lines.append((loc, toks))
    return lines


def norm_es(s: str) -> str:
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return ''.join(c for c in s.translate(str.maketrans({'v': 'u', 'b': 'u', 'y': 'i'})) if c.isalnum())


def decode_and_count(lines, key_dict, word_plan_specs, reject_signs=frozenset(), language="es", allow_empty_slots=False):
    rank = {'D': 2, 'P': 1, 'E': 0}
    def norm(s):
        if language == 'es': return norm_es(s)
        assert language == 'nl'
        return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())

    def vals(t):
        if t in reject_signs:
            return {}
        return key_dict.get(t, {}).get('values', {})

    def isnull(t):
        v = vals(t)
        return any(p == '∅' and d['grade'] in ('D', 'P') for p, d in v.items()) and all(
            p == '∅' or d['grade'] == 'E' for p, d in v.items()
        )

    def describe(t):
        if t.startswith('CLEAR{'):
            return t
        v = vals(t)
        if not v:
            return '[' + t + ']'
        return '/'.join(p + ('?' if d['grade'] == 'E' else '') for p, d in v.items())

    def settings(t):
        if t.startswith('CLEAR{'):
            return None
        v = vals(t)
        p = key_dict.get(t, {}).get('primary')
        if not v or not p or p not in v:
            return '?'
        return p + ('?' if v[p]['grade'] == 'E' else '')

    stream = []
    allgroups = 0
    stable = 0
    unknown = Counter()
    raw = []
    for loc, ts in lines:
        for j, t in enumerate(ts, 1):
            if t.startswith('CLEAR{'):
                continue
            allgroups += 1
            v = vals(t)
            if not v or all(d['grade'] == 'E' for d in v.values()):
                unknown[t] += 1
            if any(d['grade'] in ('D', 'P') for d in v.values()):
                stable += 1
            if not isnull(t):
                stream.append((t, loc, j))
        raw.append(loc + '\t' + ' '.join(ts) + '\n      \t' + ' | '.join(describe(t) for t in ts))
        raw.append('      \t' + ''.join((settings(t) or '') if not t.startswith('CLEAR{') else '<CLEAR>' for t in ts))

    coverage = {
        'groups': allgroups,
        'stable_key_groups': stable,
        'content_groups_excluding_attested_nulls': len(stream),
        'unknown_or_weak': dict(unknown.most_common()),
    }

    def valid(toks, word, grade_floor=1):
        w = norm(word)
        paths = {0: []}
        for t in toks:
            nxt = {}
            for pos, path in paths.items():
                for p, d in vals(t).items():
                    if rank[d['grade']] < grade_floor:
                        continue
                    pn = '' if p == '∅' else norm(p)
                    if w.startswith(pn, pos):
                        new = pos + len(pn)
                        cand = path + [(p, d['grade'])]
                        if new not in nxt or sum(rank[g] for _, g in cand) > sum(rank[g] for _, g in nxt[new]):
                            nxt[new] = cand
            paths = nxt
            if not paths:
                return None
        return paths.get(len(w))

    rows = []
    counts = Counter()
    if word_plan_specs is not None:
        ptr = 0
        for spec in word_plan_specs:
            n_s, x = spec.split(':', 1)
            n = int(n_s)
            unc = x.startswith('?')
            word = (x[1:] if unc else x).replace('_', ' ')
            part = stream[ptr : ptr + n]
            assert len(part) == n and (n > 0 or (n == 0 and allow_empty_slots)), (ptr, n, spec)
            toks = [t for t, _, _ in part]
            loc = f'{part[0][1]}:{part[0][2]}–{part[-1][1]}:{part[-1][2]}' if part else '(no content group)'
            ptr += n
            good = valid(toks, word)
            count = len(word.split()) if word != '[...]' else 1
            if good and not unc:
                status = 'sure'
                evidence = ' '.join(f'{p}:{g}' for p, g in good)
                if all(g == 'D' for _, g in good):
                    counts['direct_only'] += count
            else:
                status = 'hole'
                evidence = ' '.join(describe(t) for t in toks)
                if not unc:
                    counts['unmarked_mismatch'] += count
            counts[status] += count
            rows.append(
                {
                    'word': word,
                    'location': loc,
                    'groups': ' '.join(toks),
                    'status': status,
                    'count': count,
                    'evidence': evidence,
                }
            )
        assert ptr == len(stream), (ptr, len(stream))

    total = counts['sure'] + counts['hole']
    summary = None
    if total:
        summary = {
            'cipher_words': total,
            'sure': counts['sure'],
            'holes': counts['hole'],
            'direct_only': counts['direct_only'],
            'sure_pct': round(100 * counts['sure'] / total, 2),
            'threshold_95pct_words': (95 * total + 99) // 100,
            'status': 'read' if counts['sure'] * 100 >= 95 * total else 'read in part',
            'groups': allgroups,
            'counted_content_groups': len(stream),
        }
    return '\n'.join(raw) + '\n', coverage, summary, rows

