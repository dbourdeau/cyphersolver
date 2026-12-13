"""Adapter for docs/_replay.py: key.tsv applied to the cipher numbers of the three letters, against their readings.

Each decryption_<date>.tsv row is one cipher word or code as written (numbers in the order of the page, with the
table the word is in: the table is set by the last one-digit indicator written before it, 6 = A, 3 = B, 5 = C,
9 = D, 4 = E, as transcription_<date>.txt shows; the ranges 33-55, 56-77 and 78-100 belong to one table each, and
10-32 to A or B). Numbers of 110 and more are codes. key.tsv gives every value; open codes have none. One label per
page side (main text and margin apart). The cipher marks word ends with a full stop but runs words together in
places, so words are counted over the reading (DIVIDED = False). In the reading, *{...}* is a code with its value,
*[NNN]* an open code (read here as a hole), letters in [ ] are supplied by the reader.
"""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
DATES = ['1673-06-21', '1674-01-17', '1674-12-05']
SOURCES = {'key': 'key.tsv', 'transcription': 'decryption_*.tsv (numbers of transcription_*.txt)',
           'reading': 'reading_*.md'}
IND = {'A': '6', 'B': '3', 'C': '5', 'D': '9', 'E': '4'}


def load_key():
    alph, nom = {}, {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        line = line.rstrip('\n').replace('\r', '')
        if not line or line.startswith('#') or line.startswith('alphabet\t'):
            continue
        a, code, value, kind = line.split('\t')[:4]
        if kind == 'nomenclator':
            nom[code] = value or None
        else:
            alph.setdefault(a, {})[code] = value
    return alph, nom


def label(d, r):
    return f"{d} {r['scan']}{r['side']}" + (' margin' if r['place'] == 'margin' else '')


def mechanical():
    alph, nom = load_key()
    out = {}
    order = []
    for d in DATES:
        with open(os.path.join(HERE, f'decryption_{d}.tsv'), encoding='utf-8') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                lab = label(d, r)
                if lab not in out:
                    out[lab] = []; order.append(lab)
                if r['kind'] == 'code':
                    out[lab].append([(r['numbers'], nom.get(r['numbers']))])
                    continue
                word = []
                for n in r['numbers'].split(','):
                    v = alph[IND[r['table']]].get(n) if n.isdigit() else None
                    word.append((r['table'] + n, v))
                out[lab].append(word)
    return [(lab, out[lab]) for lab in order]


def reading():
    res = {}
    for d in DATES:
        txt = open(os.path.join(HERE, f'reading_{d}.md'), encoding='utf-8').read().replace('\r', '')
        body = txt.split('\n## Reading\n', 1)[1].split('\n## ', 1)[0]
        for para in body.split('\n\n'):
            para = para.strip()
            m = re.match(r'\*\*\[(\d{4})([LR])\]\*\*', para) or re.match(r'\*In the margin of (\d{4})([LR]):\*', para)
            if not m:
                continue
            lab = f'{d} {m.group(1)}{m.group(2)}' + (' margin' if para.startswith('*In the margin') else '')
            para = para[m.end():]
            spans = re.findall(r'\*([^*]+)\*', para)
            words = []
            for s in spans:
                s = re.sub(r'\[\d{3}\]', ' # ', s)            # open code: a hole
                s = s.replace('{', ' ').replace('}', ' ').replace('^', '')
                words.append(s)
            if any(w.strip() for w in words):
                res[lab] = ' '.join(words)
    return res


if __name__ == '__main__':
    import json
    # counts by the bracket rule, recomputed from the readings, against profile.json
    prof = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))
    texts = {t['doc']: t for t in prof['outcome']['texts']}
    tot_w = tot_h = 0
    ok = True
    for d in DATES:
        w = h = 0
        for r in csv.DictReader(open(os.path.join(HERE, f'decryption_{d}.tsv'), encoding='utf-8'), delimiter='\t'):
            if r['status'] == 'sup':
                continue
            if r['kind'] == 'code':
                w += 1; h += '[' in r['reading']; continue
            ws = r['reading'].split()
            w += len(ws); h += sum('[' in x for x in ws)
        t = texts[d]
        same = (w, h) == (t['cipher_words'], t['holes']) and round((w - h) / w, 4) == t['read_share']
        ok &= same
        print(f"{d}: {w} cipher words, {h} holes, read share {(w - h) / w:.4f} "
              f"(profile: {t['cipher_words']}, {t['holes']}, {t['read_share']}) {'ok' if same else 'DIFFERS'}")
        tot_w += w; tot_h += h
    fr = round((tot_w - tot_h) / tot_w, 4)
    ok &= fr == prof['outcome']['fraction_read']
    print(f"all three: {tot_w} words, {tot_h} holes, read share {fr} (profile fraction_read {prof['outcome']['fraction_read']})")
    print('result:', 'ok' if ok else 'DIFFERS')
    raise SystemExit(0 if ok else 1)
