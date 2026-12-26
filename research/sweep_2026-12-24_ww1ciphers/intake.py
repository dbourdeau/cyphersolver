"""Put the open messages of this sweep into the catalogue, one entry per message (26 Dec 2026).

George Lasry asked for his open messages to be taken in (relayed by Daniel Bourdeau, 26 Dec 2026). This follows the format of
the WWI Cipher Repository entries already in the catalogue: citation, series, link and dated listing, and no transcript,
scan, key or editorial text. Only messages of class `new` in messages.json that are still on his Undeciphered page and have
no link in the catalogue are added. The grouped leads 12254-12315 they come from are closed as duplicates of the entries.

    python intake.py <listed.json> [extra.json]           report
    python intake.py <listed.json> [extra.json] --write   write catalogue.json, research/leads.json and intake.json

listed.json is ww1_sync.read_index() of his Undeciphered page: {slug: [category, family, code, series]}.
extra.json holds messages listed after 25 Dec 2026 that were checked against the repository, and messages that left the list with less
than half read: [{slug, title, part_read}].
"""
import collections
import datetime
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT / 'docs'), str(ROOT / 'tools')]
import _check_catalogue as K  # noqa: E402
import ww1_sync as S  # noqa: E402

BASE = 'https://www.ww1ciphers.com/message/'
PAGE = re.compile(r'ww1ciphers\.com/message/([a-z0-9]+(?:-[a-z0-9]+)*)')
SWEEP = 'WWI Cipher Repository sweep'
MONTH = 'January|February|March|April|May|June|July|August|September|October|November|December'
DATE = re.compile(rf'((?:{MONTH}) \d{{1,2}}, (?:18|19)\d\d|\d{{1,2}} (?:{MONTH}) \[?(?:18|19)\d\d\]?(?: or later)?|(?:{MONTH}) (?:18|19)\d\d|undated)')
REPO = (('PAAA', 'paaa'), ('NARA', 'nara'), ('TNA', 'tna'))

# What this repository already knows about a series or message. Pointers only: nothing here is a reading.
KNOWN_LEAD = {
    12263: 'One of the three Belgian books, "J", is very probably F.-J. Sittler, Dictionnaire abréviatif chiffré, 4th ed. 1879 '
           '(research/belgium1900_sittler/). No telegram has been read with it.',
    12264: 'George Lasry has reconstructed part of the code of the Japanese legation; 29 more values are in research/japan1900_nishi_values/.',
    12266: 'Sibling: targets/giers1900, five letter-cipher telegrams of the same legation and volume. Test that key first.',
    12292: 'Sibling: catalogue 12025 (targets/msb1917). Test Code 2500 first.',
}
KNOWN = {'paaa-rz201-18497-img597': 'George Lasry has read part of this telegram; seven more values, in one passage, are in '
                                    'research/japan1900_nishi_values/. The rest is not read.',
         'tna-adm223-762-19171202-no4-afb': 'George Lasry gives one body group of 67 (Beachy Head), as noted on 13 Dec 2026 '
                                            '(research/audit_2026-12-13_cryptoole_delta/). The rest is not read.'}
# Lead 12265 was scored for Chinese secret code B, which is read (targets/codeb1901). What is left is in code A.
RESCORE = {12265: (3, 2, 4)}


def main():
    args = [a for a in sys.argv[1:] if a != '--write']
    write = '--write' in sys.argv
    listed = json.loads(pathlib.Path(args[0]).read_text(encoding='utf-8'))
    extra = json.loads(pathlib.Path(args[1]).read_text(encoding='utf-8')) if len(args) > 1 else []
    today = datetime.date.today().isoformat()
    cat, entries = K.load(K.CAT, 'entries')
    ld, leads = K.load(K.LEADS, 'leads')
    held = set(PAGE.findall(json.dumps(entries)))
    groups = [x for x in leads if x.get('source') == SWEEP]
    lead_of = {s: x for x in groups for s in PAGE.findall(json.dumps(x))}
    msgs = [m for m in json.loads((HERE / 'messages.json').read_text(encoding='utf-8')) if m['class'] == 'new']
    todo = [m for m in msgs if m['slug'] in listed and m['slug'] not in held]
    todo += [m for m in extra if (m['slug'] in listed or m.get('part_read')) and m['slug'] not in held]
    paths = {m['slug']: m['path'] for m in msgs}

    nid = max(x['id'] for x in entries + leads) + 1
    added, by_lead = [], collections.defaultdict(list)
    for m in todo:
        path, lead = listed.get(m['slug']) or paths[m['slug']], lead_of.get(m['slug'])
        d = DATE.search(m['title'])
        y = re.findall(r'(?<![\d/])(?:18|19)\d\d(?![\d/])', m['title']) or re.findall(r'(?:18|19)\d\d', path[-1])
        repo = next((r for p, r in REPO if m['title'].startswith(p)), 'unidentified')
        if not y:
            sys.exit(f'no year for {m["slug"]}: {m["title"]}')
        imp, sol, dif = RESCORE.get(lead['id']) or tuple(lead[k] for k in ('importance', 'solvability', 'difficulty')) if lead else (3, 2, 4)
        lang = lead['language'] if lead else 'unknown'
        e = {'id': nid, 'counted': True, 'year': int(y[0]), 'date': d.group(1) if d else y[0], 'title': m['title'],
             'correspondents': '', 'place': '' if not lead or lead['place'] == 'unknown' else lead['place'],
             'language': lang if lang == 'unknown' else f'{lang} (expected)', 'region': 'Other', 'shelfmark': m['title'],
             'cls': '', 'seen': 'catalogue', 'source': 'WWI Cipher Repository', 'access': 'online',
             'status': 'Listed as undeciphered by the WWI Cipher Repository.', 'why': path[-1], 'repository': repo,
             'links': [{'label': 'WWI Cipher Repository', 'href': BASE + m['slug']}],
             'ww1': {'listing': 'unidentified' if path[0] == 'Unidentified' else 'undeciphered', 'checked': today},
             'importance': imp, 'solvability': sol, 'difficulty': dif, 'scored': 'rule',
             'score_note': 'Provisional score by rule from the source listing'
                           + (f', carried over from grouped lead {lead["id"]}' if lead else '')
                           + ' (research/sweep_2026-12-24_ww1ciphers/). The message was not viewed.'}
        known = KNOWN.get(m['slug']) or (KNOWN_LEAD.get(lead['id']) if lead else None)
        if known:
            e['known'] = known
        if m.get('part_read'):      # tools/ww1_sync.py: less than half read stays open
            e['status'] = (f"Read in part, less than half: {m['part_read']} (WWI Cipher Repository, checked "
                           f"{S.day(datetime.date.today())}). The rest is open.")
        added.append(e)
        if lead:
            by_lead[lead['id']].append(nid)
        nid += 1

    print(f'{len(msgs)} new in the sweep, {len(todo)} to add')
    for k in ('repository', 'year', 'language', 'importance', 'solvability', 'difficulty'):
        print(' ', k, collections.Counter(e[k] for e in added).most_common(12))
    bad = [(e['id'], p) for e in added for p in K.entry_problems(e)]
    urls = collections.Counter(e['links'][0]['href'] for e in added)
    print('  gate problems', bad[:5], '| repeated links', [u for u, n in urls.items() if n > 1])
    if bad or max(urls.values()) > 1:
        sys.exit('nothing written')

    untouched = []
    for x in groups:
        ids = by_lead.get(x['id'])
        if not ids:
            untouched.append(x['id'])
            continue
        total = len(set(PAGE.findall(json.dumps(x))))
        off = total - len(ids)
        span = f'{ids[0]}-{ids[-1]}' if len(ids) > 1 else str(ids[0])
        x['vetting'] = {**(x.get('vetting') or {}), 'verdict': 'duplicate', 'date': today,
                        'closed': f'Entered message by message as catalogue {span} ({len(ids)} of {total} messages)'
                                  + (f'; {off} had left George Lasry\'s list by {today}.' if off else '.')}
    print(f'  leads closed {len(by_lead)}, left as they are {untouched}')
    if write:
        entries.extend(added)
        entries.sort(key=lambda e: e['id'])
        K.save(K.CAT, cat)
        K.save(K.LEADS, ld)
        (HERE / 'intake.json').write_text(json.dumps(
            {'date': today, 'added': [{'id': e['id'], 'slug': e['links'][0]['href'].rsplit('/', 1)[-1]} for e in added]},
            ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print('written')


if __name__ == '__main__':
    main()
