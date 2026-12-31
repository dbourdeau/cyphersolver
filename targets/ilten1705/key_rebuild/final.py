"""Final keys: hand-read cuts (SEG) checked token by token against the transcriptions; statuses computed.
g=v value placed; g=? value not placed (counts as a counter-example); g=v! key value where the gloss, as transcribed,
has another word (not counted as an attestation)."""
import re, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import align
S = align.HERE + '/src/'
SEG_B = """403=il|405=in 709=si 543=nu 272=er|580=par|499=monsr|224=de|165=be 449=r 85=lip 71=s|602=pour|189=ca 208=ch 272=er
204=comme 75=r 195=ce|147=au|665=roy|224=de|948=sae|403=il|1010=samte|632=qu 403=il|48=a|419=---|609=princesse
307=fi 96=l 438=le|224=de|948=sae|58=d|261=elle|438=le 598=point 242=du|476=mariage|147=au|988=grandchambellan|96=l 407=interest
632=qu 403=il|224=de|296=fa 824=vo 657=ri 693=se 75=r|438=le 476=mariage 242=du 979=princeroyal|609=princesse
195=ce 490=minist 639=re|224=de 578=pa 659=ro 438=le|602=pour|150=autre|240=dr 97=oi|417=t 403=il
438=le 327=ga 70?=g 513=ne 75=r|831=votre|293=expedient|263=en 824=vo 5?=ye|78=i 201=cy|602=pour 977=roydeprusse
993=madamedebulow|464=mademoiselle|224=de|585=pe 96=l 826=ni 67=t 49=z|443=les|469=main 71=s|96=l 124=affaire
623=que 195=ce 71=s 218=da 478=me 71=s|124=affaire|224=de|203=co 91=n 693=se|632=qu 263=en 195=ce|632=qu 261=elle|513=ne
623=que|580=par|438=le|189=ca 50?=nal|224=du|988=grandchambellan|203=co 9?=n 764=te
280=sae|693=se 71=s|460=ma|405=in 73=s 611=pro 605=pre|105=s 455=lu 51=y|278=este|173=bien|643=ren 242=du 276=es
587=per 716=so 91=n 517=ne|48=a 53=y 67=t|805=ve 63=u 276=es|224=de|497=moy|208=ch 75=r 331=ge|224=de
224=de 460=ma 91=n 224=de 103=r|229=des 753=sus|624=que|565=on|832=vous|639=re 580=par 438=le 635=ra|242=du|476=mariage
832=vous|303=fe 639=re 117=z|224=de|264=en 771=ten 241=dre|624=que|832=vous|278=este 73=s|583=pas|405=in 731=stru 661=i 417=t
83=vous|615=pu 100=i 105=s|709=--- 276=---|429=la|203=co 109=u 795=tu 478=me|224=d 557=?|151=aus 878=? 170=bi 64=? 771=?
438=le|105=s 609=princesse 71=s|224=de|197=cette|467=maison|280=sae|625=que|832=vous|91=n|405=in 709=si 543=nu 62=e 47=s
224=de|179=bon 513=ne|351=g 116=ra 195=ce|565=on|73=s 265=en|78?=---|785=r 572=ou|805=ve 583=pas|208=ch 97=o 112?=qu|626=---
565=on|728=--- 36?=---|100=i 764=te|314=fort|78=i 54=c 53=y|377=heu 283=reu 55=x|748=succes|224=de|197=cette|124?=affaire
832=vous|147=au 639=re 49=z|823=un|791=tres|356=grand 478=me|657=ri 764=te
227=der 977=koniginpreussen 856=wer! 224=de 823=un! 71=s! 704=selbst 588=per 450=sonlich 816=umb
233=die 609=princessin 823=un 693=se 639=re 779=to 208=ch 773=ter 321=fur 226=den
214=cr 565=on 608=printze 91=n 405=in 605=pre 837=us 694=se 91=n 135=an 729=sp
639=re 208=ch 263=en 861=woll 264=en 405=in 472=mass 265=en 227=der 988=obercammerherr
284=euch 878=zu 272=er 98=k 263=en 577=nen 331=ge 332=geben 227=der 665=konig 806=ver
434=lan 331=ge 764=te 823=un! 71=s! 823=? 694=se 372=he 91=n|118=ab 852=wen
226=den 82=k 565=on 513=ne 67=t 223=dass 718=sol 208=ch 62=e 588=per 450=sonlich
64=e 135=an 856=wer 50=bung 821=unter 820=bli 176=eb 62=e 716=so 859=wir 58=d
819=und 856=wer! 224=de 6?=t|402=ihr 285=auch 169=bes 774=tes 229=des 362=se 96=l 165=be 806=ver 74?=such
263=en 399=je 237=do 208=ch 175=bloss 570=al 132=ss 321=fur 284=euch
819=und 279=et 841=wa 243=durch 405=in 709=si 543=nu 48=a 777=tion 276=es
166=bey 225=dem 557=ober 190=cammer 375=herr 91=n 405=in 472=mass 263=en 402=ihr
335=gegen 722=sonst 526=ni 62=e 470=man 226=den 856=wer! 227=der 148=auch 693=se!
51=y 284=euch! 279=et 845=was 218=da 827=von 485=mer 98=k 264=en 878=zu|436=la 93=ssen"""
SEG_A = """445=se 71=s|124=affaire 73=s|331=me 107=tt 484=r|62=e 308=la 207=dis 184=co 75=r 202=de|229=entre|184=co 96=l 158=be
237=et 15=ba|75=r 256=fu 505=s|238=et|262=ga 70=?|347=? 77=? 96=l 135=a 100=mi 476=ti|62=e 204=de 88=l 499=un 202=de
203=s 63=deu 55=x|500=vou 505=s|409=pui 451=ssi 234=ez|247=faire 176=ce|308=la|387=par|310=le|339=moyen|204=de|309=la
251=fe 90=m 331=me|214=du|407=premier|148=avec|308=la 416=que 96=l 311=le|417=que|500=vou 505=s|237=et 289=es|162=bien
86=l 124=affaire|149=aussy|128=ai 445=se 62=e"""
SHOW = dict(B={'48': 'à', '948': 'S.A.E.', '280': 'S.A.E.', '1010': 'Sa Mté', '499': 'Monsr.', '988': 'Grand Chambellan',
    '665': 'Roy', '977': 'Roy de Prusse', '609': 'Princesse', '979': 'Prince Royal', '993': 'Madame de Bulow',
    '464': 'Mademoiselle', '293': 'expédient', '278': 'esté', '748': 'succès', '321': 'für', '223': 'daß', '472': 'maß',
    '175': 'bloß', '132': 'ß', '450': 'sönlich', '632': "qu'", '58': 'd', '96': "l", '608': 'Printze'}, A={'86': "l'", '88': "l'"})
# accepted other forms of the same value
VAR = dict(B={'665': 'konig', '977': 'koniginpreussen', '609': 'princessin', '988': 'obercammerherr', '224': 'd du'}, A={})
NOTE = dict(B={
    '91': "n in all 8 places: co-n-se(quence), per-so-n-ne, de-ma-n-de-r, n'(insinuiés), Printze-n, Preusse-n, sehe-n, Cammerherr-n; the earlier note took it for a null",
    '665': 'König in the German letter', '977': 'König in Preußen in the German letter', '609': 'Princessin in the German letter; the gloss has Madame la Princesse once',
    '988': 'Ober-Cammerherr in the German letter', '948': 'S.A.El. once in the gloss',
    '224': "de also inside words (de-ma-n-de-r); d' before a vowel; the gloss has du once",
    '242': 'the gloss has "de" once (le point du mariage)',
    '71': 'final s; in letter D twice in 823.71, un-s, where the gloss as transcribed has sich / euch',
    '823': 'un, un-se-re; 823.71 twice = uns against the gloss (sich, euch); one place in letter D not placed (823.694.372.91, zu sehen)',
    '856': "an-wer-bung; wer (der auch sey) where the gloss as transcribed has oder; wer-de, wer-de-t where it has würde, würdet",
    '51': 'lu-y; se-y (gloss as transcribed: bey)', '693': 'also se-y in letter D (gloss as transcribed: bey)',
    '67': 'a-y-t (gloss: aye), Pe-l-ni-t-z, k-on-ne-t', '100': 'pu-i-s-(si-es), (sou-ha)-i-te: the glosses puissiez and souhaite run over the neighbouring unglossed groups',
    '276': 'ren-du-es, ve-u-es, insinuation-es', '97': 'o or oi: ch-o-(que), dr-oi-t',
    '557': 'Ober in letter D; the same number stands under d\'offrir in letter C', '878': 'zu twice in letter D; the same number stands in aussi bientost in letter C',
    '64': 'e in persönlich-e; part of aussi bientost not fixed', '771': 'en-ten-dre; part of aussi bientost not fixed',
    '460': 'ma-in-s, de-ma-n-de-r', '105': 'pre-s, pu-i-s, le-s', '588': 'the pair 588.450 = persönlich twice; the cut is ours', '450': 'the pair 588.450 = persönlich twice; the cut is ours'},
  A={'62': 'closes mettr-e, amiti-é, aisé-e; the earlier note took it for a null',
    '237': 'e(s)t: et, et-es (estes)', '184': 'dis-co-r-de, Co-l-be',
    '70': 'part of gagner; cut not fixed', '347': 'end of gagner or start of l\'amitié; cut not fixed', '77': 'end of gagner or start of l\'amitié; cut not fixed',
    '308': 'la-que-l-le, la (discorde), ce-la', '505': 'vou-s, Bar-fu-s'})
FORCE = dict(B={'97': 'doubtful', '588': 'doubtful', '450': 'doubtful'}, A={})

def source(files):
    out = []
    for f, st in files:
        body = '\n'.join(l for l in open(S + f, encoding='utf-8') if not l.startswith('#'))
        out += [(g.split('.'), gl.strip()) for g, gl in re.findall(r'\[([0-9.?]+) = ([^\]]*)\]', body)]
    return out

def build(code, seg, files):
    toks = [(t.split('=')[0], t.split('=')[1], k == 0 and n == 1) for run in re.split(r'[|\n]', seg)
            for n in [len(run.split())] for k, t in enumerate(run.split())]
    src = source(files); flat = [g for gs, _ in src for g in gs]
    assert [t[0] for t in toks] == flat, next((i, a, b) for i, (a, b) in enumerate(zip([t[0] for t in toks], flat)) if a != b)
    direct = [len(gs) == 1 and gl != '---' for gs, gl in src for _ in gs]
    occ = collections.defaultdict(list)
    for (g, v, _), d in zip(toks, direct):
        if '?' not in g: occ[g].append((v, d))
    rows, stat = [], collections.Counter()
    for g in sorted(occ, key=int):
        o = [x for x in occ[g] if x[0] != '---']
        if not o: rows.append((g, '', 'no value', 0, len(occ[g]), 'no gloss')); stat['no value'] += 1; continue
        good = [v for v, _ in o if v != '?' and not v.endswith('!')]
        if not good: rows.append((g, '', 'doubtful', 0, len(occ[g]), NOTE[code].get(g, ''))); stat['doubtful'] += 1; continue
        val = collections.Counter(good).most_common(1)[0][0]
        same = [v for v in good if v == val or v in VAR[code].get(g, '').split()]
        contra = len(good) - len(same) + sum(v == '?' for v, _ in o)
        st = 'doubtful' if contra else 'confirmed' if len(same) >= 2 else 'single attestation, ' + ('direct' if any(d for _, d in o) else 'split')
        st = FORCE[code].get(g) or st
        rows.append((g, SHOW[code].get(g, val), st, len(same), len(occ[g]), NOTE[code].get(g, ''))); stat[st] += 1
    glossed = [(g, v) for g, v, _ in toks if v != '---']
    st = {r[0]: r[2] for r in rows}
    fit = sum(v != '?' and not v.endswith('!') for _, v in glossed)
    print(f'code {code}: tokens {len(toks)}, without gloss {len(toks) - len(glossed)}, glossed {len(glossed)}, placed in the gloss {fit}, '
          f'against the gloss as transcribed {sum(v.endswith("!") for _, v in glossed)}, not placed {sum(v == "?" for _, v in glossed)}')
    print('  groups', len(rows), dict(stat), '; hidden-digit tokens', sum('?' in g for g, _, _ in toks))
    print('  tokens under a confirmed value', sum(st.get(g) == 'confirmed' for g, _, _ in toks))
    # letters of the cuts against the letters of the gloss, block by block
    i, ok = 0, 0
    for gs, gl in src: pass
    a = [''.join(v.strip('!') for _, v, _ in [t]) for t in toks]
    j = 0
    for gs, gl in src:
        mine = ''.join(a[j:j + len(gs)]); j += len(gs)
        g = align.norm(re.sub(r'\([^)]*\)', '', gl))
        if mine == g: ok += 1
        else: print('    differs from its own gloss:', '.'.join(gs), mine, '|', g)
    print('  runs equal to their gloss letter by letter', ok, '/', len(src))
    return rows

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else None
    for code, seg, files, d, head in (
        ('B', SEG_B, [('letters_BC_1705_1706.txt', 0), ('letter_D_1706.txt', 0)], 'ilten1705', 'Code B, letters to Ilten of 1705-06'),
        ('A', SEG_A, [('letter_A_1697.txt', 0)], 'ilten1697', 'Code A, Hattorf to Ilten, 7 Nov 1697')):
        rows = build(code, seg, files)
        if out:
            with open(f'{out}/{d}/key.tsv', 'x', encoding='utf-8') as f:
                f.write(f'# {head}: key reconstructed from the interlinear gloss, our proposal (Brice Dudout, with Claude agents, 31 December 2026). No key sheet is known.\n'
                        '# status: confirmed = the same value in 2 places or more, no unexplained counter-example; single attestation, direct = the gloss stands over this group alone;\n'
                        '# single attestation, split = our cut of a longer gloss; doubtful = places that disagree or a cut that is not fixed; no value = never glossed.\n'
                        '# places = places where the value fits the gloss; total = places in the letters. Groups with a hidden digit (70?, 5? ...) are left out.\n'
                        'group\tvalue\tstatus\tplaces\ttotal\tnote\n')
                for r in rows: f.write('\t'.join(map(str, r)) + '\n')
