"""Eight more clear texts (清代軍機處電報檔匯編 vols 29 and 31) beside forms of forms.txt, after the seven pairs of pairs.py.
python3 pairs2.py : writes check2.tsv, values2.tsv, second_witnesses2.tsv, excluded2.tsv, counts2.tsv, decodes2.txt and prints the check.
Format as pairs.py: (name, [clear, one string per uncut stretch of figures], {code or '#position': reason}); □ = nothing printed."""
import os, sys, collections
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H)
import pairs as P
NP = 'not printed (鈞 + address formula)'
PAIRS = [
 ('V2-171', ['經費請再撥兩月祥宋'], {
   6381: '費 is 6380 (V4-021): one figure apart, one of the two is a slip',
   564: '再 is 0363 in qing1909t331; 0564 lies among the 亻 codes: slip suspected'}),
 ('V3-226', ['魚奉所請添員是贊駐使辦和會洋律事非贊公斷員辦裁判事和館較他館多此一重大事積待已久務請允諾並先電閩督飭陳來洋至禱恂虞'], {
   1235: '奉 is 1225 (C): one figure apart',
   2379: 'print 洋; 2379 is 法 (C) and 洋 is 2397 at code 53 of this form: 法律 on the form or two figures swapped',
   7643: '館 is 7644 (C, and code 30 of this form)'}),
 ('V4-014', ['本日赴瑞有事乞電日來弗祥諫'], {}),
 ('V5-020', ['□□養電敬悉日本入農業會現未認何等查', '認一等', '認二等', '認四等', '認五等輸納數目照第十款章程誥敬'], {
   '#1': NP, '#2': NP, 1845: '誥 is 6845 (C): first figure off'}),
 ('V5-027', ['□□農業會批准一等早向義外部聲明頃奉宥電復至該部詳述該部請交大皇帝批准約憑查此約憑似應由誥轉交誥交訖須簽字乞酌奪誥感'], {
   '#1': NP, '#2': NP, '#6': 'underlined by the clerk'}),
 ('V5-030', ['□□農業會批准合同敬送義外部存案照章簽字昨因賀年義王晤誥提及感謝乞代奏誥東'], {'#1': NP, '#2': NP}),
 ('V6-009', ['西十月三號柏林無綫電會各國均派代表聞德政府曾請大部派員查留美電學畢業生吳桂靈現由柏林回國可否請照會駐京德使電達外部派晟同參贊銜福蘭克暨吳桂靈赴會以張國譽乞示晟庚'], {
   3083: '桂 is 3083 here and 3082 at code 69: one is a slip', 3082: '桂 is 3082 here and 3083 at code 37: one is a slip',
   3494: '會 is 3493 (C); group underlined by the clerk', 7845: 'group underlined by the clerk',
   83: 'group underlined by the clerk', 6421: 'group underlined by the clerk', 7263: 'group underlined by the clerk'}),
 ('V7-005', ['學堂衛生會西本月五號開議九號即散範稟'], {'#14': 'underlined by the clerk', '#15': 'underlined by the clerk'}),
]
def rows():
    for n, ts, ex in PAIRS:
        assert len(ts) == len(P.F[n]); i = 0; allc = []
        for s, t in zip(P.F[n], ts):
            cs = [s[k:k+4] for k in range(0, len(s), 4)]; assert len(cs) >= len(t) and set(''.join(cs[len(t):])) <= {'0'}, n
            allc += list(zip(cs, t))
        for e in ex:
            if isinstance(e, int): assert [c for c, _ in allc].count('%04d' % e) == 1, (n, e)
        for i, (c, ch) in enumerate(allc, 1):
            yield n, i, c, ch, ex.get('#%d' % i) or (ex.get(int(c)) if c.isdigit() else 'figure not read')
ALL = list(rows())
def key0(c): return P.KEY[c][0] if P.KEY.get(c, ('', ''))[1] == 'C' else ''
def key1(c): return P.NEW[c][0] if c in P.NEW else key0(c)
VAL = collections.defaultdict(lambda: collections.defaultdict(list))
for n, i, c, ch, bad in ALL:
    if not bad: VAL[c][ch].append(f'{n}#{i}')
NEW4, SECOND = {}, {}
for c, d in sorted(VAL.items()):
    assert len(d) == 1, (c, dict(d)); (ch, w), = d.items()
    if key1(c): assert key1(c) == ch, (c, key1(c), ch)
    (SECOND if key1(c) else NEW4)[c] = (ch, w)
def key4(c): return NEW4[c][0] if c in NEW4 else key1(c)
if __name__ == '__main__':
    W = lambda f, h, rs: open(f'{H}/{f}', 'w', encoding='utf-8').write(h + '\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rs))
    # 1. the check, on every printed position whatever its later exclusion
    T = [r for r in ALL if r[3] != '□' and r[2].isdigit()]
    print('CHECK (all printed positions with four read figures)')
    tot = collections.Counter()
    for lab, k in (('key.tsv C', key0), ('values.tsv', lambda c: P.NEW[c][0] if c in P.NEW else '')):
        for n in [p[0] for p in PAIRS] + ['ALL']:
            t = [r for r in T if n in (r[0], 'ALL') and k(r[2])]; bad = [f'{r[0]}#{r[1]} {r[2]} key {k(r[2])} print {r[3]}' for r in t if k(r[2]) != r[3]]
            print(' ', lab, n, f'{len(t)-len(bad)}/{len(t)}', bad if bad else '')
    met = collections.defaultdict(list)
    for n, i, c, ch, b in T:
        if c in P.NEW: met[c].append((f'{n}#{i}', ch, b))
    W('check2.tsv', 'code\tvalue\tplaces in pairs.py\tplaces met here\tprinted here\tresult', [(c, P.NEW[c][0], len(P.NEW[c][2]), ','.join(x[0] for x in m), ''.join(dict.fromkeys(x[1] for x in m)), 'agrees' if all(x[1] == P.NEW[c][0] for x in m) else 'DIFFERS') for c, m in sorted(met.items())])
    one = [c for c in P.NEW if len(P.NEW[c][2]) == 1]
    ok = [c for c, m in met.items() if all(x[1] == P.NEW[c][0] for x in m)]; use = [c for c in ok if any(not x[2] for x in met[c])]
    print('values.tsv', len(P.NEW), 'met', len(met), 'agree', len(ok), 'by an unexcluded place', len(use), '| single-place', len(one), 'met', sum(c in met for c in one), 'agree', sum(c in ok for c in one), 'unexcluded', sum(c in use for c in one))
    print(' single-place confirmed:', ' '.join(c + P.NEW[c][0] for c in one if c in use)); print(' others:', ' '.join(c + P.NEW[c][0] for c in use if c not in one))
    # 2. values
    R = [(c, ch, ' '.join(P.KEY.get(c, ('', ''))).strip() or 'none', len(w), ','.join(w), ','.join(sorted(x for x in list(P.KEY) + list(P.NEW) if key1(x) == ch and x != c))) for c, (ch, w) in NEW4.items()]
    W('values2.tsv', 'code\tchar\tin key.tsv\tplaces\twitnesses\tother codes of the character', R)
    print('NEW grade C', len(R), 'one place', sum(r[3] == 1 for r in R))
    print('second witness for codes already C (main or PR):', len(SECOND))
    W('second_witnesses2.tsv', 'code\tchar\tfrom\tplaces here', [(c, ch, 'values.tsv' if c in P.NEW else 'key.tsv', ','.join(w)) for c, (ch, w) in SECOND.items()])
    X = [(n, i, c, ch, key1(c) or '-', b) for n, i, c, ch, b in ALL if b and b != 'figure not read' and b != NP]
    W('excluded2.tsv', 'telegram\tposition\tcode\tprinted\tkey\treason', X); [print('  excluded', *x) for x in X]
    # 3. counts
    out, D = [], ['# plain = grade C; {} probable; ‹code› no value. Key: key.tsv + the fifteen pairs; figures of plate.tsv applied.']
    for cat in ('8567', '8568', '8569', '8570', '8571', '8573', '8574'):
        a = [c for c in P.codes(cat) if c != '3163']; b = [c for c in P.codes(cat, True) if c != '3163']
        ch = [f'{i}:{c}{NEW4[c][0]}' for i, c in enumerate(P.codes(cat, True), 1) if c in NEW4]
        out.append((cat, len(a), sum(bool(key0(c)) for c in a), sum(bool(key1(c)) for c in b), sum(bool(key4(c)) for c in b), f'{100*sum(bool(key4(c)) for c in b)/len(b):.1f}'))
        print(*out[-1], ' '.join(ch))
        D.append(f'= {cat}\n' + ''.join('洪' if c == '3163' else key4(c) or ('{%s}' % P.KEY[c][0] if c in P.KEY else f'‹{c}›') for c in P.codes(cat, True))); print(D[-1])
    W('counts2.tsv', 'telegram\tcodes\tkey.tsv\t+ values.tsv and plate\t+ eight pairs\tpercent', out); open(H + '/decodes2.txt', 'w', encoding='utf-8').write('\n'.join(D) + '\n')
