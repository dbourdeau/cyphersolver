"""Applies key.txt to the transcription and compares the result with the reading and with f. 4r.

python3 decode.py          writes decode/f3r_image_alone.txt and decode/count.txt
python3 decode.py --check  compares them with the stored files and writes nothing
"""
import pathlib, re, sys
HERE = pathlib.Path(__file__).parent


def lines(name):
    return [l for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]


groups = [l.split()[1] for l in lines('transcription/f3r.txt')]
image = ''.join(re.sub(r'\{.\}', '?', g) for g in groups).upper()[::-1]
with_f4r = ''.join(re.sub(r'[{}]', '', g) for g in groups).upper()[::-1]

words = [re.sub(r"[^A-Z]", '', w) for w in lines('reading/f3r.txt')[0].upper().split()]
assert ''.join(words) == with_f4r, 'the reading has a letter that the key does not give'

DIGIT = dict(zip('01234', 'ZERO ONE TWO THREE FOUR'.split()))
body = ' '.join(lines('transcription/f4r_decipherment.txt')[5:]).upper().replace('NO.', 'NUMBER')
clerk = []
for w in re.sub(r"[^A-Z0-9 ]", '', body).split():
    clerk += [DIGIT.get(c, c) for c in w] if re.search(r'\d', w) else [w]
assert len(clerk) == len(words)

at, cut = 0, []
for w in words:
    cut.append(image[at:at + len(w)])
    at += len(w)
doubt = [w for w in cut if '?' in w]
spell = [f'{a} / {b}' for a, b in zip(words, clerk) if a != b]
decoded = '# Output of key.txt on transcription/f3r.txt, letters settled by shape only. ? = shape does not settle it.\n' \
          '# Cut into words where the reading cuts them; nothing else is changed.\n' + ' '.join(cut) + '\n'
count = '\n'.join([
    f'groups\t{len(groups)}', f'letters\t{len(image)}', f'different letters\t{len(set(with_f4r))}',
    f'letters not settled by shape\t{image.count("?")}', f'words\t{len(words)}',
    f'words complete from the image alone\t{len(words) - len(doubt)}\t{(len(words) - len(doubt)) / len(words):.3f}',
    f'words with an unsettled letter\t{len(doubt)}\t{", ".join(doubt)}',
    f'words complete with f. 4r beside them\t{len(words)}\t1.000',
    f'words spelt differently on f. 4r (f. 3r / f. 4r)\t{len(spell)}\t{"; ".join(spell)}']) + '\n'
for name, text in (('decode/f3r_image_alone.txt', decoded), ('decode/count.txt', count)):
    f = HERE / name
    if '--check' in sys.argv:
        assert f.read_text(encoding='utf-8') == text, name
    else:
        f.write_text(text, encoding='utf-8')
print(count, end='')
print('check: ok' if '--check' in sys.argv else 'written')
