# Replay of the Clave No 1 test (coverage + one measurement) from the files in this folder.
# Usage: python3 -I replay_measure.py CORPUS_LETTERS.txt OUT_DIR
#   CORPUS_LETTERS.txt : lm-es1900/corpus-es1900-letters.txt (sha256 in lm-es1900/SHA256.txt; not stored in the repository)
#   OUT_DIR            : an empty directory; the replay is built and run there, nothing is written elsewhere.
# The hashed scripts (scripts/*.py) are NOT edited. Their absolute paths, written for the author's machine, are replaced
# in memory by OUT_DIR, and the files they expect are laid out in OUT_DIR in the same shape. Standard library only.
import sys, os, shutil, hashlib, json, types

HERE = os.path.dirname(os.path.abspath(__file__))
OLD_B = '/Users/bdudout/Documents/cypher/dechiffrements-europe/'
OLD_LMC = '/private/tmp/claude-501/s/129075132856/scratchpad/escudero-lm4.bin'
EXPECT = {  # sha256 of every file read (see MANIFESTE-HACHAGE.txt and SHA256SUMS.txt)
    'scripts/commun.py': 'b9a2d1ce08a1393ca2f43af1ba0117cdcb7f5838c7a0d74c9fe8aeef61cdbd95',
    'scripts/couverture.py': '9f809148e36c7d6f220ca26bedbdbd134091b59af79d90b609971404a27827cb',
    'scripts/mesure.py': 'eaa8917ec52affc3e79598a6a832a5c38d80b50029fcfc58db492b4a85849169',
    'scripts/escudero-1-2_mesure.py': 'dc3438caa102a0a388fda3be86f4d5ac20b9ee408f15758e265b698f843aa745',
    'data/table.tsv': 'a929108de4a7feb81dcd131ca84dd9822ee53030d67fc9b2f0ba021c4b7a35d6',
    'inputs/TRANSCRIPTION-DLI.31.6043.1.md': 'e70e5690d31178ee6ce21c56a533b86398660214ab258cfde6b7faa467813835',
    'inputs/TRANSCRIPTION-DLI.31.6047.1.md': '40e9ab1289d8fc14aee98a5a83a3f406733790090e871cb88b5d640d2bc8a417',
}
CORPUS_SHA = 'c2c3b3ec3446ead8819c21e36608387e9128a1a8e4f6404a70e5f0a9ae9258ba'


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    corpus, out = sys.argv[1], os.path.abspath(sys.argv[2])
    for rel, h in EXPECT.items():
        assert sha(os.path.join(HERE, rel)) == h, 'hash mismatch: ' + rel
    assert sha(corpus) == CORPUS_SHA, 'corpus hash mismatch'
    assert os.path.isdir(out) and not os.listdir(out), 'OUT_DIR must be an existing empty directory'
    B = out + '/'
    D = B + 'reyes-diaz-1890/1460-libres/'
    C = D + 'escudero-clair-connu-1/'
    for d in (C + 'data', C + 'scripts', D + 'escudero-1-2/scripts', B + 'lm-es1900'):
        os.makedirs(d)
    shutil.copy(corpus, B + 'lm-es1900/corpus-es1900-letters.txt')
    for n in ('data/table.tsv', 'data/table.sha256'):
        shutil.copy(os.path.join(HERE, n), C + n)
    for n in ('6043.1', '6047.1'):
        shutil.copy(os.path.join(HERE, 'inputs/TRANSCRIPTION-DLI.31.' + n + '.md'), D)

    def load(name):
        s = open(os.path.join(HERE, 'scripts', name), encoding='utf-8').read()
        return s.replace(OLD_B, B).replace(OLD_LMC, B + 'lm-cache.bin')

    # commun.get_lm() reads this file from D and executes its first part: it gets the same path substitution.
    open(D + 'escudero-1-2/scripts/mesure.py', 'w', encoding='utf-8').write(load('escudero-1-2_mesure.py'))

    sys.path.insert(0, C + 'scripts')
    mod = types.ModuleType('commun')
    mod.__dict__['__file__'] = C + 'scripts/commun.py'
    exec(compile(load('commun.py'), 'commun.py', 'exec'), mod.__dict__)
    sys.modules['commun'] = mod
    for name in ('couverture.py', 'mesure.py'):
        print('--- ' + name)
        exec(compile(load(name), name, 'exec'), {'__name__': '__main__', '__file__': C + 'scripts/' + name})
    print('--- result files: ' + C + 'data/')


main()
