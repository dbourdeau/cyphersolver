#!/usr/bin/env python3
"""Run the verse-note estimator on Cyphersolver's corrected IVTFF parser output.

Usage: python3 -B cyphersolver_bridge.py TARGET NOTE_ROOT [TROVACOR_DATA]
TARGET is targets/voynich at the pinned Cyphersolver commit. NOTE_ROOT has the
note's code/ and hashed IVTFF files under daten/voynich/. TROVACOR_DATA defaults
to the note's daten/trovacor/repo/data; use a checkout at the pinned commit.
Prints JSON to stdout; no downloads or writes.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import random
import re
import sys
from unicodedata import normalize


ZL_SHA = 'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc'
IT_SHA = '7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5'
PARSER_SHA = '44c03db10baeddd70cbb251ff6d73770a616bcafeb6a8322f7ef55bf3619f6c7'
TSV_SHA = '346fea5691ad41c7e88844316bfec57d4faef62220d7540692dcad3f08a8e26d'
TSV_HEADER = 'folio\tline_id\tlocus_type\tlang\thand\tillus\tquire\tpara_start\tpara_end\tline_words\n'


def running_lines(rows, glyph_units):
    out = []
    previous, paragraph = None, 0
    for folio, _, kind, language, _, section, _, start, end, text in rows:
        if kind != 'P':
            continue
        if folio != previous or start:
            paragraph += 1
        words = [glyph_units(w) for w in text.split() if re.fullmatch('[a-z]+', w)]
        if words:
            out.append(dict(doc=language + section, page=folio, par=f'v{paragraph}', words=words, hyph=False))
        if end:
            paragraph += 1
        previous = folio
    return out


def native_prefix(lines, size):
    out = []
    for line in lines:
        if not size:
            break
        kept = line['words'][:size]
        out.append(dict(line, words=kept))
        size -= len(kept)
    if size:
        raise ValueError('Source is shorter than the requested prefix')
    return out


def words(lines):
    return [word for line in lines for word in line['words']]


def poem_sort_key(path):
    return normalize('NFC', path.name)


def trovacor_lines(folder, norm_words):
    # Match the note's poem order regardless of filesystem filename normalization.
    out, seen = [], set()
    for path in sorted(folder.glob('*.json'), key=poem_sort_key):
        poem = poem_sort_key(path)
        if poem in seen:
            raise ValueError(f'Duplicate normalized poem name: {poem}')
        seen.add(poem)
        data = json.loads(path.read_text(encoding='utf-8'))
        for i, stanza in enumerate(data.get('Stanzas') or data.get('stanzas') or []):
            for line in stanza:
                ws = norm_words(line)
                if ws:
                    out.append(dict(doc='occitan', page=poem, par=f'{poem}:{i}', words=ws, hyph=False))
    return out


def require_hash(path, expected):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != expected:
        raise ValueError(f'SHA-256 mismatch: {path} (got {digest})')
    return path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('target', type=Path)
    p.add_argument('note_root', type=Path)
    p.add_argument('trovacor_data', type=Path, nargs='?')
    args = p.parse_args()

    sys.path.insert(0, str((args.note_root / 'code').resolve()))
    import gp
    import vms

    parser_file = require_hash(args.target / 'parse_ivtff.py', PARSER_SHA)
    spec = importlib.util.spec_from_file_location('upstream_ivtff', parser_file)
    upstream = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(upstream)
    corpus = args.note_root / 'daten' / 'voynich'
    zl = upstream.parse(require_hash(corpus / 'ZL3b-n.txt', ZL_SHA))
    it = upstream.parse(require_hash(corpus / 'IT2a-n.txt', IT_SHA))
    committed = require_hash(args.target / 'data/ZL3b-n.words.tsv', TSV_SHA).read_bytes()
    generated = TSV_HEADER + ''.join('\t'.join(map(str, row)) + '\n' for row in zl)
    if generated.encode() != committed:
        raise ValueError('Fresh ZL parser output differs from the committed TSV')

    trovacor = args.trovacor_data or args.note_root / 'daten/trovacor/repo/data'
    verse = trovacor_lines(trovacor, gp.norm_words)
    poems = len({line['page'] for line in verse})
    if poems != 1668:
        raise ValueError(f'Expected 1668 TrovaCor poems, got {poems}')
    zl_lines = running_lines(zl, vms.eva_units)
    it_lines = running_lines(it, vms.eva_units)
    repoured = gp.lay_into(verse, zl_lines)
    native = native_prefix(verse, len(words(repoured)))
    if words(native) != words(repoured):
        raise ValueError('Matched TrovaCor streams differ in content or order')

    cases = {
        'note_ZL': gp.voynich_lines('ZL3b-n.txt'),
        'note_IT': gp.voynich_lines('IT2a-n.txt'),
        'note_TrovaCor_native_full': verse,
        'note_TrovaCor_in_note_ZL': gp.lay_into(verse, gp.voynich_lines('ZL3b-n.txt')),
        'cyphersolver_ZL': zl_lines,
        'cyphersolver_IT': it_lines,
        'matched_TrovaCor_native': native,
        'matched_TrovaCor_in_cyphersolver_ZL': repoured,
    }
    seeds = dict(zip(cases, ('V:ZL', 'V:IT', 'E:okzitanisch', 'ZLlage:E:okzitanisch',
                             'V:ZL', 'V:IT', 'E:okzitanisch', 'ZLlage:E:okzitanisch'), strict=True))
    metrics = {}
    for name, lines in cases.items():
        seed = sum((i + 1) * ord(c) for i, c in enumerate(seeds[name]))
        metrics[name] = dict(lines=len(lines), tokens=len(words(lines)), seed=seed,
                             **gp.position_controlled(lines, random.Random(seed), 100))
    print(json.dumps(dict(zl_tsv_byte_identical=True, zl_rows=len(zl), it_rows=len(it),
                          trovacor_poems=poems, matched_stream_identical=True,
                          shuffles=100, metrics=metrics), indent=2))


if __name__ == '__main__':
    main()
