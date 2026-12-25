"""Reconstruct the 24 December supplement from the 20 December supplement without modifying earlier files.
Run with python3 -IB check.py. --write rebuilds only this supplement's outputs.
"""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
D = HERE.parent
BELING = D / 'beling_2026-12-20'
sys.path[:0] = [str(D), str(D.parents[1] / 'docs')]
import replay
import _replay


def read(path):
    return Path(path).read_text(encoding='utf-8')


def emit(filename, text):
    f = HERE / filename
    if '--write' in sys.argv:
        f.write_text(text, encoding='utf-8', newline='\n')
    if f.read_text(encoding='utf-8') != text:
        raise ValueError(f'{f.name} differs from inputs')


def rows(path):
    for line in read(path).splitlines():
        if line[:1].isdigit():
            yield line.split('\t')


def alter(text, changes):
    for old, new in changes:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


def group(t):
    return re.split(r'[_{]', t, maxsplit=1)[0]


k = {g: (v, src) for g, v, src in rows(BELING / 'key.tsv')}

# 1. Period-decipherment key reconciliations
k['313'] = ('able', 'Period decipherments: 1762 140r.08 "inevit-able", 140v.01 "consider-able-s", 14 Aug 1775 f.154v.14 "a-gre-able" (replaces ble; matches valliere1767).')
k['261'] = ('gre', 'Period decipherments: 1762 140r.10 "le re-gre-t" (uncut) and 14 Aug 1775 f.154v.14 "a-gre-able" with 313=able (replaces grea; matches valliere1767).')
k['337'] = ('a', 'Period decipherment: 1774 f.100r.11 / f.103r.13 "mal a propos" word-boundary split 431_2=mal + 337=a (replaces la; matches 20 places in valliere1767).')
k['431'] = ('mal', 'Period decipherment: 1774 f.100r.11 / f.103r.13 "mal a propos" (431_2 + 337=a); 2-stroke cut 431_// in June f.139v.5 "mal-gre" (matches 4 places in valliere1767).')
k['431_//'] = ('mal', '2-letter cut matching 1774 f.100r.11 431_2 = mal; June f.139v.5 431_// 261 = "malgre".')
k['118'] = ('verit', 'Period decipherments: 14 Aug f.156v.17 118_/=veri "verifier", 14 Aug f.156r.15 118_//=ver "renverrez", 1774 f.100r.5 118_2=ver "ouverte"; uncut 118 + 313=able gives "veritable" x2 in June.')
k['118_//'] = ('ver', '2-letter cut of 118 = verit (1774 f.100r.5 "ouverte", 14 Aug f.156r.15 "renverrez", June f.139v.9 "ouverture", f.145v.14 "ouverte").')
k['556_/'] = ('sembl', '1-letter cut of 556 = semble (14 Aug f.153v.15); June f.141v.10 556_/ 313 341 = "semblables".')
k['665'] = ('ger', 'Period decipherments: 1774 f.099v.3 "venger", 14 Aug f.154r.6 "dangereuses", f.155v.13 "dangereux", 1762 140r.04 "dangereux", 140r.16 "juger" (replaces er).')
k['676'] = ('francois', 'aug1775-p1-7; also "france" in 14 Aug 1775 f.156r.15 / f.159r.10 "en france" and June f.144r.7, f.147r.16 (declared in replay.py COMBINATIONS).')
k['264'] = ('fro', 'pairs-after-freeze (1774 f.099v.5 "refroidis"); also "ci" in 1762 139r.08-09 "officier" and June f.140r.3 "officier" (declared in replay.py COMBINATIONS).')

# 2. 1756 contemporary marginal decipherment (22PO/A/3 f. 132r)
k['349'] = ('os', '1756 witness 22PO/A/3 f.132r.3 (8 Sept 1756, Machault to Le Maire) 362 349 610 169_/ aligned to marginal "d\'ossun"; confirms June f.139v.7 548 349 203 465 = "d\'Ossun".')
k['450'] = ('reponse', '1756 witness 22PO/A/3 f.132r.2 "de reponse" and 14 Aug f.155r.17 450_//=repon "repond"; June f.141v.4 "reponse", f.146v.16 "repondre".')
k['450_//'] = ('repon', '2-letter cut of 450 = reponse (14 Aug f.155r.17 "repond", June f.146v.16 "repondre").')

# 3. High-confidence AI single-sign checks (period-backed or pre-existing key_v3)
k['532'] = ('dont', '14 Aug 1775 f.157r.7 (AI single-sign check: 532, high; no human check) aligned to decipherment f.159r.26-27 "affaire dont Je connois"; also June x4, 1758 f.78r.4, valliere1767 x3.')
k['142_3'] = ('inter', '1762 f.139v.04 / f.141r.11 "interpretation" (period decipherment, PR #1889); June f.138r.8 (AI single-sign check: 142_3, high) "interprete".')
k['227_/'] = ('eu', '1-letter cut of 227 = eux (14 Aug f.154r.6 "dangereuses" vs f.155v.13 "dangereux"); June f.139v.13 (AI single-sign check: 227_/, high) "l\'Europe", n\'eut, eu, facheeuses.')
k['269_/'] = ('che', '1-letter cut of 269 = ches (14 Aug f.154v.15 "chefs"); June f.144v.10 (AI single-sign check: 269_/, high) "relache", f.142r.12 "relache", f.147v.4 "acheter", f.138v.17 "facheeuses".')
k['531_/'] = ('evenement', '1-letter plural cut of 531 = evenements (14 Aug f.155r.1, June f.140r.14, f.145r.13); June f.146v.3-4 (AI single-sign check: 108, high; both June transcribers agree 531_/) "l\'evenement".')

# 4. Reviewed period cuts and two-word/cut internal keys (internal AI review; no human review)
k['119_/'] = ('craint', '1-letter cut of 119 = crainte (1762 139v.12); June f.138r.7 "n\'avois craint".')
k['315'] = ('xi', '1762 139r.06 "re-fle-xi-ons" (period decipherment); June f.139r.10 9 315 665 = "exiger".')
k['577_/'] = ('te', '1-letter cut of 577 = tes (14 Aug f.154v.6, f.155r.16); June f.143r.7 "numerotees".')
k['664_/'] = ('vou', '1-letter cut of 664 = vous (period decipherments); June f.145r.12 "voulu".')
k['91'] = ('sa', 'inferred-sure: June f.141r.8 "hasardeux", 1758 f.75r.10 "hasard", June f.142r.5 "Safarines".')
k['166_/'] = ('force', 'inferred-sure: 1-letter cut of plural forces; June f.141v.3 "force", f.144v.10 "forcee", f.145v.12 "forcees".')
k['183'] = ('tro', 'inferred-sure: June f.146r.11 uncut 183 in "montroient" (with 170=mon) and f.138v.14 1-letter cut 183_/=tr in "detrvire" (detruire, u/v fold).')
k['183_/'] = ('tr', 'inferred-sure: 1-letter cut of 183 = tro; June f.138v.14 222 183_/ 248 294 = "detrvire" (detruire).')
k['304'] = ('voi', 'inferred-sure: June f.138r.7 "n\'avois" and f.140r.10 "devoit".')
k['324'] = ('expedi', 'inferred-sure: June f.140v.9 "expedition" and 2-letter cut 324_//=expe at f.144v.5 "experimente".')
k['324_//'] = ('expe', 'inferred-sure: 2-letter cut of 324 = expedi; June f.144v.5 "experimente".')
k['434'] = ('tot', 'inferred-sure: June f.138v.16 "tot ou tard", f.141r.14 and f.146r.16 "plus tot".')
k['579'] = ('effets', 'inferred-sure: June f.147v.5 uncut "effets" vs f.139r.14 1-letter cut 579_/ = "effet".')
k['579_/'] = ('effet', 'inferred-sure: 1-letter cut of 579 = effets (June f.139r.14 "en effet").')
k['593'] = ('dispose', 'inferred-sure: June f.147r.12 uncut "l\'indisposer" vs f.145v.4 1-letter cut 593_/ = "dispos" in "disposition".')
k['593_/'] = ('dispos', 'inferred-sure: 1-letter cut of 593 = dispose (June f.145v.4 "disposition").')
k['613'] = ('notre', 'inferred-sure: June f.145v.13 "a notre egard" and f.138r.4 x2.')
k['631'] = ('c', 'inferred-sure: June f.141v.6 "Maroc:", f.141r.15 "Maroc", and f.141v.2 "Cette".')
k['636'] = ('lieux', 'inferred-sure: June f.144v.8 and f.145r.2 uncut plural "lieux" vs f.140r.9 and f.143v.9 1-letter cut 636_/ = singular "lieu".')
k['636_/'] = ('lieu', 'inferred-sure: 1-letter cut of 636 = lieux (June f.140r.9 "le lieu", f.143v.9 "au lieu").')
# 5. Additional reviewed readings (checked on archive scans; each sign backed by period decipherment or 2+ independent words)
k['305'] = ('e', '1762 period decipherment 139r.15-16 "re-present-e-e" (with uncut 447 = present, cf. 140r.14 "presens" and 1774 f.100r.1 447_3 = pres in "empresse"); 21 places in valliere1767; June f.138v.7-8 "employ-e-e".')
k['54'] = ('laisse', 'inferred-sure: 1758 f.76r.7 "vous laisser faire", valliere1767 f.121v "ne me laissera rien a desirer" and f.125v "jamais laisse entrevoir", June f.138v.10 "Je laisse" and f.146r.2 "leur laisser concevoir".')
k['188'] = ('paix', 'inferred-sure: 1758 f.75v.3 "conserver la paix" (uncut), 1758 f.76r.2 188_/=pai in "en paier la valeur" (1-letter cut), June f.141v.8 "propos de paix".')
k['372'] = ('pouvoir', 'Period decipherments: 1762 139r.14 372_/=pouvoi "pouvoit", 1774 f.100r.2 372_3=pouv "pouves"; 1758 f.77v.10 uncut "pouvoir"; June f.143v.10 372_//=pouvo "pouvons"; valliere1767 372/=pouvoi x3, 372/3=pouv.')
k['372_//'] = ('pouvo', '2-letter cut of 372 = pouvoir (period-witnessed 1762 372_/=pouvoi, 1774 372_3=pouv); June f.143v.10 372_// 591 = "pouvons".')
k['591'] = ('ns', 'inferred-sure: 1758 f.77r.5 "pre-ce-de-ns", June f.142v.5 "tra-ns-port", June f.143v.10 372_// 591 = "pouvo-ns" (replaces ons).')
k['317'] = ('vo', 'inferred-probable: June f.146r.13 and f.146v.5 "de-vo-ns" (with 591=ns); valliere1767 f.127r.03 "des-a-vo-u-er" (1 probable parallel; stays hole).')
k['138'] = ('premier', 'inferred-sure: 1774 f.099v.4 138_4=pre in period-deciphered "l\'appre[h]enee" (f.103r.3); valliere1767 x4 ("premier", "premiere", "premiers"); June f.145v.9 "au premiers ... et au seconds".')
k['152_/'] = ('desir', 'inferred-sure: 1-letter cut of 152 = desire (June f.138r.9 uncut "desire", valliere1767 f.121v "desirer", f.119v 2-letter cut 152//=desi in "desister"); June f.147v.1 152_/ 39 = "desiroit".')
k['228'] = ('ayant', 'inferred-sure: 1758 f.78v.1 3-letter cut 228_///=ay ("je vous en ay marque"), valliere1767 f.119v "n\'ay", f.134v "ayent" (228/3), f.127r uncut "n\'ayant"; June f.147r.16 uncut "n\'ayant".')

kt = '# group\tvalue\tsource\n' + ''.join(
    f'{g}\t{k[g][0]}\t{k[g][1]}\n'
    for g in sorted(k, key=lambda x: (int(group(x)), x))
)
emit('key.tsv', kt)

# High-confidence AI single-sign transcription updates on top of beling_2026-12-20/cipher.txt
fixes = {
    ('f139v.13', 5): ('227_//', '227_/'),
    ('f143v.17', 5): ('284_//', '284_///'),
    ('f144v.10', 6): ('269', '269_/'),
    ('f146r.5', 10): ('4x8', '448'),
}

# Whole sequences confirmed in period decipherments where the two values differ in length
# (264 = fro in 1774 refroidis vs ci in 1762 officier; 676 = francois vs france in 14 Aug en france).
COMBINATIONS = {
    ('482', '551', '264', '122'): (2, 'ci'),
    ('448', '676'): (1, 'france'),
    ('589', '676'): (1, 'france'),
}

orig_lines = read(BELING / 'cipher.txt').splitlines()
ct, raw_stream, dots, missed = [], [], [], Counter()
distinct_groups = set()
for line in orig_lines:
    if line.startswith('# December 20 copy.'):
        continue
    if not re.match(r'^f\d+[rv]\.\d+\s', line):
        ct.append(line)
        continue
    left, sep, right = line.partition('  #')
    lab, *tokens = left.split()
    dec = []
    for j, t in enumerate(tokens, 1):
        if '{struck}' in t:
            continue
        if (lab, j) in fixes:
            before, after = fixes[(lab, j)]
            assert t == before, (lab, j, t, before)
            t = tokens[j - 1] = after
        g = group(t)
        distinct_groups.add(g)
        if t in replay.SHORTENED:
            v = '[' + replay.SHORTENED[t] + ']'
            dec.append(replay.SHORTENED[t])
        elif t in k:
            val = k[t][0]
            v = '-' if val == '0' else val
            dec.append('·' if val == '0' else val)
        elif g in k:
            val = k[g][0]
            v = '-' if val == '0' else val
            dec.append('·' if val == '0' else val)
        else:
            v = '?'
            dec.append('[' + g + ']')
            missed[g] += 1
        raw_stream.append([g, v])
        for seq, (idx, alt) in COMBINATIONS.items():
            if len(raw_stream) >= len(seq) and tuple(x[0] for x in raw_stream[-len(seq):]) == seq:
                raw_stream[idx - len(seq)][1] = alt
    dots.append(lab + ' ' + '.'.join(dec))
    ct.append(' '.join([lab] + tokens) + sep + right)
values = [f'{g}\t{v}' for g, v in raw_stream]

emit('cipher.txt', '# 24 December copy built on beling_2026-12-20/cipher.txt. Applies four high-confidence AI single-sign image checks.\n' + '\n'.join(ct) + '\n')
emit('decode.txt', '# Decoded line-by-line values applying key.tsv and replay.py shortenings.\n' + '\n'.join(dots) + '\n')
emit('values.tsv', '# model: fr-1750-nospace\n# key.tsv and cipher.txt with attested cuts and replay.py shortenings\n' + '\n'.join(values) + '\n')
assert len(values) == 3078
print('Groups lacking values:', len(missed), 'distinct,', sum(missed.values()), 'occurrences; total distinct:', len(distinct_groups))

fr = alter(read(BELING / 'reading_fr_diplomatic.md'), [
    ('with the 20 December key', 'with the 24 December key'),
    # 3 broken half-word fragments joined
    ('laquelle est [677] blie la sûreté', 'laquelle est [677]blie la sûreté'),
    ('puisque les deu [2] cour son', 'puisque les deu[2] cour son'),
    ('en se réser [8] d\'observer', 'en se réser[8] d\'observer'),
    # Paragraph 1
    ("si je n'a[304]s crainte (?) qu'il n'euxt pas interesprete (?)",
     "si je n'avois craint qu'il n'eût pas interprété"),
    ('de détrvire (p) une opinion', 'de détruire une opinion'),
    ('pourroit [434] ou tard avoi des suites fâcheseuxses;',
     'pourroit tôt ou tard avoi des suites fâcheeuses;'),
    # Paragraph 2
    ('mais ce prisnce vous [663] encore\ne[315]er de nous',
     'mais ce prisnce vou[663] encore\nexiger de nous'),
    # Paragraph 3
    ("et magréa (?) touts les [449]ation que M. le\nmarquis d'[349]sun a eux ordres",
     "et malgré touts les [449]ation que M. le\nmarquis d'Ossun a eu ordres"),
    ("de\nl'Euxrope (?) que cet", "de\nl'Europe que cet"),
    ('et les\noffi[ci]er de la flotei', 'et les\nofficier de la flotei'),
    # Paragraph 4
    ('si nous avisons cu (?) le [636] ou', 'si nous avisons cu (?) le lieu ou'),
    ('pour ses [324]tion en Barbar,', 'pour ses expédition en Barbar,'),
    # Paragraph 5
    ('projets hasardeux (p) en lui-même, afin que (?)',
     'projets hasardeux en lui-même, dont'),
    ('croire plus [434] que Roy', 'croire plus tôt que Roy'),
    ('plus de [166] lorsqu\'on fait attention à la [let]ter de M. le marqueis de Grimaldi au ministre du roy de Maroc: (p)',
     'plus de force lorsqu\'on fait attention à la réponse de M. le marqueis de Grimaldi au ministre du roy de Maroc:'),
    ('de semblebles perfidies. [452] Com l\'armment d\'Espagnol est très considérble,',
     'de semblables perfidies. [452] Com l\'armment d\'Espagnol est très considérable,'),
    ('cette Régence. Est (?) une motif plausible',
     'cette Régence est une motif plausible'),
    ('des [267]s sa (p) farines (?) dans le territoire',
     'des [267]s Safarines dans le territoire'),
    ('pour la relâches de ses', 'pour la relâche de ses'),
    # Paragraph 6
    ('et chesbec[5]s.', 'et chebec[5]s.'),
    ('travaillés (?) et numéroteses, (?) des pioches',
     'travaillés et numérotées, des pioches'),
    # Paragraph 7
    ('Quel que soit le vérble objet', 'Quel que soit le véritable objet'),
    ('prendr pour [120]er les François', 'prendr pour [120]ger les François'),
    ("et qu'au [636] de parer", "et qu'au lieu de parer"),
    ('des bâtiment afin que vous puissies vous [en] servir,',
     'des bâtiment dont vous puissies vous servir,'),
    ('en Francois (?) si la [284]', 'en France si la [284]'),
    # Paragraph 8
    ('le plus [324]rimenté, qui vous sera', 'le plus expérimenté, qui vous sera'),
    ("dans\nles [636] où la flote espagnole fera ses opération, sur le prétexte d'une relâches [166]e,",
     "dans\nles lieux où la flote espagnole fera ses opération, sur le prétexte d'une relâche [166]e,"),
    ('se[422] les circonstances et les [636];', 'se[422] les circonstances et les lieux;'),
    ("que j'ay vouslu (?) vous procurer", "que j'ay voulu vous procurer"),
    # Paragraph 9
    ('entièrement à votre [593]ition, et que vous devez',
     'entièrement à votre disposition, et que vous devez'),
    ('en expliquant au [138]s leur vérble\ndestination, et au seconds la [284] où nous sommes de prendr des [441] [166]es par leur silence à [613] égard.',
     'en expliquant au [138]s leur véritable\ndestination, et au seconds la [284] où nous sommes de prendr des [441] [166]es par leur silence à notre égard.'),
    ("L'instrution ouverte, afin que chaque capne",
     "L'instrution ouverte, dont chaque capne"),
    # Paragraph 10
    ('également vous [4x8] servir', 'également vous en servir'),
    ('si les Espagnol se montrient (p) dans', 'si les Espagnol se montroient dans'),
    ("à croire que l'événements,", "à croire que l'événement,"),
    ('préjudicible au François.', 'préjudiciable au François.'),
    # Paragraph 11
    ('vous vous bornerez de terdre (?) que Roy',
     'vous vous bornerez de répondre que Roy'),
    ("d'affaire, afin que vous devez tenir les intérês des François entièrement",
     "d'affaire, dont vous devez tenir les intérês des (?) François entièrement"),
    ("ne pût l'in[593]r, et alors", "ne pût l'indisposer, et alors"),
    ("que la Francois (?) n'[228] eux aucune connoisance",
     "que la France n'[228] eu aucune connoisance"),
    # Paragraph 12
    ('fesoitent achester à Marseille, par [92] de\nnégociant, des [579] ou vivres',
     'fesoitent acheter à Marseille, par [92] de\nnégociant, des effets ou vivres'),
    ("et l'étendue de [613] [377] et de [613]", "et l'étendue de notre [377] et de notre"),
    ('qui ne doit être employ[é]e (?) [305] qua avec', 'qui ne doit être employée qua avec'),
    ('Je [54] à votre prudence', 'Je laisse à votre prudence'),
    ("Si en [579] l'Espagnol", "Si en effet l'Espagnol"),
    ('convenves (?) expressément', 'convenues expressément'),
    ('On deuroit (?)\ncroire plus tôt', 'On devroit\ncroire plus tôt'),
    ("roy de Maroc (p) d'avoi", "roy de Maroc d'avoi"),
    ('Cette (p) pré[657]ption', 'Cette pré[657]ption'),
    ("à aucune propos de [188] qu'il", "à aucune propos de paix qu'il"),
    ('bâtiment de traonsport (p) et en', 'bâtiment de transport et en'),
    ('nous pouvons (p) appréenee,', 'nous pouvons appréenee,'),
    ('si la [284] le [315]ge; car je dois', "si la [284] l'exige; car je dois"),
    ("d'une relâche [166]e, ou sur", "d'une relâche forcée, ou sur"),
    ('expliquant au [138]s leur véritable', 'expliquant au premiers leur véritable'),
    ('prendr des [441] [166]es par leur silence', 'prendr des [441] forcées par leur silence'),
    ('pour ne leur [54]r concevoir', 'pour ne leur laisser concevoir'),
    ('il [568]taqueront plus [434] les pa', 'il [568]taqueront plus tôt les pa'),
    ('nous ne [668]ons (p) entrer', 'nous ne [668]ns entrer'),
    ("que la France n'[228] eu aucune", "que la France n'ayant eu aucune"),
    ("qu'ellei ignoroit entièrement, [152]oit surtout", "qu'ellei ignoroit entièrement, désiroit surtout"),
])
emit('reading_fr_diplomatic.md', fr)

en = alter(read(BELING / 'reading_en_diplomatic.md'), [
    ('The December 20 supplement updates\nthe December 10 translation and December 12 diplomatic edition.',
     'The December 24 supplement updates\nthe December 20 supplement and December 12 diplomatic edition.'),
    ('is [677] [bli]e the safety', 'is [677]blie the safety'),
    ('even if I had not [304] fear{ed} that he would not have been interested in this step,',
     'even if I had not feared that he would not have interpreted this step,'),
    ('of destroying (p) an opinion [626]sse in itself, which could\n[434] or later',
     'of destroying an opinion [626]sse in itself, which could\nsooner or later'),
    ('183 is tentative. 626\nand 434 remain unread.', '626 remains unread.'),
    ('but that this prince [663] you further to e[315]er from us',
     'but that this prince vou[663] further to require from us'),
    ("and despite (?) all the [449]ations that the marquis\nd'[349]sun was ordered",
     "and despite all the [449]ations that the marquis\nd'Ossun was ordered"),
    ('and the officer[s] of the fleet', 'and the officers of the fleet'),
    ("Note: d'[349]sun is the marquis d'Ossun, French ambassador at Madrid; ",
     "Note: "),
    ('if we had had the [636] where the storm', 'if we had had the place where the storm'),
    ('for its\n[324]tions in Barbary,', 'for its\nexpeditions in Barbary,'),
    ('since the two [2] courts are', 'since the two[2] courts are'),
    ('hazardous (p) in itself, so that (?) the Spaniard',
     'hazardous in itself, from which the Spaniard'),
    ('One should (?) rather believe [434] that', 'One should (?) rather believe sooner that'),
    ('gains more [166] when one considers the [letter] of the marquis de Grimaldi to the minister of the\nKing of Morocco (p):',
     'gains more force when one considers the reply of the marquis de Grimaldi to the minister of the\nKing of Morocco:'),
    ('with this Regency.\n6. [It] is (?) a plausible motive',
     'with this Regency is a plausible motive'),
    ('of the [267]s [91] farines (?) in the territory',
     'of the Safarines [267]s in the territory'),
    ('travail(le)s (?) and numbered (?),', 'worked and numbered,'),
    ('to [120]er the French', 'to [120]ger the French'),
    ('vessels so that you can use them,', 'vessels which you can use,'),
    ('back to France (?) if the [284]', 'back to France if the [284]'),
    ('make for the [636] where the Spanish fleet', 'make for the places where the Spanish fleet'),
    ('circumstances and the [636];', 'circumstances and the places;'),
    ('that I wished (?) to procure', 'that I wished to procure'),
    ('silence on [613] account.', 'silence on our account.'),
    ('if the Spaniards showed\n(p) themselves', 'if the Spaniards showed\nthemselves'),
    ('confine yourself to terdre (?) that the King',
     'confine yourself to answering that the King'),
    ('affairs, so that you must keep the interests of the French',
     'affairs, from which you must keep the interests of (?) the French'),
    ('that France (?) [228] eux no knowledge',
     'that France [228] had no knowledge'),
    ('[579] or\nvictuals', 'goods or\nvictuals'),
    ('the extent of [613] [377] and of\n[613] [623]', 'the extent of our [377] and of\nour [623]'),
    ('which should be used (?) [305] only with', 'which should be used only with'),
    ('I [54] to your prudence', 'I leave to your prudence'),
    ('If in [579] the Spaniard', 'If in fact the Spaniard'),
    ('the two[2] courts are convenves (?) expressly', 'the two[2] courts have agreed expressly'),
    ('One should (?) rather believe sooner that the King of Spain intends to [punish] the King of Morocco (p)', 'One should rather believe sooner that the King of Spain intends to [punish] the King of Morocco'),
    ('4. This (p) presumption gains more force', '4. This presumption gains more force'),
    ('no proposal of [188] unless he has', 'no proposal of peace unless he has'),
    ('four hundred transport (p) ships', 'four hundred transport ships'),
    ('against what we can (p) fear,', 'against what we can fear,'),
    ('if the [284] [315]ge it; for I must', 'if the [284] requires it; for I must'),
    ('on the pretext of a [166]e call,', 'on the pretext of a forced call,'),
    ('by explaining to the [138]s their true', 'by explaining to the former their true'),
    ('taking [441] [166]es through their silence', 'taking forced [441] through their silence'),
    ('[73] [434] rather than [177]', '[73] rather than [177]'),
    ('that France [228] had no knowledge of the views of the Spaniards, which she was wholly ignorant of, [152]oit above all', 'that France, having had no knowledge of the views of the Spaniards, which she was wholly ignorant of, desired above all'),
])
emit('reading_en_diplomatic.md', en)

probable = ','.join(g for g, (_, source) in k.items() if source.startswith('inferred-probable'))
run = subprocess.run(
    [sys.executable, '-IB', str(D / 'scripts/count_words.py'),
     str(HERE / 'reading_fr_diplomatic.md'), str(HERE / 'values.tsv'), '--holes', probable],
    check=True, text=True, capture_output=True,
)
print(run.stdout.strip())

# Replay check with parent engine
replay.SOURCES.update(
    key=str(HERE / 'key.tsv'),
    transcription=str(HERE / 'cipher.txt'),
    reading=str(HERE / 'reading_fr_diplomatic.md'),
)
target = replay.reading(replay.SOURCES['reading'])
poly = getattr(replay, 'POLYPHONY', {})
tot = Counter()
for lab, units in replay.mechanical():
    diffs, counts, _, _ = _replay.compare(lab, units, target[lab], poly, False)
    tot.update(counts)
    for row in diffs:
        if row[-1] in ('silent', 'dropped') or (row[-1] == 'added' and not row[-2].startswith('[')):
            raise ValueError(row)
print('Supplement replay:', dict(tot))
