"""Replay the contributor's split and run the repository validator without changing thresholds."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import gzip
import json
import random
import re
import sys

import replay
from replay import HERE
sys.path.insert(0, str(HERE.parents[1]/'docs'))
import _validate as validator

# Russian adapter from kwadrat1921. The bundled model registry has no Russian scorer.
MODEL = 'ru-stomoniakov-wiki'
ALPHABET = 'абвгдежзиклмнопрстуфхцчшщыьэюя'


def norm(s):
    return s.lower().translate(str.maketrans('ёйъ', 'еиь'))


class Russian(validator.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == MODEL and norm is None
        self.model_id, self.m = model_id, model

    def enc(self, value):
        return self.m.encode(norm(value))


def prediction(corpus, key, index):
    s = re.sub('[^а-я]', '', norm(corpus))
    known = {s[j:j+4] for j in range(len(s)-3)}
    codes = [p for i,j,h,p in replay.units() if i >= 19]
    obs = ''.join(key.get(p,'.') for p in codes)
    windows = [i for i in range(len(obs)-3) if '.' not in obs[i:i+4]]
    def hits(txt):
        return sum(txt[i:i+4] in known for i in windows)
    print('Test', hits(obs), '/', len(windows))
    assert (hits(obs),len(windows)) == ((85,123) if index == 1 else (89,123))
    for test, seed in [('key',2026121309+index), ('order',5611)]:
        rng = random.Random(seed)
        trials = []
        for _ in range(2000):
            if test == 'key':
                values = [key[p] for p in sorted(key)]
                rng.shuffle(values)
                alt = dict(zip(sorted(key),values))
                txt = ''.join(alt.get(p,'.') for p in codes)
            else:
                values = list(obs.replace('.',''))
                rng.shuffle(values)
                it = iter(values)
                txt = ''.join(next(it) if c != '.' else '.' for c in obs)
            trials.append(hits(txt))
        print(test, len(trials), 'maximum', max(trials))
        assert max(trials) < hits(obs)


if __name__ == '__main__':
    replay.files()
    with gzip.open(HERE.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz','rt',encoding='utf-8') as f:
        corpus = f.read()
    model = validator.lm.DenseLM.build(norm(corpus), validator.ORDER, ALPHABET)
    validator.Scorer = Russian
    validator.default_model = lambda language,year: MODEL
    counts = Counter(p for i,j,h,p in replay.units() if i <= 18)
    robust = {p:v for p,v in replay.KEY.items() if counts[p] >= 2}
    with TemporaryDirectory() as tmp:
        runs = [('auto', replay.AUTO, [19, 1]), ('curated', replay.KEY, [19, 1]),
                ('no-singletons', robust, [19]), ('collated', replay.KEY, [1])]
        for index, (label, key, starts) in enumerate(runs, 1):
            if index <= 2:
                prediction(corpus,key,index)
            for start in starts:
                name = label + ('-tail' if start == 19 else '-full')
                path = Path(tmp)/(name+'.tsv')
                if label == 'collated':
                    path = HERE/'validation.tsv'
                else:
                    path.write_text(replay.pairs(key,start), encoding='utf-8')
                for fake in (False, True):
                    res = validator.validate(HERE.name, pairs=path, control=fake)
                    print(json.dumps(dict(run=name,control=fake,**res)), flush=True)
                    assert 'error' not in res
                    # The automatic whole-tape artificial control also passes. See NOTES.
                    expected = name == 'auto-full' if fake else name != 'auto-tail'
                    assert (res['verdict'] == 'pass') == expected
