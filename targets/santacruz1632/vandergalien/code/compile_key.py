#!/usr/bin/env python3
"""compile_key.py OUT.json PAIR.align [PAIR.align ...]
Compile a key table from aligned cipher/decipherment pairs.

Input lines:  <line-id> tok=val tok=val ... ; "~" = null; tok^X = token cancelled by null sign X above it; tok^4 = token under the\ndoubling mark (read twice);
CLEAR(...) = clear words; "?" before a value = the value the sense wants but that the token does not otherwise
have (recorded as an anomaly, not entered in the key). Lines starting with # are comments.

Output JSON: {"entries": {token: {"values": {value: [witnesses]}, "primary": value, "n": count}},
              "anomalies": [...], "sources": [...]}
Also prints the plaintext each pair spells, so it can be read against the contemporary decipherment."""
import sys, json, re, os, collections

def parse(path):
    name = os.path.basename(path).replace('.align', '')
    rows = []
    for raw in open(path, encoding='utf-8'):
        line = raw.rstrip('\n')
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        parts = line.split()
        lid = parts[0]
        body = line[len(lid):].strip()
        toks = []
        # split respecting CLEAR(...)
        i = 0
        while i < len(body):
            if body[i].isspace():
                i += 1; continue
            if body.startswith('CLEAR(', i):
                depth = 0; j = i + 5
                while j < len(body):
                    if body[j] == '(':
                        depth += 1
                    elif body[j] == ')':
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                toks.append(('CLEAR', body[i + 6:j]))
                i = j + 1
            else:
                j = i
                while j < len(body) and not body[j].isspace():
                    j += 1
                item = body[i:j]
                if '=' not in item:
                    raise SystemExit(f'{path} {lid}: bad item {item!r}')
                t, v = item.split('=', 1)
                toks.append((t, v))
                i = j
        rows.append((name, lid, toks))
    return rows

def main():
    out = sys.argv[1]
    entries = collections.defaultdict(lambda: collections.defaultdict(list))
    anomalies = []
    sources = []
    for path in sys.argv[2:]:
        rows = parse(path)
        sources.append(os.path.basename(path))
        text = []
        for name, lid, toks in rows:
            for t, v in toks:
                if t == 'CLEAR':
                    text.append('{' + v + '}')
                    continue
                wit = f'{name}:{lid}'
                if '^' in t:
                    base, null = t.split('^', 1)
                    if null == '4':      # the doubling mark: the sign under it is read twice
                        entries[base][v].append(wit + ' (under the doubling mark)')
                        entries['^4']['(the sign under this mark is read twice)'].append(wit + ' (above ' + base + ')')
                        text.append(v); text.append(v)
                        continue
                    entries[null]['~'].append(wit + ' (above ' + base + ')')
                    continue
                if v.startswith('?'):
                    anomalies.append({'token': t, 'wanted': v[1:], 'where': wit})
                    text.append('<' + v[1:] + '>')
                    continue
                entries[t][v].append(wit)
                if v != '~':
                    text.append(v)
        print(f'== {os.path.basename(path)}')
        print(' '.join(text))
        print()
    table = {}
    for t, vals in entries.items():
        ordered = sorted(vals.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        table[t] = {'primary': ordered[0][0], 'n': sum(len(w) for _, w in ordered),
                    'values': {v: w for v, w in ordered}}
    def sortkey(t):
        return (0, int(t)) if t.isdigit() else (1, t.lower())
    table = {t: table[t] for t in sorted(table, key=sortkey)}
    json.dump({'sources': sources, 'entries': table, 'anomalies': anomalies}, open(out, 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    multi = {t: list(e['values']) for t, e in table.items() if len(e['values']) > 1}
    print(f'{len(table)} tokens; {sum(e["n"] for e in table.values())} aligned occurrences; '
          f'{len(multi)} tokens with more than one value; {len(anomalies)} anomalies')
    for t, vs in multi.items():
        print('  multi:', t, {v: len(table[t]["values"][v]) for v in vs})
    for a in anomalies:
        print('  anomaly:', a)

if __name__ == '__main__':
    main()
