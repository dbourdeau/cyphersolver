"""Key replay adapter for docs/_replay.py on targets/nishi1900."""
import pathlib
import decode

HERE = pathlib.Path(__file__).resolve().parent

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription_img597.txt, transcription_img604.txt',
    'reading': 'reading_img597.txt, reading_img604.txt',
}


def mechanical():
    key = decode.load_key()
    out = []
    for doc_id in ('img597', 'img604'):
        lines = decode.read_lines(HERE / f'transcription_{doc_id}.txt')
        for idx, toks in enumerate(lines, 1):
            words = [[(t, key.get(t, None))] for t in toks]
            out.append((f'{doc_id}:L{idx:02d}', words))
    return out


def reading():
    out = {}
    for doc_id in ('img597', 'img604'):
        for raw in (HERE / f'reading_{doc_id}.txt').read_text(encoding='utf-8').splitlines():
            s = raw.strip()
            if not s or s.startswith('#'):
                continue
            lbl, text = s.split(':', 1)
            out[f'{doc_id}:{lbl.strip()}'] = text.strip()
    return out
