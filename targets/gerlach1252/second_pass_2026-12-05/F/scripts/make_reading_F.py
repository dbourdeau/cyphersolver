"""make_reading_F.py: second-pass German reading of batch F and its word count. make_reading_E.py (the make_reading_J.py
logic: scripts2/make_reading.py + strict_holes) adapted to F's first pass, with these additions:
  'left' words (pass 1 printed a judged slip as decoded: '- 40.04 leign: kept as decoded; the judge reads "leiden"') are marked
  words too (marked_F.py): read only if the pass-2 decode gives the judge's word, or by a manual decision; else a hole;
  manual_second: the value for a second identical marked word on one line; plain_sub (display only, stays read);
  hole_show: the shown target of a [?] scribal-form hole (display only);
  plain_holes: a plain word of pass 1 that the pass-2 decode no longer gives (a hole); '⟨zu X⟩' is one cipher word;
  the line '(joined to 46.05)' carries no word.
Marks: plain = read; <word> = a hole (strict: a letter the hand left out; or the hand's other form); [?] = a hole, no sense or
undecided sign. Count rule (strict, by cipher words): read only if plain. {..}{clear} text not counted. need = ceil(0.95 x words)."""
import re, json, collections, os
W = '/home/claude/gsp/F'
CFG = json.load(open(f'{W}/manual_F.json', encoding='utf-8'))
def K(d): return {(k.split('|')[0], int(k.split('|')[1]), k.split('|')[2]): v for k, v in d.items()}
MAN, MAN2, STRICT, SCRIB, NOS = K(CFG['manual']), K(CFG['manual_second']), K(CFG['strict_holes']), K(CFG['scribal']), K(CFG['nosense'])
PSUB, PHOLE, HSHOW = K(CFG['plain_sub']), K(CFG['plain_holes']), K(CFG.get('hole_show', {}))
R = [l.rstrip('\n').split('\t') for l in open(f'{W}/reconcile_F.tsv', encoding='utf-8')][1:]
rec = collections.defaultdict(list)
for r in R: rec[(r[0], int(r[1]), r[2])].append(r)
txt = open(f'{W}/first_pass/reading.md', encoding='utf-8').read()
out, tot, holes, used = [], collections.Counter(), collections.defaultdict(list), collections.Counter()
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    out.append(f"\n## p.{page}\n")
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        ln = int(m.group(2)); new = []
        clear = re.findall(r"\{[^}]*\}\{clear\}", m.group(3))
        text = re.sub(r"\{[^}]*\}\{clear\}", "", m.group(3))
        text = re.sub(r"^\(joined to [^)]*\)$", "", text.strip()).replace("⟨zu ", "⟨zu~")
        if clear: new += clear
        for w in text.split():
            key = (page, ln, w); used[key] += 1
            tot[page] += 1
            r = rec[key].pop(0) if rec[key] else None
            if key in MAN and used[key] == 1:
                new.append(MAN[key]); continue
            if key in MAN2 and used[key] == 2:
                new.append(MAN2[key]); continue
            if key in STRICT:
                tg, why = STRICT[key]; holes[page].append(f"{page}.{ln:02d} <{tg}>: {why}"); new.append(f"<{tg}>"); continue
            if r:
                if r[6] == 'resolved':
                    new.append(r[5].replace('~', ' ')); continue
                tg = HSHOW.get(key, (r[5] or w).strip('⟨⟩').replace('~', ' '))
                if key in SCRIB:
                    holes[page].append(f"{page}.{ln:02d} <{tg}>: the hand writes {SCRIB[key]}"); new.append(f"<{tg}>"); continue
                if key in NOS:
                    holes[page].append(f"{page}.{ln:02d} [?]: {NOS[key]}"); new.append("[?]"); continue
                raise SystemExit(f"unhandled marked word {key}")
            if key in PHOLE:
                holes[page].append(f"{page}.{ln:02d} <{w}>: {PHOLE[key]}"); new.append(f"<{w}>"); continue
            new.append(PSUB.get(key, w))
        out.append(f"`{page}.{ln:02d}` " + ' '.join(new) + "  ")
    out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[page]) + "\n" if holes[page] else "\nHoles: none\n")
left = [k for k, v in rec.items() if v]
assert not left, left
open(os.environ.get('BODY', f'{W}/reading_F_pass2_body.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
rows, T = [], [0, 0]
for p in sorted(tot, key=int):
    t, h = tot[p], len(holes[p]); T[0] += t; T[1] += t - h
    need = -(-95 * t // 100)
    rows.append(f"| p.{p} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | {need} | {'yes' if t-h >= need else 'no, ' + str(need-(t-h)) + ' short'} |")
need = -(-95 * T[0] // 100)
open(os.environ.get('CNT', f'{W}/count_F_pass2.md'), 'w').write("| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + '\n'.join(rows) + f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | {need} | {'yes' if T[1] >= need else 'no, ' + str(need-T[1]) + ' short'} |\n")
print(open(os.environ.get('CNT', f'{W}/count_F_pass2.md')).read())
