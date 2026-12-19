"""Check the editorial divisions against every source sign and generate the audit files."""
from collections import Counter

from solve import HERE, first, source


def groups(raw):
    for part in raw.strip('.').split('.'):
        for i in range(0, len(part), 2):
            yield part[i:i+2]


def replay():
    key = {}
    for line in (HERE/'key.tsv').read_text().splitlines()[1:]:
        pair, value, grade, evidence = line.split('\t')
        assert pair not in key and grade in ('I', 'M') and evidence
        key[pair] = value, grade
    pages = {}
    for line in (HERE/'divisions.txt').read_text().splitlines():
        if line in ('184v', '190r'):
            folio = line
            record = {'184v': 5618, '190r': 5620}[folio]
            rows = list(source(record))
            words, lines = [], []
            pages[folio] = record, words, lines
            continue
        label, *chunks = line.split()
        name, signs = rows[len(lines)]
        assert name == label, (folio, label, name)
        parts = []
        pos = 0
        for chunk in chunks:
            guess, sep, raw = chunk.partition('=')
            if not sep:
                raw, guess = chunk, ''
            if raw.startswith('+'):
                word = words[-1]
                assert word['guess'] and word['line'] != label
            else:
                word = dict(guess=guess, line=label, spans=[], null=raw.startswith('-'))
                words.append(word)
            parts.append((word, []))
            for token in groups(raw.lstrip('+-')):
                glyphs = signs[pos:pos+len(token)]
                assert ''.join(map(first, glyphs)) == token, (folio, label, pos, token, glyphs)
                pos += len(token)
                val, grade = key.get(token, ('['+token+']', '?'))
                original = ''.join(glyphs)
                item = (original, val, grade)
                parts[-1][1].append(item)
                word['spans'].append(item)
                if word['null']:
                    assert token in ('q', '8', '9') and len(word['spans']) == 1
                elif not word['guess']:
                    assert grade == 'I' and original == token, (label, chunk, item)
        assert pos == len(signs), (folio, label, pos, signs[pos:])
        lines.append((label, parts))
    assert list(pages) == ['184v', '190r']
    text, literal, ledger = [], [], ['folio\tline\tgroups\tliteral\treading\tstatus']
    for folio, (record, words, lines) in pages.items():
        assert len(lines) == len(list(source(record)))
        header = f'# R{record} f. {folio} · https://de-crypt.org/decrypt-web/RecordsView/{record}'
        text.append(header)
        literal.append(header)
        counts = Counter()
        symbols = Counter()
        for label, parts in lines:
            for out, col in [(text, 0), (literal, 1)]:
                runs = [' '.join(x[col] for x in spans) for word, spans in parts]
                out.append(label+'  '+' | '.join(runs))
        for w in words:
            raw, vals, grades = zip(*w['spans'])
            symbols.update(raw)
            bare = ''.join(vals)
            status = 'null?' if w['null'] else 'hole' if w['guess'] else 'sure'
            counts[status] += 1
            counts[status+' groups'] += len(raw)
            reading = {'?': '[?]', '': bare}.get(w['guess'], '[?'+w['guess']+']')
            if w['null']:
                reading = '—'
            ledger.append('\t'.join([folio, w['line'], ' '.join(raw), bare, reading, status]))
        print(folio, len(lines), 'rows,', len(symbols), 'distinct written groups,', symbols.most_common(5))
        for unit in ('', ' groups'):
            n = counts['sure'+unit]
            d = n + counts['hole'+unit]
            print(f'{n}/{d} = {n/d:.3%} sure{unit or " words"}, {d-n} unresolved')
        print(counts['null?'], 'standalone tentative nulls excluded')
    for name, data in [('transcription.txt', text), ('decryption.txt', literal), ('words.tsv', ledger)]:
        (HERE/name).write_text('\n'.join(data)+'\n')


if __name__ == '__main__':
    replay()
