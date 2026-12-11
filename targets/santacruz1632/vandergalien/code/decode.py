#!/usr/bin/env python3
"""decode.py --tx transcription.txt --key key.json [--grid grid.json] [--extra extra.json] --out decryption.txt
             [--stats s.json] [--stream stream.json]

Unedited output of the key on the transcription, line by line.
Rules (stated in keyB/SIGNS.md and in each key file):
  - a leading `?` (doubtful sign) is dropped for the lookup;
  - a whole token that has its own entry in `extra` (for example `2^"`) takes that value;
  - `A^B`: B in {TRI, h4, END} (a null sign above A) cancels A; B = 4 (the doubling mark, attested) reads A twice;
    B = PSI reads A twice only when `extra` carries the entry `^PSI` = double (an inferred rule: the second copy
    is then graded as that entry); B = CAR (caret) or `"` (marks of unknown function) leaves A as it is;
  - CLEAR(...) passes through in braces;
  - a token with no value is shown as <token>; a null as ~.
Values: `key` gives grade C/P values (primary value used); `grid` gives grade I values (shown with a trailing *);
`extra` (round 2 and later) gives values added after the freeze, each with its grade (shown with a trailing + if
its grade is not C, P or I).
--stream writes one record per token (line, token, kind, parts with value and grade, doubt, mark) for count_words.py."""
import argparse, json, re, sys

NULL_ABOVE = {'TRI', 'h4', 'END'}

def load(args):
    key = json.load(open(args.key, encoding='utf-8'))
    val = {}
    grade = {}
    for t, e in key['entries'].items():
        val[t] = e['primary']; grade[t] = e['values'][e['primary']]['grade']
    if args.grid:
        g = json.load(open(args.grid, encoding='utf-8'))
        for t, e in g['entries'].items():
            if t not in val:
                val[t] = e['value']; grade[t] = 'I'
    if args.extra:
        x = json.load(open(args.extra, encoding='utf-8'))
        for t, e in x['entries'].items():
            val[t] = e['value']; grade[t] = e['grade']
    return val, grade

def parse_line(body):
    """yield ('clear', text) or ('tok', token)"""
    i = 0
    while i < len(body):
        if body[i].isspace():
            i += 1; continue
        if body.startswith('CLEAR(', i):
            j = body.index(')', i)
            yield ('clear', body[i + 6:j]); i = j + 1
        else:
            j = i
            while j < len(body) and not body[j].isspace():
                j += 1
            yield ('tok', body[i:j]); i = j

def decode_token(tok, val, grade):
    """return list of (shown, value_or_None, grade_or_None, kind)"""
    t = tok.lstrip('?')
    above = None
    if t in val and '^' in t:                       # a marked sign with its own entry (extra)
        v = val[t]; g = grade[t]
        mark = '' if g in ('C', 'P') else ('*' if g == 'I' else '+')
        return [(v + mark, v, g, 'value')]
    if '^' in t:
        t, above = t.split('^', 1)
    if above in NULL_ABOVE:
        return [('(' + t + ')', None, None, 'cancelled')]
    if t in val:
        v = val[t]; g = grade[t]
        if v == '~':
            return [('~', None, g, 'null')]
        mark = '' if g in ('C', 'P') else ('*' if g == 'I' else '+')
        out = [(v + mark, v, g, 'value')]
        if above == '4':
            out.append((v + mark, v, g, 'value'))
        elif above == 'PSI' and val.get('^PSI') == 'double':
            g2 = grade['^PSI']
            out.append((v + ('*' if g2 == 'I' else ''), v, g2, 'value'))
        return out
    return [('<' + t + '>', None, None, 'unknown')]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tx', required=True); ap.add_argument('--key', required=True)
    ap.add_argument('--grid'); ap.add_argument('--extra')
    ap.add_argument('--out', required=True); ap.add_argument('--stats'); ap.add_argument('--stream')
    args = ap.parse_args()
    val, grade = load(args)
    out = [f'# Decryption: unedited output of the key on the transcription, line by line.',
           f'# key: {args.key}' + (f'; grid: {args.grid}' if args.grid else '') + (f'; extra: {args.extra}' if args.extra else ''),
           '# ~ = null sign; (x) = group cancelled by a null sign written above it; <x> = sign with no value in the key;',
           '# value* = value inferred from the syllable table (grade I); value+ = value added after the freeze with a grade',
           '# other than C or P (see the key file); {..} = words in clear. A group under the doubling mark is given twice.']
    n = dict(tokens=0, value=0, null=0, cancelled=0, unknown=0, value_C=0, value_P=0, value_I=0, value_other=0)
    unknown = {}
    stream = []
    for raw in open(args.tx, encoding='utf-8'):
        line = raw.rstrip('\n')
        if line.startswith('##'):
            out.append(line); continue
        if not line.strip() or line.startswith('#'):
            continue
        lid, body = line.split(' ', 1)
        shown = []
        for kind, x in parse_line(body):
            if kind == 'clear':
                shown.append('{' + x + '}')
                stream.append(dict(line=lid, tok='CLEAR', kind='clear', text=x, doubt=False, mark=None, parts=[]))
                continue
            n['tokens'] += 1
            for s, v, g, k in decode_token(x, val, grade)[:1]:
                n[k] += 1
                if k == 'value':
                    n['value_' + (g if g in ('C', 'P', 'I') else 'other')] += 1
                if k == 'unknown':
                    u = x.lstrip('?').split('^')[0]; unknown[u] = unknown.get(u, 0) + 1
            parts = decode_token(x, val, grade)
            shown.extend(s for s, v, g, k in parts)
            stream.append(dict(line=lid, tok=x, kind=parts[0][3], doubt=x.startswith('?'),
                               mark=(x.split('^', 1)[1] if '^' in x else None),
                               parts=[dict(value=v, grade=g) for s, v, g, k in parts if k == 'value']))
        out.append(f'{lid} {body}')
        out.append(f'\t{" ".join(shown)}')
    open(args.out, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    n['coverage'] = round((n['value'] + n['null'] + n['cancelled']) / max(1, n['tokens']), 4)
    n['unknown_types'] = dict(sorted(unknown.items(), key=lambda kv: (-kv[1], kv[0])))
    if args.stats:
        json.dump(n, open(args.stats, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if args.stream:
        json.dump(stream, open(args.stream, 'w', encoding='utf-8'), ensure_ascii=False)
    print(json.dumps({k: v for k, v in n.items() if k != 'unknown_types'}))
    print('unknown types:', len(unknown), ' '.join(f'{k}:{v}' for k, v in n['unknown_types'].items()))

if __name__ == '__main__':
    main()
