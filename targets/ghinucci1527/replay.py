"""Adapter for docs/_replay.py: key.tsv applied to r8613_tokens.txt, against r8613_reading.txt, line by line.

The decode rule is decode.py's: one token, one key value; '-' is a null. POLYPHONY is the one
second value key.tsv's notes give (p+ = s, "also 'a' in aut/amicitiam?"). '-' is a null (it gives nothing); a token with no value is an
open code. Clear text ({...} in the transcription) is kept only to anchor the alignment, and a clear word
marked uncertain (?) anchors only when the reading's line has that word. In the reading, <...> is the
deciphered text and the rest is clear; [..n] (n tokens not read) is a hole; (?) after a word marks it doubtful and is
dropped; a word in ( ) or [ ] is supplied (a marked emendation). The cipher runs on without word division, so words
are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'r8613_tokens.txt', 'reading': 'r8613_reading.txt'}
POLYPHONY = {'p+': ['a']}     # key.tsv's own note on p+: "also 'a' in aut/amicitiam?"


def _key():
    key = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        line = line.rstrip('\n')
        if not line or line.startswith('%%'):
            continue
        t, v = line.split('\t')[:2]
        key[t] = '' if v == '-' else v
    return key


def _fold(w):
    return re.sub(r'[^a-z]', '', w.lower())


def mechanical():
    key = _key()
    rwords = {}
    for lab, (t, _) in reading_runs(merge=False).items():
        rwords[lab] = {_fold(w) for w in t.split()}
    out, label = [], None
    for line in open(os.path.join(HERE, 'r8613_tokens.txt'), encoding='utf8'):
        line = line.rstrip('\n')
        m = re.match(r'# (P\d+) line (\d+)', line)
        if m:
            label = f'{m.group(1)}.{int(m.group(2)):02d}'; continue
        if line.startswith('#') or label is None or not line.strip():
            continue
        word = []
        for tok in re.findall(r'\{[^}]*\}|\S+', line):
            if tok.startswith('{'):              # clear text anchors; a word marked uncertain (?) only when the
                clear = ' '.join(w.rstrip('?') for w in tok[1:-1].split()   # reading's line has it as written
                                 if not w.endswith('?') or _fold(w) in rwords.get(label, ()))
                if clear:
                    word.append((None, clear))
            else:
                word.append((tok, key.get(tok)))
        out.append((label, [word]))
        label = None
    return out


def reading_runs(merge=True):
    """-> {label: (text, [(line number in r8613_reading.txt, offset of the line in text)])}. The text is the line after
    its number, rewritten without changing its length: [..n] becomes a hole #, (?) and the angle brackets become
    spaces, (word) becomes [word]. A reading line with no transcription line (all clear) joins the line before it."""
    have = {label for label, _ in mechanical()} if merge else None
    out, part, last = {}, None, None
    for n, line in enumerate(open(os.path.join(HERE, 'r8613_reading.txt'), encoding='utf8')):
        line = line.rstrip('\n')
        if re.fullmatch(r'P\d+', line.strip()):
            part = line.strip(); continue
        m = re.match(r'(\d+)(\s+)(.*)$', line)
        if not m or part is None or line.startswith('#'):
            continue
        t = ' ' * m.start(3) + m.group(3)
        t = re.sub(r'\[\.\.\d*\]', lambda x: ' #'.ljust(len(x.group())), t)
        t = t.replace('(?)', '   ').replace('<', ' ').replace('>', ' ')
        t = re.sub(r'\((\w+)\)', r'[]', t)
        label = f'{part}.{int(m.group(1)):02d}'
        if merge and label not in have and last in out:
            text, offs = out[last]
            out[last] = (text + ' ' + t, offs + [(n, len(text) + 1)])
            continue
        out[label] = (t, [(n, 0)]); last = label
    return out


def reading():
    return {k: t for k, (t, _) in reading_runs().items()}
