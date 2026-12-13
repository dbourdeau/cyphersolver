# Score round 2 (rule of heldout/PLAN.md). Positions = 1937 dictionary (page, index in printed row order), read by the
# main agent on the page images after the freeze; None = headword not in printed pp. 1-35 (names, κ-, π-, τ- words ...).
import csv
POS = {  # (item, token_index): (headword as looked up, page, idx) ; strict reading
 ('173.103.10','25'):('ἐν',27,48), ('173.103.10','45'):('ἐνόψει: not a headword in pp.1-35',None,None),
 ('173.103.10','58'):('καί',None,None), ('173.103.11','11'):('αἰχμάλωτος',3,40), ('173.103.11','24'):('αἰχμάλωτος',3,40),
 ('173.103.11','29'):('εἷς/εἰς',25,32), ('173.103.11','70'):('εἷς/εἰς',25,32), ('173.103.11','74'):('δι (syllable)',18,23),
 ('173.103.12','12'):('αι (syllable)',1,9), ('173.103.12','14'):('αἰχμαλωτίζω',3,40), ('173.103.12','34'):('ἐπειδή',30,64),
 ('173.103.12','47'):('εἷς/εἰς',25,32), ('173.103.34','17'):('Ἰωάννινα (name)',None,None), ('173.103.34','23'):('εἶναι',25,21),
 ('173.103.34','28'):('ἀπό (p10 row 32)',10,52), ('173.103.38','22'):('ἔνδειξις',27,67),
 ('173.103.38','29'):('αἰχμάλωτος',3,40), ('173.103.38','65'):('εἷς/εἰς',25,32), ('173.103.38','97'):('ἐάν',24,0),
 ('173.103.38','135'):('Γούλα (name)',None,None), ('173.103.39','48'):('ἐγώ',24,64), ('173.103.40','12'):('εἰσαγγελεύς',25,34),
 ('173.103.40','27'):('δέν',18,94), ('173.103.40','40'):('εἰσαγγελεύς',25,34), ('173.103.40','73'):('εἰσαγγελεύς',25,34),
 ('173.103.40','87'):('εἰσαγγελεύς',25,34), ('173.103.40','101'):('εἰσαγγελεύς',25,34), ('173.103.41','20'):('Α / α',1,0),
 ('173.103.41','36'):('αἰχμαλωσία',3,39), ('173.103.41','92'):('Α / α',1,0), ('173.103.41','119'):('κύριος',None,None),
 ('173.103.41','122'):('ὁ, ἡ, τό (article)',None,None), ('173.103.47','14'):('ἄφθονος',15,1),
 ('173.103.47','40'):('ἀπό (p10 row 32)',10,52), ('173.103.47','72'):('25.000: no headword for 25,000 in pp.1-35 (strict)',None,None),
 ('173.103.47','91'):('εἰκοσακισχίλιοι (20.000)',25,2), ('173.103.47','93'):('ποσόν',None,None), ('173.103.47','101'):('ἐπί',30,83),
 ('173.103.47','104'):('διά',19,71), ('173.103.48','35'):('αἰχμαλωτίζω',3,40), ('173.103.48','51'):('δραχμή',22,92)}
def ab(s): p, i = s.split('.'); return int(p)*100 + int(i)
rows = list(csv.DictReader(open('scorable.tsv', encoding='utf-8'), delimiter='\t'))
items = []
for r in rows:
    k = (r['item'], r['token_index']); hw, p, i = POS[k]
    lo, hi = ab(r['win_from']), ab(r['win_to'])
    items.append((r, hw, None if p is None else p*100+i, lo, hi))
hits = sum(1 for r,hw,pos,lo,hi in items if pos is not None and lo <= pos <= hi)
n = len(items); pairs = 0; nh = 0
for a in range(n):
    for b in range(n):
        if a == b: continue
        pairs += 1; pos = items[a][2]; lo, hi = items[b][3], items[b][4]
        if pos is not None and lo <= pos <= hi: nh += 1
print(f'scorable {n}  hits {hits}  rate {hits/n:.3f}  null {nh}/{pairs} = {nh/pairs:.4f}  ratio {(hits/n)/(nh/pairs):.1f}')
# distinct groups (same base counted once; first occurrence)
seen = {}; 
for r,hw,pos,lo,hi in items:
    b = r['token'][:4]
    if b not in seen: seen[b] = (pos is not None and lo <= pos <= hi)
print(f'distinct bases {len(seen)}  hits {sum(seen.values())}  rate {sum(seen.values())/len(seen):.3f}')
with open('scored.tsv','w',encoding='utf-8') as o:
    o.write('item\tpage\ttoken_index\ttoken\twindow\tgloss\tconf\theadword_looked_up\tpos_1937\tresult\n')
    for r,hw,pos,lo,hi in items:
        res = 'HIT' if (pos is not None and lo <= pos <= hi) else 'MISS'
        o.write('\t'.join([r['item'],r['page'],r['token_index'],r['token'],f"{r['win_from']}-{r['win_to']}",r['gloss'],r['conf'],hw,'' if pos is None else f'{pos//100}.{pos%100:02d}',res])+'\n')
# Supplementary (not the frozen verdict): one item per distinct base, null over those items only
uniq = {}
for it in items:
    b = it[0]['token'][:4]
    if b not in uniq: uniq[b] = it
U = list(uniq.values()); m = len(U)
uh = sum(1 for r,hw,pos,lo,hi in U if pos is not None and lo <= pos <= hi)
un = sum(1 for a in range(m) for c in range(m) if a != c and U[a][2] is not None and U[c][3] <= U[a][2] <= U[c][4])
print(f'supplementary distinct-base: {m} items, {uh} hits ({uh/m:.3f}), null {un}/{m*(m-1)} = {un/(m*(m-1)):.4f}')
