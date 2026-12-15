#!/usr/bin/env python3
"""count_words.py --stream stream.json --src reading_src.txt [--extra key_additions.json] --out-dir DIR
                   --title "..." [--lang es]

Checks a reading against the decryption and counts its words by the Cyphersolver rule.

The reading source (reading_src.txt) is the reading written word by word:
  word            a word exactly as the key gives it (u/v, i/y/j and upper/lower case are not distinguished;
                  the letter n-tilde stands for nn)
  word|raw        a word the reader emended: `raw` is what the key gives, `word` what the reading prints
  [tok]           a code with no value; letters may stand before or after it: [PI]sisimos, [may]s
  [...]|raw       a word the key spells out but that gives no sense (unread)
  {text}          words written in clear in the manuscript (not counted)
  << ... >>       a run the clerk wrote twice: the second copy is checked but not counted
  punctuation     , . ; : ( ) attached to a word is kept for the printed reading and ignored for the check
  blank line      new paragraph

The script walks the decoded sign stream written by decode.py --stream and requires that the letters of every
word equal the next letters of the stream. It fails loudly at the first mismatch, so a reading that passes
is letter for letter the output of the key except at the places written word|raw.

Status of a word (first rule that applies):
  clear     written in clear (not counted)
  ditto     second copy of a run written twice (not counted)
  unknown   contains a code with no value, or is an unread word            -> hole
  emended   the reading departs from the letters the key gives            -> hole
  inferred  a sign in it has a value that no aligned letter attests       -> hole
  doubt     a sign in it is still marked doubtful in the transcription, or stands under a mark whose
            function is not attested                                      -> hole
  sure      every sign has an attested value (grade C or P), nothing supplied

Three shares are written to count.json:
  strict       sure / cipher words
  prereg       sure + words whose only inferred signs are cells of the syllable table that occur in at least
               two different words of the letter (the rule fixed in PREREG.md) / cipher words
  with_probable  sure + doubt + inferred / cipher words (information only; not a Cyphersolver figure)
"""
import argparse, json, os, re, sys, unicodedata


def norm(s):
    s = s.lower().replace('ñ', 'nn')
    out = []
    for ch in unicodedata.normalize('NFD', s):
        if unicodedata.category(ch) == 'Mn' and ch != '̧':   # keep the cedilla
            continue
        out.append(ch)
    s = unicodedata.normalize('NFC', ''.join(out))
    return s.replace('v', 'u').replace('y', 'i').replace('j', 'i')


def load_stream(path, extra):
    recs = json.load(open(path, encoding='utf-8'))
    kinds = {}
    if extra:
        for t, e in json.load(open(extra, encoding='utf-8'))['entries'].items():
            kinds[t] = e.get('kind', 'code')
    chars = []          # (char, token_index, grade, doubt, base_token)
    toks = []
    for i, r in enumerate(recs):
        base = r['tok'].lstrip('?')
        whole = base
        base = base.split('^')[0] if base not in kinds else base
        toks.append(dict(line=r['line'], tok=r['tok'], base=base, kind=r['kind']))
        if r['kind'] == 'value':
            doubt = bool(r['doubt']) or r.get('mark') == 'CAR'
            for n, p in enumerate(r['parts']):
                g = p['grade']
                b = base
                if n == 1 and r.get('mark') == 'PSI':
                    b = '^PSI'                       # the second copy rests on the inferred doubling rule
                for ch in norm(p['value'].replace(' ', '')):
                    chars.append((ch, i, g, doubt, b))
        elif r['kind'] == 'unknown':
            chars.append(('¤', i, 'U', bool(r['doubt']), base))
    return recs, toks, chars, kinds


PUNCT_L = '(¿¡'
PUNCT_R = '.,;:)?!'


def parse_src(path):
    """yield items: ('para',), ('clear', text), ('ditto_on',), ('ditto_off',), ('word', lead, core, trail)"""
    text = open(path, encoding='utf-8').read()
    for para in re.split(r'\n\s*\n', text.strip()):
        lines = [l for l in para.split('\n') if not l.startswith('#')]
        para = ' '.join(lines)
        if not para.strip():
            continue
        yield ('para',)
        pos = 0
        for m in re.finditer(r'\{[^}]*\}|\S+', para):
            it = m.group(0)
            if it.startswith('{'):
                yield ('clear', it[1:-1])
            elif it == '<<':
                yield ('ditto_on',)
            elif it == '>>':
                yield ('ditto_off',)
            else:
                lead = ''
                while it and it[0] in PUNCT_L:
                    lead += it[0]; it = it[1:]
                trail = ''
                while it and it[-1] in PUNCT_R and not it.endswith('[...]'):
                    trail = it[-1] + trail; it = it[:-1]
                yield ('word', lead, it, trail)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stream', required=True); ap.add_argument('--src', required=True)
    ap.add_argument('--extra'); ap.add_argument('--out-dir', required=True)
    ap.add_argument('--title', default='Reading'); ap.add_argument('--notes')
    args = ap.parse_args()
    recs, toks, chars, kinds = load_stream(args.stream, args.extra)
    pos = 0
    words = []
    ditto = False
    out_paras = []
    for it in parse_src(args.src):
        if it[0] == 'para':
            out_paras.append([]); continue
        if it[0] == 'clear':
            n = len([w for w in it[1].split() if any(ch.isalnum() for ch in w)])
            words.append(dict(word=it[1], raw='', status='clear', toks=[], line='', reason='', n_words=n))
            out_paras[-1].append('*' + it[1] + '*'); continue
        if it[0] == 'ditto_on':
            ditto = True; out_paras[-1].append('[the clerk wrote the last seven words twice:'); continue
        if it[0] == 'ditto_off':
            ditto = False; out_paras[-1].append(']'); continue
        _, lead, core, trail = it
        word, raw = (core.split('|', 1) + [None])[:2] if '|' in core else (core, None)
        unread = word == '[...]'
        codes = re.findall(r'\[([^\]]+)\]', word) if not unread else []
        # expected stream string
        if raw is not None:
            exp = norm(raw)
        else:
            exp = norm(re.sub(r'\[[^\]]+\]', '¤', word))
        got = ''.join(c[0] for c in chars[pos:pos + len(exp)])
        if got != exp:
            ctx = ''.join(c[0] for c in chars[max(0, pos - 25):pos]) + ' >>> ' + ''.join(c[0] for c in chars[pos:pos + 30])
            line = toks[chars[pos][1]]['line'] if pos < len(chars) else 'END'
            sys.exit(f'MISMATCH at word {len(words) + 1} "{core}" (line {line}): expected "{exp}", stream has "{got}"\n  context: {ctx}')
        span = chars[pos:pos + len(exp)]
        pos += len(exp)
        tix = []
        for c in span:
            if c[1] not in tix:
                tix.append(c[1])
        # check code names
        ucodes = [c[4] for c in span if c[0] == '¤']
        if codes and ucodes != codes:
            sys.exit(f'code name mismatch at "{core}": source {codes}, stream {ucodes}')
        inferred = sorted({c[4] for c in span if c[2] == 'I'})
        other = sorted({c[4] for c in span if c[2] not in ('C', 'P', 'I', 'U')})
        doubt = sorted({toks[c[1]]['tok'] for c in span if c[3]})
        if ditto:
            status, reason = 'ditto', 'second copy of a run written twice'
        elif unread:
            status, reason = 'unknown', 'spelled out by the key but gives no word: ' + (raw or '')
        elif ucodes:
            status, reason = 'unknown', 'code with no value: ' + ' '.join(ucodes)
        elif raw is not None and norm(raw) != norm(word):
            status, reason = 'emended', f'key gives "{raw}"'
        elif inferred or other:
            status, reason = 'inferred', 'inferred value: ' + ' '.join(inferred + other)
        elif doubt:
            status, reason = 'doubt', 'doubtful sign or mark: ' + ' '.join(doubt)
        else:
            status, reason = 'sure', ''
        words.append(dict(word=word, raw=raw or '', status=status, toks=[toks[i]['tok'] for i in tix],
                          line=toks[tix[0]]['line'] if tix else '', reason=reason, inferred=inferred,
                          lead=lead, trail=trail, n_words=1))
        if status == 'sure' or status == 'ditto':
            shown = word
        elif unread:
            shown = '[...]'
        elif ucodes:
            shown = word
        else:
            shown = '[?' + word + ']'
        out_paras[-1].append(lead + shown + trail)
    if pos != len(chars):
        rest = ''.join(c[0] for c in chars[pos:pos + 60])
        sys.exit(f'reading ends before the stream: {len(chars) - pos} letters left, starting "{rest}"')

    # different words per inferred sign (outside the repeated run)
    uses = {}
    for w in words:
        if w['status'] in ('clear', 'ditto'):
            continue
        for t in w.get('inferred', []):
            uses.setdefault(t, set()).add(norm(w['word']))
    def grid_ok(t):
        return kinds.get(t, 'grid') == 'grid' and len(uses.get(t, ())) >= 2
    counted = [w for w in words if w['status'] not in ('clear', 'ditto')]
    n = len(counted)
    by = {}
    for w in counted:
        by[w['status']] = by.get(w['status'], 0) + 1
    prereg_extra = [w for w in counted if w['status'] == 'inferred' and all(grid_ok(t) for t in w['inferred'])]
    for w in prereg_extra:
        w['reason'] += ' (table cell seen in two different words: counts under the PREREG rule)'
    sure = by.get('sure', 0)
    res = dict(
        title=args.title,
        rule='Cyphersolver: only sure words count; a hole is counted by words; words in clear are not counted',
        cipher_words=n, sure=sure, doubt=by.get('doubt', 0), inferred=by.get('inferred', 0),
        emended=by.get('emended', 0), unknown=by.get('unknown', 0),
        clear_words_not_counted=sum(w['n_words'] for w in words if w['status'] == 'clear'),
        repeated_words_not_counted=sum(1 for w in words if w['status'] == 'ditto'),
        share_strict=round(sure / n, 4),
        prereg_rule_words=sure + len(prereg_extra), share_prereg_rule=round((sure + len(prereg_extra)) / n, 4),
        with_probable_words=sure + by.get('doubt', 0) + by.get('inferred', 0),
        share_with_probable=round((sure + by.get('doubt', 0) + by.get('inferred', 0)) / n, 4),
        status='read' if sure / n >= 0.95 else 'read in part',
        inferred_signs={t: sorted(v) for t, v in sorted(uses.items())},
        unknown_codes=sorted({c[4] for c in chars if c[0] == '¤'}),
        stream_letters=len(chars), stream_tokens=len(recs),
    )
    os.makedirs(args.out_dir, exist_ok=True)
    with open(os.path.join(args.out_dir, 'words.tsv'), 'w', encoding='utf-8') as f:
        f.write('n\tline\tword\tkey_gives\tsigns\tstatus\treason\n')
        k = 0
        for w in words:
            if w['status'] == 'clear':
                f.write(f'\t\t{w["word"]}\t\t\tclear\twritten in clear; not counted\n'); continue
            k += 1
            f.write(f'{k}\t{w["line"]}\t{w["word"]}\t{w["raw"]}\t{" ".join(w["toks"])}\t{w["status"]}\t{w["reason"]}\n')
    json.dump(res, open(os.path.join(args.out_dir, 'count.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    body = '\n\n'.join(' '.join(p) for p in out_paras if p)
    body = body.replace('[the clerk wrote the last seven words twice: ', '[the clerk wrote these words twice: ')
    emend = [w for w in counted if w['status'] == 'emended']
    md = [f'# {args.title}', '',
          'Reading in the language of the letter, generated by `work/count_words.py` from `reading_src.txt` after the',
          'script checked it letter for letter against the decryption (`decryption.txt`).', '',
          'Marks: a plain word is sure (every sign has a value attested in an aligned letter and nothing is supplied).',
          '`[?word]` is a probable word that does not count: it rests on an inferred value, on a sign still doubtful, or',
          'on an emendation of what the key gives. `[code]` is a code with no value (letters around it are what the key',
          'gives). `[...]` is a word the key spells out without sense. *Italics* are words written in clear.',
          'Spelling is the cipher\'s (vaxe = baxe, vien = bien); u/v and i/y are regularised, punctuation and capitals',
          'are the editor\'s.', '',
          f'Count: {sure} of {n} cipher words sure ({100 * sure / n:.1f}%): **{res["status"]}**. '
          f'Holes: {by.get("inferred", 0)} words on inferred values, {by.get("emended", 0)} emended, '
          f'{by.get("unknown", 0)} with an unvalued code or unread, {by.get("doubt", 0)} on a doubtful sign or mark.',
          '', '## Text', '', body, '']
    if emend:
        md += ['## Emendations (each is a hole)', '', '| line | reading | the key gives |', '|---|---|---|']
        md += [f'| {w["line"]} | {w["word"]} | {w["raw"]} |' for w in emend]
        md.append('')
    if args.notes and os.path.exists(args.notes):
        md.append(open(args.notes, encoding='utf-8').read().rstrip() + '\n')
    open(os.path.join(args.out_dir, 'reading_es.md'), 'w', encoding='utf-8').write('\n'.join(md))
    print(json.dumps({k: v for k, v in res.items() if k not in ('inferred_signs',)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
