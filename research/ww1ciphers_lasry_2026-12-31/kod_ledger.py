"""After kod_apply.py and kod_mark.py: states, reviews, totals, credits, NOTES, hashes for the two Kod St I folders."""
import json, re, hashlib, collections
from measure import H, ROOT, R
from kod_match import A, B
D = json.loads((H / 'kod_apply.json').read_text(encoding='utf-8'))['texts']; BY = {r['id']: r for r in R}
RAISE = {'6465', '7163', '6664', '6667', '6755', '6507', '6422'}
NOSENSE = {'7009': 'most of its sentences lack their verb or object', '6666': 'the verbs and objects of its three sentences are open', '7028': 'three of its four sentences break at a hole'}
LIST = "George Lasry's requests of 31 December 2026 (research/ww1ciphers_lasry_2026-12-31/requests.md)"
def load(t): return json.loads((ROOT / 'targets' / t / 'profile.json').read_text(encoding='utf-8'))
def save(t, p):
    q = ROOT / 'targets' / t / 'profile.json'; ind = len(re.match(r'\{\n( *)', q.read_text(encoding='utf-8'))[1])
    q.write_text(json.dumps(p, ensure_ascii=False, indent=ind) + '\n', encoding='utf-8', newline='\n')
for t in ('kodst1920', 'kodst1920b'):
    p = load(t); o = p['outcome']; X = {x['doc']: x for x in o['texts']}; docs = [k.split('/')[1] for k in D if k.startswith(t + '/')]
    N = ROOT / 'targets' / t / 'NOTES.md'; n = N.read_text(encoding='utf-8'); tab = []
    old = json.loads(__import__('subprocess').run(['git', 'show', f'origin/main:targets/{t}/profile.json'], capture_output=True, cwd=ROOT).stdout.decode('utf-8'))
    OX = {x['doc']: x for x in old['outcome']['texts']}
    for d in docs:
        x = X[d]; r = BY[D[f'{t}/{d}'][2]]; ww = 'https://www.ww1ciphers.com/m/' + r['ww1'][0]
        if d in RAISE:
            x['state'] = 'read in part'
            for y in p['documents']:
                if y['id'] == d: y['read'] = 'read in part'
        if x['state'] == 'read in part':
            x['reading_review'] = {'grade': 'B', 'by': 'Claude Opus 5.6 (AI agent, for the maintainers); not a person', 'date': '2026-12-31', 'reader_kind': 'model', 'independent': False,
                'note': f"Read as Polish: George Lasry's fuller text ({ww}) with every word that our key or a second telegram does not confirm in brackets: {x['cipher_words'] - x['holes']} of {x['cipher_words']} words stand. The sentences hold together around the holes; the bracketed words are not readings."}
        else: x.pop('reading_review', None) if False else None
        s = OX[d]; tab.append(f"| {d} | {r['id']} | [m/{r['ww1'][0]}]({ww}) | {s['cipher_words'] - s['holes']} / {s['cipher_words']} | {x['cipher_words'] - x['holes']} / {x['cipher_words']} ({x['read_share']:.3f}) | {x['state']}{' (was ' + s['state'] + ')' if s['state'] != x['state'] else ''} |")
        if t == 'kodst1920':
            row = re.search(rf'^\| \[{d}\]\(texts/{d}_reading\.md\)[^\n]*$', n, re.M)
            if row:
                c = row[0].split(' | '); i = next(i for i, v in enumerate(c) if re.fullmatch(r'[\d.]+%', v.strip()))
                c[i - 2:i + 2] = [str(x['cipher_words']), str(x['holes']), f"{100 * x['read_share']:.1f}%", x['state']]; n = n.replace(row[0], ' | '.join(c))
            else: print('no NOTES row', d)
    rd = [x for x in o['texts'] if x['state'] in ('read', 'read in part')]; tw = sum(x['cipher_words'] for x in o['texts']); th = sum(x['holes'] for x in o['texts'])
    rw = sum(x['cipher_words'] for x in rd); rh = sum(x['holes'] for x in rd)
    link = 'research/ww1ciphers_lasry_2026-12-31/kod_apply.py'
    if t == 'kodst1920':
        kw = kh = kr = krh = 0
        for d in A.DOCS:
            w, h = A.count(A.reading_text(d)); kw += w; kh += h
            if X[d] in rd: kr += w; krh += h
        nd = len(o['texts']) - len(rd); dw = tw - rw; dh = th - rh
        o['fraction_read'] = round((rw - rh) / rw, 3)
        head = (f"{rw - rh:,} of {rw:,} cipher words ({100 * (rw - rh) / rw:.1f}%, {rh} holes) across the {len(rd)} telegrams at or above 60% that build sentences ({kr - krh:,} of {kr:,} by the key and the confirmed values of George Lasry alone, plus 28 words verified against outgoing drafts). "
                f"The other {nd} hold {dw - dh:,} of {dw:,} ({100 * (dw - dh) / dw:.1f}%, {dh:,} holes) and are marked decoded, not read. All 212 sheets: {kw - kh:,} of {kw:,} ({100 * (kw - kh) / kw:.1f}%, {kh:,} holes) by the key and those values, {tw - th:,} of {tw:,} ({100 * (tw - th) / tw:.1f}%) with the drafts")
        o['fraction_read_source'] = f"recount.py --check (31 Dec 2026): {head}. Before George Lasry's fuller readings of {len(docs)} telegrams were adopted ({LIST}): " + o['fraction_read_source']
        n = re.sub(r'^Status: read in part\. [^\n]*$', lambda m: 'Status: read in part. ' + head + f". Counts of 31 December 2026, after George Lasry's fuller readings of {len(docs)} telegrams were adopted (last section). 6264, 6398, 6651, 7009 and 6666 pass 60% but build no sentences. The Clear-copy recount section below gives the counts of 30 December, before that.", n, count=1, flags=re.M)
        f = ROOT / 'targets' / t / 'recount.py'; s = f.read_text(encoding='utf-8')
        rep = [("== (4405, 8497, 4092)", f"== ({kw - kh}, {kw}, {kh})"), ("== (28, 4433, 4064)", f"== (28, {kw - kh + 28}, {kh - 28})"),
               ('doc in ("6264", "6398", "6651"):  # these pass 60% but build no sentences (review of PR #5513; 6651 by us)', 'doc in ("6264", "6398", "6651", "7009", "6666"):  # these pass 60% but build no sentences (review of PR #5513; the last three by us)'),
               ("== (46, 166)", f"== ({len(rd)}, {nd})"), ("== (1139, 1167, 1665, 498)", f"== ({kr - krh}, {rw - rh}, {rw}, {rh})"),
               ("no sentences: 6264, 6398 and 6651;", "no sentences: 6264, 6398, 6651, 7009 and 6666;"),
               ('assert "4405" in out["fraction_read_source"] or "4,405" in out["fraction_read_source"]', f'assert "{kw - kh:,}" in out["fraction_read_source"]')]
        for a, b in rep:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        f.write_text(s, encoding='utf-8', newline='\n')
    else:
        o['fraction_read'] = round((tw - th) / tw, 3); rip = sum(x['state'] == 'read in part' for x in o['texts'])
        o['fraction_read_source'] = (f"Measured by targets/kodst1920b/replay.py count() (31 Dec 2026): {tw - th:,} of {tw:,} words exact ({100 * (tw - th) / tw:.1f}%), {th:,} holes across 113 dispatches, after George Lasry's fuller readings of {len(docs)} dispatches were adopted ({LIST}). "
            'Values counted: key.tsv grades A and B, and the values of lasry_verification.tsv marked key or consistency, in their own dispatch only. Before: 3696 of 6906 (53.5%).')
        n = re.sub(r'^Status: read in part \(.*$', f"Status: read in part ({tw - th:,} of {tw:,} words, {100 * (tw - th) / tw:.1f}%, by the word count of `replay.py` across 113 dispatches: `{rip}` read in part, `{113 - rip}` decoded, not read; `docs/_replay.py kodst1920b --check` finds no unmarked difference). Counts of 31 December 2026, after George Lasry's fuller readings of {len(docs)} dispatches were adopted (last section).", n, count=1, flags=re.M)
        for g in o.get('gaps') or []: g['item'] = re.sub(r'^3210 words', f'{th} words', g['item'])
        n = n.replace('3210 words', f'{th} words')
    cr = {'who': 'lasry', 'role': 'solution', 'date': '2026-12', 'covers': f'fuller readings of {len(docs)} telegrams, list of 31 Dec 2026', 'source': 'https://www.ww1ciphers.com/code/polish-kod-st-i-1920',
          'note': f'Further code values and fuller readings of {", ".join(docs)} on ww1ciphers.com, adopted here at his request ({LIST}); each value is in lasry_verification.tsv.'}
    if not any(c.get('covers') == cr['covers'] for c in o['credits']): o['credits'].append(cr)
    plaus = sum(l.split('\t')[6] == 'plausible' for l in (ROOT / 'targets' / t / 'lasry_verification.tsv').read_text(encoding='utf-8').split('\n') if l[:4] in docs)
    p['solution'].append({'date': '2026-12-31', 'kind': 'reading', 'what': f"Adopted George Lasry's fuller readings of {len(docs)} telegrams ({LIST}). A word counts only when each of its letters comes from key.tsv or from a value that also stands in a second telegram; the rest is bracketed.", 'result': 'worked'})
    names = '; '.join(f'{d} ({v})' for d, v in NOSENSE.items() if d in docs)
    n = n.rstrip('\n') + (f"\n\n## George Lasry's fuller readings (31 December 2026)\n\nHe asked us to take his fuller readings of these telegrams ({LIST}). Each was matched to our document by its code units. His running text is now the "
        "reading; our earlier one is kept below it in the same file. A word counts as read only when every letter comes from `key.tsv` or from a value that he also reads in a second, different telegram, and the reading agrees with the key output on "
        f"`docs/_replay.py`; every other word is in square brackets. The second-telegram test shows that a value fits more than one context. It is weaker than a clear text, since both contexts come from the same table of his. `lasry_verification.tsv` lists each value; `key.tsv` is unchanged. {plaus} value(s) that stand in one telegram only are marked plausible and not counted.\n\n"
        + (f'At 60% or more but still decoded, not read: {names}.\n\n' if names else '') +
        "| Telegram | Request | ww1ciphers | Words before | Words now | State |\n|---|---|---|---:|---:|---|\n" + '\n'.join(tab) + "\n\nThe requests for his other Kod St I telegrams that raised nothing by this count, and the reason for each, are in `research/ww1ciphers_lasry_2026-12-31/ledger.md`.\n")
    N.write_text(n, encoding='utf-8', newline='\n'); save(t, p); print(t, o['fraction_read'], len(rd), tw - th, tw)
    f = ROOT / 'targets' / t / ('SHA256SUMS' if t == 'kodst1920' else 'SHA256SUMS.txt'); L = []; sep = None
    for l in f.read_text(encoding='utf-8').split('\n'):
        if l.strip():
            h, name = l.split(None, 1); new = hashlib.sha256((ROOT / 'targets' / t / name.lstrip('*')).read_text(encoding='utf-8').replace('\r', '').encode()).hexdigest(); l = l.replace(h, new, 1)
        L.append(l)
    f.write_text('\n'.join(L), encoding='utf-8', newline='\n')
