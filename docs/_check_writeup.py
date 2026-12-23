"""Write-up completeness: is a finished cipher on every surface it should be on?

A finished result touches eleven places (see .claude/skills/writeup/SKILL.md). Sessions in this repository
kept skipping some of them, and concurrent sessions committed each other's folders without a write-up, so
this script checks the surfaces mechanically. It reads the working tree; it never edits anything.

Run from anywhere:

  python docs/_check_writeup.py <slug>          every surface for one write-up (slug = docs/<slug>.html)
  python docs/_check_writeup.py --audit         finished targets with no write-up, and other drift
  python docs/_check_writeup.py --gate          CI gate: fail on a head, link, markup or reading-verdict violation not in the baseline
                                                (docs/_audit_baseline.json; --gate --write-baseline refreshes it)
  python docs/_check_writeup.py --reviewed <slug> [<slug> ...] | --all  [--claims-reviewed]
                                                record that the page was re-read against the current NOTES.md and
                                                profile.json (docs/_page_sources.json); refuses a page that fails the
                                                head, link or markup checks. Any later change to those sources shows
                                                up in the audit (section Q) until the page is re-read and recorded again.
                                                --claims-reviewed adds that a separate reviewer checked the page's claims
                                                (.claude/skills/writeup/claims-review.md); a page with no record needs it.
  python docs/_check_writeup.py --hook start    SessionStart hook: short audit as context for the session
  python docs/_check_writeup.py --hook stop     Stop hook: block the stop once when a target this session
                                                worked on looks finished in its NOTES but has no write-up
                                                (worked on = a tool call that writes into targets/<d>/; reading its notes,
                                                or editing only docs/<d>.html, does not count)

Exit code 1 from <slug> or --audit when something is missing; the hook modes always exit 0.

A partial outcome ("read in part") is a stopping point only when it is justified: the folder's NOTES.md carries a
`## Remaining gaps` section (every unread piece with a blocker type) and an `## Escalation` checklist (every
standard move done or marked n/a with a reason), and profile.json has outcome.fraction_read and outcome.gaps.
See partial_problems() and the writeup skill, section 0a. The "read in part, open avenues" tier (README Conventions,
9 Dec 2026) also admits gaps marked "workable" when at least 80% of words are read (measured, 60% per counted
document), the key has evidence from outside the text, and the cheap escalation steps are done; the page then needs
an "Open avenues" section. See open_avenues_ok(); audit section U lists these targets.

A reading (class "read" or "read in part") lists its doubtful signs in NOTES.md "## Transcription doubts", each with
its reading and its checks (enlarged image, decoded text, independent transcription where one exists), or "- none:
<why>" (README Conventions, 20 Nov 2026). Required on pages first built from DOUBTS_FROM, a warning before; audit
section S. See doubt_problems().
"""
import sys, re, json, pathlib, subprocess, time, functools

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = pathlib.Path(__file__).resolve().parent          # docs/
KEYED_METHODS = {'read with known key', 'read after matching with key from external sources', 'key recovered based on adjacent plaintext',
                 'key recovered based on plaintext from external sources', 'key recovered from ciphertext-only'}
ROOT = HERE.parent
TARGETS = ROOT / 'targets'          # one folder per cipher target

def tdir(folder):
    """A target's folder: targets/<name>, or a nested research folder named from the root (research/gallica_sweep/x)."""
    return TARGETS / folder if (TARGETS / folder).is_dir() or not (ROOT / folder).is_dir() else ROOT / folder
SITE = 'https://cyphersolver.com/'
# The site was at dbourdeau.github.io/cyphersolver/ until 3 Nov 2026, and every address there redirects to the same
# page on cyphersolver.com. Ledger rows are written with SITE; a row from an older branch may still carry the old
# address, so anything that reads a write-up link out of a row accepts both (SITE_RE, then the page's slug).
SITE_RE = r'(?:cyphersolver\.com|dbourdeau\.github\.io/cyphersolver)/'
SURVEYS ={'solved', 'highlights', 'top25', 'ljs51corpus'}
INDEX_PAGES = {'siena1421'}   # a page that only lists the write-ups a split series became (Siena, Concistoro 2308)
TOOL_PAGES = {'atlas', 'keys', 'key-evolution', 'secret', 'indus-bench', 'glossary', 'contributors', 'contribute', 'further', 'archives', 'coverage', 'findings', '404', 'method', 'method-fr', 'corrections', 'films', 'iceberg', 'voynich-replicas'}   # interactive and reference pages, not write-ups
# Research notes on a lead, kept out of the write-ups on purpose: Ibn Ezra's 1139 letter stays lead 2885 in
# research/ibnezra1139, not a catalogue entry or target (owner's decision, 26 Nov 2026). Still term-checked.
NOTE_PAGES = {'ibnezra1139'}
OUTCOME_LINE_SKIP = {'solved', 'highlights', 'top25', 'ljs51corpus'}   # SURVEYS in _build_site.py: built with no outcome line on purpose
# The famous undeciphered targets (Indus script, Voynich, Beale, Kryptos ...) are written up on the site but keep no
# profile.json and stay out of the LLM-performance paper data (owner's rule, 23 Sept 2026).
FAMOUS = {'indus', 'voynich', 'beale', 'kryptos', 'dorabella', 'zodiac', 'z340', 'z13', 'linear_a', 'lineara',
          'phaistos', 'rongorongo', 'rohonc', 'goldbar', 'pigeon', 'shugborough', 'tamamshud', 'liberprimus'}
NOT_TARGETS = {'docs', 'papers', 'mtc3', 'gallica_siblings', 'gallica_sweep', 'top50', 'oldest', 'source_headings.txt'}
NOT_TARGETS |= {'research/' + n for n in NOT_TARGETS} | {'research', 'lang'}

def read(p):
    try: return pathlib.Path(p).read_text(encoding='utf-8')
    except (FileNotFoundError, UnicodeDecodeError): return ''

# ---------------------------------------------------------------------------
# the surfaces

def uncommented(s):
    """The build script without its comment lines: commented-out PAGES entries (unpublished pages) do not count."""
    return '\n'.join(ln for ln in s.split('\n') if not ln.lstrip().startswith('#'))


def manifest():
    """Return the published slugs and image declarations used by the site."""
    from _manifest import PAGES, IMAGES
    pages = {entry['slug']: entry['st'] for entry in PAGES}
    images = {slug: image is not None for slug, image in IMAGES.items()}
    version = re.search(r"^VERSION = '([^']+)'", read(HERE / '_manifest.py'), re.M)
    return pages, images, version.group(1) if version else ''

def dates():
    try: return json.loads(read(HERE / '_dates.json')).get('pages', {})
    except json.JSONDecodeError: return {}

def results_rows():
    """Records of the results ledger (results.json, read through docs/_results.py): section, target cell, where
    cell, the row as the README shows it, linked slugs, linked repo dirs."""
    import _results as R
    return [dict(section=r['section'], target=r['target'], where=r['where'], line=r['line'], slugs=r['slugs'], dirs=r['dirs'])
            for r in R.rows()]
readme_rows = results_rows      # the name before 2 Dec 2026, when the rows were parsed out of README.md

def catalogue():
    try:
        d = json.loads(read(ROOT / 'catalogue.json'))
        return d if isinstance(d, list) else d.get('entries', [])
    except json.JSONDecodeError: return []

FINISHED = re.compile(r'status:\s*\**\s*(solved|read|broken|resolved|done)\b|\bread in (full|part|substance)\b|'
                      r'\bletter is read\b|\bcipher is broken\b|\bkey (is )?recovered\b|\bdeciphered in full\b|'
                      r'\bsolved \(\d|\bsolved \d{1,2} [A-Z][a-z]+ \d{4}', re.I)
PROFILE_FINISHED = {'read', 'read in part', 'already solved', 'not a cipher'}    # profile.schema.json outcome.class
NOT_FINISHED = re.compile(r'status:\s*\**\s*(in progress|open|unsolved|attempted|stuck|blocked|no write-?up)', re.I)

def target_dirs():
    """Root folders with a NOTES.md, and whether the head of the notes reads as finished."""
    out = {}
    for d in sorted(TARGETS.iterdir()):
        if not d.is_dir() or d.name in NOT_TARGETS or d.name.startswith('.'): continue
        notes = d / 'NOTES.md'
        if not notes.exists(): continue
        head = '\n'.join(read(notes).splitlines()[:40])
        m = FINISHED.search(head)
        why = m.group(0).strip() if m else ''
        if not m:
            # the profile's outcome counts too: contributed NOTES often say "58 of 70 cipher words read" and never
            # use the wording above, and 34 finished targets went unflagged that way until 18 Dec 2026 (#2618)
            try: cls = (json.loads(read(d / 'profile.json') or '{}').get('outcome') or {}).get('class')
            except ValueError: cls = None
            if cls in PROFILE_FINISHED: why = f'profile.json outcome.class "{cls}"'
        out[d.name] = dict(finished=bool(why) and not NOT_FINISHED.search(head), why=why, mtime=notes.stat().st_mtime)
    return out

# ---------------------------------------------------------------------------
# partial readings: "read in part" has to be earned

BLOCKERS = {
    'no-key-material': 'no key on DECODE, in print, or in a sibling, and none rebuildable from the text',
    'too-short': 'too little text to break or to extend the key',
    'illegible': 'the scan cannot be read, and no better image exists',
    'needs-physical-access': 'only the archive holds the missing leaf, key or better image',
    'open-codes': 'the letter reads but nomenclator code groups do not (still workable)',
    'workable': 'could still be worked; allowed only in the "read in part, open avenues" tier (README Conventions, 9 Dec 2026)',
    'not-attempted': 'not yet worked (never allowed at close)',
}
EXTERNAL = {'no-key-material', 'too-short', 'illegible', 'needs-physical-access'}   # blockers outside the session
ESCALATION = [
    ('siblings', 'neighbouring and sibling DECODE records, and leaves next to the cipher in the volume, opened'),
    ('clear-pages', '"clear" / "cleartext" / "postscript" pages checked for being the decipherment'),
    ('known-keys', 'every known key of the same series, archive, correspondent or decade tried'),
    ('print', 'printed editions and calendars searched (CSP, Bain, Forbes, Fraknoi, Nuntiaturberichte, '
              'Politische Correspondenz, Parke, Lasry GL.htm, Tomokiyo)'),
    ('key-rebuild', 'key extended from what reads (constrained/swap annealing, seeded EM, alphabetical '
                    'bracketing of the nomenclator, LM context)'),
    ('retry', 'every unread group and doubtful reading retried with the extended key and regraded'),
]
PARTIAL = re.compile(r'status:\s*\**\s*(read in part|partly read|partial)|\bread in part\b', re.I)

READ_BAR = 0.95    # README Conventions, "The read bar"; no field standard exists (DECODE status is owner-assigned)

# "Read in part, open avenues" (README Conventions, 9 Dec 2026, owner's decision): a partial reading may be written up
# with gaps that are still workable when at least 80% of the counted documents' cipher words are read (measured, strict
# count), no counted document is under 60%, the key has evidence from outside the text it reads, and the cheap
# escalation steps were done. The target stays open; see open_avenues_ok().
OPEN_AVENUES = re.compile(r'status:\s*\**\s*read in part,?\s*(?:with\s+)?open avenues', re.I)
OA_SHARE, OA_DOC_FLOOR = (4, 5), (3, 5)          # 80% overall, 60% per counted document, as exact fractions
OA_OPEN_STEPS = {'key-rebuild', 'retry'}          # escalation steps that may stay open in this tier


def read_bar(folder):
    """(meets, reasons_not) for the read bar: coherent share >= 0.95, no gap not-attempted, every document read."""
    try: prof = json.loads(read(tdir(folder) / 'profile.json') or '{}')
    except ValueError: return None, ['profile.json unreadable']
    out = prof.get('outcome') or {}
    frac = out.get('fraction_coherent', out.get('fraction_read'))
    why = []
    if not isinstance(frac, (int, float)): why.append('no numeric fraction_read')
    elif frac < READ_BAR:
        # a target whose every text is "read" under the short-text floor (README Conventions, 19 Nov 2026) meets the bar
        import _texts
        ts = out.get('texts') or []
        if not (ts and all((t.get('state') or 'read') == 'read' and _texts.floor_problem(t) is None for t in ts)):
            why.append(f'{frac:.2f} < {READ_BAR} of text reads')
    if any((g.get('blocker') == 'not-attempted') for g in out.get('gaps') or []): why.append('a gap is not-attempted')
    docs_open = [d.get('id') for d in prof.get('documents') or [] if d.get('read') in ('read in part', 'not read')]
    if docs_open: why.append('documents not read in full: ' + ', '.join(map(str, docs_open[:4])))
    # the per-document read bar (24 Oct 2026): every text entry read, each at 95% of its words read as sense, or a
    # short text that meets the short-text floor (README Conventions, 19 Nov 2026; _texts.floor_problem)
    import _texts
    under = [str(t.get('label') or t.get('doc')) for t in out.get('texts') or []
             if (t.get('state') or 'read') in ('read in part', 'decoded, not read')
             or (isinstance(t.get('read_share'), (int, float)) and t['read_share'] < READ_BAR
                 and _texts.floor_problem(t) is not None)]
    if under: why.append('texts under 95% of words read as sense: ' + ', '.join(under[:4]))
    if out.get('fraction_read_method') == 'estimated': why.append('fraction_read is estimated, not measured')
    return not why, why

def section(text, name):
    m = re.search(rf'^##\s+{name}\b.*?$(.*?)(?=^##\s|\Z)', text, re.M | re.S | re.I)
    return m.group(1) if m else None

def partial_problems(folder, open_avenues=False):
    """(is_partial, problems, open_blockers) for a folder. Partial = profile outcome 'read in part', or no
    profile outcome and the NOTES head says read in part. open_avenues=True applies the "read in part, open avenues"
    tier's escalation rule: key-rebuild and retry may stay open (listed as "- [ ] ..." or not listed)."""
    notes = read(tdir(folder) / 'NOTES.md')
    try: prof = json.loads(read(tdir(folder) / 'profile.json') or '{}')
    except ValueError: prof = {}
    out = prof.get('outcome') or {}
    cls = out.get('class')
    head = '\n'.join(notes.splitlines()[:40])
    if cls != 'read in part' and not (cls is None and PARTIAL.search(head) and not NOT_FINISHED.search(head)):
        return False, [], set()
    probs, blockers = [], []
    gaps = section(notes, 'Remaining gaps')
    if gaps is None:
        probs.append('NOTES.md has no "## Remaining gaps" section (one line per unread piece: '
                     '"- <piece> - blocker: <type>; <why>")')
    else:
        lines = [l for l in gaps.splitlines() if l.strip().startswith(('-', '*'))]
        if not lines: probs.append('"## Remaining gaps" lists nothing')
        for l in lines:
            m = re.search(r'blocker:\s*([a-z-]+)', l, re.I)
            b = m.group(1).lower() if m else None
            if b not in BLOCKERS: probs.append(f'gap without a valid blocker type: {l.strip()[:90]}')
            elif b == 'not-attempted': probs.append(f'gap marked not-attempted: {l.strip()[:90]}')
            if b: blockers.append(b)
    esc = section(notes, 'Escalation')
    if esc is None:
        probs.append('NOTES.md has no "## Escalation" checklist (' + ', '.join(k for k, _ in ESCALATION) + ')')
    else:
        for k, what in ESCALATION:
            m = re.search(rf'^\s*[-*]\s*\[(x|n/?a)\]\s*{k}\b(.*)$', esc, re.M | re.I)
            if not m and open_avenues and k in OA_OPEN_STEPS: continue
            if not m: probs.append(f'escalation step "{k}" not done ({what})')
            elif m.group(1).lower().startswith('n') and len(m.group(2).strip(' :-')) < 10:
                probs.append(f'escalation step "{k}" marked n/a without a reason')
    if not out.get('key'): probs.append('profile.json outcome.key missing (recovered / partial / none: state of the key, apart from the text)')
    if 'fraction_read' not in out: probs.append('profile.json outcome.fraction_read missing (share of tokens read)')
    if not out.get('gaps'): probs.append('profile.json outcome.gaps missing (mirror the Remaining gaps list)')
    return True, probs, set(blockers) - EXTERNAL

def claims_open_avenues(folder):
    """Whether the head of the folder's NOTES.md gives the status "read in part, open avenues"."""
    return bool(OPEN_AVENUES.search('\n'.join(read(tdir(folder) / 'NOTES.md').splitlines()[:40])))

def open_avenues_counts(out):
    """(words read, words counted, per-text rows) over the counted texts of a profile outcome: every outcome.texts
    entry whose state is read or read in part ('decoded, not read' and 'not prose' are left out). A row is
    (name, read, total, read_share), with read and total None when the entry does not carry measured cipher_words and holes."""
    rows = []
    for t in out.get('texts') or []:
        if (t.get('state') or 'read') not in ('read', 'read in part'): continue
        n, h = t.get('cipher_words'), t.get('holes')
        name = str(t.get('label') or t.get('doc'))
        ok = isinstance(n, int) and isinstance(h, int) and not isinstance(n, bool) and 0 < n and 0 <= h <= n
        rs = t.get('read_share')
        rows.append((name, n - h if ok else None, n if ok else None, rs if isinstance(rs, (int, float)) else None))
    good = [r for r in rows if r[1] is not None]
    return sum(r[1] for r in good), sum(r[2] for r in good), rows

def open_avenues_ok(folder):
    """(ok, reasons_not) for the "read in part, open avenues" tier (README Conventions, 9 Dec 2026):
    0. NOTES.md status "read in part, open avenues" and profile outcome.class "read in part";
    1. at least 80% of words read, measured (outcome.fraction_read_method "measured"; every counted text in
       outcome.texts carries cipher_words and holes, counted by the read-bar rules);
    2. no counted text under 60% (one under it is marked "decoded, not read" and so left out of the count);
    3. outcome.key_evidence: evidence for the key from outside the text it reads;
    5. the gaps and escalation of a partial reading (partial_problems), with only key-rebuild and retry allowed open.
    Condition 4 (the reading check) and 6 (the usual write-up) are checked by check_slug like any other reading."""
    try: prof = json.loads(read(tdir(folder) / 'profile.json') or '{}')
    except ValueError: return False, ['profile.json unreadable']
    out = prof.get('outcome') or {}
    why = []
    if not claims_open_avenues(folder): why.append('NOTES.md status is not "read in part, open avenues"')
    if out.get('class') != 'read in part': why.append('profile.json outcome.class is not "read in part"')
    if out.get('fraction_read_method') != 'measured': why.append('outcome.fraction_read_method is not "measured"')
    got, total, rows = open_avenues_counts(out)
    if not rows: why.append('no counted text in outcome.texts (state read or read in part)')
    for name, r, n, rs in rows:
        if r is None:
            why.append(f'{name}: no measured cipher_words and holes in outcome.texts')
        elif rs is not None and abs(rs - r / n) > 0.01:
            why.append(f'{name}: read_share {rs:.3f} does not match {r} of {n} cipher words')
        elif r * OA_DOC_FLOOR[1] < n * OA_DOC_FLOOR[0]:
            why.append(f'{name}: {r} of {n} words read ({r / n:.0%}), under the 60% floor per document '
                       '(mark it "decoded, not read": it is then left out of the count)')
    if total and got * OA_SHARE[1] < total * OA_SHARE[0]:
        why.append(f'{got} of {total} words read ({got / total:.1%}), under 80%')
    ev = out.get('key_evidence')
    if not isinstance(ev, str) or len(ev.strip()) < 20 or ev.strip().lower() == 'unknown':
        why.append('outcome.key_evidence missing (evidence for the key from outside the text it reads: a held-out '
                   'passage, a key table, a parallel clear text, a reply or copy, a key from DECODE, print or a sibling)')
    part, probs, _ = partial_problems(folder, open_avenues=True)
    if not part: why.append('not a partial reading')
    why += probs
    return not why, why

def avenues_or_partial(folder):
    """partial_problems() for the audit and the Stop hook, with a target that passes the open-avenues tier
    reported as (True, [], set(), True): it is justified and its workable gaps are not owed."""
    part, probs, open_b = partial_problems(folder)
    if part and claims_open_avenues(folder) and open_avenues_ok(folder)[0]: return True, [], set(), True
    return part, probs, open_b, False

# README Conventions, "Doubtful signs are checked, not carried" (20 Nov 2026; Bordeaux 1653 CTTS pilot): every sign the
# transcriber (person or model) was unsure of is listed in NOTES.md "## Transcription doubts" with what settled it.
# Required on pages first built from DOUBTS_FROM; a warning on older pages.
DOUBTS_FROM = '2026-11-21'
DOUBT_LINE = ('"- <sign> (<where>) - read: <reading>; checked: image, decode[, transcription]; <evidence>", '
              'or "- none: <why>"')

def doubt_problems(folder):
    """None when the rule does not apply (no reading: class not read / read in part, or a famous target);
    else the problems with the folder's "## Transcription doubts" section ([] = fine). Each doubt names its reading
    and its checks: the enlarged image without overlays and the decoded text always; an independent transcription
    where one exists (a duplicate copy, a second transcriber, an edition). A doubt none of them settles stays open."""
    if folder in FAMOUS: return None
    try: prof = json.loads(read(tdir(folder) / 'profile.json') or '{}')
    except ValueError: return None
    if (prof.get('outcome') or {}).get('class') not in ('read', 'read in part'): return None
    sec = section(read(tdir(folder) / 'NOTES.md'), 'Transcription doubts')
    if sec is None:
        return ['NOTES.md has no "## Transcription doubts" section (one line per doubtful sign: ' + DOUBT_LINE + ')']
    lines = [l.strip() for l in sec.splitlines() if l.strip().startswith(('-', '*'))]
    if not lines: return ['"## Transcription doubts" lists nothing (write "- none: <why>" when no sign was doubtful)']
    probs = []
    for l in lines:
        m = re.match(r'[-*]\s*none\b[:\s-]*(.*)$', l, re.I)
        if m:
            if len(m.group(1).strip()) < 10: probs.append(f'"none" without a reason: {l[:90]}')
            continue
        if not re.search(r'\bread:\s*\S', l, re.I): probs.append(f'doubt without "read: <reading>": {l[:90]}')
        m = re.search(r'\bchecked:\s*([^;]*)', l, re.I)
        if not m: probs.append(f'doubt without "checked: image, decode[, transcription]": {l[:90]}'); continue
        missing = [c for c in ('image', 'decode') if c not in m.group(1).lower()]
        if missing: probs.append(f'doubt not checked against the {" and the ".join(missing)}: {l[:90]}')
    return probs

def git(*args):
    try: return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=20).stdout
    except (OSError, subprocess.TimeoutExpired): return ''

def page_on_main(slug):
    """Does docs/<slug>.html exist on origin/main or main? (Cheap: git cat-file -e, no checkout.)"""
    for ref in ('origin/main', 'main'):
        try:
            r = subprocess.run(['git', 'cat-file', '-e', f'{ref}:docs/{slug}.html'], cwd=ROOT, capture_output=True, timeout=20)
            if r.returncode == 0: return True
        except (OSError, subprocess.TimeoutExpired): pass
    return False

def key_words(target_cell):
    """The name to look for in the ranking and catalogue tables: the ledger's target cell up to the first comma."""
    t = re.sub(r'[*`\[\]]', '', target_cell).split(',')[0].split(' → ')[0].strip()
    return t[:40]

# ---------------------------------------------------------------------------
# one write-up

def image_problems(slug, images=None, skip=None):
    """Images on the page (README Conventions, writeup skill section 1): every image figure names its own source in
    data-credit, and the page shows a snip of the cipher (a figure or an IMAGES
    entry), or docs/_explore_skip.json "snip" says why none can be had. Returns (uncredited figures, problems)."""
    if images is None: images = manifest()[1]
    if skip is None:
        try: skip = json.loads(read(HERE / '_explore_skip.json') or '{}')
        except ValueError: skip = {}
    page = read(HERE / f'{slug}.html') or ''
    figs = [m for m in re.finditer(r'<figure((?! class="(?:party|lead))[^>]*)>.*?</figure>', page, re.S)
            if re.search(r'<img src="[^"]+\.(?:jpe?g|png|gif|webp|svg)"', m.group(0)) and 'portrait_' not in m.group(0)]
    bare = [re.search(r'<img src="([^"]+)"', m.group(0)).group(1) for m in figs
            if not (re.search(r'data-credit="([^"]*)"', m.group(1)) or [0, ''])[1].strip()]
    probs = []
    if bare: probs.append(f'{len(bare)} image figure(s) without data-credit naming their source: {", ".join(bare[:6])}')
    im = images.get(slug)      # True when IMAGES has a lead crop (its credit is the entry's third field)
    if not figs and not im and slug not in skip.get('snip', {}):
        probs.append('no snip of the cipher on the page: crop one from the scans (IMAGES entry or a figure), '
                     'or record why none can be had in docs/_explore_skip.json "snip"')
    return bare, probs

def _toks(s):
    """Names and years of a heading: 4+ letter words (accents folded) and 4-digit years."""
    import html, unicodedata
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or '')).replace('\\', '')
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return set(re.findall(r'[a-z]{4,}|\d{4}', s))

def manifest_titles():
    """Return the title and label for every page in the published manifest."""
    from _manifest import PAGES
    return {entry['slug']: ' '.join((entry.get('title') or '', entry.get('label') or '')) for entry in PAGES}

def page_heads():
    """slug -> (<title>, <h1>, page) of every docs/*.html page."""
    heads = {}
    for f in HERE.glob('*.html'):
        t = read(f)
        ti, h1 = re.search(r'<title>(.*?)</title>', t, re.S), re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
        heads[f.stem] = (ti.group(1).strip() if ti else '', h1.group(1).strip() if h1 else '', t)
    return heads

def head_problems(slug, heads=None, titles=None):
    """A hand-written head (title, h1, sources) copied from another page and not replaced: the page then describes
    one letter under another's heading. Checked against the manifest title, the other pages and the Sources links."""
    heads = heads or page_heads()
    titles = titles if titles is not None else manifest_titles()
    if slug not in heads or slug not in titles: return []
    title, h1, page = heads[slug]
    if re.match(r'This page has (been split|moved)', h1): return []
    probs, want = [], _toks(titles[slug])
    for name, val in (('title', title), ('h1', h1)):
        if want and val and not want & _toks(val):
            probs.append(f'the {name} "{re.sub(r"<[^>]+>", "", val)[:50]}" shares no name or year with the manifest title: copied from another page?')
    for other, (ot, oh, _) in heads.items():
        if other != slug and title and ot == title and not re.match(r'This page has', oh):
            probs.append(f'the <title> is the same as docs/{other}.html: copied from another page?')
    folders = {f.lower() for f in re.findall(r'targets/([A-Za-z0-9_\-]+)', page)}
    if folders and tdir(slug).is_dir() and slug.lower() not in folders and folders <= {s.lower() for s in titles}:
        probs.append(f'the page links only to the folder of another write-up ({", ".join(sorted(folders))}), not targets/{slug}')
    return probs

@functools.lru_cache(maxsize=None)
def _ids(page):
    """The id attributes of a page, scanned once: every anchor link into the page asks for them."""
    return frozenset(re.findall(r'\bid="([^"]+)"', page))

def link_problems(slug, heads=None):
    """Dead links inside a page: a page, an anchor or a repository path that does not exist."""
    from urllib.parse import unquote
    heads = heads or page_heads()
    if slug not in heads: return []
    page = heads[slug][2]
    own = _ids(page)
    probs = []
    for f, a in re.findall(r'href="([^"#?:]+\.html)(?:#([^"]*))?"', page):
        if not (HERE / f).exists():
            probs.append(f'links docs/{f}, which does not exist')
        elif a and '=' not in a and f[:-5] in heads and a not in _ids(heads[f[:-5]][2]):
            probs.append(f'links {f}#{a}, but that page has no such anchor')
    for a in sorted(set(re.findall(r'href="#([^"=]+)"', page))):
        if a not in own: probs.append(f'links #{a}, but the page has no such id')
    for path in sorted(set(re.findall(r'github\.com/dbourdeau/cyphersolver/(?:tree|blob)/main/([^"#?\s<)]+)', page))):
        if not (ROOT / unquote(path)).exists(): probs.append(f'links the repository path {path}, which does not exist on main')
    return probs

# ---------------------------------------------------------------------------
# hardening (8 Nov 2026): the review ledger, the integrity check, the gate and the hooks' self-staleness test.
#
# Why these and not heuristics: a pass over all 559 pages found stale text (a page not updated after NOTES.md or
# profile.json moved on), leftovers from splits, counts that drifted between the head, the body and the profile, and
# broken markup. Commit times did not predict stale pages (sessions update NOTES and the page together and still miss
# spots), "numbers in the head must appear in the sources" flagged half the site, and R-numbers in the head matched
# the profiles even on the pages that had leftovers. What can be exact is: (1) a fingerprint of NOTES.md and the
# profile taken when a person or agent has re-read the page against them, so any later change to those sources is
# flagged until the page is re-read; (2) markup and entity damage; (3) the head and link checks above.

LEDGER = HERE / '_page_sources.json'          # slug -> {digest, reviewed}: the sources as they were when the page was last reviewed
BASELINE = HERE / '_audit_baseline.json'      # known violations of the gated checks; the gate fails only on new ones
_DIGEST_KEYS = ('documents', 'system', 'conditions', 'outcome')     # not 'solution': steps are appended by every attempt

def _page_folders(slug, rows=None):
    rows = rows if rows is not None else readme_rows()
    fs = {d.rstrip('/').split('/')[-1] for r in rows if slug in r['slugs'] for d in r['dirs']}
    if not fs and tdir(slug).is_dir(): fs = {slug}
    return sorted(f for f in fs if tdir(f).is_dir())

def source_digest(slug, rows=None):
    """Fingerprint of the sources a page is written from (NOTES.md, and the profile without its solution steps)."""
    import hashlib
    h, n = hashlib.sha1(), 0
    for f in _page_folders(slug, rows):
        notes = read(tdir(f) / 'NOTES.md')
        if notes:
            h.update(f.encode() + b'\0' + re.sub(r'[ \t]+\n', '\n', notes.replace('\r\n', '\n')).strip().encode('utf-8')); n += 1
        try: prof = json.loads(read(tdir(f) / 'profile.json') or '{}')
        except ValueError: prof = {}
        if prof:
            h.update(f.encode() + b'\1' + json.dumps({k: prof.get(k) for k in _DIGEST_KEYS}, sort_keys=True, ensure_ascii=False).encode('utf-8')); n += 1
    return h.hexdigest() if n else None

def load_ledger():
    try: return json.loads(read(LEDGER) or '{}')
    except ValueError: return {}

def ledger_problems(slug, ledger=None, rows=None):
    """A page whose NOTES.md or profile.json changed after the page was last reviewed (or never was recorded)."""
    d = source_digest(slug, rows)
    if d is None: return []                       # no target folder behind this page (surveys, tool pages)
    rec = (ledger if ledger is not None else load_ledger()).get(slug)
    if not rec:
        return [f'no review record: have the page claims-checked against its sources (.claude/skills/writeup/claims-review.md), fix the findings, '
                f'then run python docs/_check_writeup.py --reviewed {slug} --claims-reviewed']
    if rec.get('digest') != d:
        return [f'NOTES.md or profile.json changed since the page was last reviewed ({rec.get("reviewed", "?")}): re-read the page against them, '
                f'fix what is stale (head, glance box, counts, Still open, credits), then run python docs/_check_writeup.py --reviewed {slug}']
    return []

_INTEGRITY_TAGS = frozenset('p li ul ol div details summary table tr td th section figure figcaption h2 h3 a em strong pre span blockquote dl dt dd main nav code'.split())
_ENTITY_BARE = re.compile(r'(?<!&)(?:rsquo|lsquo|ldquo|rdquo|ndash|mdash|hellip|eacute|egrave|agrave);')
_ENTITY_DOUBLE = re.compile(r'&amp;(?:rsquo|lsquo|ldquo|rdquo|ndash|mdash|hellip|eacute|egrave|agrave|nbsp);')

def integrity_problems(slug, heads=None):
    """Broken markup left by an edit: unbalanced tags, bare or double-escaped entities (cipher&rsquo;srsquo;s)."""
    from html.parser import HTMLParser
    heads = heads or page_heads()
    if slug not in heads: return []
    text = re.sub(r'<(script|style)[\s\S]*?</\1>', '', heads[slug][2])
    class P(HTMLParser):
        def __init__(s): super().__init__(); s.n = {}
        def handle_starttag(s, t, a):
            if t in _INTEGRITY_TAGS: s.n[t] = s.n.get(t, 0) + 1
        def handle_endtag(s, t):
            if t in _INTEGRITY_TAGS: s.n[t] = s.n.get(t, 0) - 1
    p = P(); p.feed(text)
    probs = [f'unbalanced <{t}> ({n:+d})' for t, n in sorted(p.n.items()) if n]
    m = _ENTITY_BARE.search(text) or _ENTITY_DOUBLE.search(text)
    if m: probs.append('damaged character entity near "' + re.sub(r'\s+', ' ', text[max(0, m.start() - 25):m.end() + 15]) + '"')
    return probs

def reveal_problems(slug):
    """A "watch it decipher" file whose words are not spaced: no word starts, no clear word dividers, and values that are
    not whole words (cipher-reveal.js then prints the passage as one unbroken run; 26 Nov 2026)."""
    f = HERE / 'reveal' / f'{slug}.json'
    if not f.is_file(): return []
    try: skip = json.loads(read(HERE / '_explore_skip.json') or '{}')
    except ValueError: skip = {}
    if slug in skip.get('reveal', {}): return []
    try: d = json.loads(read(f) or '{}')
    except ValueError: return []
    toks = d.get('tokens') if isinstance(d, dict) else None
    if not toks: return []
    if any(t.get('w') for t in toks): return []
    plain = [t for t in toks if t.get('cls') == 'plain' and t.get('p') is not None]
    if sum(1 for t in plain if not str(t['p']).strip() or str(t['p']).strip() == '·') >= 3: return []
    vals = [str(t.get('p') or '') for t in toks if t.get('cls') != 'null' and str(t.get('p') or '').strip()]
    if vals and sum(len(v) for v in vals) / len(vals) >= 3.5: return []
    return [f'reveal/{slug}.json has no word starts, so the letters run together: python docs/_reveal_words.py {slug} "<spaced reading>"']

def summary_problems(slug, rows=None):
    """A text summary left as the template ('..., <folder or document id>.'): say what the text is about."""
    out = []
    for f in _page_folders(slug, rows):
        try: prof = json.loads(read(tdir(f) / 'profile.json') or '{}')
        except ValueError: continue
        for t in (prof.get('outcome') or {}).get('texts') or []:
            sm, doc = str(t.get('summary') or '').strip().rstrip('.'), t.get('doc')
            ids = doc if isinstance(doc, list) else [doc]
            if any(i and sm.endswith(', ' + str(i)) for i in ids) or sm.endswith(', ' + f):
                out.append(f'{f}: text summary is the template ("{sm[-40:]}"): say what the text is about')
    return out

def gate_violations():
    """The checks that must not get worse: {check: {slug: [problems]}}."""
    pages = manifest()[0]
    heads, titles = page_heads(), manifest_titles()
    out = {'heads': {}, 'links': {}, 'integrity': {}, 'reveal': {}, 'summary': {}}
    for s in sorted(pages):
        if s in SURVEYS or s not in heads: continue
        for check, fn in (('heads', lambda: head_problems(s, heads, titles)), ('links', lambda: link_problems(s, heads)),
                          ('integrity', lambda: integrity_problems(s, heads)), ('reveal', lambda: reveal_problems(s)),
                          ('summary', lambda: summary_problems(s))):
            pr = fn()
            if pr: out[check][s] = pr
    out['readings'] = reading_violations()
    return out

def reading_violations():
    """{target folder: [problems]} from docs/_reading_verdict.py: a rejected reading, a key file and pairs file that
    disagree with no clean key replay, a stale stored statistical test. Audit section T; gated against the baseline,
    so the cases known on 5 Dec 2026 (research/reading_audit/KEY_PAIRS_2026-12-05.md) pass and a new one fails."""
    import _reading_verdict as RV
    out = {}
    for pp in sorted(TARGETS.glob('*/validation.tsv')):
        pr = RV.routine_problems(RV.target(pp.parent.name, sentences=False))
        if pr: out[pp.parent.name] = pr
    return out

def gate(write_baseline=False):
    """Exit status for CI: 1 when a gated check fails on a page that is not in the baseline."""
    cur = gate_violations()
    if write_baseline:
        BASELINE.write_text(json.dumps({c: sorted(v) for c, v in cur.items()}, indent=1) + '\n', encoding='utf-8')
        print('baseline written: ' + ', '.join(f'{c} {len(v)}' for c, v in cur.items())); return 0
    try: base = json.loads(read(BASELINE) or '{}')
    except ValueError: base = {}
    bad = 0
    for c, v in cur.items():
        for s, pr in v.items():
            if s in base.get(c, []): continue
            bad += 1; print(f'GATE {c}: ' + (f'targets/{s}/' if c == 'readings' else f'docs/{s}.html') + ': ' + '; '.join(pr))
    ledger, rows = load_ledger(), readme_rows()
    drift = [s for s in sorted(manifest()[0]) if s not in SURVEYS and ledger_problems(s, ledger, rows)]
    print(f'gate: {bad} new violation(s); baseline holds ' + ', '.join(f'{c} {len(base.get(c, []))}' for c in cur)
          + f'; {len(drift)} page(s) whose NOTES.md/profile.json changed since their last review (informational: run --reviewed <slug> after re-reading)')
    for s in drift[:40]: print(f'  review needed: {s}')
    import _check_style
    bad += _check_style.report()      # corners, shadows, typefaces and colours of the stylesheets
    return 1 if bad else 0

def mark_reviewed(args):
    """Record the current NOTES.md/profile.json fingerprint for pages that have just been re-read against them.
    Refuses a page whose head, links or markup fail, so recording is not a rubber stamp. --claims-reviewed says a
    separate reviewer also checked the page's claims against its sources (.claude/skills/writeup/claims-review.md);
    a page with no earlier record cannot be recorded without it."""
    claims = '--claims-reviewed' in args
    slugs = [a for a in args if a != '--claims-reviewed']
    pages = manifest()[0]
    rows, heads, titles = readme_rows(), page_heads(), manifest_titles()
    if slugs == ['--all']: slugs = sorted(s for s in pages if s not in SURVEYS and s in heads)
    ledger, done, refused, today = load_ledger(), 0, 0, time.strftime('%Y-%m-%d')
    for s in slugs:
        if s not in pages: print(f'{s}: not a write-up in docs/_manifest.py'); refused += 1; continue
        d = source_digest(s, rows)
        if d is None: continue
        pr = head_problems(s, heads, titles) + link_problems(s, heads) + integrity_problems(s, heads)
        if pr: print(f'{s}: not recorded, fix first: ' + '; '.join(pr)); refused += 1; continue
        prev = ledger.get(s)
        if prev is None and not claims:
            print(f'{s}: not recorded: a new page needs its claims review (.claude/skills/writeup/claims-review.md); '
                  f'run it, fix the findings, then python docs/_check_writeup.py --reviewed {s} --claims-reviewed')
            refused += 1; continue
        rec = {'digest': d, 'reviewed': today}
        if claims: rec['claims'] = today
        elif prev and prev.get('claims'): rec['claims'] = prev['claims']
        ledger[s] = rec; done += 1
    LEDGER.write_text(json.dumps(ledger, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    print(f'recorded {done} page(s), refused {refused}'); return 0 if not refused else 1

def _checkout_staleness():
    """(commits this checkout is behind origin/main, whether its copy of this script differs from origin/main's);
    (None, None) when that cannot be told (offline, no remote). A stale checkout runs stale checks and blocks wrongly."""
    try:
        subprocess.run(['git', 'fetch', '--quiet', 'origin', 'main'], cwd=ROOT, capture_output=True, timeout=8)
        behind = int(subprocess.run(['git', 'rev-list', '--count', 'HEAD..origin/main'], cwd=ROOT, capture_output=True, text=True, timeout=8).stdout.strip() or 0)
        theirs = subprocess.run(['git', 'show', 'origin/main:docs/_check_writeup.py'], cwd=ROOT, capture_output=True, timeout=8)
        norm = lambda b: b.replace(b'\r\n', b'\n')
        return behind, theirs.returncode == 0 and norm(theirs.stdout) != norm(pathlib.Path(__file__).read_bytes())
    except Exception:
        return None, None

def _stale_note(behind):
    return (f'WARNING: this checkout is {behind} commits behind origin/main and its docs/_check_writeup.py differs from origin/main\'s, '
            'so the write-up audit and the Stop hook may be out of date (they can block on rules that main has since changed). '
            'Update it: git stash (if generated files are modified), then git pull.')

def _block_once(inp, reason, tag):
    """Block the stop once per distinct reason and session (background agents must not re-block the same list)."""
    import hashlib, tempfile
    sid = re.sub(r'\W', '', inp.get('session_id') or 'nosession')
    mark = pathlib.Path(tempfile.gettempdir()) / f'cypher_{tag}_{sid}.txt'
    digest = hashlib.sha1(reason.encode('utf-8')).hexdigest()
    if read(mark).strip() == digest: return False
    try: mark.write_text(digest, encoding='utf-8')
    except OSError: pass
    print(json.dumps({'decision': 'block', 'reason': reason})); return True

def check_slug(slug):
    pages, images, version = manifest()
    rows = readme_rows()
    ok = True
    def item(good, text, warn=False):
        nonlocal ok
        mark = 'ok  ' if good else ('warn' if warn else 'MISS')
        if not good and not warn: ok = False
        print(f'  [{mark}] {text}')

    page_path = HERE / f'{slug}.html'
    page = read(page_path)
    print(f'{slug}: write-up surfaces')
    item(bool(page), f'docs/{slug}.html exists')
    if page:
        # _openings.py turns class="hero" into class="hero op ..." when it builds the page's opening
        hero = re.search(r'<section class="hero(?: op[^"]*)?">', page)
        item(bool(hero), 'page has a <section class="hero"> (kicker, h1, sub, meta)')
        item('<p class="meta">' in page, 'hero has the <p class="meta"> byline the builder stamps')
        # the builder adds the outcome and credits lines from the profile; a slug the builder cannot match to its
        # folder (paets1673-feb vs paets1673_feb, 8 Dec 2026) builds a page without them and nothing else notices
        profs = [f for f in _page_folders(slug, rows) if (tdir(f) / 'profile.json').exists()]
        if profs and slug not in FAMOUS:
            item('<p class="outcome">' in page or slug in OUTCOME_LINE_SKIP, f'hero has the outcome line the builder adds from {"/".join(profs)}/profile.json '
                 '(missing: the build did not link the page to its profile; see profile_slug() in _build_site.py, then rebuild)')
            cred = []
            for f in profs:
                try: cred += (json.loads(read(tdir(f) / 'profile.json') or '{}').get('outcome') or {}).get('credits') or []
                except ValueError: pass
            if cred:
                item('<p class="credits">' in page, 'hero has the credits line the builder adds from outcome.credits '
                     '(missing: the page is not linked to its profile, or no credited name is in contributors.json)')
        item(bool(re.search(r'<title>.+</title>', page)) and 'name="description"' in page, 'title and meta description')
        for prob in head_problems(slug) or [None]:
            item(prob is None, prob or 'title, h1 and Sources belong to this page (not copied from another)')
        for prob in link_problems(slug) or [None]:
            item(prob is None, prob or 'every link on the page (pages, anchors, repository paths) resolves')
        for prob in integrity_problems(slug) or [None]:
            item(prob is None, prob or 'markup is sound (balanced tags, no damaged character entities)')
        for prob in ledger_problems(slug) or [None]:
            item(prob is None, prob or 'the page was reviewed against the current NOTES.md and profile.json (review ledger)')
        rec = load_ledger().get(slug)
        if rec is not None:
            item(bool(rec.get('claims')), 'a separate reviewer checked the page\'s claims against its sources (python docs/_check_writeup.py '
                 f'--reviewed {slug} --claims-reviewed; see .claude/skills/writeup/claims-review.md)', warn=True)
        item(bool(re.search(r'<h2[^>]*>.*?Sources', page, re.S)), 'a Sources section', warn=True)
        hero_end = page.find('</section>', hero.start()) if hero else -1
        item(hero_end >= 0 and bool(re.match(r'\s*<main>', page[hero_end + 10:])),
             '<main> opens right after the hero (without it the body has no margins and no contents strip)')
        item(bool(re.search(r'<main>\s*(<nav class="toc".*?</nav>\s*)?(<figure class="lead">.*?</figure>\s*)?<div class="callout[" ]', page, re.S)),
             'a summary callout at the top of <main>', warn=True)
        item('class="callout glance"' in page, 'the summary is the "At a glance" box (<div class="callout glance">)', warn=True)
        item('<p class="muted">' in page, 'a closing <p class="muted"> pointing to the repository folder', warn=True)
        for img in set(re.findall(r'<img[^>]+src="([^"]+)"', page)):
            item((HERE / img).exists(), f'figure file docs/{img} exists')
        item(f'?v={version}' in page if version else True, 'page carries the current stylesheet version (else rebuild)', warn=True)
        item(bool(git('ls-files', f'docs/{slug}.html').strip()), 'page is tracked by git', warn=True)
    st = pages.get(slug)
    item(st is not None, f'PAGES entry in docs/_manifest.py (st={st})')
    item(slug in images, 'IMAGES entry in docs/_manifest.py (None is allowed, a lead figure is better)')
    item(slug in dates(), 'docs/_dates.json has the page (created by the first build)')
    mine = [r for r in rows if slug in r['slugs']]
    item(bool(mine), f'results.json record links {SITE}{slug}.html')
    findings = read(HERE / 'findings.html')
    reg = re.search(r'<h2 id="recent">.*?(?=\n<h2|\n<!-- |\Z)', findings, re.S)
    item(bool(reg) and f'href="{slug}.html"' in reg.group(0), 'findings.html has a <li> linking the page')
    wu = read(HERE / 'writeups.html')
    if wu: item(f'href="{slug}.html"' in wu, 'writeups.html lists the page (regenerated by the build)', warn=True)
    # the catalogue holds open targets only: a written-up target's entry is removed (or narrowed and marked attempted)
    folders = set(mine[0]['dirs']) if mine else set()
    if not any(f.lower().rstrip('/').split('/')[-1] == slug.lower() for f in folders) \
            and (not folders or tdir(slug).is_dir()):
        folders.add(slug)
    rids = {int(n) for f in folders for n in re.findall(r'\bR(\d{2,5})\b', read(tdir(f) / 'NOTES.md'))}
    cat = [e for e in catalogue() if not (e.get('outcome') or '').startswith('attempted')
           and ((e.get('writeup') or '') == f'{slug}.html' or rids & set(e.get('decode_ids') or [])
                or any(f'{f}/' in str(e.get('status', '')) for f in folders))]
    item(not cat, 'catalogue.json no longer lists the target (read/resolved entries are removed, see the skill)'
         + (': still there as #' + ', #'.join(str(e.get('id')) for e in cat) if cat else ''), warn=True)
    for folder in sorted(folders):
        if folder in FAMOUS:
            item(not (tdir(folder) / 'profile.json').exists(),
                 f'{folder}: a famous target keeps no profile.json and stays out of the paper data')
            continue
        prof = tdir(folder) / 'profile.json'
        good = False
        if prof.exists():
            try:
                import _check_profile, io, contextlib
                with contextlib.redirect_stdout(io.StringIO()):
                    good = _check_profile.check(folder, quiet=True)[0] == 'valid'
            except Exception:
                good = False
        item(good, f'{folder}/profile.json exists and is valid (/profile skill; python docs/_check_profile.py {folder})')
    # a partial reading has to be justified before it is written up as one
    for folder in sorted(folders):
        try: cls = (json.loads(read(tdir(folder) / 'profile.json') or '{}').get('outcome') or {}).get('class')
        except ValueError: cls = None
        if cls == 'read':
            meets, why = read_bar(folder)          # not `ok`: that is the result flag item() maintains
            item(meets, f'{folder}: "read" meets the read bar (README Conventions)' + ('' if meets else ': ' + '; '.join(why)),
                 warn=any(w.startswith('no numeric') for w in why))
    # a key recovered by the project is checked against chance and overfitting (docs/_validate.py, Lasry Oct 2026)
    for folder in sorted(folders):
        try: out = json.loads(read(tdir(folder) / 'profile.json') or '{}').get('outcome') or {}
        except ValueError: out = {}
        if out.get('class') in ('read', 'read in part') and str(out.get('method', '')).startswith('key recovered'):
            verdict = (out.get('validation') or {}).get('verdict')
            item(bool(verdict), f'{folder}: recovered key validated statistically (python docs/_validate.py {folder} --write, '
                 f'or --na "reason")' + (f': {verdict}' if verdict else ''))
    # every reading shows its full texts: transcription and decryption per document, the key if changed (_texts.py)
    import _texts
    for folder in sorted(folders):
        try: prof = json.loads(read(tdir(folder) / 'profile.json') or '{}')
        except ValueError: prof = {}
        if _texts.needs_texts(prof):
            tp = _texts.texts_problems(tdir(folder), prof)
            item(not tp, f'{folder}: full texts listed in outcome.texts (transcription + decryption per document, key file)'
                 + ''.join(f'\n         - {p}' for p in tp))
            item(not _texts.summary_missing(prof), f'{folder}: a summary of contents on the texts (outcome.texts[].summary)', warn=True)
            # the texts must read as sentences, with an English translation (George Lasry, 22 Oct 2026, matignon1586)
            hard, soft = _texts.reading_problems(tdir(folder), prof)
            item(not hard, f'{folder}: the reading builds coherent sentences and is translated (docs/_check_reading.py {folder})'
                 + ''.join(f'\n         - {p}' for p in hard))
            if soft:
                item(False, f'{folder}: readability notes' + ''.join(f'\n         - {p}' for p in soft), warn=True)
    for folder in sorted(folders):
        part, probs, open_b = partial_problems(folder)
        if not part: continue
        claims = claims_open_avenues(folder)
        oa, oa_why = open_avenues_ok(folder) if (claims or 'workable' in open_b) else (False, [])
        if oa: part, probs, open_b = partial_problems(folder, open_avenues=True)
        item(not probs, f'{folder}: "read in part" is justified (gaps with blockers, escalation checklist, coverage)'
             + ''.join(f'\n         - {p}' for p in probs))
        # "read in part, open avenues" (README Conventions, 9 Dec 2026): "workable" gaps only in this tier
        if claims or 'workable' in open_b:
            item(oa, f'{folder}: the "read in part, open avenues" tier holds (80% of words measured, 60% per counted '
                 'document, key evidence from outside the text, siblings/clear-pages/known-keys/print done; '
                 '"workable" gaps are allowed only in this tier)' + ''.join(f'\n         - {p}' for p in oa_why))
        if oa and page:
            heads = [re.sub('<[^>]+>', '', h).strip().lower() for h in re.findall(r'<h2[^>]*>(.*?)</h2>', page, re.S)]
            item(any(h.startswith('open avenues') for h in heads),
                 f'{folder}: the page has an "Open avenues" section (h2) listing the next steps on the workable gaps')
            try: got, total, _ = open_avenues_counts(json.loads(read(tdir(folder) / 'profile.json')).get('outcome') or {})
            except ValueError: got = total = 0
            text = re.sub(r'(?<=\d)[,\u2009\u202f ](?=\d{3}\b)', '', re.sub('<[^>]+>', ' ', page))
            item(bool(re.search(rf'\b{got}\s+of\s+{total}\b', text)),
                 f'{folder}: the page states the extent ("read in part · {got} of {total} words")')
    # doubtful signs are checked, not carried (README Conventions, 20 Nov 2026): hard for pages first built from
    # DOUBTS_FROM (or not built yet), a warning on older pages
    first = (dates().get(slug) or {}).get('first')
    for folder in sorted(folders):
        dp = doubt_problems(folder)
        if dp is None: continue
        item(not dp, f'{folder}: every doubtful sign is listed and checked in NOTES.md "## Transcription doubts" '
             f'(image, decode, independent transcription where one exists; README Conventions)'
             + ''.join(f'\n         - {p}' for p in dp), warn=bool(first) and first < DOUBTS_FROM)
    # a finished target read from DECODE records queues its DECODE edits (decode_updates/, see the skill)
    try:
        dq = json.loads(read(ROOT / 'decode_updates' / 'queue.json') or '{}').get('targets', {})
    except ValueError:
        dq = {}
    for folder in sorted(folders):
        prof = tdir(folder) / 'profile.json'
        if not prof.exists():
            continue
        try:
            p = json.loads(read(prof))
        except ValueError:
            continue
        cls = (p.get('outcome') or {}).get('class', '')
        has_ids = any(re.search(r'\bR ?\d{2,5}\b', d.get('id', '') + ' ' + d.get('shelfmark', '')) for d in p.get('documents', []))
        if not has_ids or cls not in ('read', 'read in part', 'partly read'):
            continue
        q = dq.get(folder)
        todo = q and not q.get('skip') and 'TODO' in json.dumps(q)
        item(bool(q) and not todo, f'decode_updates/queue.json queues the DECODE edits for {folder} '
             f'(python decode_updates/queue.py add {folder}, fill the TODOs; or queue.py skip {folder} "<why>")'
             + (': TODO fields left' if todo else ''))
    # understanding over output (Tao, Nature 22 Oct 2026): a reader can follow how the cipher works, modern prior work
    # is credited, and a person has checked a passage without AI. Warnings for now; most pages predate the rules.
    if page:
        heads = ' '.join(re.sub('<[^>]+>', '', h).lower() for h in re.findall(r'<h2[^>]*>(.*?)</h2>', page, re.S))
        item(bool(re.search(r'\b(key|cipher|code|method|system|how|tried|decipherment)\b', heads)),
             'a section that explains how the cipher works or how it was broken (the key, the cipher, method ...)', warn=True)
    for folder in sorted(folders):
        try: p = json.loads(read(tdir(folder) / 'profile.json') or '{}')
        except ValueError: continue
        out, ps = p.get('outcome') or {}, (p.get('conditions') or {}).get('prior_solution')
        if isinstance(ps, dict) and ps.get('exists') in ('in print', 'online', 'unpublished', 'partial'):
            roles = {c.get('role') for c in out.get('credits') or [] if isinstance(c, dict)}
            item(bool(roles & {'prior solution', 'key or decipherment used'}),
                 f'{folder}: the earlier reading ({ps["exists"]}: {str(ps.get("where", ""))[:60]}) is credited in outcome.credits '
                 f'(role "prior solution" or "key or decipherment used")', warn=True)
        if out.get('class') in ('read', 'read in part'):
            hc = out.get('human_check')
            item(bool(hc), f'{folder}: outcome.human_check records a person checking a passage against the image without AI'
                 + (f' ({hc.get("result")}, {hc.get("by")})' if hc else ''), warn=True)
    # key replay (docs/_replay.py; Le Monde, 16 Nov 2026: reviewers applied posted keys and did not get the posted
    # readings): where a folder has a replay.py adapter, the key applied to the transcription must give the reading,
    # or the reading must mark each place where it does not
    import _replay
    for folder in sorted(folders):
        if folder in FAMOUS: continue
        if not _replay.has_adapter(folder):
            try: p = json.loads(read(tdir(folder) / 'profile.json') or '{}')
            except ValueError: continue
            out = p.get('outcome') or {}
            if out.get('method') in KEYED_METHODS and out.get('class') in ('read', 'read in part'):
                item(False, f'{folder}: no key replay yet (add targets/{folder}/replay.py, see docs/_replay.py, so the key can be '
                     f'applied to the transcription and compared with the reading)', warn=True)
            continue
        try: rs = _replay.run(folder, write=False)[0]
        except Exception as e:
            item(False, f'{folder}: key replay failed to run (python docs/_replay.py {folder}): {e!r}'); continue
        item(_replay.unmarked(rs) == 0, f'{folder}: key replay: ' + _replay.line(rs)
             + f' (python docs/_replay.py {folder}; every difference is listed in targets/{folder}/replay.tsv: correct the key or '
               f'the transcription, or mark the emendation in the reading)')
        sv = _replay.saved(folder)
        item(bool(sv) and sv.get('words') == rs['words'], f'{folder}: replay.json and replay.tsv are current '
             f'(rerun python docs/_replay.py {folder})', warn=True)
    # portraits and "watch it decipher" (skill steps 2 and 2a): required on every page, or a reason recorded in
    # docs/_explore_skip.json {"portrait": {slug: why}, "reveal": {slug: why}}
    try: skip = json.loads(read(HERE / '_explore_skip.json') or '{}')
    except ValueError: skip = {}
    try: pics = json.loads(read(HERE / '_portraits.json') or '{}')
    except ValueError: pics = {}
    item(any(q.get('img') for q in pics.get(slug) or []) or slug in skip.get('portrait', {}),
         'a correspondent portrait in docs/_portraits.json (python docs/_add_portrait.py), '
         'or the reason there is none in docs/_explore_skip.json "portrait"')
    for prob in image_problems(slug, skip=skip)[1] or [None]:
        item(prob is None, prob or 'every image names its source (data-credit) and the page shows a snip of the cipher')
    item((HERE / 'reveal' / f'{slug}.json').exists() or slug in skip.get('reveal', {}),
         f'a "watch it decipher" file docs/reveal/{slug}.json, or the reason there is none in docs/_explore_skip.json "reveal"')
    for prob in reveal_problems(slug) + summary_problems(slug):
        item(False, prob, warn=True)
    # the explore data (skill step 2a): nudges only, since many targets have no named key or no known route
    try: kw = json.loads(read(HERE / 'keys.json') or '{}')
    except ValueError: kw = {}
    try: at = json.loads(read(HERE / 'atlas.json') or '{}')
    except ValueError: at = {}
    for folder in sorted(folders):
        try: p = json.loads(read(tdir(folder) / 'profile.json') or '{}')
        except ValueError: continue
        keyed = (p.get('outcome') or {}).get('method') in KEYED_METHODS or (p.get('conditions') or {}).get('attack') in ('sibling key', 'key from archive', 'published key') or any(
            s.get('kind') in ('sibling key', 'key from source') and s.get('result') in ('worked', 'partial') for s in p.get('solution') or [])
        if keyed:
            item(any(l.get('target') == slug for l in kw.get('links', [])) or slug in kw.get('unlinked', {}),
                 f'docs/keys.json links the key that read {folder}, or says why not in "unlinked" (its outcome or steps involve a key)')
        routed = [d for d in p.get('documents') or [] if '->' in str(d.get('route', '')) and '?' not in str(d.get('route', ''))
                  and 'unknown' not in str(d.get('route', '')).lower()]
        if routed:
            item(any(l.get('slug') == slug for l in at.get('letters', [])),
                 f'docs/atlas.json maps the letters of {folder} ({len(routed)} documents have a route): give each document '
                 f'"places": {{"from", "to"}} with gazetteer names (tools/atlas_places.py) and rebuild', warn=True)
    if mine:
        name = key_words(mine[0]['target'])
        ledgers = ('SOLVED_CATALOGUE.md', 'SOLVED_RANKING.md') if st != 'stuck' else ()
        for f in ledgers:
            item(name.lower() in read(ROOT / f).lower(), f'{f} mentions "{name}" (checked by name, confirm the row by eye)')
        if ledgers:
            import _ranking as RK
            item(folder in RK.scores(), f'SOLVED_RANKING.md row for {folder} ends with <!-- t:{folder} --> (leaderboard points read its score; '
                 f'python docs/_ranking.py --tag proposes it)', warn=True)
    print('  result:', 'complete' if ok else 'INCOMPLETE - see MISS lines')
    return ok

# ---------------------------------------------------------------------------
# the audit

def _html_slugs():
    return {p.stem for p in HERE.glob('*.html')} - {'index', 'catalogue', 'writeups'} - TOOL_PAGES - NOTE_PAGES

def finished_unwritten(pages=None, rows=None, dirs=None, html_slugs=None):
    """(gaps, on_main): targets finished in their notes with no results.json record and no page, as (folder, why); and those
    whose page exists on main only. The shared checkout is often on a stale branch, so a page that exists on main
    counts as written up and is only mentioned. Audit section A, and all the Stop hook needs of the audit."""
    pages = manifest()[0] if pages is None else pages
    rows = readme_rows() if rows is None else rows
    dirs = target_dirs() if dirs is None else dirs
    html_slugs = _html_slugs() if html_slugs is None else html_slugs
    listed_dirs = set().union(*(r['dirs'] for r in rows)) if rows else set()
    gaps, on_main = [], []
    for d, info in dirs.items():
        if not info['finished']: continue
        if d in listed_dirs or d in pages or d in html_slugs: continue
        if page_on_main(d): on_main.append(d)
        else: gaps.append((d, info['why']))
    return gaps, on_main

def audit(brief=False):
    pages, images, _ = manifest()
    rows = readme_rows()
    dirs = target_dirs()
    listed_slugs = set().union(*(r['slugs'] for r in rows)) if rows else set()
    html_slugs = _html_slugs()
    problems = 0

    # 1. finished in the notes, nowhere else
    gaps, on_main = finished_unwritten(pages, rows, dirs, html_slugs)
    print(f'A. Finished in NOTES.md, no results.json record and no site page: {len(gaps)}')
    for d, why in gaps: print(f'   {d}/   (notes say: "{why}")')
    if on_main: print(f'   (written up on main, not in this checkout: {", ".join(on_main)})')
    problems += len(gaps)

    # 2. results.json records with a repo link but no write-up page
    notes_only = [r for r in rows if not r['slugs'] and r['dirs']
                  and r['section'].split(' ')[0] in ('Solved:', 'Read', 'Explained:', 'Partly', 'Found')]
    print(f'B. results.json records with no write-up page (notes only): {len(notes_only)}')
    if not brief:
        for r in notes_only: print(f'   [{r["section"][:22]}] {key_words(r["target"])}  ->  {", ".join(sorted(r["dirs"]))}/')

    # 3. catalogue.json holds open targets only: anything marked read/resolved should have been removed
    cat = [e for e in catalogue() if e.get('outcome') and not e['outcome'].startswith('attempted')]
    print(f'C. catalogue.json entries marked read or resolved, still in the catalogue (remove them): {len(cat)}')
    for e in cat: print(f'   #{e.get("id")} {str(e.get("title", ""))[:60]}  (outcome: {e.get("outcome")})')
    problems += len(cat)

    # 4. site pages / results.json / manifest drift, and the RESULTS.md tables written from results.json
    drift = []
    for s in sorted(set(pages) - SURVEYS - listed_slugs): drift.append(f'docs/{s}.html is in the manifest but results.json has no record linking it')
    # a 'This page has moved' stub left where a target was split or renamed is not a write-up
    moved = {s for s in html_slugs - set(pages) if '<title>Moved: ' in (HERE / f'{s}.html').read_text(encoding='utf-8', errors='replace')[:600]}
    for s in sorted(html_slugs - set(pages) - SURVEYS - INDEX_PAGES - moved): drift.append(f'docs/{s}.html exists but has no PAGES entry in _manifest.py')
    for s in sorted(listed_slugs - html_slugs): drift.append(f'results.json links {s}.html, which does not exist in docs/')
    for s in sorted(set(pages) - set(images) - SURVEYS): drift.append(f'{s} has no IMAGES entry (add one, or None)')
    import _results as R
    drift += [f'results.json: {x}' for x in R.problems()]
    if R.sync_results(check=True): drift.append('RESULTS.md differs from results.json: run python docs/_results.py')
    print(f'D. Manifest / results.json / RESULTS.md / docs drift: {len(drift)}')
    for x in drift: print('   ' + x)
    problems += len(drift)

    # 5. partial readings still workable: unjustified, or with gaps not blocked from outside (informational)
    workable, avenues = [], []
    for d in dirs:
        part, probs, open_b, oa = avenues_or_partial(d)
        if oa: avenues.append(d)
        elif part and (probs or open_b): workable.append((d, probs, open_b))
    print(f'E. "Read in part" targets still workable (unjustified, or gaps not blocked from outside): {len(workable)}')
    for d, probs, open_b in workable:
        why = f'{len(probs)} check(s) fail' if probs else 'open gaps: ' + ', '.join(sorted(open_b))
        print(f'   {d}/  ({why})')
        if not brief:
            for p in probs: print(f'      - {p}')
    # "read in part, open avenues" (README Conventions, 9 Dec 2026): written up with workable gaps, still open to work
    print(f'U. "Read in part, open avenues" (written up at 80% or more with workable gaps; open to reopen, informational): {len(avenues)}')
    for d in avenues:
        try: got, total, _ = open_avenues_counts(json.loads(read(tdir(d) / 'profile.json')).get('outcome') or {})
        except ValueError: got = total = 0
        print(f'   {d}/  ({got} of {total} words read)')
    # 6. the read bar, both ways (informational)
    ready, below = [], []
    for d in dirs:
        try: cls = (json.loads(read(tdir(d) / 'profile.json') or '{}').get('outcome') or {}).get('class')
        except ValueError: continue
        if cls not in ('read', 'read in part'): continue
        ok, why = read_bar(d)
        if cls == 'read in part' and ok: ready.append(d)
        if cls == 'read' and not ok and not any(w.startswith('no numeric') for w in why): below.append((d, why))
    print(f'F. Read bar (README Conventions): read in part but meeting the bar: {len(ready)}; classed read but below it: {len(below)}')
    for d in ready: print(f'   reclass to read?  {d}/')
    for d, why in below: print(f'   below the bar     {d}/  ({"; ".join(why)})')
    # 7. outcome method (README Conventions): every classified target sits in the results.json section of its method, and
    # every page whose target has a profile carries a method (the badge is derived from it by _build_site.py)
    import _methods as M
    paths = M.profile_paths()
    drift = []
    # A record is compared when it links one folder. Until 2 Dec 2026 this loop never fired: it tested the heading
    # without its "### " against M.SECTION, which has it. A folder that holds several items (napoleon: the letter
    # read with the known key, and two it could not attack) passes when one of its records sits in the profile's section.
    import _results as R
    filed = {}
    for r in R.rows():
        if r['method'] and len(r['dirs']) == 1: filed.setdefault(next(iter(r['dirs'])).split('/')[-1].lower(), []).append(r)
    for folder, recs in filed.items():
        prof = M.load(paths[folder]) if folder in paths else None
        out = (prof or {}).get('outcome') or {}
        got = {out.get('method')} | {x.get('method') for x in out.get('parts') or []}
        if not prof or any(r['method'] == out.get('method') for r in recs): continue
        for r in recs:
            if r['method'] not in got:
                drift.append(f'{key_words(r["target"])}: results.json section "{r["section"]}" but profile method is {out.get("method")!r}')
    for s in sorted(pages):
        if s in SURVEYS or s in FAMOUS: continue
        prof = M.load(paths[s]) if s in paths else None
        if prof and ((prof.get('outcome') or {}).get('method') not in M.METHODS):
            drift.append(f'{s}.html: profile.json has no outcome.method (run docs/_classify_outcomes.py)')
    print(f'G. Outcome method (README Conventions): results.json section or page without a matching profile method: {len(drift)}')
    for x in drift: print('   ' + x)
    # 8. images: every figure credited to its own source; a snip of the cipher on every page (informational)
    try: skip = json.loads(read(HERE / '_explore_skip.json') or '{}')
    except ValueError: skip = {}
    imgs = []
    for s in sorted(html_slugs - SURVEYS):
        if s not in pages: continue
        bare, probs = image_problems(s, images, skip)
        if probs: imgs.append((s, len(bare), any(p.startswith('no snip') for p in probs)))
    print(f'H. Images (writeup skill section 1): {sum(1 for x in imgs if x[1])} pages with uncredited figures '
          f'({sum(x[1] for x in imgs)} figures), {sum(1 for x in imgs if x[2])} pages with no snip of the cipher')
    if not brief:
        for s, n, nosnip in imgs:
            print(f'   {s}: ' + ', '.join(filter(None, [f'{n} uncredited' if n else '', 'no snip' if nosnip else ''])))
    # 8b. page heads: title/h1/sources copied from another page (limantour1909 -> gonzaga1542, branicki1757, 7 Nov 2026)
    heads, titles = page_heads(), manifest_titles()
    wrong = [(s, head_problems(s, heads, titles)) for s in sorted(html_slugs - SURVEYS) if s in pages]
    wrong = [(s, p) for s, p in wrong if p]
    print(f'M. Page heads (title, h1, sources) that do not belong to the page: {len(wrong)}')
    for s, pr in wrong: print(f'   {s}.html: ' + '; '.join(pr))
    problems += len(wrong)
    # 8c. dead links inside pages (a repository folder that was split or renamed leaves its links behind)
    dead = [(s, link_problems(s, heads)) for s in sorted(html_slugs - SURVEYS) if s in pages]
    dead = [(s, p) for s, p in dead if p]
    print(f'N. Dead links inside pages (page, anchor or repository path): {len(dead)} pages')
    for s, pr in dead: print(f'   {s}.html: ' + '; '.join(pr))
    problems += len(dead)
    # 8d. broken markup; 8e. pages whose sources moved on after the last review (hardening, 8 Nov 2026)
    broken = [(s, integrity_problems(s, heads)) for s in sorted(html_slugs - SURVEYS) if s in pages]
    broken = [(s, p) for s, p in broken if p]
    print(f'P. Broken markup in pages (unbalanced tags, damaged entities): {len(broken)} pages')
    for s, pr in broken: print(f'   {s}.html: ' + '; '.join(pr))
    problems += len(broken)
    ledger = load_ledger()
    drift = [(s, ledger_problems(s, ledger, rows)) for s in sorted(html_slugs - SURVEYS) if s in pages]
    drift = [(s, p) for s, p in drift if p]
    print(f'Q. Pages whose NOTES.md or profile.json changed since the page was last reviewed (review ledger): {len(drift)}')
    for s, pr in drift: print(f'   {s}: ' + pr[0][:150])
    problems += len(drift)
    # 9. full texts (George Lasry, 22 Oct 2026): every reading lists its transcription and decryption per document
    import _texts
    notext, nosum = [], []
    for d in dirs:
        try: prof = json.loads(read(tdir(d) / 'profile.json') or '{}')
        except ValueError: continue
        if not _texts.needs_texts(prof): continue
        tp = _texts.texts_problems(tdir(d), prof)
        if tp: notext.append((d, tp))
        elif _texts.summary_missing(prof): nosum.append(d)
    print(f'I. Full texts (outcome.texts): {len(notext)} readings without complete texts, {len(nosum)} with texts but no summary')
    if not brief:
        for d, tp in notext: print(f'   {d}/  ({tp[0]}' + (f'; +{len(tp) - 1} more' if len(tp) > 1 else '') + ')')
        for d in nosum: print(f'   no summary: {d}/')
    # 10. readability (George Lasry, 22 Oct 2026): texts that do not build sentences, readings with no translation.
    # Structural only here (no scoring, which is slow); research/reading_audit/ holds the scored and read audit.
    untrans, decoded, unreviewed = [], [], []
    for d in dirs:
        try: prof = json.loads(read(tdir(d) / 'profile.json') or '{}')
        except ValueError: continue
        if not _texts.needs_texts(prof): continue
        hard, _ = _texts.reading_problems(tdir(d), prof, score=False)
        if any('translation' in h for h in hard): untrans.append(d)
        if any('decoded, not read' in h for h in hard): decoded.append(d)
        if any('no reading_review' in h for h in hard): unreviewed.append(d)
    print(f'J. Readability: {len(unreviewed)} readings with a document no reader has reviewed as sentences, '
          f'{len(untrans)} without an English translation, {len(decoded)} classed "read" with decoded-not-read texts '
          f'(research/reading_audit/ holds the 22 Oct 2026 audit)')
    if not brief:
        for d in decoded: print(f'   decoded, not read: {d}/')
    # 11. catalogue entries a target folder claims (_claims.py). The catalogue build tags the "in progress" ones; an
    # entry whose claimants have all stopped needs the outcome the writeup skill sets ("attempted, open") or removal
    import _claims
    claims, entries = _claims.claims(), {e.get('id'): e for e in catalogue()}
    stopped = [(n, cs) for n, cs in sorted(claims.items()) if n in entries and not entries[n].get('outcome') and not _claims.in_progress(cs)]
    n_prog = sum(1 for n, cs in claims.items() if n in entries and _claims.in_progress(cs))
    print(f'K. Catalogue entries worked here: {n_prog} tagged "in progress" from their folders\' NOTES; '
          f'{len(stopped)} claimed by a folder no longer in progress but with no outcome (set "attempted, open" or remove the entry)')
    for n, cs in stopped:
        print(f'   #{n} {str(entries[n].get("title", ""))[:50]}  <- ' + ', '.join(f'targets/{f}/ ({st})' for f, st, _ in cs))
    problems += len(stopped)
    # an in-progress folder that names a catalogue number the claim rule misses leaves the entry showing Open while it
    # is worked (catalogue 2393, George Lasry 25 Nov 2026). Listed only where the entry is open and nobody claims it.
    missed = [(f, [i for i in ids if int(i) in entries and not entries[int(i)].get('outcome') and int(i) not in claims])
              for f, ids in _claims.unclaimed()]
    missed = [(f, ids) for f, ids in missed if ids]
    print(f'K2. In-progress folders naming an open catalogue entry they do not claim: {len(missed)} (start a line with '
          f'"Catalogue <n>." in the first 20 lines of NOTES.md if the folder works on it; otherwise ignore)')
    for f, ids in missed:
        print(f'   targets/{f}/  names #' + ', #'.join(ids))
    # 12. the catalogue vetting gate (_check_catalogue.py): entries from GATE_ID on need a complete vetting block
    import _check_catalogue
    fail, line = _check_catalogue.summary()
    print(f'L. Catalogue vetting (README Conventions, "Catalogue vetting bar"): {line}')
    for e in fail:
        print(f'   #{e["id"]} {str(e.get("title", ""))[:50]}  (move to research/leads.json or vet it)')
    problems += len(fail)
    # 13. key replay (docs/_replay.py): saved results only, so the audit stays fast; informational
    import _replay
    have, bad, none = [], [], 0
    for d in dirs:
        if d in FAMOUS: continue
        if _replay.has_adapter(d):
            sv = _replay.saved(d); have.append(d)
            if not sv or _replay.unmarked(sv): bad.append((d, sv))
            continue
        try: out = (json.loads(read(tdir(d) / 'profile.json') or '{}').get('outcome') or {})
        except ValueError: continue
        if out.get('method') in KEYED_METHODS and out.get('class') in ('read', 'read in part'): none += 1
    print(f'R. Key replay (docs/_replay.py: does the posted key give the posted reading?): {len(have)} targets with a replay, '
          f'{len(bad)} of them with unmarked differences; {none} keyed readings with no replay yet')
    if not brief:
        for d, sv in bad:
            print(f'   {d}/  (' + (_replay.line(sv) if sv else 'never run: python docs/_replay.py ' + d) + ')')
    # 14. transcription doubts (README Conventions, 20 Nov 2026): informational for pages built before DOUBTS_FROM;
    # a page built from that date with a missing or incomplete section counts as a problem
    pdates = dates()
    page_of = {f: s for r in rows for s in r['slugs'] for f in r['dirs']}
    lacking, faulty, new_bad = 0, 0, []
    for d in dirs:
        dp = doubt_problems(d)
        if not dp: continue
        if dp[0].startswith('NOTES.md has no'): lacking += 1
        else: faulty += 1
        slug = page_of.get(d)          # no page yet: the per-page check enforces it when the page is written
        first = (pdates.get(slug) or {}).get('first') if slug else None
        if slug and (not first or first >= DOUBTS_FROM): new_bad.append((d, dp))
    print(f'S. Transcription doubts (README Conventions, "Doubtful signs are checked, not carried"): {lacking} readings with no '
          f'"## Transcription doubts" section, {faulty} with an incomplete one; {len(new_bad)} of them on pages from {DOUBTS_FROM} (required there)')
    for d, dp in new_bad:
        print(f'   {d}/  ({dp[0][:110]}' + (f'; +{len(dp) - 1} more' if len(dp) > 1 else '') + ')')
    problems += len(new_bad)
    # 15. reading verdict (docs/_reading_verdict.py, 5 Dec 2026): data files only, ~2-15 s for every target. The cases
    # in the baseline are known (research/reading_audit/KEY_PAIRS_2026-12-05.md); a new one counts as a problem
    rv = reading_violations()
    try: known = set(json.loads(read(BASELINE) or '{}').get('readings', []))
    except ValueError: known = set()
    fresh = [d for d in rv if d not in known]
    print(f'T. Reading verdict (docs/_reading_verdict.py: rejected, key file and pairs file disagreeing with no clean replay, '
          f'stale statistical test): {len(rv)} targets, {len(fresh)} not in the baseline (fix: rerun the target\'s '
          f'mk_validation.py or correct the key, then python docs/_validate.py <folder> --write)')
    for d in (rv if not brief else fresh):
        print(f'   {d}/  ' + ('NEW  ' if d in fresh else '') + '; '.join(rv[d])[:160])
    problems += len(fresh)
    return problems, gaps

# ---------------------------------------------------------------------------
# hooks

def hook_start():
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): problems, gaps = audit(brief=True)
    behind, differs = _checkout_staleness()
    stale = _stale_note(behind) + '\n' if behind and differs else ''
    if not problems and not stale:
        print(json.dumps({'suppressOutput': True})); return
    if not problems:
        print(json.dumps({'hookSpecificOutput': {'hookEventName': 'SessionStart', 'additionalContext': stale}})); return
    text = stale + ('Write-up audit (docs/_check_writeup.py --audit). A finished cipher is not done until it is written up: '
            'run the /writeup skill for it. Section E lists partial readings that can still be pushed toward a full '
            'reading: "read in part" is a stopping point only when every gap has an outside blocker.\n' + buf.getvalue())
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'SessionStart', 'additionalContext': text}}))

# What counts as writing into a target folder, for the Stop hook. Python file writes anywhere in a command that names
# the folder count; shell writes (a redirect, sed -i, tee, mv, cp, rm, touch, git add/commit...) count when they sit in
# the same command segment as the folder, or the command first cd's into it. Reads, greps and git show of its notes
# do not, and neither does a mention in a GitHub link or a link/code label of the HTML a script writes to a page.
_PY_WRITE = re.compile(r"open\([^)]*['\"][wax]b?['\"]|write_text|write_bytes|\.write\(|json\.dump")
_SH_WRITE = re.compile(r"\bsed\s+-i|\btee\b|\bmv\b|\bcp\b|\brm\b|\btouch\b|\bgit\s+(add|commit|apply|checkout|restore|rm|mv)\b")
_REDIRECT = re.compile(r"(?<![<>=-])>(?![&=])")          # an output redirect, looked for outside quoted strings

def _tool_uses(transcript):
    """(tool name, input dict) of every tool call in a session transcript (JSON lines)."""
    for line in transcript.splitlines():
        if 'tool_use' not in line: continue
        try: ev = json.loads(line)
        except ValueError: continue
        msg = ev.get('message') if isinstance(ev, dict) else None
        content = msg.get('content') if isinstance(msg, dict) else None
        for c in content if isinstance(content, list) else []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and isinstance(c.get('input'), dict):
                yield c.get('name') or '', c['input']

def _shell_writes(seg):
    seg = re.sub(r'\d?>\s*/dev/null|\d>&\d|&>\s*/dev/null', '', seg)
    return bool(_SH_WRITE.search(seg) or _REDIRECT.search(re.sub(r"'[^']*'|\"[^\"]*\"", "''", seg)))

def _writes_folder(d, name, inp):
    """Does this tool call write into targets/<d>/? Edit/Write/NotebookEdit by file path; a shell command as above.
    Wording fixes to docs/<d>.html alone leave the target untouched."""
    folder = r'(?<!main/)targets/' + re.escape(d) + r'(?![\w-])(?!/?</)'
    if name in ('Edit', 'Write', 'NotebookEdit', 'MultiEdit'):
        path = str(inp.get('file_path') or inp.get('notebook_path') or '').replace('\\', '/')
        return bool(re.search(folder, path))
    if name in ('Bash', 'PowerShell'):
        cmd = str(inp.get('command') or '').replace('\\', '/')
        if not re.search(folder, cmd): return False
        cd_in = bool(re.search(r'\bcd\s+\S*' + folder, cmd))
        # Python that writes: the folder and the write must sit in the same code body (a heredoc), or the same line
        bodies = [m.group(2) for m in re.finditer(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n(.*?)\n\s*\1\b", cmd, re.S)]
        for body in bodies or cmd.split('\n'):
            if _PY_WRITE.search(body) and (cd_in or re.search(folder, body)): return True
        if cd_in and _shell_writes(cmd): return True
        return any(re.search(folder, seg) and _shell_writes(seg) for seg in re.split(r';|&&|\|\||\n', cmd))
    return False

def hook_stop():
    try: inp = json.loads(sys.stdin.read() or '{}')
    except json.JSONDecodeError: inp = {}
    if inp.get('stop_hook_active'):                     # we already blocked once this stop; never loop
        print(json.dumps({'suppressOutput': True})); return
    behind, differs = _checkout_staleness()
    if behind and differs:                              # a stale script blocks on rules main has changed: warn, do not block
        print(json.dumps({'suppressOutput': True, 'systemMessage': _stale_note(behind)})); return
    dirs = target_dirs()
    gaps, _ = finished_unwritten(dirs=dirs)             # section A alone: the rest of the audit is not used here
    # only targets this session worked in: a tool call whose input names a path in the folder (a folder merely
    # mentioned in prose, or in this script's own audit output, does not count); without a transcript, fall
    # back to uncommitted changes in the folder or notes edited in the last 6 h
    tpath = inp.get('transcript_path') or ''
    tpath = re.sub(r'^/([a-zA-Z])/', lambda m: m.group(1).upper() + ':/', tpath)     # Git Bash spelling on Windows
    transcript = read(tpath) if tpath else ''
    uses = list(_tool_uses(transcript))
    status = git('status', '--porcelain')
    def touched(d):
        # worked on = a call that writes into the folder; reading its notes to check a page does not count
        if transcript: return any(_writes_folder(d, name, inp) for name, inp in uses)
        return re.search(rf'[ /]{re.escape(d)}/', status) or time.time() - dirs[d]['mtime'] < 6 * 3600
    mine = [(d, why) for d, why in gaps if touched(d)]
    if mine:
        names = ', '.join(d for d, _ in mine)
        reason = (f'Write-up check: {names} reads as finished in NOTES.md ("{mine[0][1]}") but has no results.json record '
                  f'and no site page. Before stopping, either run the /writeup skill for it now (every surface, then '
                  f'`python docs/_check_writeup.py {mine[0][0]}` must print "complete"), or, if it is not finished, put '
                  f'"Status: in progress" at the top of targets/{mine[0][0]}/NOTES.md so the check stops asking.')
        print(json.dumps({'decision': 'block', 'reason': reason})); return
    # a target this session wrote into whose NOTES.md or profile.json no longer matches its page's last review
    rows = readme_rows()
    ledger, written = load_ledger(), manifest()[0]
    stale_pages = sorted({s for d in dirs if (touched(d) if transcript else False)
                          for r in rows if d in {x.rstrip('/').split('/')[-1] for x in r['dirs']} for s in r['slugs']
                          if s in written and ledger_problems(s, ledger, rows)})
    if stale_pages:
        reason = ('Review check: you changed the sources (NOTES.md or profile.json) of ' + ', '.join(stale_pages[:8])
                  + ', so the write-up page may now say something the sources no longer support (stale counts, a Still open line, '
                  'a glance box, credits). Re-read each page against its NOTES.md and profile.json, fix what changed, run '
                  'python docs/_check_writeup.py <slug> and then python docs/_check_writeup.py --reviewed <slug>.')
        if _block_once(inp, reason, 'review'): return
    # a partial reading this session worked on: push it further, or justify each gap
    part = []
    for d in dirs:
        if not (touched(d) if transcript else re.search(rf'[ /]{re.escape(d)}/', status)): continue   # no mtime fallback here
        is_part, probs, open_b, _ = avenues_or_partial(d)
        if is_part and (probs or open_b): part.append((d, probs, open_b))
    if not part:
        print(json.dumps({'suppressOutput': True})); return
    lines = [f'{d}: ' + ('; '.join(probs[:6]) if probs else 'gaps still open by choice: ' + ', '.join(sorted(ob)))
             for d, probs, ob in part]
    reason = ('Partial-reading check: "read in part" is a stopping point only when every unread piece has an outside '
              'blocker (no-key-material, too-short, illegible, needs-physical-access), or when it meets the '
              '"read in part, open avenues" tier (80% of words measured, 60% per counted document, key evidence from '
              'outside the text, cheap escalation steps done; README Conventions, 9 Dec 2026). ' + ' | '.join(lines) +
              '. Keep working the escalation steps (siblings, clear-pages, known-keys, print, key-rebuild, retry) '
              'toward a full reading, and record each gap and step in NOTES.md "## Remaining gaps" / "## Escalation" '
              'and profile.json outcome.gaps. If the work genuinely has to stop now, put "Status: in progress" '
              'at the top of NOTES.md and say in your reply what is left.')
    # block once per distinct list: the same unchanged gaps do not re-block every stop (background agents)
    if not _block_once(inp, reason, 'partial'): print(json.dumps({'suppressOutput': True}))

if __name__ == '__main__':
    args = sys.argv[1:]
    try:
        if args[:1] == ['--hook']:
            (hook_stop if args[1:2] == ['stop'] else hook_start)()
        elif args[:1] == ['--audit']:
            problems, _ = audit()
            sys.exit(1 if problems else 0)
        elif args[:1] == ['--gate']:
            sys.exit(gate(write_baseline='--write-baseline' in args))
        elif args[:1] == ['--reviewed'] and len(args) > 1:
            sys.exit(mark_reviewed(args[1:]))
        elif len(args) == 1 and re.fullmatch(r'[a-z0-9_-]+', args[0]):
            sys.exit(0 if check_slug(args[0]) else 1)
        else:
            print(__doc__); sys.exit(2)
    except SystemExit: raise
    except Exception as e:                              # a hook must never break the session
        if args[:1] == ['--hook']: print(json.dumps({'suppressOutput': True, 'systemMessage': f'_check_writeup.py: {e!r}'}))
        else: raise
