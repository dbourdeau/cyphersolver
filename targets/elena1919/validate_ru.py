"""Use docs/_validate.py with a Cyrillic alphabet and the existing Russian corpus.
Adapted from kravtsov1919, via kwadrat1921 and kubaniec1920. No changes to its per-character scoring, permutations, refits, thresholds or seed.
"""
import gzip
import json
import sys

import replay

HERE = replay.HERE
sys.path.insert(0, str(HERE.parents[1]/'docs'))
import _validate as validator

MODEL = 'ru-stomoniakov-wiki'
ALPHABET = 'абвгдежзиклмнопрстуфхцчшщыьэюя'


def norm(s):
    return s.lower().replace('ё','е').replace('й','и').replace('ъ','ь')


class Russian(validator.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == MODEL and norm is None
        self.model_id = model_id
        self.m = model

    def enc(self, value):
        return self.m.encode(norm(value))


if __name__ == '__main__':
    replay.files()
    with gzip.open(HERE.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz','rt',encoding='utf-8') as f:
        model = validator.lm.DenseLM.build(norm(f.read()), validator.ORDER, ALPHABET)
    # The registry does not ship a Russian model. Supply only the language adapter.
    validator.Scorer = Russian
    validator.default_model = lambda language, year: MODEL
    result = validator.validate(HERE.name, control='--control' in sys.argv)
    validator.show(HERE.name, result)
    if '--json' in sys.argv:
        print(json.dumps(result, ensure_ascii=False))
    if '--control' in sys.argv:
        assert 'error' not in result and result['verdict'] != 'pass'
    else:
        assert 'error' not in result and result['verdict'] == 'too short'
