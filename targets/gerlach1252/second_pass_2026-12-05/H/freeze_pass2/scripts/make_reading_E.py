"""make_reading_E.py: second-pass German reading of batch E and its word count. The logic of make_reading_J.py
(scripts2/make_reading.py + strict_holes), adapted to E's first-pass reading format ('30.03  words', marked words
⟨target⟩ or [?], notes '- 30.03 decoded → shown'). Inputs: first_pass/reading.md (word breaks, line numbers),
reconcile_E.tsv (marked_E.py), manual_E.json. Outputs: reading_E_pass2_body.md, count_E_pass2.md.
Marks: plain = read; <word> = a hole (strict: a letter the hand left out; or the hand's other form); [?] = a hole, no sense.
Count rule (strict, by cipher words): a word is read only if it is plain. {..}{clear} text, the section-end flourishes
(not_a_word) and the empty p.39 are not counted. need = ceil(0.95 x words)."""
import re, json, collections, os
W = '/home/claude/gsp/E'
CFG = json.load(open(f'{W}/manual_E.json', encoding='utf-8'))
def K(d): return {(k.split('|')[0], int(k.split('|')[1]), k.split('|')[2]): v for k, v in d.items()}
MAN, STRICT, SCRIB, NOS = K(CFG['manual']), K(CFG['strict_holes']), K(CFG['scribal']), K(CFG['nosense'])
NOTW = {(k.split('|')[0], int(k.split('|')[1]), k.split('|')[2]) for k in CFG['not_a_word']}
SKIP = set(CFG['skip_pages'])
R = [l.rstrip('\n').split('\t') for l in open(f'{W}/reconcile_E.tsv', encoding='utf-8')][1:]
rec = collections.defaultdict(list)
for r in R: rec[(r[0], int(r[1]), r[2])].append(r)
txt = open(f'{W}/first_pass/reading.md', encoding='utf-8').read()
out, tot, holes = [], collections.Counter(), collections.defaultdict(list)
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    if page in SKIP:
        out.append(f"\n## p.{page}\n\nNo cipher on this page (no decoded text).\n"); continue
    out.append(f"\n## p.{page}\n")
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        ln = int(m.group(2)); new = []
        clear = re.findall(r"\{[^}]*\}\{clear\}", m.group(3))
        text = re.sub(r"\{[^}]*\}\{clear\}", "", m.group(3))
        if clear: new += clear
        for w in text.split():
            key = (page, ln, w)
            if key in NOTW:
                new.append('(end mark)'); continue
            tot[page] += 1
            if key in MAN:
                new.append(MAN[key]); continue
            if key in STRICT:
                tg, why = STRICT[key]; holes[page].append(f"{page}.{ln:02d} <{tg}>: {why}"); new.append(f"<{tg}>"); continue
            if "⟨" in w or "[?]" in w:
                r = rec[key].pop(0) if rec[key] else None
                if r and r[6] == 'resolved':
                    new.append(r[5]); continue
                if key in SCRIB:
                    tg = w.strip('⟨⟩'); holes[page].append(f"{page}.{ln:02d} <{tg}>: the hand writes {SCRIB[key]}"); new.append(f"<{tg}>"); continue
                if key in NOS:
                    holes[page].append(f"{page}.{ln:02d} [?]: {NOS[key]}"); new.append("[?]"); continue
                raise SystemExit(f"unhandled marked word {key}")
            new.append(w)
        out.append(f"`{page}.{ln:02d}` " + ' '.join(new) + "  ")
    out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[page]) + "\n" if holes[page] else "\nHoles: none\n")
open(os.environ.get('BODY', f'{W}/reading_E_pass2_body.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
rows, T = [], [0, 0]
for p in sorted(tot, key=int):
    t, h = tot[p], len(holes[p]); T[0] += t; T[1] += t - h
    need = -(-95 * t // 100)
    rows.append(f"| p.{p} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | {need} | {'yes' if t-h >= need else 'no, ' + str(need-(t-h)) + ' short'} |")
need = -(-95 * T[0] // 100)
open(os.environ.get('CNT', f'{W}/count_E_pass2.md'), 'w').write("| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + '\n'.join(rows) + f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | {need} | {'yes' if T[1] >= need else 'no, ' + str(need-T[1]) + ' short'} |\n")
print(open(os.environ.get('CNT', f'{W}/count_E_pass2.md')).read())
