"""Keep files recorded in a hash manifest byte for byte on every platform.

On Windows (core.autocrlf=true) Git checks text files out with CRLF, and a file whose SHA-256 was recorded with LF
endings then fails its manifest. .gitattributes marks the folders named frozen, *-frozen, *_frozen, timestamps and
stamps by hand; this tool adds, between the "hashed:start" / "hashed:end" markers, a "<folder>/* -text" rule for every
other folder holding a tracked file named in a hash manifest (*.sha256, SHA256SUMS: lines "<64 hex>  <path>").

    python tools/frozen_attributes.py            # report: folders covered, folders missing
    python tools/frozen_attributes.py --write    # rewrite the block in .gitattributes
    python tools/frozen_attributes.py --check    # exit 1 when the block is out of date
    python tools/frozen_attributes.py --verify   # check every manifest line; exit 1 on a mismatch not in hash_exceptions.json

After --write, files already checked out keep their old line endings: delete them and check them out again
(git ls-files --eol shows "w/crlf" for the ones still converted).  Added 9 Dec 2026.

tools/hash_exceptions.json lists the files whose recorded hash no longer matches, with the reason (edited after
hashing, a snapshot of a living file, or a hashed version never committed here). A manifest is a record of what was
frozen: it is not rewritten to fit the file, and a deliberate later edit is not undone.
"""
import os, re, subprocess, sys, hashlib, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATTR = os.path.join(ROOT, '.gitattributes')
START, END = '# hashed:start (tools/frozen_attributes.py --write; do not edit by hand)', '# hashed:end'
LINE = re.compile(r'^([0-9a-fA-F]{64})\s+\*?(.+?)\s*$')
# the hand-written folder rules above the block; a folder under one of them needs no rule of its own
HAND = re.compile(r'(^|/)(frozen|[^/]*[-_]frozen|timestamps|stamps|stamps_[^/]*)/')


def tracked():
    out = subprocess.run(['git', '-C', ROOT, 'ls-files', '-z'], capture_output=True, check=True).stdout
    return [p.decode('utf-8') for p in out.split(b'\0') if p]


def hashed_folders():
    files = tracked()
    have = set(files)
    folders = set()
    for m in files:
        name = os.path.basename(m)
        if not (name.endswith('.sha256') or name == 'SHA256SUMS'): continue
        base = os.path.dirname(m)
        try:
            text = open(os.path.join(ROOT, m), encoding='utf-8', errors='replace').read()
        except OSError:
            continue
        for line in text.splitlines():
            g = LINE.match(line)
            if not g: continue
            p = os.path.normpath(os.path.join(base, g.group(2))).replace(os.sep, '/')
            if p in have and not HAND.search(p):
                folders.add(os.path.dirname(p))
    return sorted(folders)


def verify():
    """Every manifest line whose file exists: (ok, known exceptions, new mismatches)."""
    exc = json.load(open(os.path.join(ROOT, 'tools', 'hash_exceptions.json'), encoding='utf-8'))['exceptions']
    known = {(x['file'], x['sha256']) for x in exc}
    ok, seen, new = 0, set(), []
    for m in tracked():
        name = os.path.basename(m)
        if not (name.endswith('.sha256') or name == 'SHA256SUMS'): continue
        base = os.path.dirname(m)
        for line in open(os.path.join(ROOT, m), encoding='utf-8', errors='replace').read().splitlines():
            g = LINE.match(line)
            if not g: continue
            p = os.path.normpath(os.path.join(base, g.group(2))).replace(os.sep, '/')
            fp = os.path.join(ROOT, p)
            if not os.path.isfile(fp): continue
            want = g.group(1).lower()
            if hashlib.sha256(open(fp, 'rb').read()).hexdigest() == want: ok += 1
            elif (p, want) in known: seen.add((p, want))
            else: new.append((m, p))
    return ok, len(seen), new


def pattern(folder):
    """A gitattributes pattern for every file directly in the folder (spaces and specials escaped)."""
    esc = re.sub(r'([\[\]*?!\\])', r'\\\1', folder).replace(' ', '[[:space:]]')
    return f'{esc}/* -text' if folder else '/* -text'


def block(folders):
    return '\n'.join([START] + [pattern(f) for f in folders] + [END])


def current():
    s = open(ATTR, encoding='utf-8').read() if os.path.exists(ATTR) else ''
    m = re.search(re.escape(START) + r'.*?' + re.escape(END), s, re.S)
    return s, (m.group(0) if m else None)


def main():
    folders = hashed_folders()
    new = block(folders)
    s, old = current()
    if '--write' in sys.argv:
        s = s.replace(old, new) if old else s.rstrip('\n') + '\n\n' + new + '\n'
        with open(ATTR, 'w', encoding='utf-8', newline='\n') as f: f.write(s)
        print(f'.gitattributes: {len(folders)} folders with hashed files')
    elif '--verify' in sys.argv:
        ok, known, new = verify()
        print(f'hash manifests: {ok} files match; {known} known exceptions (tools/hash_exceptions.json); {len(new)} new mismatches')
        for m, p in new: print(f'   {p}  (in {m})')
        if new: sys.exit(1)
    elif '--check' in sys.argv:
        if old != new:
            sys.exit(f'.gitattributes: the hashed-files block is out of date ({len(folders)} folders); run python tools/frozen_attributes.py --write')
        print(f'.gitattributes: hashed-files block up to date ({len(folders)} folders)')
    else:
        had = set((old or '').splitlines())
        missing = [f for f in folders if pattern(f) not in had]
        print(f'{len(folders)} folders hold files named in a hash manifest; {len(missing)} not yet in .gitattributes')
        for f in missing[:40]: print('  ', f)


if __name__ == '__main__':
    main()
