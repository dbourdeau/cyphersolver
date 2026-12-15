"""Adapter for docs/_replay.py: key_ragazzoni_meister_full.txt applied to R16_transcription_corrected.txt, against
R16_reading.md, as one run.

The cipher is a stream of single digits: two digits make a letter or a name, a marked digit closes a word code, a lone
8 is a null, and a slip of the transcription costs a digit. The division of the stream into codes is the one the
target's decode made (research/reading_audit/b24_bg_decode.py, a beam search; its trace is the comment block of
R16_decode_b24.txt). The adapter checks that trace against the transcription token by token, so that every digit is
accounted for, and looks each code up in the key file afresh: it does not take the trace's values. A digit the decode
dropped is a unit with no value; the null 8 gives nothing; the '.' marks of the transcription are passed over as the
decode does. In two places R16_reading.md states another division than the trace, and the adapter follows the reading
there, as its header and notes give it: "7 0 8 1 8" is 70 + 18 (Ambasciatore di Duca di Ferrara; the trace drops the 1),
and "3^. 9 8" after futu is a dotted 3 and a 9 that the key does not list, then a null (the trace drops the dotted 3 and
reads 98 Spagna). POLYPHONY holds the second values the key material gives: 29 = et (Meister) or che (Lasry's F18
key), and the hooked 26 = che or chi (Meister's table as R16_reread_log.md copies it, "26 che/chi").
The clear heading anchors the alignment. In R16_reading.md [?word] is a word read against a look-alike digit (the file's
own mark, taken as marked), [x] a marked letter and […] the unread tail ("the last eleven digits": eleven holes). Names are written out as the key's words. The
null 8 does not always fall between words, so words are counted over the reading.
"""
import os, re, ast

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key_ragazzoni_meister_full.txt', 'transcription': 'R16_transcription_corrected.txt',
           'reading': 'R16_reading.md'}
POLYPHONY = {'29': ['che'],          # key_F18_lasry.txt: 29 - che; key_ragazzoni_meister_full.txt: 29 - et
             '26¸': ['chi']}         # R16_reread_log.md, Meister's hooked x6 row: "26 che/chi"


def _key():
    key = {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        m = re.match(r'(\S+) - (.+)$', line.strip())
        if m and not line.startswith('#'):
            key[m.group(1)] = m.group(2)
    return key


def _code(group):
    """'3 3' -> 33, '2 6¸' -> 26¸, '1? 8+' -> 18+, '3^. 4' -> 34^., '0^.' -> 0. (the key file's spellings)."""
    toks = [t.replace('?', '') for t in group.split()]
    if len(toks) == 1:
        return '0.' if toks[0] == '0^.' else toks[0]
    a, b = toks
    if a.endswith('^.'):
        return a[0] + b + '^.'
    return a + b


def _trace():
    out = []
    for line in open(os.path.join(HERE, 'R16_decode_b24.txt'), encoding='utf8'):
        if line.startswith("#   ("):
            out.append(ast.literal_eval(line[1:].strip()))
    return out


def _tokens():
    out = []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        if line.startswith('#'):
            continue
        line = line.replace('<CLEARTEXT', ' <CLEARTEXT')
        out += [t for t in re.findall(r'<CLEARTEXT[^>]*>|<SIGNATURE>|\S+', line) if t != '.']
    return out


def mechanical():
    key, toks, i, word = _key(), _tokens(), 0, []
    trace, skip = _trace(), 0
    for n, it in enumerate(trace):
        kind = it[0]
        if skip:
            skip -= 1; continue
        if kind == 'drop' and it[1] == '1' and trace[n + 1][0] == 'sep' and trace[n - 2][:2] == ('n', 'Ambasciatore di'):
            assert toks[i:i + 2] == ['1', '8']          # the reading's division: 70 + 18
            i += 2; skip = 1
            word.append(('18', key.get('18')))
        elif kind == 'drop' and it[1] == '3^.' and trace[n + 1][2:] == ('9 8',):
            assert toks[i:i + 3] == ['3^.', '9', '8']   # the reading's division: futu + a dotted 3 and 9, then a null
            i += 3; skip = 1
            word += [('3^.', None), ('9', None), ('8', '')]
        elif kind == 'clear':
            assert toks[i] == it[1], (toks[i], it)
            i += 1
            t = re.sub(r'<CLEARTEXT\s*(IT\b)?|>|\?', ' ', it[1]).strip()
            if t and t != 'SIGNATURE':
                word.append((None, t))
        elif kind == 'sep':
            assert toks[i] == '8', (toks[i], it)
            i += 1
            word.append(('8', ''))
        elif kind == 'drop':
            assert toks[i] == it[1], (toks[i], it)
            i += 1
            word.append((it[1], None))
        elif kind == 'unk':
            i += 2
            word.append((it[1], None))
        else:
            group = it[2].split()
            assert toks[i:i + len(group)] == group, (toks[i:i + len(group)], it)
            i += len(group)
            code = _code(it[2])
            word.append((code, key.get(code)))
    assert i == len(toks), (i, len(toks))
    return [('R16', [word])]


def reading():
    text, on = [], False
    for line in open(os.path.join(HERE, SOURCES['reading']), encoding='utf8'):
        if line.startswith('## '):
            on = line.startswith('## Reading')
            continue
        if on:
            text.append(line.rstrip('\r\n'))
    return {'R16': ' '.join(text).replace('[…]', '#' * 11)}
