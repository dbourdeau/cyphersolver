"""make_reading_L.py: write the second-pass German reading of batch L and its word count.

Input: the first-pass reading (gerlach_next/L/reading.md, its word breaks and line numbers), reconcile_L.tsv
(which marked words the second-pass decode now gives as written) and the undecided-sign words below.
Marks in the output: plain word = read (the decoded letters give it, period spelling);
  <word> = a hole: the decode gives another form (decoded form in the page notes), the reading's sense supplied;
  word? = a hole: the word stands on a sign still undecided on the image;
  [?] = a hole: no sense.
Count rule (README read bar, by cipher words): a word is read only if it is plain. Clear-script text {..} is not counted.
"""
import re, collections, os
import sys, json
B = sys.argv[1]
os.chdir(f'/home/claude/fr_gerlach/{B}2')
CFG = json.load(open(f'manual_{B}.json', encoding='utf-8'))
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
txt = open(f'/home/claude/gerlach_next/{B}/reading.md', encoding='utf-8').read()
R = [l.rstrip('\n').split('\t') for l in open(os.environ.get('REC', f'reconcile_{B}.tsv'), encoding='utf-8')][1:]
status = {(r[0], int(r[1]), r[2]): r for r in R}
def _k(s):
    p, l, w = s.split('|'); return (p, int(l), w)
MANUAL = {_k(k): v for k, v in CFG.get('manual', {}).items()}          # marked word -> now read as v
READ_LEFT = {(k.split('|')[0], int(k.split('|')[1])) for k in CFG.get('read_left', [])}
UNDECIDED = {_k(k): v for k, v in CFG.get('undecided', {}).items()}     # plain word -> stands on undecided sign
UNDEC_IN_HOLES = {_k(k): v for k, v in CFG.get('undec_in_holes', {}).items()}
PASS2_DEC = {_k(k): v for k, v in CFG.get('pass2_dec', {}).items()}
NOT_A_WORD = set(CFG.get('not_a_word', []))
out, tot, holes = [], collections.Counter(), collections.defaultdict(list)
for sec in re.split(r"^## p\. ?", txt, flags=re.M)[1:]:
    head = sec.split("\n", 1)[0].strip()
    page = head.split()[0] + ("b" if "second" in head else "")
    out.append(f"\n## p.{page}\n")
    for m in re.finditer(r"^`([0-9a]+(?:/2)?)\.(\d+)` (.*?)\s*$", sec, re.M):
        ln = int(m.group(2)); new = []
        for w in m.group(3).split():
            mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w)
            base = mm.group(1) if mm else w
            if w.startswith('{'):
                new.append(w); continue
            if not re.search(r"[a-z?]", w) or f"{page}|{ln}|{w}" in NOT_A_WORD:
                continue  # a stray footnote mark of the first pass (115.03), not a word
            tot[page] += 1
            if mm:
                r = status.get((page, ln, base))
                key = (page, ln, base)
                if key in MANUAL:
                    new.append(MANUAL[key]); continue
                if r and r[3] == 'left' and (page, ln) in READ_LEFT:
                    new.append(base); continue
                if r and r[6] == 'resolved':
                    new.append(r[5]); continue
                dec = r[4] if r else ''
                tgt = (r[5] if r else '') or ''
                if base.startswith('⟨'):
                    shown = '<' + base.strip('⟨⟩') + '>'
                elif '[?]' in base:
                    shown = '[?]'
                else:
                    shown = '<' + (tgt or base) + '>'
                why = UNDEC_IN_HOLES.get((page, ln, tgt))
                p2 = PASS2_DEC.get((page, ln, tgt))
                holes[page].append(f"{page}.{ln:02d} {shown}: first pass decoded *{dec}*" + (f", second pass *{p2}*" if p2 else ", unchanged in the second pass") + (f"; sign undecided on the image: {why}" if why else ""))
                new.append(shown)
            else:
                if (page, ln, base) in UNDECIDED:
                    holes[page].append(f"{page}.{ln:02d} {base}?: stands on {UNDECIDED[(page, ln, base)]}, undecided on the image")
                    new.append(base + '?')
                else:
                    new.append(base)
        out.append(f"`{page}.{ln:02d}` " + ' '.join(new) + "  ")
    out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[page]) + "\n" if holes[page] else "\nHoles: none\n")
open(os.environ.get('BODY', f'reading_{B}_pass2_body.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
rows = []
T = [0, 0]
for p in sorted(tot, key=lambda x: (int(re.sub("[a-z]", "", x)), x)):
    t, h = tot[p], len(holes[p]); T[0] += t; T[1] += t - h
    need = -(-95 * t // 100)
    rows.append(f"| p.{p} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | {need} | {'yes' if t-h >= need else 'no, ' + str(need-(t-h)) + ' short'} |")
open(os.environ.get('CNT', f'count_{B}_pass2.md'), 'w').write("| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + '\n'.join(rows) + f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | {-(-95*T[0]//100)} | {'yes' if T[1] >= -(-95*T[0]//100) else 'no'} |\n")
print(open(os.environ.get('CNT', f'count_{B}_pass2.md')).read())
