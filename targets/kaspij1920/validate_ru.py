"""Use docs/_validate.py with a Cyrillic alphabet and the existing Russian corpus.
No changes to its per-character scoring, permutations, refits, thresholds or seed.
"""
import gzip
import json
import os
import sys
from tempfile import TemporaryDirectory
from pathlib import Path

import replay
sys.path.insert(0, str(replay.HERE.parents[1]/'docs'))
import _validate as validator

MODEL = 'ru-stomoniakov-wiki'
ALPHABET = 'абвгдежзиклмнопрстуфхцчшщыьэюя'
SHORT_OR_DAMAGED = {
    '9546': 'too short',
    '9546-lwow': 'too short',
    '9563': 'too short',
    '9579': 'underdetermined',
    '61-II-3arm': 'weak',
}


def norm(s):
    return s.lower().replace('ё','е').replace('й','и').replace('ъ','ь')


class Russian(validator.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == MODEL and norm is None
        self.model_id = model_id
        self.m = model

    def enc(self, value):
        return self.m.encode(norm(value))


def corpus_path():
    return Path(os.environ.get('RU_WIKI_CORPUS', replay.HERE.parent / 'stomoniakov1921/ru_wiki_corpus.txt.gz'))


if __name__ == '__main__':
    replay.files()
    with gzip.open(corpus_path(), 'rt', encoding='utf-8') as f:
        model = validator.lm.DenseLM.build(norm(f.read()), validator.ORDER, ALPHABET)
    validator.Scorer = Russian
    validator.default_model = lambda language, year: MODEL
    control = '--control' in sys.argv
    for doc, filename in {**replay.DOCS, **dict.fromkeys(replay.WITNESSES)}.items():
        with TemporaryDirectory() as tmp:
            if filename:
                path = replay.HERE/filename
            else:
                path = Path(tmp)/(doc+'-validation.tsv')
                path.write_text('\n'.join(replay.validation(doc))+'\n', encoding='utf-8')
            result = validator.validate(replay.HERE.name, pairs=path, control=control)
        validator.show(doc, result)
        if '--json' in sys.argv:
            print(json.dumps(result, ensure_ascii=False))
        assert 'error' not in result
        if doc in SHORT_OR_DAMAGED and not control:
            assert result['verdict'] == SHORT_OR_DAMAGED[doc], (doc, result['verdict'])
        else:
            assert (result['verdict'] == 'pass') != control, (doc, control, result['verdict'])

    if '--sensitivity' in sys.argv:
        with TemporaryDirectory() as tmp:
            for doc, opts in [(d, opt) for d in replay.RADIO_139
                              for opt in (dict(variant='straight'), dict(body=True))] + [
                              ('88', dict(variant='straight')), ('88', dict(body=True)),
                              ('126', dict(variant='straight')), ('126', dict(variant='older')),
                              ('8533-14', dict(variant='58259')), ('61-II', dict(nofig=True)), ('109', dict(nofig=True)),
                              ('109', dict(body=True)), ('109', dict(variant='59274')),
                              ('109', dict(variant='5?274')), ('109', dict(variant='5?274', nofig=True)),
                              ('162', dict(variant='straight')), ('162', dict(variant='alternate')),
                              ('162', dict(nofig=True)), ('162', dict(variant='alternate', nofig=True))]:
                path = Path(tmp)/'alternate.tsv'
                path.write_text('\n'.join(replay.validation(doc, **opts))+'\n', encoding='utf-8')
                result = validator.validate(replay.HERE.name, pairs=path)
                validator.show(f'{doc} {opts}', result)
                if doc in replay.RADIO_139:
                    assert result['verdict'] == 'pass'
                if doc == '162':
                    assert result['verdict'] == 'pass'
                    if opts.get('nofig'):
                        fake = validator.validate(replay.HERE.name, pairs=path, control=True)
                        validator.show(f'{doc} {opts} control', fake)
                        assert fake['verdict'] != 'pass'
