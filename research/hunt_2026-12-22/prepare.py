"""Run once before merge.py --write: attach the messages of systems the catalogue already has to an existing entry, and write
merge_exclude.json (the ready records that merge.py must leave out). Usage: PYTHONUTF8=1 python research/hunt_2026-12-22/prepare.py [--write]"""
import json, glob, os, sys
sys.path.insert(0, 'docs')
import _check_catalogue as C
H = 'research/hunt_2026-12-22/'; WRITE = '--write' in sys.argv
cat, entries = C.load(C.CAT, 'entries'); by = {e['id']: e for e in entries}
TAG = 'Hunt of 22 Dec 2026: '
excl = [[m['lane'], m['title'], 'merged into: ' + m['merged_into']] for m in json.load(open(H + 'nara_other/cross_lane_merges.json', encoding='utf8'))]
def add(i, field, text):
    old = by[i].get(field) or ''
    if text not in old: by[i][field] = (old + ' ' + text).strip()
for f in sorted(glob.glob(H + '*/ready.json')):
    lane = os.path.basename(os.path.dirname(f))
    for r in json.load(open(f, encoding='utf8')):
        s = r.get('system_already_in_catalogue'); ids = s.get('ids') if isinstance(s, dict) else s
        if not ids: continue
        t = min(ids); n = r.get('message_count') or len(r.get('messages') or [])
        excl.append([lane, r['title'], f'same system as {ids}; attached to {t}'])
        add(t, 'folio_note', f"{TAG}further messages in the same system, not separate entries: \"{r['title']}\" ({n} messages, {r['shelfmark']}); list in {H}{lane}/.")
        print(t, n, r['title'][:80])
add(669, 'status', TAG + "the 428 radiograms still unread in this file were sorted message by message into cipher systems (" + H + "nara_other/messages.json). "
    "Each system with its own key now has its own entry; the ANCHAR and Nikolaev messages stay here, and so do the two remainders whose system is not determined "
    "(77 German wires, 63 Soviet wires; " + H + "nara_other/stays_in_669.json).")
print(len(excl), 'excluded')
if WRITE:
    C.save(C.CAT, cat); json.dump(excl, open(H + 'merge_exclude.json', 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=1)
