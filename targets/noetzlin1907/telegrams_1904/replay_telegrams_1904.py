"""Replay of the two measures: python3 -I targets/noetzlin1907/telegrams_1904/replay_telegrams_1904.py
Standard library only. The two measure scripts are kept as frozen, with the folder layout they were run in; this file
rebuilds that layout in a temporary folder, runs both and compares their output with the recorded files."""
import json, pathlib, shutil, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
LAYOUT = {'cipher_1904.txt': 'copieA/chiffre.txt', 'clear_1904.txt': 'copieA/clair.txt', 'lists_1904.tsv': 'copieA/listes.tsv',
          'lists_1907.txt': 'copieA/listes1907-a.txt', 'lib.py': 'outils/lib.py', 'measure_1904.py': 'outils/mesure1.py',
          'measure_1907.py': 'outils/mesure3.py', '../key_1908.tsv': 'gel/key_1908.tsv',
          '../transcription_1907.txt': 'gel/transcription_1907.txt'}
ok = True
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    for d in ('copieA', 'gel', 'outils', 'final'): (t / d).mkdir()
    for a, b in LAYOUT.items(): shutil.copyfile(H / a, t / b)
    for script, out, ref in (('mesure1', 'mesure1.json', 'measure_1904.json'), ('mesure3', 'mesure3.json', 'measure_1907.json')):
        subprocess.run([sys.executable, '-I', '-B', str(t / 'outils' / (script + '.py')), str(t)], check=True, stdout=subprocess.DEVNULL)
        same = json.loads((t / 'final' / out).read_text('utf-8')) == json.loads((H / ref).read_text('utf-8'))
        print(ref, 'same' if same else 'DIFFERENT'); ok &= same
    same = (t / 'final/decode_1907_epoque.tsv').read_text('utf-8') == (H / 'decode_1907_period.tsv').read_text('utf-8')
    print('decode_1907_period.tsv', 'same' if same else 'DIFFERENT'); ok &= same
print('REPLAY_OK' if ok else 'REPLAY_FAILED'); sys.exit(not ok)
