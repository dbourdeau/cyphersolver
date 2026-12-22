#!/usr/bin/env python3
"""Re-run the frozen preparation, table building and measurement in a temporary copy of the original layout.

The frozen scripts carry the absolute path of the machine they ran on; this wrapper rewrites that one constant in the
temporary copies (the committed files are not touched) and compares every output with the committed file, byte for byte.
It repeats a measurement already made: it is a reproduction, not a new test.
"""
import pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

with tempfile.TemporaryDirectory() as t:
    base = pathlib.Path(t)
    (base / 'paris').mkdir(); (base / 'lot1').mkdir()
    shutil.copy(ROOT / 'transcription' / 'R8071.txt', base / 'paris')
    shutil.copy(ROOT / 'transcription' / 'R8072.txt', base / 'paris')
    shutil.copy(ROOT / 'transcription' / 'R8073.txt', base / 'lot1')
    for name in ('prep_paris.py', 'build_paris.py', 'measure_paris.py'):
        src = (HERE / name).read_text(encoding='utf-8')
        sub = base.as_posix() + '/' + ('' if name == 'prep_paris.py' else 'paris/')
        src, n = re.subn(r"(?m)^B='[^']*'", lambda m: f"B='{sub}'", src)
        assert n == 1, name
        (base / 'paris' / name).write_text(src, encoding='utf-8')
    bad = 0
    for script, printed in (('prep_paris.py', 'prep-sortie.txt'), ('build_paris.py', 'build-sortie.txt'),
                            ('measure_paris.py', 'MESURE-JUSTESSE-PARIS.txt')):
        out = subprocess.run([sys.executable, str(base / 'paris' / script)], capture_output=True, check=True,
                             text=True, encoding='utf-8').stdout
        print(out, end='')
        if out.strip() != (HERE / printed).read_text(encoding='utf-8').strip():
            print('DIFFERS from', printed); bad += 1
    for made, committed in (('HELDOUT-PARIS.txt', HERE / 'HELDOUT-PARIS.txt'), ('data-paris.json', HERE / 'data-paris.json'),
                            ('table-paris.tsv', ROOT / 'key' / 'table-paris.tsv')):
        if (base / 'paris' / made).read_bytes() != committed.read_bytes():
            print('DIFFERS from', made); bad += 1
    print('reproduced: all outputs identical' if not bad else f'{bad} difference(s)')
sys.exit(1 if bad else 0)
