"""Build the key used for the 31 Aug 1515 letter (key/KEY_carpi1515.tsv).

Step 1. Rebuild the gloss key of 28 Nov 2026 with the frozen builder, from the contemporary interlinear glosses of
Carpi's letters 33-2-3, 29-2-57 and 29-3-9 (verification/r2_2026-11-28/KEY_SOURCE.tsv), and check that it is
byte-identical to the frozen, FreeTSA-stamped KEY_R2.tsv. Writes key/gloss_key_r2.tsv.

Step 2. Write the working key in the shape codes of transcription/SIGN_CHART.md. Every value has one basis:
  gloss        - the value of the rebuilt gloss key (step 1) for the same shape code;
  gloss&       - the sign stands under the gloss word '&' in 33-2-3 (the builder gives one letter per sign, so it gave t);
  pencil       - given by a legible word of the later pencil decipherment over fol. 106r lines 9-11 (checked below);
  letter       - inferred inside this letter, from the places listed;
  walder+gloss - identified in Anton Walder, Kryptographie unter Kaiser Maximilian I. (2015, pp. 100-102, 131-133, 169,
                 174 Anhang C) from 29-2-57 and verified directly on the full-resolution AIS scans of the contemporary
                 interlinear glosses in 29-2-57 (1 June 1513) and 29-2-50 (1513).
Where the working value differs from the gloss key, the row says so.

Step 3. Check the pencil basis: decode the groups under the pencil words with the working key and print them side
by side with the pencil words.

usage: python3 scripts/build_key.py   (run from anywhere; paths are relative to the target folder)"""
import csv, subprocess, sys, filecmp
from pathlib import Path
T = Path(__file__).resolve().parent.parent
R2 = T / 'verification' / 'r2_2026-11-28'

# step 1
out = T / 'key' / 'gloss_key_r2.tsv'
cnt = T / 'key' / 'gloss_key_r2_counts.tsv'
subprocess.run([sys.executable, str(R2 / 'scripts' / 'build_key_pair.py'), str(R2 / 'KEY_SOURCE.tsv'),
                '33-2-3,29-2-57,29-3-9', str(out), str(cnt)], check=True, capture_output=True)
same = filecmp.cmp(out, R2 / 'KEY_R2.tsv', shallow=False)
print('gloss key rebuilt from KEY_SOURCE.tsv; identical to frozen KEY_R2.tsv:', same)
if not same: sys.exit('rebuild differs from the frozen key')
G = {r['sign']: r['value'] for r in csv.DictReader(open(out, encoding='utf8'), delimiter='\t')}

# step 2: (code, value, basis, gloss-key code or '', places / note)
ROWS = [
 ('p', 'e', 'gloss', 'p', ''),
 ('-o', 'e', 'gloss', '-o', 'circle with a bar'),
 ('+o', 'e', 'pencil', '', 'cross followed by a circle: facere 9.6, pravitate 10.12'),
 ('w', 'i', 'gloss', 'w', ''),
 ('Q', 'i', 'gloss', 'Q', ''),
 ('o', 'a', 'pencil', '', 'a single plain circle: eam 10.4, quam 10.5, causam 10.7'),
 ('i', 'a', 'gloss', 'i', ''),
 ('4', 'a', 'pencil', '4', 'facere 9.6, quia 10.14; the gloss key has 4 = s (in the 1513 letters s is written 4; here s is z)'),
 ('OO', 'n', 'gloss', 'OO', 'two plain circles side by side or tied'),
 ('D', 'o', 'gloss', 'D', 'triangle'),
 ('T', 'o', 'gloss', 'T', ''),
 ('X1', 'o', 'letter', '', 'triangle with a stem: omnino 106v 4.10, Gallos 106v 11.8, secreto 106r 20.9'),
 ('a', 't', 'gloss', 'a', 'alpha'),
 ('b', 'm', 'gloss', 'b', ''),
 ('BO', 'm', 'gloss', 'b', 'b with an open top loop; one place, 106r 18.8'),
 ('n', 'b', 'gloss', 'n', ''),
 ('H', 'b', 'letter', 'H', 'one place, 106r 21.8: an n crossed by a bar, read as the gloss key n (= b) by the sense; the gloss key has H = q (22 occurrences, 13 of them q)'),
 ('g', 'h', 'gloss', 'g', ''),
 ('3', 'g', 'gloss', '3', ''),
 ('Y1', 'd', 'gloss', 'Y1', ''),
 ('K1', 'l', 'gloss', 'K', 'the gloss key code K was split into K1 and K2 in the 1515 chart'),
 ('K2', 'p', 'pencil', 'K', 'pravitate 10.11; the gloss key has K = l'),
 ('E', 'u', 'gloss', 'E', ''),
 ('d', 'u', 'pencil', '', 'quam 10.5, causam 10.7'),
 ('q', 'f', 'gloss', 'q', 'also pencil: facere 9.6, differt 10.2'),
 ('q/', 'q', 'pencil', 'q/', 'quam 10.5, quia 10.14; the gloss key has q/ = a'),
 ('z', 's', 'pencil', '', 'sententia 9.4, causam 10.7, sed 10.13; this sign is absent from the 1513 letters'),
 ('SA', 'r', 'pencil', '', 'differt 10.2, pravitate 10.11'),
 ('CX1', 'r', 'pencil', '', 'facere 9.6'),
 ('s', 'r', 'letter', '', 'a circle with a free flick, the same family as SA (4 places: 106r 14.5, 20.5; 106v 1.8, 10.8)'),
 ('Y2', 'c', 'pencil', '', 'causam 10.7, nec 10.8'),
 ('+', 'c', 'letter', '', 'a plain cross not followed by a circle: facere 106r 20.6, discrimen 106v 2.6 and 6.10, recusasset 3.2, ac 12.7'),
 ('V^o', 'x', 'pencil', '', 'ex 10.9'),
 ('7', 'et', 'gloss&', '7', 'stands under the gloss "&" in 33-2-3; the gloss key, one letter per sign, gave t'),
 ('8', 'con', 'pencil', '8', '"con" written over 106r 11.7; contra 106v 12.3; the gloss key has 8 = m'),
 ('F', 'a', 'gloss', 'F', 'phi; one place in this letter (106v 2.10), where the sense needs f'),
 ('5', 'NULL', 'walder+gloss', '', 'null (Blendzeichen): Walder 2015 pp. 100-101, 169, 174; verified on 29-2-57 fol. 1r l. 4 (esse), l. 6 (Aragon + 5 2), fol. 2r l. 13 (renuerent 5 2 m), l. 19 (gallorum 2 5), l. 22 (nunc = oo d 5 oo r), l. 24 (M.V. 5 2 m) and 29-2-50'),
 ('2', 'NULL', 'walder+gloss', '', 'null (Blendzeichen): Walder 2015 pp. 100-101, 169, 174; verified on 29-2-57 fol. 1r l. 6 (Aragon + 5 2), fol. 2r l. 13 (renuerent 5 2 m; est 2), l. 19 (gallorum 2 5), l. 22 (nunc = oo d 2 oo r), l. 24 (M.V. 5 2 m) and 29-2-50'),
 ('M1', 'NULL', 'walder+gloss', '', 'null (Blendzeichen, three-legged m): Walder 2015 pp. 100-101, 169, 174; verified on 29-2-57 fol. 2r l. 13 (renuerent 5 2 m), l. 23 (esse = +o 4 m 4 +o), l. 24 (M.V. 5 2 m) and 29-2-50'),
 ('AR', '<Papa>', 'walder+gloss', '', 'nomenclator sign (Sagittarius arrow) = Pope Leo X: Walder 2015 pp. 101, 132, 174; verified on 29-2-57 fol. 1r l. 4 (glossed papam), l. 5 (papa), l. 28 (ponti), fol. 2r l. 12 (ponti) and 33-2-3 img 07 l. 17 (Pont.)'),
 ('ZZ', '<Veneti>', 'walder+gloss', '', 'nomenclator sign (Aquarius two wavy lines) = Republic of Venice: Walder 2015 pp. 101-102, 174; verified on 29-2-57 fol. 2r l. 13 (glossed Venetos) and l. 24 (Venetos)'),
 ('M2', '<Rex_Arragoniae>', 'walder+gloss', '', 'nomenclator sign (Virgo) = King Ferdinand II of Aragon: Walder 2015 pp. 131 fn. 314, 174; verified on 29-2-57 fol. 1r l. 4 (glossed Re: Arrago:), l. 6 (M2 5 2 glossed Re: Arra:), l. 19 (Re: Arrago:), l. 25 (Re: Arra:)'),
]
seen = set()
with open(T / 'key' / 'KEY_carpi1515.tsv', 'w', encoding='utf8', newline='\n') as f:
    f.write('code\tvalue\tbasis\tgloss_key_code\tgloss_key_value\tsame_as_gloss_key\tnote\n')
    for code, val, basis, gk, note in ROWS:
        assert code not in seen; seen.add(code)
        gv = G.get(gk, '') if gk else ''
        if basis == 'gloss': assert gv == val, (code, gv, val)
        f.write(f"{code}\t{val}\t{basis}\t{gk}\t{gv}\t{'yes' if gv == val else ('no' if gv else '-')}\t{note}\n")
print('key/KEY_carpi1515.tsv:', len(ROWS), 'codes;', sum(1 for r in ROWS if r[2] in ('gloss', 'gloss&')), 'from the gloss key,',
      sum(1 for r in ROWS if r[2] == 'pencil'), 'from the pencil,', sum(1 for r in ROWS if r[2] == 'letter'), 'from this letter,',
      sum(1 for r in ROWS if r[2] == 'walder+gloss'), 'from Walder 2015 + direct 29-2-57/29-2-50 gloss verification')

# step 3
sys.path.insert(0, str(T / 'scripts'))
from decode import load_key, decode_group
K = load_key()
PENCIL = [('9', '4', 'sententia'), ('9', '6', 'facere'), ('10', '1', 'non'), ('10', '2', 'differt'),
          ('10', '3', 'ob'), ('10', '4', 'eam'), ('10', '5', 'quam'), ('10', '7', 'causam'), ('10', '8', 'nec tamen'),
          ('10', '9', 'ex'), ('10', '10', 'animi'), ('10', '11+12', 'pravitate'), ('10', '13', 'sed'), ('10', '14', 'quia')]
rows = {(r['line'], r['grp']): r['signs'] for r in csv.DictReader(open(T / 'transcription' / '106r_settled.tsv', encoding='utf8'), delimiter='\t')}
ok = 0
for ln, g, word in PENCIL:
    d = ''.join(decode_group(rows[(ln, x)], K) for x in g.split('+'))
    w = word.replace(' ', '').replace('v', 'u')
    hit = d == w
    ok += hit
    print(f'  106r {ln}.{g}\tpencil {word:10}\tkey {d:12}\t{"same" if hit else "differs"}')
print(f'pencil words given exactly by the key: {ok} of {len(PENCIL)}. Not used: 9.3 (the pencil shows only "...od"), 9.5 "mea"'
      ' (partly illegible) and 10.6 (no pencil word legible over it). The two that differ: 10.3 (triangle and two uprights; the pencil has "ob"), and'
      ' 10.10 (three circles: the key cannot tell a+n from n+a, so the order is taken from the sense).')
