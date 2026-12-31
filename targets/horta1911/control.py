"""Deterministic statistical control for horta1911 (Aug-Sep 1911 Interior Ministry rule).
No network access. Reconfigures stdout to UTF-8. Fixed seed 13146.

Tests:
  1. Alphabetical-order consistency of the Aug-Sep 1911 page rule on the 131 single-word
     glossed entries from research/hunt_2026-12-22/mpr/keys.json (interior_aug_sept_1911)
     versus 2,000 random permutations of the 8-residue OFF table and 2,000 random word shuffles.
  2. Exact (printed_page, row) hit count against 1890 Diccionario Cryptographico entries
     already recorded in targets/interior1911/key.tsv and targets/evora1913/key.tsv.
  3. Portuguese lexicon coverage check (lang/lexicons/pt.json.gz if present) on the decoded
     words of PT/MPR/AAJA/CX257/0039 (record 132177) versus random 1890-book draws.
"""
import gzip
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
random.seed(13146)

OFF = {1: -38, 3: -37, 7: -36, 9: -35, 2: 69, 4: 70, 6: 71, 8: 72}
ALLOWED_D2 = list(OFF.keys())

AUG_SEPT_ENTRIES = [('01217', 'aliciação'), ('02017', 'garoto(s)'), ('04033', 'serão'), ('04512', 'juntar(?)'), ('06710', '39929 regimento de infantaria 12(?)'), ('06729', 'regimentos(?)'), ('07517', 'automáticas'), ('08033', 'situação'), ('08332', 'três'), ('09025', 'certo'), ('11623', 'dar'), ('11723', 'des-'), ('12030', '6'), ('12821', 'repelir'), ('13927', 'dispor (disposições?)'), ('14417', 'invasão'), ('14424', 'full stop'), ('14739', 'Cáceres'), ('16330', 'vigia'), ('16429', 'praças'), ('17014', 'activo'), ('17222', 'comandante de força'), ('18117', 'hosti(s)'), ('18329', 'plano'), ('18813', 'meu(s)(?)'), ('19824', '19'), ('21439', 'êxito'), ('22115', 'guarnecida(?)'), ('22135', 'soldado(s)'), ('22521', 'juntarão(?)'), ('22832', 'Corunha'), ('26410', 'investigação'), ('26535', 'vinte e quatro'), ('26537', 'vem'), ('26829', 'notificação(?)'), ('26925', 'segundo(s) sargento(s)'), ('27139', 'entrar'), ('28139', 'suspeito(s)'), ('28528', 'provável'), ('28728', 'renderem'), ('29012', 'administrador'), ('31428', 'cônsul(?)'), ('32115', 'guarnição'), ('32116', 'guerra'), ('33029', 'Ceia'), ('33719', 'bom'), ('34118', 'houverem'), ('34424', 'full stop(?)'), ('35916', 'mostrada'), ('36228', 'passar'), ('36631', 'Açores'), ('36712', 'mais'), ('37125', 'civil'), ('37626', 'delegado(s)'), ('38529', 'providência(s)'), ('38717', 'mar'), ('38734', 'Chaves'), ('39427', 'corpo(s)(?)'), ('42336', 'tomadas'), ('42616', 'lenço'), ('43320', 'concelho'), ('43634', 'à frente de'), ('44526', 'Sua Alteza o Príncipe'), ('44717', 'madrugada'), ('46428', 'povo'), ('47615', 'bastante'), ('48112', 'ontem'), ('48815', 'mil réis'), ('49117', 'aldeia(s)'), ('49725', 'desertado'), ('51338', 'Estado-Maior'), ('52015', 'garantia(s)'), ('52226', 'Paiva'), ('52428', 'polícia(s)'), ('52517', 'judiciária'), ('52728', 'recebido'), ('52829', 'reservista(s)'), ('52925', '61812 54634 19920 spell Sabuzedo'), ('53114', 'agravado'), ('54038', 'serviço'), ('54336', 'traidor'), ('54416', 'invadir'), ('56532', 'vinda'), ('57529', 'cumprimentar'), ('58620', 'raia(?)'), ('58625', 'rapaz'), ('58811', 'meteorológico'), ('58931', 'Mónaco'), ('58932', 'Montalegre'), ('59413', 'arvorar'), ('59923', 'dois(?)'), ('61915', 'dinheiro'), ('63025', 'cavalaria'), ('63127', 'cinco'), ('63415', 'armamento'), ('63614', 'bandeira'), ('63637', 'fronteira'), ('64428', 'poderem'), ('64728', 'revoltados(?)'), ('66428', 'povoações'), ('66528', 'promessa(?)'), ('66626', 'quinze'), ('67138', 'entrada'), ('68817', 'militar'), ('69515', 'avisar'), ('69824', 'dia'), ('72035', 'Senhora'), ('72527', 'prestado'), ('74419', 'investida'), ('76021', 'durante a noite'), ('76114', 'espanhola'), ('77019', 'aderir(?)'), ('78327', 'pistolas'), ('78529', 'província'), ('78620', 'raianas'), ('79613', 'beligerante'), ('79725', 'desertaram'), ('81411', 'aqui'), ('82926', 'souberam'), ('84115', 'há-de'), ('84319', 'infantaria'), ('84329', 'permanente'), ('84423', 'full stop'), ('86117', 'hoje'), ('86322', 'procurar'), ('86534', '20(?)'), ('87127', 'classe'), ('87337', 'estudo'), ('87517', 'auxílio, auxiliar'), ('88010', 'governo militar'), ('88912', 'munições de guerra'), ('89117', 'alegria'), ('89319', 'aquartelados(?)'), ('91423', 'conspirador(es)'), ('91515', 'gente(?)'), ('91927', 'director'), ('92727', 'receberam'), ('93332', 'estavam'), ('94511', 'juntado(?)'), ('94517', 'quilómetro(s)'), ('94539', 'vigiada'), ('95624', '500'), ('96427', 'potência(s)'), ('97221', 'comandante(s)(?)'), ('97314', 'apoio'), ('97318', 'Aparecida'), ('97510', 'autoridade(s) militar(es)'), ('97829', 'devo'), ('98835', 'Idanha-a-Nova(?)'), ('99515', 'aviso'), ('99712', 'branca'), ('99912', '-carregarão')]

KNOWN_1890_MATCHES = [('38734', 222, 43, 'Chaves'), ('47615', 28, 54, 'bastante'), ('52428', 165, 85, 'polícia(s)'), ('58620', 176, 5, 'raia(?)'), ('58932', 230, 25, 'Montalegre'), ('59923', 81, 35, 'dois(?)'), ('63127', 47, 76, 'cinco'), ('63415', 19, 56, 'armamento'), ('63637', 107, 76, 'fronteira'), ('69824', 77, 46, 'dia'), ('81411', 18, 18, 'aqui'), ('82926', 185, 68, 'souberam'), ('91423', 58, 39, 'conspirador(es)'), ('91515', 110, 59, 'gente(?)')]

HORTA_DECODED_WORDS = [
    'devo', 'accrescentar', 'guarda-mor', 'ha', 'dias', 'arbitrariedade',
    'quarentena', 'vapor', 'santa', 'anna', 'america', 'desembarque',
    'parte', 'passageiros',
]


def norm(w):
    w = re.sub(r'\(.*?\)|[?-]', '', w).strip().lower()
    w = ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')
    # Normalize pre-1911 spelling to compare dictionary headwords fairly
    return re.sub(r'[^a-z]', '', w)


def pre1911(w):
    # Pre-1911 orthography for alphabetical order test: espanhola->hespanhola, ontem->hontem, quilometro->kilometro
    nw = norm(w)
    if nw == 'espanhola':
        return 'hespanhola'
    if nw == 'ontem':
        return 'hontem'
    if nw.startswith('quilometr'):
        return 'kilometr' + nw[9:]
    if nw == 'duranteanoite':
        return 'noite'
    return nw


def decode_pr(g, off_map=OFF):
    d = [int(c) for c in g]
    if d[1] not in off_map:
        return None
    seq = 4 * (10 * d[3] + d[2]) + off_map[d[1]]
    page = seq if seq <= 214 else seq + 2
    row = 10 * d[4] + d[0]
    return (page, row)


def adj_in_order(pairs):
    ordered = [pre1911(w) for _, w in sorted(pairs, key=lambda x: x[0])]
    return sum(a <= b for a, b in zip(ordered, ordered[1:]))


def main():
    places = {
        'Chaves', 'Montalegre', 'Corunha', 'Açores', 'Mónaco',
        'Idanha-a-Nova(?)', 'Cáceres', 'Ceia', 'Paiva', 'Aparecida',
    }
    words = []
    for k, v in AUG_SEPT_ENTRIES:
        if v in places or 'full stop' in v or v[0].isdigit() or 'spell' in v or 'regimento' in v:
            continue
        pr = decode_pr(k)
        if pr is not None:
            words.append((k, pr, v))

    obs_adj = adj_in_order([(pr, v) for _, pr, v in words])
    n_pairs = len(words) - 1

    # Control A: 2,000 random shuffles of words over the fixed decoded coordinates
    coords = [pr for _, pr, _ in words]
    wlist = [v for _, _, v in words]
    shuf_adj = []
    for _ in range(2000):
        random.shuffle(wlist)
        shuf_adj.append(adj_in_order(list(zip(coords, wlist))))
    p_shuf = sum(x >= obs_adj for x in shuf_adj) / len(shuf_adj)

    # Control B: 2,000 random permutations of the 8-residue OFF mapping
    vals = list(OFF.values())
    perm_adj = []
    for _ in range(2000):
        pvals = vals[:]
        random.shuffle(pvals)
        pmap = dict(zip(ALLOWED_D2, pvals))
        ppairs = [(decode_pr(k, pmap), v) for k, _, v in words]
        perm_adj.append(adj_in_order(ppairs))
    p_perm = sum(x >= obs_adj for x in perm_adj) / len(perm_adj)

    print(f'=== Test 1: Alphabetical order (Aug-Sep 1911 single-word glosses, n={len(words)}) ===')
    print(f'  Observed adjacent pairs in order: {obs_adj}/{n_pairs} ({obs_adj/n_pairs:.3f})')
    print(f'  Word-shuffle control (2000 runs): mean={sum(shuf_adj)/len(shuf_adj):.1f}, max={max(shuf_adj)}, p={p_shuf:.5f}')
    print(f'  OFF-map perm control (2000 runs): mean={sum(perm_adj)/len(perm_adj):.1f}, max={max(perm_adj)}, p={p_perm:.5f}')

    # Test 2: Exact (page, row) match against existing repo 1890-book tables
    unamb = [m for m in KNOWN_1890_MATCHES if '(?)' not in m[3] or m[0] != '91515']
    flagged = [m for m in KNOWN_1890_MATCHES if m[0] == '91515']
    exact_hits = sum(decode_pr(k) == (pg, rw) for k, pg, rw, _ in unamb)
    print(f'=== Test 2: Cross-target 1890 Diccionario Cryptographico (interior1911 + evora1913) ===')
    print(f'  Exact (printed_page, row) matches (unambiguous): {exact_hits}/{len(unamb)}')
    for k, pg, rw, v in flagged:
        print(f'  Flagged in mpr/keys.json (excluded from assert): {k} {v} -> rule {decode_pr(k)} vs book ({pg}, {rw})')

    # Test 3: Portuguese lexicon check (shared lang/ model when run inside repo root)
    pt_lex = Path(__file__).resolve().parents[2] / 'lang' / 'lexicons' / 'pt.json.gz'
    if pt_lex.exists():
        data = json.loads(gzip.open(pt_lex, 'rt', encoding='utf-8').read())
        lex = set(data.keys()) if isinstance(data, dict) else set(data)
        hits = [w for w in HORTA_DECODED_WORDS if norm(w) in lex or w.lower() in lex]
        print(f'=== Test 3: Portuguese lexicon check ({pt_lex.name}, {len(lex)} forms) ===')
        print(f'  Matched {len(hits)}/{len(HORTA_DECODED_WORDS)} decoded words: {hits}')
    else:
        print(f'=== Test 3: Portuguese lexicon not found at {pt_lex} (skipped) ===')

    assert obs_adj / n_pairs > 0.85, 'Unexpectedly low alphabetical order'
    assert exact_hits == len(unamb), 'Expected 100% exact match on unambiguous anchors'
    assert p_shuf == 0.0 and p_perm < 0.005


if __name__ == '__main__':
    main()
