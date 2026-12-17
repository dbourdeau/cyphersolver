"""Run the original test with the corpus located relative to this package."""
from pathlib import Path
import gzip
import hashlib
import sys
from frozen import control as locked

HERE = Path(__file__).resolve().parent
table, digits, part, clean, runs = locked.table, locked.digits, locked.part, locked.clean, locked.runs


def corpus():
    path = HERE.parent / 'stomoniakov1921/ru_wiki_corpus.txt.gz'
    if not path.is_file():
        path = next(p / 'data/099/soviet1919_23/corp/ru_wiki_corpus.txt.gz'
                    for p in HERE.parents if (p / 'data/099/soviet1919_23/corp').is_dir())
    b = gzip.decompress(path.read_bytes())
    assert hashlib.sha256(b.replace(b'\r', b'')).hexdigest() == '6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d'
    return clean(b.decode('utf-8'))


locked.corpus = corpus
if __name__ == '__main__':
    locked.run('--974' in sys.argv, '--check' in sys.argv)
