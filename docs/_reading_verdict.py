"""One verdict on a claimed reading, from declarative files only: does the key give the reading, is the reading more
than chance and overfitting, and how much of the cipher does it read, measured rather than typed in?

    python docs/_reading_verdict.py <folder>              a target, from targets/<folder>/validation.tsv and its key
    python docs/_reading_verdict.py <folder> --stat       also rerun the statistical test (docs/_validate.py, ~1 min)
    python docs/_reading_verdict.py --pairs F [--key K] [--model M] [--against T] [--stat]
                                                        a submission from outside the repository
    python docs/_reading_verdict.py --audit               every target with a validation.tsv (no test is rerun)
    add --json for the result as JSON

It runs no code from a target or a submission: the inputs are data files. The checks themselves live elsewhere and
are reused here; this script puts them together into one answer. For a target it also shows the sentence score of
docs/_check_reading.py (the reading gate: do the decryption files build sentences?) as a note, not a gate: there a
reader's recorded review is the test and the score a pointer.

Inputs
  pairs   validation.tsv, the format of docs/_validate.py: one cipher token per line, <token> TAB <reading>;
          '?' or empty = unread, '-' = a null, `[abc]` = an emendation marked by the reader; header '# model: <id>'.
  key     one or more key files (in a target, the .json, .tsv and tab-separated .txt files of outcome.key_file in
          profile.json, else key.json or key.tsv; in a submission, each --key). Several files are merged: a reading
          agrees when any file gives its value. A target's declared polyphony in replay.json (docs/_replay.py) is
          added to its key. JSON shapes: {token: value}, {"map": {...}}, {"alphabet": {...}} (with "codes"),
          {token: {"value": ...}}. TSV: columns named by a header (cipher/token/sign/group ..., value/plain/reading
          ...), else the column of the first three that best matches the pairs file's tokens, and the next one.
          A value may be a string, null (an open code), '' or 'null' (a null), a list, or alternatives 'a/b', 'a, b',
          '{a|b}'; '(...)' annotations are dropped, 'e...' (begun) matches any reading starting with e.
          Tokens are matched as written, then with surrounding parentheses added or dropped.
  against (submissions) the transcription the reading claims to read, whitespace-separated tokens.

Checks
  1 coverage      cipher tokens read in the pairs file (nulls count as read). A pairs file may hold only the aligned
                  part of a text, so the share judged against the read bar is the lower of that and profile.json
                  outcome.fraction_read in a target, and read tokens over the transcription's tokens in a submission
                  (a submission with no --against cannot be accepted). A drift over DRIFT between the pairs share and
                  fraction_read is reported (fraction_read may count words, so it is a note).
  2 consistency   with a key: every read token compared with the key's value(s) for its sign, letters folded like
                  docs/_replay.py (case, accents, punctuation dropped; u=v, i=j, ł=l). exact / i-y / marked (differs
                  inside [ ]) / inflected (a code word of 3+ letters read with another ending) / differs (an unmarked
                  difference) / no value (open code, not counted). A null read where the key names a mark (stop,
                  punkt, 0, start ...) agrees. In a target, a key file whose sign names match but whose values agree
                  under MIN_KEY_AGREE is taken as another layout and set aside, and a clean key replay (every
                  difference marked) outranks the pairs file, which often drops the reading's marks; a submission's
                  key counts in full.
                  Without a usable key: the key implied by the pairs (each sign's commonest reading) and the share of
                  tokens read otherwise (polyphony). A target's saved key replay (replay.json) is reported too.
  3 statistics    docs/_validate.py's verdict: stored in profile.json outcome.validation (stale when its token count
                  is not the pairs file's), or rerun with --stat (quick mode).
  4 transcription (submissions with --against) how much of the transcription the submitted token sequence matches.

Verdict
  accepted          consistent, statistical pass, read share >= READ_BAR (0.75)
  accepted in part  consistent, statistical pass, read share from PART_BAR (0.40) to READ_BAR
  rejected          a statistical fail, or unmarked differences in the saved key replay
  not established   anything else, with the reasons: key file and pairs disagree over MAX_DIFFERS, polyphony with no
                    key declaring it, no test or a stale one, too short, underdetermined, weak, a submission that
                    does not match its transcription or gives none
Exit status: 0 accepted / accepted in part, 1 rejected, 2 not established or an input error.
Tested 5 Dec 2026: morier1808's reading resubmitted from outside is accepted; the same signs with the key's values
shuffled among them (a self-consistent fake) come out underdetermined, so not established; with morier's real key
attached the fake is blocked on 94% disagreement; half the text against the whole transcription is not accepted.
The first audit's key-against-pairs findings, and what was done about them: research/reading_audit/KEY_PAIRS_2026-12-05.md.

The token read share is a proxy for the read bar in README Conventions, which counts words read as sense; the
checker measures what can be measured from the files and says so. It does not judge whether a reading is right.
"""
import sys, re, json, pathlib, unicodedata, collections, difflib

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
from _texts import READ_BAR, PART_BAR

DRIFT = 0.05             # |profile fraction_read - measured token share| above this is reported
MAX_DIFFERS = 0.01       # unmarked differences from the key above this share of compared tokens reject the reading
MIN_KEY_MATCH = 0.5      # below this share of read tokens found in the key, the key is treated as another notation
MIN_KEY_AGREE = 0.5      # below this share of compared tokens agreeing, the key file is taken not to line up
MAX_POLYPHONY = 0.10     # as docs/_validate.py
MIN_AGAINST = 0.95       # a submission's tokens must match this share of the transcription it claims to read
STAT_OK = {'pass'}
STAT_BAD = {'fail'}


# ------------------------------------------------------------------ reading the files

def read_pairs(path):
    """-> (header dict, [(token, reading)]). Same parsing as docs/_validate.py."""
    head, pairs = {}, []
    for line in pathlib.Path(path).read_text(encoding='utf-8').splitlines():
        if line.startswith('#') and '\t' not in line:
            m = re.match(r'#\s*(model|source|note|norm)\s*:\s*(.*)', line)
            if m: head[m.group(1)] = m.group(2).strip()
            continue
        if not line.strip(): continue
        tok, _, val = line.partition('\t')
        pairs.append((tok.strip(), val.strip()))
    return head, pairs


LETTER_FOLD = {'v': 'u', 'j': 'i', 'ł': 'l', 'ø': 'o', 'đ': 'd', 'ð': 'd', 'ħ': 'h', 'ı': 'i', 'ſ': 's',
               'æ': 'ae', 'œ': 'oe', 'ß': 'ss', 'þ': 'th'}
# key values that name a mark rather than letters: a reading of '-' (nothing in the plain text) agrees with them
MARKERS = {'', 'stop', 'punkt', 'point', 'period', 'comma', 'virgule', 'punto', 'punctum', 'start', 'end', 'begin',
           'begindesbriefs', 'endedesbriefs', 'nul', 'null', 'nulle', 'nihil', 'blank', '0', 'paragraph', 'hyphen',
           'punctuation', 'punctuationmark', 'separator', 'divider', 'wordbreak'}


def fold(s):
    """Letters only, lower case, no accents; u=v, i=j, ł=l and the like. Keeps letters of any script."""
    out = []
    for c in unicodedata.normalize('NFD', s.lower()):
        if unicodedata.category(c).startswith('M'):
            continue
        if c.isalnum():
            out.append(LETTER_FOLD.get(c, c))
    return ''.join(out)


def alternatives(value):
    """A key value -> set of folded alternatives, or None for an open code. '' or 'null' (a null) -> {''}.
    A value with '...' (begun, not finished) is kept as 'prefix...' and matches any reading that starts with it."""
    if value is None:
        return None
    if isinstance(value, dict):
        for k in ('value', 'plain', 'reading'):
            if k in value:
                return alternatives(value[k])
        return None
    if isinstance(value, (list, tuple)):
        alts = set()
        for v in value:
            a = alternatives(v)
            if a: alts |= a
        return alts or None
    if not isinstance(value, str):
        return None
    if value.strip().lower() == '(open)':                             # a sign listed in the key without a value
        return None
    v = re.sub(r'\s*\([^)]*\)', '', value).strip().rstrip('?')       # '(170)', '(col. 1)': annotations
    if re.fullmatch(r'\[[^\]]*\]', v):
        v = v[1:-1]                                                  # '[ser.mo Re]': a bracketed code value
    else:
        v = re.sub(r'\s*\[[^\]]*\]', '', v).strip()                  # 'here [ad]': an annotation
    if v.lower() in ('null', 'nul', 'nulle', '-'):
        return {''}
    s = re.fullmatch(r'([^\W\d_]{3,})/([^\W\d_]{1,2})', v)           # 'dean/s': dean or deans
    if s:
        return {fold(s.group(1)), fold(s.group(1) + s.group(2))}
    m = re.fullmatch(r'\{(.*)\}', v)
    parts = (m.group(1).split('|') if m else
             re.split(r'\s*[|/,;]\s*', v) if re.search(r'.[|/,;].', v) and len(v) < 30 else [v])
    return {fold(p) + ('...' if '...' in p or '…' in p else '') for p in parts}


def matches(alts, reading):
    """Does a reading (folded alternatives of the reader, e.g. 'u|v') agree with the key's alternatives?"""
    for r in reading:
        for a in alts:
            if a == r or (a.endswith('...') and r.startswith(a[:-3])):
                return True
    return False


TOKEN_HEADS = {'cipher', 'token', 'sign', 'group', 'code', 'symbol', 'glyph', 'figure', 'number', 'chiffre', 'cifra'}
VALUE_HEADS = {'value', 'plain', 'plaintext', 'reading', 'clear', 'meaning', 'letter', 'valeur', 'valor', 'clair',
               'decode', 'decoded', 'word'}


def load_tsv_key(path, tokens):
    """A tab-separated key. Columns are taken from a header row when it names them (cipher/token/sign/group ...,
    value/plain/reading ...); otherwise the token column is the one of the first three whose cells best match the
    pairs file's tokens, and the value is the next column. Lines starting # are comments."""
    lines = pathlib.Path(path).read_text(encoding='utf-8').splitlines()
    rows = [l.split('\t') for l in lines if l.strip() and not l.startswith('#')]
    if not rows:
        return {}
    # a header is the first data row, or the last comment line with tabs before the data ('# code<TAB>value ...')
    first = next(i for i, l in enumerate(lines) if l.strip() and not l.startswith('#'))
    comment_heads = [l.lstrip('#').replace('<TAB>', '\t').split('\t') for l in lines[:first]
                     if l.startswith('#') and ('\t' in l or '<TAB>' in l)]
    tc = vc = None
    for cand, is_row in ([(rows[0], True)] + [(h, False) for h in comment_heads[-1:]]):
        head = [re.split(r'[\s<(]', c.strip().lower(), maxsplit=1)[0] for c in cand]
        tc = next((i for i, c in enumerate(head) if c in TOKEN_HEADS), None)
        vc = next((i for i, c in enumerate(head) if c in VALUE_HEADS and i != tc), None)
        if tc is not None and vc is not None:
            if is_row:
                rows = rows[1:]
            break
    if tc is not None and vc is not None:
        pass
    else:
        loose = {t.strip('()') for t in tokens}
        tc = max(range(3), key=lambda c: sum(len(r) > c + 1 and r[c].strip().strip('()') in loose for r in rows))
        vc = tc + 1
    key = {}
    for r in rows:
        if len(r) > max(tc, vc) and r[tc].strip():
            a = alternatives(r[vc])
            key.setdefault(r[tc].strip(), set())
            if a is not None and key[r[tc].strip()] is not None:
                key[r[tc].strip()] |= a
    return {t: (a or None) for t, a in key.items()}


def load_keys(paths, tokens):
    """Several key files -> one {token: alternatives}: a reading agrees when any file gives its value."""
    merged = {}
    for p in paths:
        k = load_tsv_key(p, tokens) if p.suffix.lower() in ('.tsv', '.txt') else load_key(p)
        for t, a in k.items():
            if t not in merged or merged[t] is None:
                merged[t] = set(a) if a is not None else None
            elif a is not None:
                merged[t] |= a
    return merged


def load_key(path):
    """-> {token: alternatives or None}. Entries whose value is not a key value are left out."""
    data = json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError(f'{path}: not a JSON object')
    for k in ('map', 'alphabet', 'key'):
        if isinstance(data.get(k), dict):
            inner = dict(data[k])
            for extra in ('codes', 'nomenclator', 'words'):          # common companions of an alphabet
                if isinstance(data.get(extra), dict):
                    inner.update({t: v for t, v in data[extra].items() if t not in inner})
            data = inner
            break
    key = {}
    for tok, val in data.items():
        if isinstance(tok, str) and tok.startswith('_'):
            continue
        if isinstance(val, (str, list, dict)) or val is None:
            key[tok] = alternatives(val)
    return key


def lookup(key, tok):
    for t in (tok, tok.strip('()'), f'({tok})'):
        if t in key:
            return True, key[t]
    return False, None


# ------------------------------------------------------------------ the checks

def is_unread(v):
    return not v or v == '?' or not fold(v.replace('[..]', '').replace('…', '')) and v != '-'


def coverage(pairs):
    n = len(pairs)
    unread = sum(is_unread(v) for _, v in pairs)
    nulls = sum(v == '-' for _, v in pairs)
    return {'tokens': n, 'read': n - unread, 'unread': unread, 'nulls': nulls,
            'read_as_validate': sum(bool(v) and v != '?' for _, v in pairs),   # docs/_validate.py's own count
            'share': round((n - unread) / n, 4) if n else None}


def consistency(pairs, key):
    C = collections.Counter(); examples = collections.defaultdict(collections.Counter)
    found = 0
    for tok, v in pairs:
        if is_unread(v):
            continue
        ok, alts = lookup(key, tok)
        if not ok:
            C['not in key'] += 1; continue
        found += 1
        if alts is None:
            C['no value'] += 1; continue
        rs = {''} if v == '-' or v.lower() in ('nul', 'null', 'nulle') else {fold(x) for x in re.split(r'[|/]', v)} if re.search(r'[|/]', v) else {fold(v)}
        if matches(alts, rs):
            C['exact'] += 1
        elif rs == {''} and alts & MARKERS:
            C['exact'] += 1                     # a mark (stop, punkt, start ...) the reading renders as nothing
        elif any(len(a) == len(r) and all(x == y or {x, y} == {'i', 'y'} for x, y in zip(a, r)) for a in alts for r in rs):
            C['i/y'] += 1
        elif '[' in v:
            C['marked'] += 1
        elif any(len(a) >= 3 and len(r) >= 3 and (r.startswith(a) or a.startswith(r)) for a in alts for r in rs):
            C['inflected'] += 1                 # a code word read with another ending: consul/consuls, ministers/minister
        else:
            C['differs'] += 1
            examples[tok][(v, '/'.join(sorted(x if x else "''" for x in alts)))] += 1
    read = sum(not is_unread(v) for _, v in pairs)
    compared = C['exact'] + C['i/y'] + C['marked'] + C['inflected'] + C['differs']
    res = {k: C.get(k, 0) for k in ('exact', 'i/y', 'marked', 'inflected', 'differs', 'no value', 'not in key')}
    res['compared'] = compared
    res['key_match'] = round(found / read, 3) if read else 0.0
    res['differs_share'] = round(C['differs'] / compared, 4) if compared else None
    res['differs_by_sign'] = [{'sign': t, 'key': next(iter(c))[1], 'read': {rv: n for (rv, _), n in c.most_common(3)}}
                              for t, c in sorted(examples.items(), key=lambda x: -sum(x[1].values()))[:8]]
    return res


def implied_key(pairs):
    by = collections.defaultdict(collections.Counter)
    for tok, v in pairs:
        if not is_unread(v):
            by[tok][v] += 1
    read = sum(sum(c.values()) for c in by.values())
    off = sum(sum(c.values()) - c.most_common(1)[0][1] for c in by.values())
    multi = {t: dict(c.most_common(4)) for t, c in by.items() if len(c) > 1}
    top = dict(sorted(multi.items(), key=lambda x: -(sum(x[1].values()) - max(x[1].values())))[:8])
    return {'types': len(by), 'polyphony': round(off / read, 4) if read else None,
            'signs_with_several_values': len(multi), 'worst_signs': top}


def against(pairs, path):
    toks = [t for t, _ in pairs]
    ref = pathlib.Path(path).read_text(encoding='utf-8').split()
    sm = difflib.SequenceMatcher(None, ref, toks, autojunk=False)
    same = sum(b.size for b in sm.get_matching_blocks())
    return {'file': str(path), 'transcription_tokens': len(ref), 'submitted_tokens': len(toks),
            'matched': same, 'share_of_transcription': round(same / len(ref), 4) if ref else None}


def stored_stat(prof, cov):
    v = ((prof or {}).get('outcome') or {}).get('validation')
    if not isinstance(v, dict) or 'verdict' not in v:
        return None
    if not ('nulls' in v or 'na' in v or v['verdict'] in ('not applicable', 'too short')
            or (v.get('model') and isinstance(v.get('tokens'), int))):
        # another test written into the field by hand (courtin1657 held a pre-registered held-out test there until
        # 5 Dec 2026): its verdict is not docs/_validate.py's, so it neither passes nor rejects the reading here
        return {'source': 'profile.json outcome.validation (not a docs/_validate.py record)',
                'error': f"outcome.validation records another test (verdict {v['verdict']!r}), not docs/_validate.py: "
                         f"run python docs/_validate.py <folder>"}
    out = {'source': 'profile.json outcome.validation', 'verdict': v['verdict'], 'date': v.get('date'),
           'model': v.get('model'), 'tokens': v.get('tokens')}
    if v['verdict'] != 'not applicable' and isinstance(v.get('tokens'), int) and v['tokens'] != cov['read_as_validate']:
        out['stale'] = f"recorded on {v['tokens']} read tokens, the pairs file now has {cov['read_as_validate']}"
    return out


def fresh_stat(folder, pairs_path, model=None):
    import _validate
    path = pathlib.Path(pairs_path)
    if model:                                   # a model given on the command line goes in through a copy
        head, _ = read_pairs(path)
        if not head.get('model'):
            tmp = path.with_name(path.stem + '.withmodel.tsv')
            tmp.write_text(f'# model: {model}\n' + path.read_text(encoding='utf-8'), encoding='utf-8')
            path = tmp
    res = _validate.validate(folder or '_submission', str(path), quick=True)
    if path.name.endswith('.withmodel.tsv'):
        path.unlink()
    if 'error' in res:
        return {'source': 'docs/_validate.py --quick', 'error': res['error']}
    return {'source': 'docs/_validate.py --quick (rerun now)', 'verdict': res['verdict'], 'model': res['model'],
            'tokens': res['tokens'], 'score': res['score'], 'nulls': res.get('nulls'), 'power': res.get('power')}


# ------------------------------------------------------------------ putting it together

KEY_SUFFIXES = ('.json', '.tsv', '.txt')


def is_key_file(p):
    """.json and .tsv; a .txt only when it is tab-separated (armstrong's pairs.txt layers pencil values on a table)."""
    if not p.is_file() or not p.name.lower().endswith(KEY_SUFFIXES):
        return False
    if p.suffix.lower() == '.txt':
        lines = [l for l in p.read_text(encoding='utf-8', errors='replace').splitlines()[:50] if l.strip()
                 and not l.startswith('#')]
        return bool(lines) and sum('\t' in l for l in lines) >= 0.8 * len(lines)
    return True


def key_paths_for(folder, prof):
    """The key files profile.json names (outcome.key_file: .json, .tsv, tab-separated .txt), else key.json or key.tsv."""
    tdir = ROOT / 'targets' / folder
    kf = ((prof or {}).get('outcome') or {}).get('key_file')
    names = kf if isinstance(kf, list) else [kf] if kf else []
    found = [tdir / n for n in names if isinstance(n, str) and is_key_file(tdir / n)]
    if not found:
        found = [tdir / n for n in ('key.json', 'key.tsv') if (tdir / n).is_file()][:1]
    return found


def check(pairs_path, key_paths=(), prof=None, folder=None, stat=False, model=None, against_path=None):
    head, pairs = read_pairs(pairs_path)
    if not pairs:
        return {'error': f'{pairs_path}: no token lines'}
    r = {'folder': folder, 'pairs': str(pathlib.Path(pairs_path).relative_to(ROOT)) if
         pathlib.Path(pairs_path).resolve().is_relative_to(ROOT) else str(pairs_path),
         'model': model or head.get('model'), 'coverage': coverage(pairs)}
    cov = r['coverage']
    if prof is not None:
        o = prof.get('outcome') or {}
        fr = o.get('fraction_coherent', o.get('fraction_read'))
        r['profile'] = {'fraction_read': fr, 'method': o.get('fraction_read_method'), 'class': o.get('class')}
        if isinstance(fr, (int, float)) and abs(fr - cov['share']) > DRIFT:
            r['profile']['drift'] = round(fr - cov['share'], 3)
    replay = None
    if folder and (ROOT / 'targets' / folder / 'replay.json').exists():
        replay = json.loads((ROOT / 'targets' / folder / 'replay.json').read_text(encoding='utf-8'))
    if key_paths:
        names = ', '.join(p.name if folder else str(p) for p in key_paths)
        try:
            key = load_keys(key_paths, {t for t, _ in pairs})
            # the polyphony a target declares for its key replay (replay.json, written by docs/_replay.py) is data
            poly = (replay or {}).get('declared_polyphony') or {}
            for t, vals in poly.items():
                a = alternatives(vals)
                if a and key.get(t) is not None:
                    key[t] = key[t] | a
            if poly:
                names += ' + declared polyphony (replay.json)'
            r['key'] = {'file': names, **consistency(pairs, key)}
        except (OSError, ValueError) as e:
            r['key'] = {'file': names, 'error': str(e)}
    r['implied_key'] = implied_key(pairs)
    if replay:
        w = replay.get('words', {})
        r['replay'] = {'exact_pct': w.get('exact_pct'), 'unmarked': w.get('silent', 0) + w.get('dropped', 0),
                       'counted': w.get('counted')}
    if against_path:
        r['against'] = against(pairs, against_path)
    r['read_share'] = read_share(r)
    r['statistics'] = fresh_stat(folder, pairs_path, model) if stat else stored_stat(prof, cov)
    r['verdict'], r['reasons'] = verdict(r)
    return r


def read_share(r):
    """The share the read bar is judged on. A pairs file may hold only the aligned part of a text, so its own share
    can overstate: a submission is measured against the whole transcription (--against), a target takes the lower
    of the pairs share and profile.json's fraction_read."""
    cov, a = r['coverage'], r.get('against')
    if a:
        n = a['transcription_tokens']
        return {'value': round(min(1.0, cov['read'] / n), 4) if n else None,
                'basis': f"read tokens over the {n} tokens of the transcription"}
    fr = (r.get('profile') or {}).get('fraction_read')
    if isinstance(fr, (int, float)) and fr < cov['share']:
        return {'value': fr, 'basis': "profile.json fraction_read (lower than the pairs file's share)"}
    if r.get('folder'):
        return {'value': cov['share'], 'basis': 'tokens of the pairs file'}
    return {'value': None, 'basis': 'no transcription given (--against): the pairs file may hold only part of the text'}


def key_in_use(r):
    """-> (is the key file compared with the pairs, share of compared tokens that agree)."""
    k = r.get('key')
    key_used = bool(k and 'error' not in k and k['key_match'] >= MIN_KEY_MATCH and k['compared'])
    agree = (k['exact'] + k['i/y'] + k['marked'] + k['inflected']) / k['compared'] if key_used else 0
    if key_used and agree < MIN_KEY_AGREE and r.get('folder'):
        # a target's own key files vary in layout: names that line up with values that do not mean another layout.
        # A submission declares its key, so there the same disagreement counts in full.
        key_used = False
    return key_used, agree


def routine_problems(r):
    """What the routine checks flag for a target (docs/_check_writeup.py --audit section T and --gate): a rejected
    reading, a key file and pairs file that disagree over MAX_DIFFERS with no clean key replay to settle it, and a
    stored statistical test that is stale. [] = nothing to flag."""
    if 'error' in r:
        return []
    out = []
    if r['verdict'] == 'rejected':
        out.append('rejected: ' + (r['reasons'][0] if r['reasons'] else 'no reason given'))
    k, rp = r.get('key'), r.get('replay')
    if key_in_use(r)[0] and k['differs_share'] > MAX_DIFFERS and not (rp and not rp['unmarked'] and rp.get('counted')):
        out.append(f"key file and pairs file disagree: {k['differs']} of {k['compared']} read tokens differ with no "
                   f"mark ({100 * k['differs_share']:.1f}%), no clean key replay")
    s = r.get('statistics')
    if s and s.get('stale'):
        out.append(f"statistical test is stale: {s['stale']}")
    return out


def verdict(r):
    """-> (verdict, reasons). Reasons come in order: what rejects, what blocks acceptance, then notes."""
    bad, block, note = [], [], []
    poly = r['implied_key']['polyphony']
    implied_ok = poly is not None and poly <= MAX_POLYPHONY
    k = r.get('key')
    key_used, agree = key_in_use(r)
    if key_used:
        if k['differs_share'] > MAX_DIFFERS:
            what = (f"{k['differs']} of {k['compared']} read tokens differ from the key file with no mark "
                    f"({100 * k['differs_share']:.1f}%, over {100 * MAX_DIFFERS:.0f}%)")
            # a pairs file that is consistent with itself and disagrees with the key file: one of them is stale
            rp = r.get('replay')
            if not r.get('folder'):
                block.append(what + ': the declared key does not give the reading')
            elif rp and not rp['unmarked'] and rp.get('counted'):
                # the key replay reads the reading's [ ] marks, which pairs files often drop: it has the last word
                note.append(what + f"; the key replay ({rp['counted']} words) finds every difference marked, so the "
                                   f"pairs file has lost the reading's marks")
                k = dict(k, differs_share=0.0)
            elif implied_ok:
                block.append(what + '; the pairs are consistent with themselves, so the key file or the pairs file '
                                    'is out of date')
            else:
                block.append(what)
        elif k['differs']:
            note.append(f"{k['differs']} unmarked differences from the key file (within the {100 * MAX_DIFFERS:.0f}% allowed)")
        consistent = k['differs_share'] <= MAX_DIFFERS
    else:
        if k and 'error' in k:
            note.append(f"key unreadable: {k['error']}")
        elif k and k['key_match'] < MIN_KEY_MATCH:
            note.append(f"key file notation does not match the pairs file ({100 * k['key_match']:.0f}% of read tokens found)")
        elif k:
            note.append(f"key file does not line up with the pairs file (sign names match, but only {100 * agree:.0f}% "
                        f"of values agree: another column layout or notation)")
        else:
            note.append('no key file: consistency judged from the key the pairs imply')
        consistent = implied_ok
        if not consistent:
            block.append(f"{100 * (poly or 0):.0f}% of read tokens differ from their sign's commonest reading "
                         f"and no key file declares the alternatives (polyphonic or inconsistent)")
    rp = r.get('replay')
    if rp and rp['unmarked']:
        bad.append(f"saved key replay has {rp['unmarked']} unmarked differences (python docs/_replay.py {r['folder']})")
    s = r.get('statistics')
    if not s:
        block.append('no statistical test recorded (run with --stat, or python docs/_validate.py <folder> --write)')
    elif 'error' in s:
        block.append(f"statistical test could not run: {s['error']}")
    elif s.get('stale'):
        block.append(f"statistical test is stale: {s['stale']}")
    elif s['verdict'] in STAT_BAD:
        bad.append('statistical test: fail (a key fitted to shuffled ciphertext reads as well)')
    elif s['verdict'] not in STAT_OK:
        block.append(f"statistical test: {s['verdict']}")
    a = r.get('against')
    if a and (a['share_of_transcription'] or 0) < MIN_AGAINST:
        block.append(f"submitted tokens match {100 * (a['share_of_transcription'] or 0):.1f}% of the transcription "
                     f"(under {100 * MIN_AGAINST:.0f}%)")
    pr = r.get('profile') or {}
    if 'drift' in pr:
        note.append(f"profile fraction_read {pr['fraction_read']} differs from the measured token share "
                    f"{r['coverage']['share']} (by {pr['drift']:+.3f}; check the unit it counts)")
    rs = r['read_share']
    if rs['value'] is None:
        block.append(f"read share not measurable: {rs['basis']}")
    if bad:
        return 'rejected', bad + block + note
    if block or not consistent:
        return 'not established', block + note
    if rs['value'] >= READ_BAR:
        return 'accepted', note
    if rs['value'] < PART_BAR:
        return 'not established', [f"reads {100 * rs['value']:.1f}%, under the {PART_BAR:.0%} a partial reading needs ({rs['basis']})"] + note
    return 'accepted in part', [f"reads {100 * rs['value']:.1f}% (under {100 * READ_BAR:.0f}%; {rs['basis']})"] + note


# ------------------------------------------------------------------ output

def show(r):
    if 'error' in r:
        print(r['error']); return
    c = r['coverage']
    print(f"{r['folder'] or 'submission'}: {r['pairs']}" + (f", model {r['model']}" if r['model'] else ''))
    print(f"  coverage      {c['read']} of {c['tokens']} cipher tokens read ({100 * c['share']:.1f}%), "
          f"{c['unread']} unread, {c['nulls']} nulls")
    pr = r.get('profile')
    if pr:
        print(f"                profile fraction_read {pr['fraction_read']} ({pr['method'] or 'method not given'}), "
              f"class {pr['class']}" + (f"; drift {pr['drift']:+.3f}" if 'drift' in pr else ''))
    rs = r['read_share']
    print(f"  read share    " + (f"{100 * rs['value']:.1f}%" if rs['value'] is not None else 'not measured')
          + f" ({rs['basis']})")
    k = r.get('key')
    if k and 'error' not in k:
        print(f"  key           {k['file']}: {100 * k['key_match']:.0f}% of read tokens found; of {k['compared']} "
              f"compared: exact {k['exact']}, i/y {k['i/y']}, marked {k['marked']}, inflected code words {k['inflected']}, differs {k['differs']}"
              f"; open codes {k['no value']}")
        for d in k['differs_by_sign'][:5]:
            print(f"                  {d['sign']}: key {d['key']}, read as {', '.join(f'{v!r} x{n}' for v, n in d['read'].items())}")
    elif k:
        print(f"  key           {k['file']}: {k['error']}")
    ik = r['implied_key']
    print(f"  implied key   {ik['types']} signs; {100 * (ik['polyphony'] or 0):.1f}% of read tokens off their sign's "
          f"commonest reading; {ik['signs_with_several_values']} signs read more than one way")
    rp = r.get('replay')
    if rp:
        print(f"  key replay    replay.json: {rp['exact_pct']}% exact of {rp['counted']}, {rp['unmarked']} unmarked")
    a = r.get('against')
    if a:
        print(f"  transcription {a['matched']} of {a['transcription_tokens']} tokens of {a['file']} matched "
              f"({100 * (a['share_of_transcription'] or 0):.1f}%)")
    s = r.get('statistics')
    if s and 'error' not in s:
        print(f"  statistics    {s['verdict']} ({s['source']}" + (f", {s['date']}" if s.get('date') else '') + ')'
              + (f"; STALE: {s['stale']}" if s.get('stale') else ''))
    elif s:
        print(f"  statistics    {s['error']}")
    else:
        print('  statistics    none recorded')
    st = r.get('sentences')
    if st and 'error' not in st:
        print(f"  sentences     clean share {st['clean_share']} over {st['docs']} document(s), worst {st['worst_share']} "
              f"(docs/_check_reading.py; a pointer, not part of the verdict)")
    elif st:
        print(f"  sentences     not scored: {st['error']}")
    print(f"  verdict: {r['verdict']}")
    for w in r['reasons']:
        print(f"    - {w}")


def target(folder, stat=False, sentences=True):
    tdir = ROOT / 'targets' / folder
    pp = tdir / 'validation.tsv'
    if not tdir.is_dir():
        return {'error': f'no folder targets/{folder}'}
    if not pp.exists():
        return {'error': f'targets/{folder}: no validation.tsv (the pairs file; see docs/_validate.py)'}
    try:
        prof = json.loads((tdir / 'profile.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        prof = None
    r = check(pp, key_paths_for(folder, prof), prof, folder, stat)
    if sentences and 'error' not in r:
        try:
            import _check_reading as gate
            rows = gate.target_rows(folder)
            if rows:
                r['sentences'] = gate.target_summary(rows)
        except Exception as e:                  # the gate is a note here: its failure must not hide the verdict
            r['sentences'] = {'error': f'{type(e).__name__}: {e}'}
    return r


def audit(as_json):
    rows = []
    for pp in sorted((ROOT / 'targets').glob('*/validation.tsv')):
        r = target(pp.parent.name, sentences=False)
        if 'error' in r:
            continue
        rows.append(r)
    if as_json:
        print(json.dumps(rows, ensure_ascii=False, indent=1)); return
    tally = collections.Counter(r['verdict'] for r in rows)
    print(f"{len(rows)} targets with a pairs file: " + ', '.join(f'{n} {v}' for v, n in tally.most_common()))
    for v in ('rejected', 'not established', 'accepted in part', 'accepted'):
        sub = [r for r in rows if r['verdict'] == v]
        if not sub: continue
        print(f'\n{v} ({len(sub)})')
        for r in sub:
            v = r['read_share']['value']
            print(f"  {r['folder']:24} {100 * v if v is not None else 0:5.1f}%  {r['reasons'][0] if r['reasons'] else ''}")
    drift = [r for r in rows if 'drift' in (r.get('profile') or {})]
    print(f"\nprofile fraction_read off the measured token share by more than {DRIFT}: {len(drift)}")
    for r in drift:
        print(f"  {r['folder']:24} profile {r['profile']['fraction_read']}  measured {r['coverage']['share']}")


def main():
    a = sys.argv[1:]
    as_json = '--json' in a
    opt = lambda name: a[a.index(name) + 1] if name in a and a.index(name) + 1 < len(a) else None
    if '--audit' in a:
        audit(as_json); return 0
    if '--pairs' in a:
        kps = [pathlib.Path(a[i + 1]) for i, x in enumerate(a) if x == '--key' and i + 1 < len(a)]
        r = check(pathlib.Path(opt('--pairs')), kps, None, None,
                  '--stat' in a, opt('--model'), opt('--against'))
    else:
        args = [x for x in a if not x.startswith('--')]
        if not args:
            print(__doc__); return 2
        r = target(args[0], '--stat' in a)
    if as_json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        show(r)
    if 'error' in r:
        return 2
    return {'accepted': 0, 'accepted in part': 0, 'rejected': 1}.get(r['verdict'], 2)


if __name__ == '__main__':
    sys.exit(main())
