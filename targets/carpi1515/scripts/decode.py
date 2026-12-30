"""Decode the settled transcriptions of 34-1-41 with key/KEY_carpi1515.tsv, unedited (no departure, no supplied letter).

Tokens: the frozen round-2 tokenizer (verification/r2_2026-11-28/scripts/tokens.py: ties fused to the next sign, marks
fused to the sign before); then '+' followed by 'o' is one token '+o', and a plain circle followed by a plain or tied
circle is one token 'OO' (two circles = n), taken left to right. A '?' after a code (reader's doubt) is ignored for
lookup. A '^.' tick is dropped; a '^~' arc (nasal bar) prints '~' after the sign's value. Nulls (value 'NULL': 2, 5,
M1) drop out; a group containing only nulls prints as [null]. Nomenclator signs print as <Papa>, <Veneti>,
<Rex_Arragoniae>. Codes with no value print as {code}; punctuation prints as written.
Output: decryption_carpi1515.txt, decryption_groups.tsv, and validation.tsv in the target folder.
usage: python3 scripts/decode.py"""
import csv, sys
from pathlib import Path
T = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(T / 'verification' / 'r2_2026-11-28' / 'scripts'))
from tokens import toks as base_toks
PUNCT = {'.', ':', '/'}
def load_key():
    return {r['code']: r['value'] for r in csv.DictReader(open(T / 'key' / 'KEY_carpi1515.tsv', encoding='utf8'), delimiter='\t')}
def tokens(signs):
    t = [x.rstrip('?') or x for x in base_toks(signs)]
    out = []; i = 0
    while i < len(t):
        x = t[i]; nx = t[i + 1] if i + 1 < len(t) else None
        bx = x.split('^')[0]; bn = nx.split('^')[0] if nx else None
        if bx == '+' and bn == 'o': out.append('+o' + x[len(bx):] + (nx[1:] if nx else '')); i += 2; continue
        if bx == 'o' and bn in ('o', '-o'): out.append('OO' + x[len(bx):] + nx[len(bn):]); i += 2; continue
        out.append(x); i += 1
    return out
def value(tok, K):
    if tok in PUNCT: return tok, 'punct'
    if tok in K:
        if K[tok] == 'NULL': return '', 'null'
        return K[tok], 'key'
    marks = ''
    if '^' in tok and not tok.startswith('V^o'):
        base, *ms = tok.split('^'); marks = ''.join('~' for m in ms if m.startswith('~')); tok = base
    if tok in K:
        if K[tok] == 'NULL': return '', 'null'
        return K[tok] + marks, 'key'
    if tok.startswith('-') and tok[1:] in K:
        if K[tok[1:]] == 'NULL': return '', 'null'
        return K[tok[1:]] + marks, 'key'
    return '{' + tok + '}', 'none'
def decode_group(signs, K):
    vals = [value(t, K) for t in tokens(signs)]
    d = ''.join(v for v, k in vals)
    if not d and any(k == 'null' for _, k in vals):
        return '[null]'
    return d
if __name__ == '__main__':
    K = load_key()
    out = ['Carpi to Maximilian I, Rome, 31 Aug 1515 (HHStA RK Maximiliana 34-1-41): the cipher, decoded with',
           'key/KEY_carpi1515.tsv and nothing else (scripts/decode.py). One group per space; [null] = a group of null',
           'signs only (2, 5, M1 drop out inside words); <...> = nomenclator sign; {code} = a sign with no value in the',
           'key; ~ = an arc (nasal bar) over the sign before. Not edited: see reading/ for the reading.', '']
    gw = [['page', 'line', 'grp', 'signs', 'tokens', 'decoded', 'unvalued_tokens']]
    val_rows = ['# model: la-letters',
                '# source: decryption_groups.tsv (scripts/decode.py with key/KEY_carpi1515.tsv, no departures)',
                '# note: one line per sign token; nulls (2, 5, M1) marked -; nomenclator signs and unread X5 left out as ?']
    tot = {'tokens': 0, 'null': 0, 'none': 0}
    for page, fn in (('106r', '106r_settled.tsv'), ('106v', '106v_settled.tsv')):
        rows = list(csv.DictReader(open(T / 'transcription' / fn, encoding='utf8'), delimiter='\t'))
        rows.sort(key=lambda r: (int(r['line']), float(r['x'] or 0)))
        out.append(f'fol. {page}'); lines = {}
        for r in rows:
            if r['signs'].strip().startswith('{'):
                lines.setdefault(int(r['line']), []).append('[clear text]'); continue
            tk = tokens(r['signs']); vals = [value(t, K) for t in tk]
            nn = sum(1 for v, k in vals if k == 'none')
            tot['tokens'] += sum(1 for v, k in vals if k != 'punct')
            tot['null'] += sum(1 for v, k in vals if k == 'null')
            tot['none'] += nn
            d = ''.join(v for v, k in vals)
            if not d and any(k == 'null' for _, k in vals):
                d = '[null]'
            lines.setdefault(int(r['line']), []).append(d)
            gw.append([page, r['line'], r['grp'], r['signs'], ' '.join(tk), d, nn])
            for t, (v, k) in zip(tk, vals):
                if k == 'punct':
                    continue
                if k == 'null':
                    val_rows.append(f"{t}\t-")
                elif k == 'key' and not v.startswith('<'):
                    val_rows.append(f"{t.split('^')[0] if not t.startswith('V^o') else t}\t{v.rstrip('~')}")
                else:
                    val_rows.append(f"{t}\t?")
        for ln in sorted(lines): out.append(f'{page} {ln:2}: ' + ' '.join(lines[ln]))
        out.append('')
    out.append(f"sign tokens {tot['tokens']}; nulls {tot['null']}; tokens with no value in the key {tot['none']}")
    with open(T / 'decryption_carpi1515.txt', 'w', encoding='utf8', newline='\n') as f: f.write('\n'.join(out) + '\n')
    with open(T / 'decryption_groups.tsv', 'w', encoding='utf8', newline='\n') as f:
        for r in gw: f.write('\t'.join(map(str, r)) + '\n')
    with open(T / 'validation.tsv', 'w', encoding='utf8', newline='\n') as f:
        f.write('\n'.join(val_rows) + '\n')
    print('\n'.join(out))
