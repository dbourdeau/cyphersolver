"""Replay the 15 September report. An optional local French lexicon replays the shuffled control."""
import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
KEY = TARGET / 'key/key_v1.tsv'


def check_hash(path, expected):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f'Unexpected digest for {path.name}: {actual}')


def replay(script, recorded, *arguments):
    result = subprocess.check_output([sys.executable, '-I', script, *arguments])
    if result != (HERE / recorded).read_bytes():
        raise ValueError(f'The output differs from {recorded}')
    print(result.decode().rstrip().splitlines()[-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lexicon', nargs='?', type=Path)
    args = parser.parse_args()
    check_hash(KEY, '4efc0bd898b4ed8ee0056868ef149b61e4832011d4f498382fa2e9ead805a1e6')
    check_hash(HERE / 'blind.txt', '062edbaebe5c967f8842feb6ac526ffeea4e7d7238ba321ec98da0c702b726b4')
    check_hash(HERE / 'BLIND.tsv', 'dc882cbdb95a7c8cf88859796b765b6cb8b8315c76d0f8d8448279af393f7c27')
    replay(HERE / 'original-replay.py.txt', 'RAW_REPLAY.txt', KEY)
    collated = subprocess.check_output([sys.executable, '-I', HERE / 'collate.py'])
    if collated != (HERE / 'COLLATED.tsv').read_bytes():
        raise ValueError('The reviewed groups differ from the recorded collation')
    if args.lexicon:
        check_hash(args.lexicon, '75e81515ed0714c8d98d6aa0cc71ba3094834653de005f9bdbb874257639e92d')
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            reader = root / 'output/reader'
            scorer = reader / 'score.py'
            files = {
                scorer: HERE / 'original-score.py.txt',
                reader / 'blind.txt': HERE / 'blind.txt',
                root / 'output/dresden_six_papers_2026-12-06/repo/targets/flemming1716/key/key_v1.tsv': KEY,
                root / 'output/new_targets_2026-12-03/manteuffel1716/scripts/score.py': TARGET / 'verification/r1_2026-12-05/scripts/score.py',
                root / 'sources/raw/new_targets_2026-12-03_main/lexicon/fr_words.json': args.lexicon,
            }
            for destination, source in files.items():
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, destination)
            replay(scorer, 'SCORE.txt')


if __name__ == '__main__':
    main()
