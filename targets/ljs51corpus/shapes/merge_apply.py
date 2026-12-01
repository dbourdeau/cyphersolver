"""Turn the merge choices exported from the merge page into decisions for cluster.py.

python targets/ljs51corpus/shapes/merge_apply.py <ljs51-shape-merges.json> <out review_*.json>

Reads the merge page the reviewer saw (output/ljs51/shapes/merge/index.html) and the review page of the same build
(review/index.html, for the full membership of each target shape). Each approved merge becomes a move of every sign of
the small shape that may join the target (signs shown as staying apart stay where they are). Notes read by hand are in
NOTES_READ. Shapes kept apart are recorded, so merge_suggest.py does not offer the same pair again.
"""
import json, sys
from pathlib import Path

OUT = Path('C:/Users/dbour/cypher/output/ljs51/shapes')

# notes on the merge page, read by hand: (shape the note is on, what it says to do)
NOTES_READ = {
    '20261201-110251': {
        166: ('move_first_of', 80),   # "the first sign in shape 80 fits into 166" (1r.2 S5)
        174: ('move_first_of', 92),   # "the first shape in shape 92 fits into 174" (51r.5 S18)
        224: ('dissolve', None),      # "shape 224 dont go together"
    },
}


def data(name):
    page = (OUT / name).read_text(encoding='utf-8')
    return json.loads(page.split('const DATA = ')[1].split(';\nconst KEY')[0])


def main():
    src, dst = sys.argv[1], sys.argv[2]
    ch = json.loads(Path(src).read_text(encoding='utf-8'))
    M, R = data('merge/index.html'), data('review/index.html')
    if not (ch['build'] == M['build'] == R['stamp']):
        sys.exit(f"builds differ: choices {ch['build']}, merge page {M['build']}, review page {R['stamp']}")
    G = {g['id']: [s['k'] for s in g['signs']] for g in R['groups']}
    S = {x['id']: x for x in M['suggestions']}
    moves, shapes = [], []
    for m in ch['merges']:
        for k in m['signs']:
            moves.append({'sign': k, 'into': G[m['into']], 'why': f"merge shape {m['small']} into shape {m['into']} (approved)"})
    for sid, (how, other) in NOTES_READ.get(ch['build'], {}).items():
        note = ch['notes'].get(str(sid), '')
        if how == 'move_first_of':
            o = next(o for o in S[sid]['opts'] if o['id'] == other)
            moves.append({'sign': o['signs'][0]['k'], 'into': G[sid], 'why': f'note on shape {sid}: "{note}"'})
        elif how == 'dissolve':
            shapes.append({'shape': sid, 'how': 'dissolve', 'note': note, 'members': G[sid], 'keep': [], 'new': []})
    apart = [{'small': G[i], 'candidates': [G[o['id']] for o in S[i]['opts']]} for i in ch['apart'] if i in S]
    res = {'what': 'Merges of small shapes approved by eye on the merge page (merge_apply.py)', 'build': ch['build'],
           'reviewed': ch['saved'], 'shapes': shapes, 'dividers': [], 'moves': moves, 'kept_apart': apart,
           'notes': ch['notes']}
    Path(dst).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"{len(ch['merges'])} merges -> {len(moves)} moves; {len(shapes)} dissolved; {len(apart)} kept apart recorded")


if __name__ == '__main__':
    main()
