#!/usr/bin/env python3
"""Word count of this folder, read from its files: nothing is typed in here.

    python3 scripts/recount.py            # table of cipher words, holes and image-only reads per document
    python3 scripts/recount.py --check    # also exit 1 when the files disagree with each other or with profile.json

Inputs (all in the target folder):
  transcription.tsv   the frozen sign copy
  doubts.tsv          every doubtful sign: the shape read, the other shapes the image allows, whether they change the value
  words.tsv           the reading word by word: which signs carry each word, and the word as printed in the reading
  texts/*_reading.md  the readings (words.tsv is checked against them)
  scripts/decode.py   the key: value and source of every sign
  profile.json        cipher_words and holes of each outcome.texts entry are checked against the count

Rules (NOTES.md, Counting):
  A cipher word is one with at least one cipher sign; clear words do not count.
  A word is a hole when the reading brackets any of its letters. The script checks that every word whose key output
  differs from the reading, or that has a sign without a counted value, is bracketed; a bracketed word that the key
  gives in full must say why in words.tsv (lost, illegible, a writer's slip).
  A value from the standard rune row, a period table or a number alphabet counts. A value recovered from this text
  (or a shape analogy) counts when at least two different words of the text fix it (maintainer's review of #4594,
  28 Dec 2026: "If several different words of the text fix a value ... it is a normal key value and may count");
  fixed by one word only, it is a hole. A value taken from another manuscript's key counts and is reported apart.
  Image only: a read word none of whose signs is doubtful in doubts.tsv (changes_value = yes).
  Context: a read word, with doubtful signs settled by the 26 Dec 2026 rule (the image allows few shapes, listed
  in doubts.tsv; the key is independent of the passage; only one shape gives a word in the sentence).
"""
import importlib.util, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('decode', os.path.join(HERE, 'scripts', 'decode.py'))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)


def fold(s):
    s = s.lower().replace('ð', 'd').replace('ö', 'o')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    s = s.replace('j', 'i').replace('y', 'i').replace('v', 'u')
    return ''.join(c for c in s if c.isalpha() or c == '?')


def tsv(name):
    rows = []
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        head = None
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            cells = line.rstrip('\n').split('\t')
            if head is None:
                head = cells; continue
            rows.append(dict(zip(head, cells + [''] * (len(head) - len(cells)))))
    return rows


def reading_words(path):
    """Cipher words of a reading file, in order: «clear» passages and comment lines dropped, punctuation stripped."""
    out = []
    for line in open(os.path.join(HERE, path), encoding='utf-8'):
        if line.startswith('#'):
            continue
        line = re.sub(r'«[^»]*»', ' ', line)
        for tok in line.split():
            tok = tok.strip('.,;:!?()')
            if tok and any(c.isalpha() or c == '#' for c in tok):
                out.append(tok)
    return out


def analyse():
    """-> (results per document, fixers, problems, counted(), units by (doc, id)). Used by main() and by replay.py."""
    problems = []
    units = D.units()                                   # doc -> [unit dict]
    U = {(d, u['id']): u for d, us in units.items() for u in us}
    doubts = {(r['doc'], r['unit']): r for r in tsv('doubts.tsv')}
    words = tsv('words.tsv')

    # doubts.tsv covers every transcription row that lists alternatives
    for r in D.load():
        if r.get('alt', '').strip():
            pre = D.row_prefix(r)
            if not any(u.startswith(pre) for (_, u) in doubts):
                problems.append(f'transcription row {pre} lists alternatives but has no line in doubts.tsv')

    # the words that fix each non-standard sign (distinct words across the folder)
    fixers = {}
    for w in words:
        for uid in w['units'].split():
            u = U.get((w['doc'], uid))
            if u and u['source'] in D.WORD_SOURCES:
                fixers.setdefault(u.get('keyrow', u['sign']), set()).add(fold(w['reading']))

    def counted(u):
        if u['value'] is None:
            return False
        if u['source'] in D.WORD_SOURCES:
            return len(fixers.get(u.get('keyrow', u['sign']), ())) >= 2
        return u['source'] in D.COUNTED_SOURCES

    res = {}
    for doc in D.DOCS:
        ws = [w for w in words if w['doc'] == doc]
        printed = []
        for f in D.DOCS[doc]['readings']:
            printed += reading_words(f)
        if [w['reading'] for w in ws] != printed:
            problems.append(f'{doc}: words.tsv readings {[w["reading"] for w in ws]} differ from the reading file(s) {printed}')
        n = holes = img = outside = 0
        rows = []
        seen = set()
        for w in ws:
            us = []
            for uid in w['units'].split():
                if (doc, uid) not in U:
                    problems.append(f'{doc} word {w["n"]}: unit {uid} not in the transcription'); continue
                us.append(U[(doc, uid)]); seen.add(uid)
            if not us:
                continue
            n += 1
            key = ''.join(u['value'] or '?' for u in us)
            plain = w['reading'].replace('[', '').replace(']', '')
            key_ok = fold(key) == fold(plain)
            src_ok = all(counted(u) for u in us)
            bracketed = '[' in w['reading']
            if not bracketed and not (key_ok and src_ok):
                problems.append(f'{doc} word {w["n"]} "{w["reading"]}": key gives "{key}"'
                                f'{"" if src_ok else " with an uncounted value"} but the reading does not bracket it')
            if bracketed and key_ok and src_ok and not w.get('note', '').strip():
                problems.append(f'{doc} word {w["n"]} "{w["reading"]}" is bracketed although the key gives it: say why in words.tsv')
            doubtful = [u['id'] for u in us if doubts.get((doc, u['id']), {}).get('changes_value') == 'yes']
            if bracketed:
                holes += 1; st = 'hole'
            else:
                st = 'read'
                if not doubtful:
                    img += 1; st = 'read (image)'
                else:
                    st = 'read (context: ' + ', '.join(doubtful) + ')'
                if any(u['source'] == 'outside' for u in us):
                    outside += 1; st += ' [value from another manuscript]'
            rows.append((w['n'], w['reading'], key, st))
        missing = [u['id'] for u in units[doc] if u['id'] not in seen and u.get('in_words', True)]
        if missing:
            problems.append(f'{doc}: signs in no word of words.tsv: {missing}')
        res[doc] = dict(n=n, holes=holes, read=n - holes, image=img, outside=outside, rows=rows)
    return res, fixers, problems, counted, U


def main():
    res, fixers, problems, counted, U = analyse()
    print(f"{'document':16} {'words':>5} {'read':>5} {'image':>6}   read%  image%")
    T = [0, 0, 0, 0]
    for doc, r in res.items():
        print(f"{doc:16} {r['n']:>5} {r['read']:>5} {r['image']:>6}   {100*r['read']/r['n']:5.1f}  {100*r['image']/r['n']:5.1f}"
              + (f"   (read without values from another manuscript: {r['read']-r['outside']})" if r['outside'] else ''))
        T = [T[0] + r['n'], T[1] + r['read'], T[2] + r['image'], T[3] + r['outside']]
    if len(res) > 1:
        print(f"{'TOTAL':16} {T[0]:>5} {T[1]:>5} {T[2]:>6}   {100*T[1]/T[0]:5.1f}  {100*T[2]/T[0]:5.1f}")
    print('\nNon-standard values and the different words that fix them (counted at two or more):')
    for sign, fx in sorted(fixers.items()):
        print(f"  {sign:14} {'counts' if len(fx) >= 2 else 'hole  '}  {', '.join(sorted(fx))}")
    if '-v' in sys.argv or '--words' in sys.argv:
        for doc, r in res.items():
            print('\n' + doc)
            for n_, rd, key, st in r['rows']:
                print(f'  {n_:>3} {rd:22} key {key:16} {st}')

    # profile.json agrees
    prof = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))
    for t in prof.get('outcome', {}).get('texts', []):
        r = res.get(t.get('doc'))
        if r and (t.get('cipher_words') != r['n'] or t.get('holes') != r['holes']):
            problems.append(f"profile.json {t.get('doc')}: cipher_words/holes {t.get('cipher_words')}/{t.get('holes')}, count {r['n']}/{r['holes']}")
    fr = prof.get('outcome', {}).get('fraction_read')
    if isinstance(fr, (int, float)) and T[0] and abs(fr - T[1] / T[0]) > 0.0005:
        problems.append(f'profile.json fraction_read {fr} differs from {T[1]}/{T[0]} = {T[1]/T[0]:.3f}')

    if problems:
        print('\nPROBLEMS:'); [print('  ' + p) for p in problems]
    else:
        print('\nchecks: words.tsv, readings, doubts.tsv, key and profile.json agree')
    if '--check' in sys.argv and problems:
        sys.exit(1)


if __name__ == '__main__':
    main()
