from tokens import toks as base
def toks(signs):
    t = base(signs); out = []; i = 0
    while i < len(t):
        if t[i] in ('o', 's') and i + 1 < len(t) and t[i + 1] in ('o', 's'):
            out.append('OO'); i += 2
        else:
            out.append(t[i]); i += 1
    return out
