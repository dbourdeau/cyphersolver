"""Shared tokenizer: a group's sign string -> list of sign tokens.
'_' underline flags are dropped; a '-' tie is fused to the sign after it ('- o' -> '-o', '- E' -> '-E');
a mark token starting with '^' is fused to the sign before it ('4 ^:' -> '4^:'); a group in braces is clear text
and gives no tokens."""
def toks(signs):
    s = signs.strip()
    if not s or s.startswith('{') or s == '-': return []
    out = []; tie = False
    for t in s.split():
        if t in ('_', '>'): continue
        if t == '-': tie = True; continue
        if t.startswith('^'):
            if out: out[-1] += t
            continue
        out.append(('-' if tie else '') + t); tie = False
    return out
