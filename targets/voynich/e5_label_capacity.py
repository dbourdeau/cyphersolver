"""e5_label_capacity.py -- can a sub-word-unit cipher (letter / pair / N frequent words per written word) write a herbal's
plant names in one word?  e5_PREREG.md.   usage: PYTHONUTF8=1 python e5_label_capacity.py
"""
import csv, sys, json, hashlib, collections, statistics, pathlib
H = pathlib.Path(__file__).parent; D = H / 'data' / 'external' / 'herbal_comparator'
csv.field_size_limit(10 ** 9)
sys.path.insert(0, str(H))


def fold(w): return w.replace('v', 'u').replace('j', 'i')


def load(name):
    rows = []
    for r in csv.DictReader(open(D / name, encoding='utf-8'), delimiter='\t'):
        nm = [fold(w) for w in r['heading'].split() if fold(w) != 'herba']
        rows.append((nm, [fold(w) for w in r['text'].split()]))
    return rows


def herbal(rows):
    allw = [w for _, t in rows for w in t]
    bg = collections.Counter(a + b for w in allw for a, b in zip(w, w[1:]))
    pairs = {b for b, _ in bg.most_common(60)}
    freq = [w for w, _ in collections.Counter(allw).most_common()]
    names = [w for nm, _ in rows for w in nm]
    out = {'chapters': len(rows), 'name_words': len(names), 'tokens': len(allw), 'types': len(freq)}
    def need(w, nomen):
        if w in nomen: return 1
        n = 0; i = 0
        while i < len(w):
            if w[i:i + 2] in pairs: i += 2
            else: i += 1
            n += 1
        return n
    for N in (227, 2000):
        nomen = set(freq[:N]); k = [need(w, nomen) for w in names]
        out[f'N{N}'] = {'one_unit': sum(x == 1 for x in k), 'share': sum(x == 1 for x in k) / len(k),
                        'in_nomenclator': sum(w in nomen for w in names),
                        'words_needed_median': statistics.median(k), 'words_needed_min': min(k), 'words_needed_max': max(k)}
    whole = [sum(need(w, set(freq[:227])) for w in nm) for nm, _ in rows if nm]
    out['per_chapter_name_words_needed_N227'] = {'median': statistics.median(whole), 'min': min(whole), 'max': max(whole),
                                                 'one_word': sum(x == 1 for x in whole), 'n': len(whole)}
    return out


def voynich():
    import re, e1_labels as e1
    lab = []
    for raw in e1.SRC.read_text(encoding='utf-8', errors='replace').splitlines():
        m = re.match(r'<(f\d+[rv]\d?|\w+)\.(\d+),([@+*=&~/])([A-Za-z])(\w*)>\s*(.*)$', raw)
        if m and m.group(4) == 'L':
            ws = e1.clean(m.group(6))
            if ws: lab.append({'words': ws})
    return lab


def main():
    R = {'prereg_sha256': hashlib.sha256(open(H / 'e5_PREREG.md', 'rb').read()).hexdigest()}
    R['macer'] = herbal(load('macer.chapters.tsv')); R['pseudo_apuleius'] = herbal(load('pseudo_apuleius.chapters.tsv'))
    try:
        lab = voynich()
        n = [len(x['words']) for x in lab]
        R['voynich_labels'] = {'loci': len(n), 'one_word': sum(x == 1 for x in n), 'at_most_two': sum(x <= 2 for x in n),
                               'share_one': sum(x == 1 for x in n) / len(n), 'share_le2': sum(x <= 2 for x in n) / len(n)}
    except Exception as e:
        R['voynich_labels'] = {'error': repr(e), 'from_v_e1': {'loci': 994, 'one_word': 862}}
    json.dump(R, open(H / 'results' / 'e5.json', 'w'), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main()
