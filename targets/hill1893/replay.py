"""Replay the three Daly telegrams. Run directly to check raw decryptions and counts for both settings."""
import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
DALY = ('6108', '6202', '6564')
STEPHEN = ('6186', '6193', '6206')
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'slater1890_index.json + slater1890_patch.json, K = 400',
           'transcription': 'transcription_{6108,6202,6564}.txt, clear/code flags in alignment_*.tsv',
           'reading': 'reading_{6108,6202,6564}.md'}


def read(name):
    return (HERE / name).read_text(encoding='utf-8')


def body(n):
    return ''.join(line for line in read(f'transcription_{n}.txt').splitlines(True)
                   if not line.startswith('#'))


def alignment(n):
    return list(csv.reader(read(f'alignment_{n}.tsv').splitlines(), delimiter='\t'))


def prose(n):
    return read(f'reading_{n}.md').split('\n\n', 2)[2].strip()


def reading():
    return {n: ' '.join(re.findall('⟦([^⟧]+)⟧', prose(n))) for n in DALY}


def mechanical():
    vocab = json.loads(read('slater1890_index.json'))
    vocab.update(json.loads(read('slater1890_patch.json')))
    rank = {}
    for i in sorted(map(int, vocab)):
        rank.setdefault(vocab[str(i)], i)
    pairs = []
    for n in DALY:
        words = []
        rows = [r for r in alignment(n) if r[4] != 'reading-only']
        tokens = re.findall(r"[A-Za-z][A-Za-z'-]*", body(n))
        assert tokens == [r[0] for r in rows], n
        # Check clear words and the positions of the cipher spans separately.
        frame = re.sub('⟦([^⟧]+)⟧', lambda m: ' '.join('#' for _ in m[1].split()), prose(n))
        expected = [t.lower() if kind == 'clear' else '#' for t, _, _, _, kind in rows]
        assert re.findall(r"[a-z][a-z'-]*|#", frame.lower()) == expected + ['jas', 'j', 'hill'], n
        for token, number, value, _, kind in rows:
            if kind == 'clear':
                continue
            assert kind == 'code', (n, token)
            i = rank.get(token.lower())
            plain = vocab.get(str((i - 400 - 1) % 25000 + 1)) if i else None
            assert (number, value) == (str(i or ''), plain or ''), (n, token)
            pairs.append(f"{token}\t{plain or '?'}")
            words.append([(token, plain)])
        yield n, words
    assert pairs == [s for s in read('validation_daly.tsv').splitlines() if not s.startswith('#')]


if __name__ == '__main__':
    list(mechanical())
    profile = json.loads(read('profile.json'))
    distinct = set()
    total = holes = 0
    for n in STEPHEN + DALY:
        k = 400 if n in DALY else 200
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'body.txt'
            source.write_text(body(n), encoding='utf-8')
            raw = subprocess.check_output(
                [sys.executable, '-X', 'utf8', 'scripts/gen_decryption.py',
                 'slater1890_index.json', str(k), str(source), f'alignment_{n}.tsv'],
                cwd=HERE, encoding='utf-8')
        assert raw == read(f'decryption_{n}.txt'), n
        distinct.update(t.lower() for t, _, v, _, kind in alignment(n)
                        if kind in ('code', '?') or (kind == 'del' and v))
        marked = ' '.join(re.findall('⟦([^⟧]+)⟧', prose(n))).split()
        count, missing = len(marked), sum('[' in w for w in marked)
        text = next(t for t in profile['outcome']['texts'] if t['reading'] == f'reading_{n}.md')
        assert (count, missing) == (text['cipher_words'], text['holes']), n
        assert round((count - missing) / count, 3) == text['read_share'], n
        total += count
        holes += missing
        print(n, k, count - missing, '/', count)
    assert len(distinct) == profile['system']['distinct_symbols']
    assert round((total - holes) / total, 3) == profile['outcome']['fraction_read']
    print(total - holes, '/', total, 'words,', len(distinct), 'distinct code forms')
