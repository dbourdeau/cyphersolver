"""Run docs/_validate.py unchanged except for supplying its missing Cyrillic model."""
# Adapted from targets/kawalerja1920/validate_ru.py.
import gzip
import hashlib
from pathlib import Path
import sys
from unittest.mock import patch

import replay

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'docs'))
import _validate as validate
from lang import lm


class RussianScorer(validate.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == 'ru-kinval' and norm is None
        self.model_id = model_id
        data = (HERE.parent / 'stomoniakov1921' / 'ru_wiki_corpus.txt.gz').read_bytes()
        assert hashlib.sha256(data).hexdigest() == 'd802f23025722da0c8df22fa9bc5e07f4e9704cd49e9753226da9bd49dd02207'
        corpus = gzip.decompress(data).decode('utf-8').lower().translate(str.maketrans('ёэйъ', 'ееиь'))
        self.m = lm.DenseLM.build(corpus, validate.ORDER, ''.join(sorted(replay.inverse)))

    def enc(self, value):
        assert value in replay.inverse
        return self.m.encode(value)


if __name__ == '__main__':
    replay.collate()
    control = '--control' in sys.argv
    with patch.object(validate, 'Scorer', RussianScorer):
        result = validate.validate(HERE.name, control=control)
    validate.show(HERE.name, result)
    assert result['tokens'] == 515 and result['types'] == 26
    if control:
        assert result['verdict'] in ('fail', 'weak', 'underdetermined')
    else:
        assert result['unread'] == 22 and result['verdict'] == 'pass'
        if '--write' in sys.argv:
            validate.record(HERE.name, result)
