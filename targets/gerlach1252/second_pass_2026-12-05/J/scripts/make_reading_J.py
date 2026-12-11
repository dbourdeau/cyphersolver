"""make_reading_J.py: make_reading.py (scripts2, batch O builder) with four additions for batch J, logic otherwise unchanged:
  strict_holes (word -> [target, reason]): a word where a letter the hand left out (or an extra letter) must be supplied is a hole (strict rule);
  plain_sub (plain word -> pass-2 form): display only, the word stays read;
  hole_show (marked [?] word -> shown target): display only, the word stays a hole; hole_text: the note for such a hole;
  MANUAL/hole_show keys may carry the superscript, to tell two [?] on one line apart.
Original docstring: make_reading_L.py: write the second-pass German reading of batch L and its word count.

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
os.chdir('/home/claude/gsp/J')
CFG = json.load(open(f'manual_{B}.json', encoding='utf-8'))
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
txt = open('/home/claude/gsp/J/first_pass/reading.md', encoding='utf-8').read()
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
STRICT = {_k(k): v for k, v in CFG.get('strict_holes', {}).items()}
PLAIN_SUB = {_k(k): v for k, v in CFG.get('plain_sub', {}).items()}
HOLE_SHOW = {_k(k): v for k, v in CFG.get('hole_show', {}).items()}
HOLE_TEXT = {_k(k): v for k, v in CFG.get('hole_text', {}).items()}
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
            if (page, ln, base) in STRICT:
                tg, why = STRICT[(page, ln, base)]
                holes[page].append(f"{page}.{ln:02d} <{tg}>: {why}")
                new.append('<' + tg + '>'); continue
            if mm:
                r = status.get((page, ln, base))
                key = (page, ln, base)
                if (page, ln, w) in MANUAL:
                    new.append(MANUAL[(page, ln, w)]); continue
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
                elif (page, ln, w) in HOLE_SHOW or (page, ln, base) in HOLE_SHOW:
                    hs = HOLE_SHOW.get((page, ln, w), HOLE_SHOW.get((page, ln, base))); shown = hs if hs.startswith('[') else '<' + hs + '>'
                elif '[?]' in base:
                    shown = '[?]'
                else:
                    shown = '<' + (tgt or base) + '>'
                why = UNDEC_IN_HOLES.get((page, ln, tgt)) or UNDEC_IN_HOLES.get((page, ln, w))
                p2 = PASS2_DEC.get((page, ln, tgt))
                ht = HOLE_TEXT.get((page, ln, w)) or HOLE_TEXT.get((page, ln, base))
                if ht:
                    holes[page].append(f"{page}.{ln:02d} {shown}: {ht}"); new.append(shown); continue
                holes[page].append(f"{page}.{ln:02d} {shown}: first pass decoded *{dec}*" + (f", second pass *{p2}*" if p2 else ", unchanged in the second pass") + (f"; sign undecided on the image: {why}" if why else ""))
                new.append(shown)
            else:
                if (page, ln, base) in UNDECIDED:
                    holes[page].append(f"{page}.{ln:02d} {base}?: stands on {UNDECIDED[(page, ln, base)]}, undecided on the image")
                    new.append(base + '?')
                else:
                    new.append(PLAIN_SUB.get((page, ln, base), base))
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
