"""Seed docs/_subpage_dates.json from the git history, once.

The sitemap gives each docs/solve/<id>.html and docs/further/<slug>.html the day its own data last changed
(_feeds.sub_dates). Those pages are rewritten at every build, so the day cannot be read off the files:

  solve/<id>.html     the commit that last changed that entry of catalogue.json (every field of the entry);
  further/<slug>.html the commit that last changed the "Remaining gaps" or "Escalation" section of a NOTES.md the
                      page is written from, the file followed through the move to targets/.

Run once:  python _seed_subpage_dates.py        After that _build_site.py keeps the file up to date on every build.
Re-running is safe: a date already in the file is kept, only missing ones are filled in. It needs the full history
(not a shallow clone) and takes a few minutes.
"""
import json, subprocess, sys, pathlib

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import _feeds as FD


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True,
                          encoding='utf-8', errors='replace').stdout


def solve_dates():
    """{id: day} the entry last changed, walking every commit of catalogue.json oldest first."""
    last, day = {}, {}
    log = [l.split(' ', 1) for l in git('log', '--reverse', '--format=%H %ad', '--date=short', '--', 'catalogue.json').splitlines() if l.strip()]
    for n, (sha, date) in enumerate(log, 1):
        try: entries = json.loads(git('show', f'{sha}:catalogue.json'))['entries']
        except (ValueError, KeyError, TypeError): continue
        for e in entries:
            if not isinstance(e, dict) or 'id' not in e: continue
            k, h = str(e['id']), FD.sub_hash(e)
            if last.get(k) != h: last[k], day[k] = h, date
        if n % 100 == 0: print(f'  catalogue.json: {n} of {len(log)} commits', flush=True)
    return day, last


def notes_day(folder_path, section):
    """The day the gaps or the escalation of one NOTES.md last changed; None if the file has no history."""
    # newest first, then turned round: git does not follow a rename when --follow is combined with --reverse
    out = git('log', '--follow', '--format=@%H %ad', '--date=short', '--name-only', '--', str(folder_path)).splitlines()
    versions, sha = [], None
    for line in out:
        if line.startswith('@'): sha, date = line[1:].split(' ', 1)
        elif line.strip() and sha:
            versions.append((sha, date, line.strip())); sha = None
    last = day = None
    for sha, date, path in reversed(versions):
        text = git('show', f'{sha}:{path}')
        h = FD.sub_hash([section(text, 'Remaining gaps'), section(text, 'Escalation')])
        if h != last: last, day = h, date
    return day


def main():
    import _build_site as B
    import _further_page as F
    import _check_writeup as CW
    try: store = json.loads(FD.SUB_DATES.read_text(encoding='utf-8'))
    except (FileNotFoundError, ValueError): store = {}
    solve, further = store.setdefault('solve', {}), store.setdefault('further', {})

    now = {str(e['id']): e for e in json.loads((ROOT / 'catalogue.json').read_text(encoding='utf-8'))['entries']}
    if any(not (solve.get(k) or {}).get('updated') for k in now):
        day, last = solve_dates()
        for k, e in now.items():
            if (solve.get(k) or {}).get('updated'): continue
            h = FD.sub_hash(e)
            # an entry edited in the working tree since its last commit changed today
            solve[k] = {'updated': day.get(k) if last.get(k) == h else B.TODAY, 'hash': h}

    items = F.sitemap_items(B.PAGES)
    folders = {e['p']['slug']: e['folders'] for e in F.entries(B.PAGES)}
    todo = [s for s in items if not (further.get(s) or {}).get('updated')]
    for n, slug in enumerate(todo, 1):
        rel = lambda f: (CW.tdir(f) / 'NOTES.md').resolve().relative_to(ROOT.resolve()).as_posix()
        days = [d for d in (notes_day(rel(f), CW.section) for f in folders[slug]) if d]
        further[slug] = {'updated': max(days) if days else None, 'hash': FD.sub_hash(items[slug])}
        if n % 50 == 0: print(f'  NOTES.md: {n} of {len(todo)} readings', flush=True)

    FD.SUB_DATES.write_text(json.dumps(store, indent=0, sort_keys=True, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
    for name, recs in (('solve', solve), ('further', further)):
        print(f'{name}: {sum(1 for r in recs.values() if r.get("updated"))} of {len(recs)} pages dated')


if __name__ == '__main__':
    main()
