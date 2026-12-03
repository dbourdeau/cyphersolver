"""Facts beside the colour of each volume in the sweep coverage list (called by build_coverage.build()).

A colour cannot say how much of a volume was searched, how, or how much cipher it holds. So each row also gets:
  n       images in the volume, when known
  seen    images a person or an AI model looked at (never more than n); None when the notes give no number
  prog    share of the images a program scored (0-1), when a program was used
  cp      image numbers known to carry cipher ("at least": only what was found)
  worth   why the volume is still worth searching: never, part, older, disagree
  score   rank among the volumes worth searching, with the reasons (rules below; tested leave-one-out)
  easy    unread cipher that has deciphered cipher beside it in the same volume
"""
import collections, re

WORDS = re.compile(r'Brev till Kungl|Depesch|Koncept|Skrivelser|Brev fr[aå]n|Envoy|Resident|Minist|Kommissarie|Sekreterare|Lettres|Correspondance|ambassad', re.I)


def nums(text, n=None, span=80):
    """Image numbers in '29-34, 37 right, 42 and 90R-93L': ranges longer than span are not page lists."""
    out = []
    for a, b in re.findall(r'(\d+)\s*(?:right|left|[RL]\b)?(?:\s*[-–]\s*(\d+))?', text or ''):
        a = int(a); b = int(b) if b else a
        if a <= b <= a + span: out += range(a, b + 1)
    return sorted({x for x in out if x > 0 and (n is None or x <= n)})


PAGE_RUN = r'((?:\d+\s*(?:right|left|[RL]\b)?\s*(?:(?:[-–,]|and)\s*)?)+)'


def item_pages(text, views_only=False):
    """Image or view numbers an entry names for its cipher: 'images 118-124', 'view 29', 'Gallica f558-f560'."""
    out = []
    for m in re.finditer((r'\bviews?\s+' if views_only else r'\b(?:images?|views?)\s+') + PAGE_RUN, text or ''): out += nums(m[1], span=20)
    for a, b in re.findall(r'Gallica[^);]*?\bf(\d+)(?:-f?(\d+))?', text or ''): out += nums(f'{a}-{b}' if b else a)
    return sorted(set(out))


def verdict_pages(text, n):
    """Cipher images a sweep table's verdict names. Only the plain forms: '(274, 310, 328)', 'also 70, 86',
    'cipher also at 11, 29', 'new cipher images 17 and 22 (besides 11, 12)', '**cipher**: 69 and 70,'."""
    t = re.sub(r'`[^`]*`', ' ', text)
    out = []
    for pat in (r'\((\d+(?:, \d+)*)[):;]', r'\balso (?:at )?' + PAGE_RUN, r'\bimages? ' + PAGE_RUN, r'\bbesides ' + PAGE_RUN,
                r'\*\*: (\d+(?:(?:, | and )\d+)*)[,;]'):
        for m in re.finditer(pat, t): out += nums(m[1], n, span=12)
    return sorted(set(out))


def years(s):
    y = [int(x) for x in re.findall(r'(?<!\d)(1[2-9]\d\d)(?!\d)', s or '')]
    return (min(y), max(y)) if y else None


def facts(row, ev):
    ch = [e for e in ev if e['kind'] == 'check']; it = [e for e in ev if e['kind'] == 'item']
    n = row.get('images')
    full = any(c['extent'] == 'all' for c in ch)
    seen = [c['seen'] for c in ch if c.get('seen')]
    if full and n: row['seen'] = n
    elif seen: row['seen'] = min(max(seen), n) if n else max(seen)
    prog = [c['prog'] for c in ch if c.get('prog')]
    if prog and not full: row['prog'] = max(prog)
    cp = sorted({p for e in ev for p in e.get('cp') or [] if not n or p <= n})
    if cp: row['cp'] = cp[:300]
    fl = sorted({p for c in ch for p in c.get('fp') or []} - set(cp))
    if fl: row['fl'] = fl[:300]
    worth = []
    if not ch: worth.append('never')
    elif not full: worth.append('part')
    if row.get('older'): worth.append('older')
    if full and all(c['result'] == 'none' for c in ch if c['extent'] == 'all') and (it or any(c['result'] == 'cipher' for c in ch)): worth.append('disagree')
    if worth and not row.get('offline'): row['worth'] = worth
    unread = any(e['state'] != 'read' and e['seen'] for e in it) or any(c['result'] == 'cipher' and c.get('state') == 'unread' for c in ch)
    glossed = any(e['state'] == 'read' and e['seen'] for e in it) or any(c['result'] == 'cipher' and c.get('state') == 'read' for c in ch)
    if unread and glossed: row['easy'] = True


# ---- ranking -------------------------------------------------------------------
def _features(rows):
    cipher = [r for r in rows if r['status'] == 'green']
    tried = [r for r in rows if r['status'] in ('green', 'red') or r['label'] == 'part']
    return dict(grp=collections.Counter(r['_grp'] for r in cipher if r.get('_grp')),
                ser_c=collections.Counter(r['series'] for r in cipher), ser_t=collections.Counter(r['series'] for r in tried),
                yrs=collections.defaultdict(list, {s: [years(r.get('date')) for r in cipher if r['series'] == s and years(r.get('date'))]
                                                   for s in {r['series'] for r in cipher}}))


def score(r, F, leave_out=False):
    """Points and reasons for one volume. leave_out: take the volume's own result out of the counts first."""
    own = leave_out and r['status'] == 'green'
    tried_own = leave_out and (r['status'] in ('green', 'red') or r['label'] == 'part')
    pts, why = 0.0, []
    g = F['grp'][r['_grp']] - own if r.get('_grp') else 0
    if g > 0:
        pts += 4; why.append(f'{g} volume{"s" if g > 1 else ""} from the same writer or file group hold cipher')
    c, t = F['ser_c'][r['series']] - own, F['ser_t'][r['series']] - tried_own
    rate = (c + 1) / (t + 4)
    pts += 3 * rate
    if c: why.append(f'cipher was found in {c} of {t} volumes searched in this series')
    y = years(r.get('date'))
    if y:
        near = [o for o in F['yrs'][r['series']] if o[0] - 5 <= y[1] and y[0] <= o[1] + 5]
        if own and years(r.get('date')) in near: near.remove(years(r.get('date')))
        if near:
            pts += 2; why.append('same years as a volume with cipher')
    if WORDS.search(r.get('title') or ''):
        pts += 1; why.append('letters or despatches')
    if not leave_out and r['status'] == 'orange':
        pts += 2; why.append('cipher is reported here but not confirmed')
    return round(pts, 2), why


def rank(rows):
    """Score every volume worth searching that is online; test the rules on the volumes already searched."""
    F = _features(rows)
    for r in rows:
        if r.get('worth') and r.get('online'):
            r['score'], r['why'] = score(r, F)
    tried = [r for r in rows if r.get('checks')]
    scored = sorted(((score(r, F, leave_out=True)[0], r['status'] == 'green') for r in tried), reverse=True)
    k = len(scored) // 3
    if k < 10: return None
    hit = lambda part: sum(x[1] for x in part)
    return dict(n=len(scored), top=[hit(scored[:k]), k], rest=[hit(scored[k:]), len(scored) - k])


# ---- how much each kind of search misses -----------------------------------------
def kind(c, n):
    if c.get('method') == 'TAMIS': return f'TAMIS v{c.get("version")}'
    if c.get('prog'): return 'A program scores the images, a model looks at the top ones'
    if c['extent'] != 'all': return 'A sample of images (12 to 36 a volume)'
    return None


def misses(rows):
    """For volumes later searched in full by another check: did the earlier, lighter search agree?"""
    out = collections.defaultdict(lambda: dict(found=0, missed=0, clean=0, alarm=0))
    for r in rows:
        ch = r.get('checks') or []
        ref = [c for c in ch if c['extent'] == 'all' and c.get('method') != 'TAMIS']
        if not ref: continue
        truth = any(c['result'] == 'cipher' for c in ref)
        for c in ch:
            k = kind(c, r.get('images'))
            if not k or c in ref: continue
            said = c['result'] in ('cipher', 'flagged')
            out[k]['found' if truth and said else 'missed' if truth else 'alarm' if said else 'clean'] += 1
    return dict(out)
