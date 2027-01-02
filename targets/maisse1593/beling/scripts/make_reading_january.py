"""The two January letters as running text, made from results/january_words.tsv (run january.py first).

  python3 -I scripts/make_reading_january.py          run from beling/ ; rewrites reading_f398.md and reading_f401.md from "## In cipher" on
A word one of the two blind copies gives by the key stands plain, in the spelling of the clear copy (abbreviations written out, i and j told apart).
Where the leaf has another word than the copy, the leaf is followed. A word with a letter missing stands as [word], from the copy, or as the leaf's own word
where january/leaf_words.tsv says what that is. The words counted are those of the leaf.
"""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
OTHER = {'prenant': 'prenans', 'seigneurs': 'sieurs', 'apres': 'avant', 'veut': 'veuille', 'plus': 'aussi', 'estreinte': 'estendre'}
LONG = {'lres': 'lettres', 'po': 'pour', 'por': 'pour', 'declaraon': 'declaration', 'reconciliaon': 'reconciliation', 'proposion': 'proposition',
        'led': 'ledict', 'lad': 'ladicte', 'susd': 'susdict', 'monsr': 'monsieur', 'extraordre': 'extraordinaire', 'coniuraon': 'conjuration',
        'desia': 'desja', 'preiudice': 'prejudice', 'adiouster': 'adjouster', 'subiect': 'subject'}
PARA = {'29': ('398', ['Sa temeraire', 'Ce que si le pape', "Je n'[ay] voulu", 'Vous Comuniquerez', 'Je vous ramenteuray']),
        '31': ('401', ['A quoy', 'En laquelle', 'Comme aussi', 'Et si beaupere', 'Comme il est certain', 'Je vous [prie] donc'])}
CLOSE = {'29': "*In clear:* Je prie Dieu, Mons.r de Maisse, qu'il vous ait en sa s.te garde. Escrit a Chartres ce xxix.e jo.r de Janvier 1593. *Countersigned* Revol.",
         '31': '*In clear:* Je ne vous feray la presente plus longue, priant Dieu vous avoir en sa s.te garde. Escrit a Chartres le der.r jo.r de Janvier 1593. '
               '*Signed* Henry, *countersigned* Revol.'}

ALSO = {'29': 'In three places the word in brackets is the copy\'s, and the leaf, with letters missing, had another that we cannot make out: '
              '"Aiant" (the leaf has one sign, like its p, before "seul[em]ent"; the edition reads "ayons"), "attendant qu\'a [Rome]" (leaf "que a r..", the rest in the binding), '
              '"[ne] [veux] toucher" (leaf "..ist toucher").',
        '31': 'The leaf has "f[on]demen[t]", "en vous es" and "pierr[e]s" for the three own words in brackets ("remuer toutes pierres", to leave no stone unturned). '
              'In two places the word in brackets is the copy\'s, and the leaf has something else that makes no sense: "bon [Commencement]" (leaf "bon comme") '
              'and "[n\']est seullement" (leaf "mest").'}


def rows(path):
    return [r.split('\t') for r in path.read_text(encoding='utf-8').splitlines() if r.strip() and not r.startswith('#')]


def nice(w):
    m = re.match(r"(.*?)([.,;]*)$", w)
    a, end = m[1], m[2]
    k = a.replace('.', '').lower()
    if k in LONG:
        return LONG[k] + end.replace('.', '')
    return re.sub(r"^([iI])(?=[aeouy']|$)", lambda x: 'J' if x[1] == 'I' else 'j', a) + end


own = {(r[0], int(r[1])): (int(r[2]), r[4]) for r in rows(HERE / 'january' / 'own_wording.tsv') + rows(HERE / 'january' / 'leaf_words.tsv')}
table = rows(HERE / 'results' / 'january_words.tsv')[1:]
for L, (leaf, paras) in PARA.items():
    W, out, notes, skip = [r for r in table if r[0] == L], [], [], -1
    for r in W:
        n, raw, verdict = int(r[1]), r[3], r[6]
        if n <= skip:
            continue
        m = re.search(r'[,;.]+$', raw)
        if (L, n) in own:
            skip, text = own[(L, n)]
            tail = re.search(r'[,;]+$', W[skip][3])
            out.append(text + (tail[0] if tail else ''))
            notes.append(f'{" ".join(x[3] for x in W[n:skip + 1]).strip(",;.")} → {text}')
        elif verdict == 'hole':
            x = nice(raw); t = re.search(r'[,;.]*$', x)[0]
            out.append(f'[{x[:len(x) - len(t)]}]{t}')
        elif raw.rstrip('.,;').lower() in OTHER and verdict == 'wording':
            o = OTHER[raw.rstrip('.,;').lower()]
            out.append(o + (m[0] if m else '')); notes.append(f'{raw.rstrip(".,;")} → {o}')
        else:
            out.append(nice(raw))
    s = re.sub(r"' ", "'", ' '.join(out))
    s = re.sub(r"'\] ", "']", s)
    s = re.sub(r'\bvous Comun', 'Vous Comun', s)
    for p in paras:
        assert s.count(p) == 1, (L, p, s.count(p))
        s = s.replace(p, '\n\n' + p)
    read, words = (sum(int(r[9].split('/')[i]) for r in W) for i in (0, 1))
    assert s.count('[') == words - read, (s.count('['), words - read)
    f = HERE / f'reading_f{leaf}.md'
    head = f.read_text(encoding='utf-8').split('## In cipher')[0]
    f.write_text(head + '## In cipher: read from the leaf\n\n' + s.replace(' \n', '\n') + '\n\n' + CLOSE[L] + '\n\n'
                 f'{words} words in cipher on the leaf, {read} read, {words - read} in brackets.\n\n'
                 '## Where the leaf has other words than the copy\n\n' + '; '.join(notes) + '.\n\n' + ALSO[L] + '\n', encoding='utf-8')
    print(leaf, words, read)
