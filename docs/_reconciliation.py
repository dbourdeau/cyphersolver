"""Trace each recovery ledger row to counted key identities or an explicit exception."""
import csv
import re
from collections import Counter
from pathlib import Path

import _methods as M

CATEGORIES = {M.KEY[m] for m in M.KEY_RECOVERED}


def sources(row):
    names = {name.lower() for name in row['folders']}
    if not names and row.get('href') == 'mondoucet.html':
        names.add('mondoucet')
    return names


def folio(row):
    match = re.fullmatch(r'ljs51-cipher-(\d+[rv])-(\d+)\.html', row.get('href', ''))
    return '.'.join(match.groups()) if match else None


# Coverage recorded in the individual ledger notes. No per-key state exists in
# the collection profile. Keep the folio explicit rather than assigning 206 keys.
FOLIOS = {'12v.8': 'partial', '12v.11': 'complete', '88v.10': 'complete',
          '1r.2': 'partial', '30v.7': 'complete'}


def reconcile(items, profiles, rules, data):
    rows, seen = [], set()
    for item in items:
        if item['cat'] not in CATEGORIES:
            continue
        names = sorted(sources(item))
        name = item.get('name', '')
        ids, explanations = set(), []
        status = 'unresolved'
        fid = folio(item)
        if fid and fid in FOLIOS:
            names = ['ljs51corpus']
            ids.add('ljs51corpus/' + fid)
            explanations.append('Individual cipher in the ledger and manuscript profile. ' + fid)
        else:
            for folder in names:
                rule = rules.get(folder, {})
                outcome = profiles.get(folder, {}).get('outcome', {})
                linked = data['profiles'].get(folder, {}).get('keys', [])
                matches = [v for text, v in rule.get('row_keys', {}).items() if text in name]
                if len(matches) > 1:
                    raise ValueError(f'Ambiguous key assignment for {name}')
                ids.update(matches[0] if matches else linked)
                if matches == [[]] and folder == 'armstrong':
                    status = 'rejected claim'
                elif outcome.get('key') == 'none':
                    status = 'no key'
                explanations.append(rule.get('reason') or
                                    f"Profile outcome.key = {outcome.get('key', 'missing')}")
        if ids:
            status = 'shared or repeated' if ids <= seen else 'counted'
        new = ids - seen
        seen.update(ids)
        counts = Counter(data['keys'][uid] for uid in new)
        rows.append(dict(row=len(rows)+1, method=item['cat'], target=' '.join(names),
                         title=name, page=item.get('href', ''), status=status,
                         key_ids=' | '.join(sorted(ids)),
                         key_states=' | '.join(data['keys'][uid] for uid in sorted(ids)),
                         complete_added=counts['complete'],
                         partial_added=counts['partial'], unclassified_added=counts['unknown'], evidence=' '.join(explanations)))
    if seen != data['keys'].keys():
        raise ValueError(f'Unassigned keys: {data["keys"].keys() - seen}')
    return rows


def write_messages(data, rules):
    # One row per unique message, with all contributing document references.
    refs = {uid: [] for uid in data['messages']}
    for name, entry in data['profiles'].items():
        for doc, group in entry['messages'].items():
            for uid in group:
                refs[uid].append((name, doc))
    with Path(__file__).with_name('message-audit.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['message_id', 'extent', 'source_documents', 'basis'])
        for uid, sources in sorted(refs.items()):
            notes = set()
            for name, doc in sources:
                rule = rules.get(name, {})
                if doc in rule.get('items', {}) or doc in rule.get('messages', {}):
                    notes.add(rule.get('source') or rule['reason'])
                else:
                    notes.add('Profile document or linked reading')
            writer.writerow([uid, data['messages'][uid],
                             ' | '.join(f'{name}/{doc}' for name, doc in sources) or uid,
                             ' | '.join(sorted(notes)) or 'Manuscript folio'])


def write_profiles(data, profiles, rules):
    """Reconcile every profile and every document, including zero-credit sources."""
    seen = set()
    with Path(__file__).with_name('profile-audit.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['profile', 'document', 'profile_class', 'document_state', 'linked_states',
                         'message_ids', 'complete_added', 'partial_added', 'decision', 'evidence'])
        for name, entry in sorted(data['profiles'].items()):
            profile = profiles[name]
            outcome = profile['outcome']
            rule = rules.get(name, {})
            docs = {d['id']: d for d in profile['documents']}
            for doc in sorted(docs.keys() | entry['messages'].keys()) or ['']:
                links = [t for t in outcome.get('texts', [])
                         if doc in (t['doc'] if isinstance(t['doc'], list) else [t['doc']])]
                states = [t.get('state', 'read') for t in links]
                ids = entry['messages'].get(doc, [])
                new = set(ids) - seen
                counts = Counter(data['messages'][uid] for uid in new)
                seen.update(new)
                reviewed = doc in rule.get('items', {}) or doc in rule.get('messages', {})
                if ids:
                    decision = 'shared' if not new else 'split' if len(ids) > 1 else 'counted'
                elif doc in entry['messages']:
                    decision = 'excluded by review'
                elif outcome['class'] not in ('read', 'read in part'):
                    decision = 'profile outside reading scope'
                elif 'decoded, not read' in states and not {'read', 'read in part'}.intersection(states):
                    decision = 'decoded only'
                else:
                    decision = 'method or extent outside scope'
                evidence = (rule.get('source') or rule.get('reason')) if reviewed else ''
                labels = dict.fromkeys(t.get('label', '') for t in links)
                writer.writerow([name, doc, outcome['class'], docs.get(doc, {}).get('read', ''),
                                 ' | '.join(states), ' | '.join(ids), counts['complete'], counts['partial'],
                                 decision, evidence or ' | '.join(filter(None, labels)) or 'Profile'])
        # Standalone manuscript ledger entries need not belong to a profile row.
        for uid in sorted(data['messages'].keys() - seen):
            group, doc = uid.split('/', 1)
            if group != 'ljs51corpus' or doc not in FOLIOS:
                raise ValueError(f'Unattributed message: {uid}')
            state = data['messages'][uid]
            writer.writerow(['', uid, '', '', '', uid, int(state == 'complete'), int(state == 'partial'),
                             'standalone folio', 'LJS 51 ledger entry'])


def write_report(rows):
    if rows:
        with Path(__file__).with_name('recovery-audit.csv').open('w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
