"""prep_tokens.py - turn a settled cipher transcription (one token per settled group, conventions of
TRANSCRIPTION_CONVENTIONS.md) into key/holdout tokens. Applied identically to the training text (30 Mar 1674)
and to the held-out text. Rules: drop '?'; '^' dropped on numbers, kept on letter signs (t^ differs from t);
'0'/'~0' -> 'o'/'~o'; '#inf' -> 'x' (copy A's cursive x); '#' -> 'sg_' (measure.py treats '#' lines as comments);
'[lost]' and '??' -> '?' (illegible, cuts a run); '.', ',', '=', '-' dropped; clear text in braces -> '|'.
Usage: python3 -I prep_tokens.py IN.txt > OUT.txt   (IN: tokens separated by spaces/newlines)"""
import re, sys
def prep(t):
    if t.startswith('{'):
        return '|'
    if t in ('.', ',', '=', '-'):
        return None
    t = t.replace('?', '') if t not in ('??',) else t
    if t in ('[lost]', '??', ''):
        return '?'
    if re.fullmatch(r'~?\d+\^?', t):
        t = t.replace('^', '')
    if t == '0': t = 'o'
    if t == '~0': t = '~o'
    t = t.replace('#inf', 'x').replace('#', 'sg_')
    return t
if __name__ == '__main__':
    text = open(sys.argv[1], encoding='utf-8').read()
    toks = re.findall(r'\{[^}]*\}|\S+', text)
    out = [p for p in (prep(t) for t in toks) if p]
    # collapse repeated breaks
    res = []
    for t in out:
        if t == '|' and (not res or res[-1] == '|'):
            continue
        res.append(t)
    print(' '.join(res))
