"""Undo the two text fixes made when this folder was assembled (4 Dec 2026), so that a file can be checked against the
RFC 3161 / OpenTimestamps manifests in timestamps/ that were made on 3 Dec 2026.

The fixes, listed line by line in CHANGES_FROM_FROZEN.tsv (file, line, kind, sha256 of the frozen file):
  name  the writer's first name was wrong in the working files and was replaced by "Bernard Zabłocki"
        on the line listed. He is Bernard Zabłocki (RUN_LOG 3 Dec 2026, 13:4xZ).
  path  absolute paths of the working machine were replaced: the home-folder prefix of the working machine by "<workdir>/".
  note  a line rewritten in words (record/RUN_LOG.md, the line reporting the name error); cannot be restored here.

    python3 -I scripts/restore_frozen.py <file> [<file> ...]     (run from the target folder)
prints, per file, whether the restored bytes give the frozen sha256. Nothing is written.
"""
import sys, hashlib, csv, collections

OLD_NAME = 'Micha' + 'ł Zabłocki'      # spelt out so that this file does not carry the wrong name as text
NEW_NAME = 'Bernard Zabłocki'

rows = collections.defaultdict(list); frozen = {}
for r in csv.DictReader(open('CHANGES_FROM_FROZEN.tsv', encoding='utf8'), delimiter='\t'):
    rows[r['file']].append((int(r['line']), r['kind'])); frozen[r['file']] = r['frozen_sha256']

for f in sys.argv[1:]:
    if f not in rows: print(f, ': no change recorded (the file is as frozen)'); continue
    lines = open(f, 'rb').read().decode('utf8').split('\n')
    ok = True
    for n, kind in rows[f]:
        if kind == 'name': lines[n - 1] = lines[n - 1].replace(NEW_NAME, OLD_NAME)
        elif kind == 'path': lines[n - 1] = lines[n - 1].replace('<workdir>/', '/' + 'home/claude/')
        else: ok = False
    h = hashlib.sha256('\n'.join(lines).encode('utf8')).hexdigest()
    print(f, ':', 'restored, matches frozen sha256' if h == frozen[f] else ('cannot restore (note line)' if not ok else 'MISMATCH'), h[:16])
