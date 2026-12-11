"""Apply Dudout's unchanged HIGH table and repeat his published French score."""
import csv
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'bourdeaux1808'
TABLE = SOURCE / 'key.tsv'
METRIC = SOURCE / 'dudout/inv319-fr/scripts/mesure_fr.py'


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


key = {r['code']: r['valeur'] for r in rows(TABLE)}
applied = {r['code']: r['published_high_value'] for r in rows(HERE / 'applied_key.tsv')}
seen = set()
for serial, expected_count, expected_score in [('57', 776, 0.8302), ('94', 474, 0.8065)]:
    folder = HERE / serial
    groups = []
    for line, literal in zip(rows(folder / 'transcription.tsv'), rows(folder / 'decryption.tsv'), strict=True):
        assert (line['side'], line['line']) == (literal['side'], literal['line'])
        codes = line['groups'].split()
        expected = ['—' if code == '-' else key.get(code, '□') for code in codes]
        assert expected == literal['values_in_sign_order'].split(' | ')
        groups.extend(c for c in codes if c != '-')
    assert len(groups) == expected_count
    seen.update(groups)
    with TemporaryDirectory() as temp:
        group_file = Path(temp) / 'groups.txt'
        group_file.write_text(' '.join(groups))
        cmd = [sys.executable, str(METRIC), str(TABLE), str(group_file), str(folder / 'french.txt'), '1808', '200']
        result = subprocess.check_output(cmd, text=True).strip()
        values = dict(item.split('=') for item in result.split())
        assert float(values['score']) == expected_score and int(values['groupes']) == expected_count
        print(f'Dispatch {serial}: {result}')
assert applied == {c: key[c] for c in seen if c in key}
