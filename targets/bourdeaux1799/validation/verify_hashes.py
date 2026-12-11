"""Check every sha256 line in the GEL-*, PREREG-*, GELS-* files of this folder against the files shipped here.
Run from anywhere:  /usr/bin/python3 -I targets/bourdeaux1799/validation/verify_hashes.py
A listed file is "ok" if any file under targets/bourdeaux1799/ has that hash (names were reorganised for the PR).
Entries pointing to scans (jpg), to the Fable run folder, or to files not shipped are reported as "not shipped"."""
import hashlib, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
have = {}
for p in root.rglob('*'):
    if p.is_file():
        have.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(), []).append(p.relative_to(root).as_posix())
ok = bad = 0
for f in sorted(list(root.glob('validation/*.sha256')) + list(root.glob('transcriptions/GELS-*.sha256'))):
    for line in f.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^([0-9a-f]{64})\s+(\S.*)$', line.strip())
        if not m: continue
        h, name = m.groups()
        if h in have: ok += 1
        else:
            bad += 1; print(f'not shipped or different: {f.relative_to(root).as_posix()}: {name}')
print(f'{ok} hashes match a shipped file, {bad} not shipped (scans, run folder) or different')
