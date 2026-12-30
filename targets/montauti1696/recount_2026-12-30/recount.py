"""recount.py: letters 18, 19, 25 and 27 counted four ways, without changing any filed file.

  key, as filed      the figures of transcriptions/ and the words of scripts/input/reader_words.md
  with the glosses   the same, and a hole counts as read when its word is written over the figures (gloss_words.tsv)
  confirmed          the same two counts with only the 13 figures that a person confirmed (column person = same); profile.json
  figures read again all the figures of figures.tsv put in place of the filed ones (words.tsv: the reader's words that follow),
                     by the key alone, then with the glosses
Method: scripts/divide.py's own division and count, run on temporary copies.
usage: python3 recount_2026-12-30/recount.py [--holes]     (from targets/montauti1696; about half a minute)
"""
import collections, csv, difflib, os, re, shutil, sys, tempfile, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); TARGET = os.path.dirname(HERE)
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(TARGET, 'scripts'))
import strict as S, divide as D

LETTERS = (18, 19, 25, 27)
rows = lambda f: list(csv.DictReader(open(os.path.join(HERE, f), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
fold = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if c.isalnum())


def count(no, trans, words):
    D.LETTERS = S.LETTERS = words
    units, pub, ws, status = D.letter(no, [os.path.join(trans, f + '.txt') for f in S.LETTER_FOLIOS[no]])
    return ws, [status[k] for k in range(len(ws))]


def swap(text, old, new, where):
    assert text.count(old) == 1, (where, old, text.count(old))
    return text.replace(old, new)


def copies(tmp, only=None):
    """transcriptions/ and reader_words.md with the figures read again (only='same': those a person confirmed)"""
    os.makedirs(tmp, exist_ok=True); trans = os.path.join(tmp, 'transcriptions'); shutil.copytree(S.TRANS, trans)
    for r in rows('figures.tsv'):
        if only and r['person'] != only: continue
        path = os.path.join(trans, r['leaf'] + '.txt'); L = open(path, encoding='utf-8').read().split('\n')
        i, = [k for k, l in enumerate(L) if l.startswith(r['line'] + ': ')]
        L[i] = swap(L[i], r['filed'], r['read_again'], (r['leaf'], r['line']))
        open(path, 'w', encoding='utf-8').write('\n'.join(L))
    text = open(S.LETTERS, encoding='utf-8').read()
    for r in rows('words.tsv'):
        if only and r['person'] != only: continue
        a = text.index(f"\n## {r['letter']}. "); b = text.find('\n## ', a + 4); b = len(text) if b < 0 else b
        part = text[a:b].replace('› ‹', '›\n‹')
        part = swap(part, r['reader_words_filed'].replace('› ‹', '›\n‹'), r['reader_words_read_again'], r['letter'])
        text = text[:a] + part + text[b:]
    words = os.path.join(tmp, 'reader_words.md'); open(words, 'w', encoding='utf-8').write(text)
    return trans, words


if __name__ == '__main__':
    tmp = tempfile.mkdtemp(); filed_words = S.LETTERS
    sets = [copies(os.path.join(tmp, 'same'), 'same'), copies(os.path.join(tmp, 'all'))]
    print('letter\tkey, as filed\twith the glosses\tconfirmed by a person, key\tconfirmed, with the glosses\tfigures read again, key\tfigures read again, with the glosses')
    for no in LETTERS:
        ws, st = count(no, S.TRANS, filed_words)
        g = {int(r['word_no']): r for r in rows('gloss_words.tsv') if r['letter'] == str(no)}
        for k, r in g.items(): assert ws[k] == r['word_filed'] and st[k] != 'read', (no, k, ws[k], st[k])
        cell = lambda n, W: f'{n}/{W} {100 * n / W:.1f}%'
        k1 = st.count('read'); out = [cell(k1, len(ws)), cell(k1 + len(g), len(ws))]
        holes = [('with the glosses', [ws[k] for k, s in enumerate(st) if s != 'read' and k not in g])]
        for name, (trans, words) in zip(('confirmed, with the glosses', 'all read again, with the glosses'), sets):
            ws2, st2 = count(no, trans, words); same = {}      # word number as filed -> word number after the change
            for a, b, n in difflib.SequenceMatcher(None, [fold(w) for w in ws], [fold(w) for w in ws2], autojunk=False).get_matching_blocks():
                for q in range(n): same[a + q] = b + q
            g2 = {same[k] for k in g}
            out += [cell(st2.count('read'), len(ws2)), cell(sum(s == 'read' or k in g2 for k, s in enumerate(st2)), len(ws2))]
            holes.append((name, [ws2[k] for k, s in enumerate(st2) if s != 'read' and k not in g2]))
        print(no, *out, sep='\t', flush=True)
        if '--holes' in sys.argv:
            for name, h in holes: print(f'   holes, {name}:', '; '.join(h))
    shutil.rmtree(tmp)
