"""Own replay of Viktor Kvant's Stanislaus 1715 key (Zenodo 10.5281/zenodo.24869555).

Reads his transcription (research/kvant_zenodo_2026-12-05/stanislas1715/D_corpus/D/40008936_00638-00644.tsv) and his
key (nyckel.tsv), decodes every cipher group with the key and nothing else, and writes:
  - decryption_memorial_letter.txt : rows of 638-643 V (the cipher letter whose clear copy is the memorial 645-649)
  - decryption_personal_letter.txt : rows of 643 H, 644 V, 644 H (the separate letter with no clear copy)
  - replay.out                      : agreement of the decryption with the memorial and with his decode
Before decoding, the image-checked fixes in ../transcription_fixes_image_only.tsv (if present) replace single groups
of his transcription; his deposit under research/ is left untouched.
A group with no key value is written [n]; a group he marks as cut off or unsure ('5?', '87?') is written as he gives it,
decoded only when the digits before the '?' are a whole group in the key (then marked with a trailing ?).
"""
import csv, os, re, sys, unicodedata
from difflib import SequenceMatcher

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(ROOT, 'research', 'kvant_zenodo_2026-12-05', 'stanislas1715')

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'[^a-z]', '', s)

def load_key(path=None):
    k = {}
    path = path or os.path.join(SRC, 'nyckel.tsv')
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        k[r['token']] = r['varde']
    return k

def load_page(p):
    rows = []
    for r in csv.DictReader(open(os.path.join(SRC, 'D_corpus', 'D', '40008936_%05d.tsv' % p), encoding='utf-8'),
                            delimiter='\t'):
        rows.append((p, r['rad'], r['typ'], r['tal'], r['tolkning']))
    return rows

def apply_fixes(rows):
    """Replace groups named in ../transcription_fixes_image_only.tsv (row, CH-group index from 1, old, new)."""
    path = os.path.join(HERE, '..', 'transcription_fixes_image_only.tsv')
    if not os.path.exists(path):
        return rows, 0
    fixes = {}
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        fixes[(r['row'], int(r['group']))] = (r['old'], r['new'])
    out = []; n = {}; done = 0
    for p, rad, typ, tal, tolk in rows:
        if typ == 'CH':
            lab = '%d %s' % (p, rad)
            n[lab] = n.get(lab, 0) + 1
            f = fixes.get((lab, n[lab]))
            if f:
                assert tal == f[0], 'fix %s group %d: expected %r, found %r' % (lab, n[lab], f[0], tal)
                tal = f[1]; done += 1
        out.append((p, rad, typ, tal, tolk))
    assert done == len(fixes), 'only %d of %d fixes applied' % (done, len(fixes))
    return out, done

def decode_tok(t, key):
    base = re.sub(r'[ᵃ-ᶻᵉᵒᶜ]+$', '', t)          # superscript letters he records after a group
    if base in key:
        return key[base], 'ok'
    m = re.match(r'^(\d+)\?$', base)
    if m and m.group(1) in key and len(m.group(1)) >= 3:
        return '[%s?=%s]' % (m.group(1), key[m.group(1)]), 'unsure'
    return '[%s]' % t, 'none'

def decode_rows(rows, key):
    def personal(p, rad):
        return (p == 643 and rad.startswith('H')) or p == 644
    out = {'memorial': [], 'personal': []}
    cur = None
    for p, rad, typ, tal, tolk in rows:
        part = 'personal' if personal(p, rad) else 'memorial'
        lab = '%d %s' % (p, rad)
        if cur is None or cur[0] != lab:
            cur = [lab, []]
            out[part].append(cur)
        if typ == 'KLAR':
            cur[1].append('<%s>' % tolk.strip())
        elif typ == 'CH':
            cur[1].append(decode_tok(tal, key)[0])
    return out

def word_score(out_mem, memtxt_raw):
    """Place each row's decryption at its best spot in the memorial; a memorial word is read when every letter of it
    is matched by a letter the key gives (unvalued, cut and unsure groups never match); words no row reaches are
    outside the cipher text (the hidden first half of point 5) and are left out."""
    words = re.findall(r"[^\s,.;:!?'()]+", memtxt_raw)
    chars = []; wid = []
    for i, w in enumerate(words):
        n = norm(w)
        chars.append(n); wid += [i] * len(n)
    M = ''.join(chars)
    matched = [False] * len(M); covered = [False] * len(M)
    for lab, toks in out_mem:
        s = ''.join('#' if t.startswith('[') else ('' if t.startswith('<') else norm(t)) for t in toks)
        if len(s.replace('#', '')) < 6:
            continue
        sm = SequenceMatcher(None, s, M, autojunk=False)
        blk = sm.find_longest_match(0, len(s), 0, len(M))
        lo = max(0, blk.b - blk.a - 8); hi = min(len(M), lo + len(s) + 16)
        sm2 = SequenceMatcher(None, s, M[lo:hi], autojunk=False)
        mb = [b for b in sm2.get_matching_blocks() if b.size]
        if not mb:
            continue
        first = lo + mb[0].b; last = lo + mb[-1].b + mb[-1].size
        for j in range(first, last):
            covered[j] = True
        for b in mb:
            for j in range(b.size):
                matched[lo + b.b + j] = True
    nw = len(words)
    cov = [False] * nw; nm = [0] * nw
    for j, w in enumerate(wid):
        if covered[j] or matched[j]:
            cov[w] = True
        if matched[j]:
            nm[w] += 1
    inside = [i for i in range(nw) if cov[i] and chars[i]]
    strict = [i for i in inside if nm[i] == len(chars[i])]
    loose = [i for i in inside if nm[i] >= max(1, len(chars[i]) - 1) or nm[i] >= 0.75 * len(chars[i])]
    unread = [words[i] for i in inside if i not in set(loose)]
    return nw, len(inside), len(strict), len(loose), unread

def main():
    key = load_key()
    rows = []
    for p in range(638, 645):
        rows += load_page(p)
    rows, nfix = apply_fixes(rows)
    def personal(p, rad):
        return (p == 643 and rad.startswith('H')) or p == 644
    out = {'memorial': [], 'personal': []}
    stats = {'memorial': [0, 0, 0], 'personal': [0, 0, 0]}
    cur = None
    for p, rad, typ, tal, tolk in rows:
        part = 'personal' if personal(p, rad) else 'memorial'
        lab = '%d %s' % (p, rad)
        if cur is None or cur[0] != lab:
            cur = [lab, []]
            out[part].append(cur)
        if typ == 'KLAR':
            cur[1].append('<%s>' % tolk.strip())
            continue
        if typ != 'CH':
            continue
        v, st = decode_tok(tal, key)
        stats[part][0] += 1
        stats[part][1 if st == 'ok' else 2] += 1 if st != 'unsure' else 0
        if st == 'unsure':
            stats[part][2] += 1
        cur[1].append(v)
    for part in out:
        with open(os.path.join(HERE, 'decryption_%s_letter.txt' % part), 'w', encoding='utf-8') as f:
            f.write('# Mechanical decryption with nyckel.tsv (Kvant, Zenodo 10.5281/zenodo.24869555) of his transcription\n')
            f.write('# D_corpus/D; one line per manuscript row; [n] = group with no key value or cut/unsure group; <...> clear text.\n')
            for lab, toks in out[part]:
                f.write('%-9s: %s\n' % (lab, ''.join(toks)))
    log = []
    if nfix:
        log.append('image-checked fixes applied from transcription_fixes_image_only.tsv: %d groups' % nfix)
    for part in out:
        n, ok, bad = stats[part]
        log.append('%s: %d cipher groups, %d with a key value, %d without (cut, unsure or unvalued)' % (part, n, ok, bad))
    # memorial comparison
    mem = []
    for r in csv.DictReader(open(os.path.join(SRC, 'memorial_enigt.tsv'), encoding='utf-8'), delimiter='\t'):
        mem.append((r['punkt'], r['roll'], r['enigt']))
    memtxt = norm(''.join(m[2] for m in mem))
    letter = norm(''.join(re.sub(r'\[[^\]]*\]|<[^>]*>', '', ''.join(t)) for _, t in out['memorial']))
    sm = SequenceMatcher(None, letter, memtxt, autojunk=False)
    matched = sum(b.size for b in sm.get_matching_blocks())
    log.append('memorial letter: decryption %d letters, memorial %d letters, matched in order %d '
               '(%.3f of the decryption, %.3f of the memorial)' % (len(letter), len(memtxt), matched,
                                                                  matched / len(letter), matched / len(memtxt)))
    # per row: best local match of each row's decryption inside the memorial
    good = 0; tot = 0
    for lab, toks in out['memorial']:
        s = norm(re.sub(r'\[[^\]]*\]|<[^>]*>', '', ''.join(toks)))
        if len(s) < 8:
            continue
        m = SequenceMatcher(None, s, memtxt, autojunk=False)
        blk = m.find_longest_match(0, len(s), 0, len(memtxt))
        lo = max(0, blk.b - blk.a - 5); hi = lo + len(s) + 10
        r2 = SequenceMatcher(None, s, memtxt[lo:hi], autojunk=False)
        mm = sum(b.size for b in r2.get_matching_blocks())
        tot += len(s); good += mm
        log.append('  %-9s %.2f  %s' % (lab, mm / len(s), s[:70]))
    log.append('memorial letter, row by row (each row placed at its best spot in the memorial): %d of %d letters '
               'match (%.3f)' % (good, tot, good / tot))
    # his decode of the personal letter, compared with ours from his key (unsure groups decoded as he does)
    res = __import__('json').load(open(os.path.join(SRC, 'memorial_resultat.json'), encoding='utf-8'))
    his = re.sub(r'\[[^\]]*\]', '', res['foljebrev_avkodat'])
    ours = ''.join(re.sub(r'<[^>]*>', '', ''.join(t)) for _, t in out['personal'])
    ours = re.sub(r'\[[^\]]*\]', '', re.sub(r'\[(\d+)\?=([^\]]*)\]', r'\2', ours))
    diffs = [(ours[a - 4:b + 4], his[c - 4:d + 4]) for t, a, b, c, d in
             SequenceMatcher(None, ours, his, autojunk=False).get_opcodes() if t != 'equal']
    log.append('personal letter: our decryption with his key against his foljebrev_avkodat (marks removed): %d '
               'differences: %s' % (len(diffs), '; '.join('%s / %s' % d for d in diffs)))
    # transcription files (his groups, one line per row, clear text in < >)
    for part, lab_ok in (('memorial', lambda p, r: not ((p == 643 and r.startswith('H')) or p == 644)),
                         ('personal', lambda p, r: (p == 643 and r.startswith('H')) or p == 644)):
        with open(os.path.join(HERE, '..', 'transcription_%s_letter.txt' % part), 'w', encoding='utf-8') as f:
            f.write('# Viktor Kvant\'s adjudicated transcription (corpus D, Zenodo 10.5281/zenodo.24869555) of Riksarkivet\n')
            f.write('# 40008936, one line per manuscript row (image, side V left / H right, row); groups as he gives them\n')
            f.write('# (n? = cut by the binding or unsure, superscript letters kept); clear text in < >. Written by replay_stanislas.py.\n')
            if nfix:
                f.write('# %d groups (all in the personal letter) replaced from transcription_fixes_image_only.tsv (image-checked, 14 Dec 2026).\n' % nfix)
            line = None; buf = []
            for p, rad, typ, tal, tolk in rows:
                if not lab_ok(p, rad) or typ not in ('CH', 'KLAR'):
                    continue
                lab = '%d %s' % (p, rad)
                if lab != line:
                    if buf:
                        f.write('%-9s: %s\n' % (line, ' '.join(buf)))
                    line = lab; buf = []
                buf.append(tal if typ == 'CH' else '<%s>' % tolk.strip())
            if buf:
                f.write('%-9s: %s\n' % (line, ' '.join(buf)))
    # with the corrected key (key_replay.tsv): decryption files and word count against the memorial
    key2 = load_key(os.path.join(HERE, '..', 'key_replay.tsv'))
    out2 = decode_rows(rows, key2)
    for part in out2:
        with open(os.path.join(HERE, 'decryption_%s_letter.txt' % part), 'w', encoding='utf-8') as f:
            f.write('# Mechanical decryption with key_replay.tsv (Kvant nyckel.tsv, Zenodo 10.5281/zenodo.24869555, with five\n')
            f.write('# values corrected from the memorial and nine from the clear copy 00636-00637, see NOTES) of his\n')
            f.write('# transcription D_corpus/D with the fixes in transcription_fixes_image_only.tsv; one line per row;\n')
            f.write('# [n] group with no key value, [n?=v] group cut by the binding or marked unsure; <...> clear text.\n')
            for lab, toks in out2[part]:
                f.write('%-9s: %s\n' % (lab, ''.join(toks)))
    memraw = ' '.join(m[2] for m in mem)
    for nm, o in (('Kvant key', decode_rows(rows, key)), ('corrected key', out2)):
        nw, inside, read, loose, unread = word_score(o['memorial'], memraw)
        log.append('memorial letter, %s: memorial %d words, %d reached by the cipher rows; every letter matched %d '
                   '(%.3f); all but one letter or 3/4 of the letters matched %d (%.3f)'
                   % (nm, nw, inside, read, read / inside, loose, loose / inside))
        if nm == 'corrected key':
            log.append('  not read: ' + ' '.join(unread))
    open(os.path.join(HERE, 'replay.out'), 'w', encoding='utf-8').write('\n'.join(log) + '\n')
    print('\n'.join(log))

if __name__ == '__main__':
    main()
