"""docs/_validate.py on this message, with the Russian texts of the repository as the letter model (the registry in lang/
has no Russian model). Writes validation.tsv, prints the result; --write records it in profile.json."""
import gzip
import pathlib
import sys

D = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(D), str(D.parents[1] / 'docs')]
import _validate as validate
import decode
from lang import lm


class Russian(validate.Scorer):
    def __init__(self, model_id, norm=None):
        self.model_id = model_id
        data = gzip.decompress((D.parent / 'stomoniakov1921' / 'ru_wiki_corpus.txt.gz').read_bytes()).decode('utf-8')
        letters = ''.join(sorted(decode.K.values()))
        self.m = lm.DenseLM.build(data.lower().translate(str.maketrans('ёэйъ', 'ееиь')), validate.ORDER, letters)

    def enc(self, value):
        return self.m.encode(value)


if __name__ == '__main__':
    lines = [f'{p}\t{decode.K.get(p, "?")}' for r in decode.rows() for p in decode.pairs(r)]
    (D / 'validation.tsv').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    validate.Scorer = Russian
    validate.default_model = lambda language, year: 'ru-stomoniakov-wiki'
    result = validate.validate(D.name, pairs=D / 'validation.tsv')
    validate.show(D.name, result)
    if '--write' in sys.argv:
        validate.record(D.name, result)
