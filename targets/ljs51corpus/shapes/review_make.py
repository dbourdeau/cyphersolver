"""Turn a reviewer's export from the local review page into explicit decisions for cluster.py.

python targets/ljs51corpus/shapes/review_make.py <ljs51-shape-review.json> <out.json>

The export marks signs on the shape numbers of the reviewed build. Read with the review page's data
(output/ljs51/shapes/review/index.html, the build the reviewer saw), each reviewed shape becomes:
  members: every sign key of the shape at review time (so the shape can be found again after a rebuild),
  keep:    the signs that stay together as the shape,
  new:     further groups the review asks for,
and every other member is taken out to stand alone. Default reading: marked signs do not belong (keep = unmarked).
Notes that say otherwise are read by hand below (INTERPRET), each with the reviewer's note beside it.
"""
import json, sys
from pathlib import Path

OUT = Path('C:/Users/dbour/cypher/output/ljs51/shapes')

# Shapes whose note changes the default reading. Values: 'marked' (the marked signs are the shape, the rest stand alone),
# 'split' (marked signs are a second shape, the rest stay), 'dissolve' (every sign alone), ('last', n) (the last n signs in
# the page's order are the shape), 'divider' (marked signs are pieces of a word divider, not signs: out, and listed; the
# rest alone), ('merge', other) (the shape joins shape other), ('move', {sign: other}) (named signs join another shape).
INTERPRET_FIRST = {
    65: 'marked',     # "the ones I exed out are all one sign class. others are different and not matching to each other"
    102: 'marked',    # "only the X ones are the same"
    116: 'marked',    # "x's look to be the same"
    40: 'marked',     # "this is all fucked up. maybe many different signs. for example ive marked all the Xs"
    36: 'split',      # "seems this is 2 differrent shapes, 4withC and more of a rwithC"
    89: 'dissolve',   # "actially like 4 different signs" (all marked)
    112: ('last', 5),  # "right 5 are moons, rest dont really match" (all marked)
    103: 'divider',   # "most of tahese are the three dots above the line - part of the word divider sign ..."
    258: ('merge', 259),  # "thing these are a bigger group" (no marks; nearest shape 259, same sign by eye)
    268: ('move', {('65v.2', 'S18'): 110}),  # "belong to another group" (V with a hook -> the V-hooks; the other fits none)
}
# Shape numbers belong to one build, so each review has its own table, keyed by the build stamp of its export
# (the first export carried none).
INTERPRET_BY_BUILD = {
    None: INTERPRET_FIRST,
    '20261201-101651': {
        # 15 "slanated vs vertical?", 19 "slanted vs horizontal?", 33 "vs and Cs with dots", 65 "closed vs open loop?":
        # questions about variants; the marks are applied as made and the unmarked variants stay together.
        71: ('move_kept', 3),   # "could most of these be sign 3": the unmarked rings of 71 are the ring of 3 by eye
    },
    '20261201-111939': {
        # 27 "some are just a line, some have a hook", 76 "tall vs short?": marks applied as made.
        151: ('move_kept', 149),   # "i feel like 149 and 151 are the same" (a T on two legs, by eye)
        206: ('move_kept', 149),   # "also the same as 149 151"
    },
}


def main():
    src, dst = sys.argv[1], sys.argv[2]
    rev = json.loads(Path(src).read_text(encoding='utf-8'))
    page = (OUT / 'review/index.html').read_text(encoding='utf-8')
    data = json.loads(page.split('const DATA = ')[1].split(';\nconst KEY')[0])
    if rev.get('build') != data.get('stamp'):
        sys.exit(f"the export is for build {rev.get('build')}, the review page is build {data.get('stamp')}: "
                 'rebuild the page the reviewer saw before reading the export')
    INTERPRET = INTERPRET_BY_BUILD.get(rev.get('build'), {})   # a build with no notes read by hand: every mark as made
    G = {g['id']: g for g in data['groups']}
    marks = {}
    for m in rev['marks']:
        marks.setdefault(m['shape'], set()).add(tuple(m['sign']))
    shapes = sorted(set(marks) | set(INTERPRET) | {int(k) for k in rev['notes']})
    out, dividers = [], []
    for sid in shapes:
        g = G[sid]
        members = [tuple(s['k']) for s in g['signs']]
        mk = marks.get(sid, set())
        how = INTERPRET.get(sid, 'default')
        keep, new, extra = [m for m in members if m not in mk], [], {}
        if how == 'marked':
            keep = [m for m in members if m in mk]
        elif how == 'split':
            new = [[m for m in members if m in mk]]
        elif how == 'dissolve':
            keep = []
        elif how == 'divider':
            dividers += [m for m in members if m in mk]
            keep = []
        elif isinstance(how, tuple) and how[0] == 'last':
            keep = members[-how[1]:]
        elif isinstance(how, tuple) and how[0] == 'merge':
            extra = {'merge_with': [tuple(s['k']) for s in G[how[1]]['signs']]}
        elif isinstance(how, tuple) and how[0] == 'move_kept':
            target = [tuple(t['k']) for t in G[how[1]]['signs']]
            extra = {'move': [[list(k), [list(x) for x in target]] for k in keep]}
            keep = []
        elif isinstance(how, tuple) and how[0] == 'move':
            moves = {}
            for (c, l), other in how[1].items():
                k = next(m for m in members if (m[0], m[1]) == (c, l) or m[1] == l and c in m[0])
                moves[k] = [tuple(s['k']) for s in G[other]['signs']]
                keep = [m for m in keep if m != k]
            extra = {'move': [[list(k), [list(x) for x in v]] for k, v in moves.items()]}
            keep = []
        out.append({'shape': sid, 'how': how if isinstance(how, str) else list(how[:1]) + [str(how[1])],
                    'note': rev['notes'].get(str(sid), ''), 'members': [list(m) for m in members],
                    'keep': [list(m) for m in keep], 'new': [[list(m) for m in n] for n in new if len(n) > 1],
                    **{k: ([list(x) for x in v] if k == 'merge_with' else v) for k, v in extra.items()}})
    res = {'what': 'Review by eye of the LJS 51 shape groups, as decisions for cluster.py (review_make.py)',
           'build': rev.get('build'), 'reviewed': rev['saved'], 'by': 'Daniel Bourdeau', 'marks': len(rev['marks']), 'notes': rev['notes'],
           'dividers': [list(m) for m in dividers], 'shapes': out}
    Path(dst).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(out)} shapes decided; {sum(len(s["members"]) - len(s["keep"]) - sum(len(n) for n in s["new"]) for s in out)} signs taken out; '
          f'{len(dividers)} divider pieces')


if __name__ == '__main__':
    main()
