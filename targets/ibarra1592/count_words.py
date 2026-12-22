"""Counts the cipher words of the readings; clear text is left out. A word with a [ ] is a hole; [... n] is n holes. Adds 'words' to COUNTS.json.
Each word read is also given to the latest source of value that one of its signs needs (the order of decrypt.LAYERS):
the letters of the reading are aligned with the unedited key output."""
import json
import re
from difflib import SequenceMatcher
import replay
d = replay.decrypt


def fold(s):
    return re.sub(r'\W', '', s.lower().replace('*', '')).replace('v', 'u').replace('j', 'i')


def layers(no, words):
    """latest layer needed by each word without a bracket"""
    out, chars, src = [], '', []
    for _, toks in d.lines(no):
        for t in toks:
            v, layer, state = d.sign(t)
            if v is None or state in ('lost', 'doubtful'):
                continue
            for c in fold(v):
                chars += c
                src.append(d.LAYERS.index(layer))
    text, owner = '', []
    for i, w in enumerate(words):
        for c in fold(re.sub(r'\[[^\]]*\]', '', w)):
            text += c
            owner.append(i)
    need = {}
    for a, b, n in SequenceMatcher(None, text, chars, autojunk=False).get_matching_blocks():
        for k in range(n):
            need.setdefault(owner[a + k], []).append(src[b + k])
    for i, w in enumerate(words):
        if '[' not in w:
            assert len(need.get(i, [])) == len(fold(w)), (no, w)
            out.append(d.LAYERS[max(need[i])])
    return out


out = {}
for no in d.NOS:
    t = replay.text(no)
    gaps = [int(n or 1) for n in re.findall(r'\[\.\.\.\s*(\d*)\]', t)]
    ws = [w for w in re.sub(r'\[\.\.\.\s*\d*\]', ' ', t).split() if re.search(r'\w', w)]
    bad = [w for w in ws if '[' in w]
    n, h = len(ws) + sum(gaps), len(bad) + sum(gaps)
    by = layers(no, ws)
    each = {k: by.count(k) for k in d.LAYERS if by.count(k)}
    cop, n47 = each.get('copy', 0), each.get('no47', 0)
    out[no] = {'cipher_words': n, 'holes': h, 'read_share': round((n - h) / n, 3), 'read_by_latest_source': each,
               'read_without_the_clear_copy': n - h - cop, 'share_without_the_clear_copy': round((n - h - cop) / n, 3),
               'read_without_no47_or_the_clear_copy': n - h - cop - n47, 'share_without_no47_or_the_clear_copy': round((n - h - cop - n47) / n, 3),
               'holes_list': bad + [f'[... {g}]' for g in gaps]}
tot = {k: sum(v[k] for v in out.values()) for k in ('cipher_words', 'holes', 'read_without_the_clear_copy', 'read_without_no47_or_the_clear_copy')}
n = tot['cipher_words']
out['all'] = {**tot, 'read_share': round((n - tot['holes']) / n, 3), 'share_without_the_clear_copy': round(tot['read_without_the_clear_copy'] / n, 3),
              'share_without_no47_or_the_clear_copy': round(tot['read_without_no47_or_the_clear_copy'] / n, 3)}
f = replay.HERE / 'COUNTS.json'
c = json.loads(f.read_text(encoding='utf-8'))
c['words'] = out
f.write_text(json.dumps(c, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print(json.dumps(out, ensure_ascii=False, indent=1))
