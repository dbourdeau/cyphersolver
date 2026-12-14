"""verify_manifests.py: check every stamp MANIFEST.sha256 under this folder against the files as committed.
usage (from second_pass_2026-12-05/): python3 -I scripts/verify_manifests.py .
A manifest in <X>/stamps/ lists paths relative to <X>; a manifest in a renamed stamp folder <B>/stamp_*/ lists
paths relative to <B>. Image files, the ref/ copies of repository files and __pycache__ are not committed."""
import os, sys, hashlib, glob
root = sys.argv[1] if len(sys.argv) > 1 else '.'
os.chdir(root)
for m in sorted(glob.glob('*/**/MANIFEST.sha256', recursive=True)):
    if m.startswith('stamps/'):
        continue
    base = os.path.dirname(os.path.dirname(m))
    ok = bad = miss = 0; badl = []; missl = []
    for line in open(m, encoding='utf-8'):
        h, p = line.rstrip('\n').split('  ', 1)
        f = os.path.join(base, p)
        if not os.path.exists(f):
            miss += 1; missl.append(p); continue
        if hashlib.sha256(open(f, 'rb').read()).hexdigest() == h: ok += 1
        else: bad += 1; badl.append(p)
    ms = hashlib.sha256(open(m, 'rb').read()).hexdigest()
    print(f'{m}: manifest sha256 {ms}; {ok} equal, {bad} changed since, {miss} not committed'
          + (f'; changed: {", ".join(badl)}' if bad else '') + (f'; not committed: {", ".join(missl)}' if miss else ''))
