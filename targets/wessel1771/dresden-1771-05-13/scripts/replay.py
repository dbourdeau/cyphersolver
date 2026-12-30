"""Run the two frozen scripts again on the published transcriptions and compare with the published files.

    python3 scripts/replay.py        (from anywhere; nothing in the folder is written)

1_consensus_cle.py and 2_mesure.py run in a temporary copy; consensus, clear line, learned key and both logs must come
out byte for byte. The hash manifests are then checked for the files that are in this folder, and the learned key is
compared with the key of the letter of 24 March 1771.
"""
import hashlib, pathlib, re, shutil, subprocess, sys, tempfile
D = pathlib.Path(__file__).resolve().parent.parent
bad = 0
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    shutil.copytree(D / 'transcriptions', t / 'transcriptions')
    shutil.copytree(D / 'scripts', t / 'scripts')
    (t / 'mesure').mkdir()
    shutil.copy(D / 'mesure/cle_publiee.tsv', t / 'mesure')
    for script, log in (('1_consensus_cle.py', '1_consensus.log'), ('2_mesure.py', '2_mesure.log')):
        r = subprocess.run([sys.executable, '-B', f'scripts/{script}'], cwd=t, capture_output=True, check=True)
        (t / 'mesure' / log).write_bytes(r.stdout.replace(b'\r\n', b'\n'))
    for f in ('consensus.tsv', 'clair_final.tsv', 'cle_apprise_s35.tsv', '1_consensus.log', '2_mesure.log'):
        same = (t / 'mesure' / f).read_bytes() == (D / 'mesure' / f).read_bytes()
        bad += not same
        print(f'mesure/{f}:', 'identical' if same else 'DIFFERENT')
for m in sorted(D.glob('*.hash.txt')):
    ok = no = absent = 0
    for l in m.read_text(encoding='utf-8').splitlines():
        g = re.match(r'([0-9a-f]{64})\s+(\S+)$', l)
        if not g: continue
        p = D / g[2]
        if not p.exists(): absent += 1
        elif hashlib.sha256(p.read_bytes()).hexdigest() == g[1]: ok += 1
        else: no += 1
    bad += no
    print(f'{m.name}: {ok} match, {no} differ, {absent} not in this folder')
def key(p):
    return dict(l.split('\t')[:2] for l in p.read_text(encoding='utf-8').splitlines() if '\t' in l and not l.startswith(('#', 'sign\t')))
new, old = key(D / 'key.tsv'), key(D.parent / 'key.tsv')
common = sorted(set(new) & set(old))
print(f'key of 24 March: {len(common)} signs in both keys, same letter for', ', '.join(f'{s} = {new[s]}' for s in common if new[s] == old[s]))
print((D / 'mesure/2_mesure.log').read_text(encoding='utf-8').rstrip())
print('result:', 'FAILED' if bad else 'ok')
sys.exit(bool(bad))
