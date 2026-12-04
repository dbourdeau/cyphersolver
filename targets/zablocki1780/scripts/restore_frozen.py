"""Undo the two text fixes made when this folder was assembled (4 Dec 2026), so that a file can be checked against the
RFC 3161 / OpenTimestamps manifests in timestamps/ that were made on 3 Dec 2026.

The fixes, listed line by line in CHANGES_FROM_FROZEN.tsv (file, line, kind, sha256 of the frozen file):
  name  the writer's first name was wrong in the working files and was replaced by "Bernard Zabłocki"
        on the line listed. He is Bernard Zabłocki (RUN_LOG 3 Dec 2026, 13:4xZ).
  path  absolute paths of the working machine were replaced: the home-folder prefix of the working machine by "<workdir>/".
  note  a line rewritten in words (record/RUN_LOG.md, the line reporting the name error); cannot be restored here.

    python3 -I scripts/restore_frozen.py <file> [<file> ...]     (run from the target folder)
prints, per file, whether the restored bytes give the frozen sha256. Nothing is written.

Line endings (note added 4 Dec 2026, audit of PR #1237, M5). The frozen files have LF line endings, and the sha256 in
CHANGES_FROM_FROZEN.tsv is of the LF bytes. Git for Windows checks text files out with CRLF by default
(core.autocrlf=true); on such a checkout every restorable file reports MISMATCH, although nothing in it was changed. Check on an
LF checkout (git clone -c core.autocrlf=false ..., or `git archive` of the commit). When a MISMATCH file holds CRLF,
the script also reports, on the same line, whether the bytes with CRLF turned to LF give the frozen sha256; the verdict
for the file as checked out is not changed by that report.
"""
import sys, hashlib, csv, collections

OLD_NAME = 'Micha' + 'ł Zabłocki'      # spelt out so that this file does not carry the wrong name as text
NEW_NAME = 'Bernard Zabłocki'

rows = collections.defaultdict(list); frozen = {}
for r in csv.DictReader(open('CHANGES_FROM_FROZEN.tsv', encoding='utf8'), delimiter='\t'):
    rows[r['file']].append((int(r['line']), r['kind'])); frozen[r['file']] = r['frozen_sha256']

def restore(f, data):
    lines = data.decode('utf8').split('\n')
    ok = True
    for n, kind in rows[f]:
        if kind == 'name': lines[n - 1] = lines[n - 1].replace(NEW_NAME, OLD_NAME)
        elif kind == 'path': lines[n - 1] = lines[n - 1].replace('<workdir>/', '/' + 'home/claude/')
        else: ok = False
    return hashlib.sha256('\n'.join(lines).encode('utf8')).hexdigest(), ok

for f in sys.argv[1:]:
    if f not in rows: print(f, ': no change recorded (the file is as frozen)'); continue
    data = open(f, 'rb').read()
    h, ok = restore(f, data)
    verdict = 'restored, matches frozen sha256' if h == frozen[f] else ('cannot restore (note line)' if not ok else 'MISMATCH')
    extra = ''
    if verdict == 'MISMATCH' and b'\r\n' in data:
        h_lf, _ = restore(f, data.replace(b'\r\n', b'\n'))
        extra = (' [file has CRLF line endings: with CRLF turned to LF it matches the frozen sha256; see the note on line endings]'
                 if h_lf == frozen[f] else ' [file has CRLF line endings: no match with LF either]')
    print(f, ':', verdict, h[:16] + extra)
