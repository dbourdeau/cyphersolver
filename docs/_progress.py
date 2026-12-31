"""Public progress measures. See PROGRESS.md for counting rules and exceptions."""
from collections import Counter, defaultdict
import json
from pathlib import Path

import _counts as C
import _methods as M
import _reconciliation as R

HERE = Path(__file__).resolve().parent
READ = {'read': 'complete', 'read in part': 'partial'}
METHODS = {M.KEY[m]: m for m in M.KEY_METHODS}


def extent(profile, doc):
    outcome = profile['outcome']
    # profile.schema.json defaults a published text's omitted state to read.
    # A group can rule out a reading, but its score need not apply to every member.
    linked = [t for t in outcome.get('texts', [])
              if doc['id'] in (t['doc'] if isinstance(t['doc'], list) else [t['doc']])]
    single = [t.get('state', 'read') for t in linked if t['doc'] in (doc['id'], [doc['id']])]
    states = single or [t.get('state', 'read') for t in linked]
    positive = set(states).intersection(READ)
    if not positive and any(x in ('decoded, not read', 'not read') for x in states):
        return None
    state = doc.get('read')
    if not state and single and positive:
        state = 'read in part' if 'read in part' in positive else 'read'
    if not state and len(profile['documents']) == 1 and len(outcome.get('texts', [])) <= 1:
        state = outcome['class']
    if state == 'read' and 'read in part' in single:
        return 'partial'
    return READ.get(state)


def record(index, ids, state):
    """Count an identity once across witnesses, retaining its strongest documented status."""
    for uid in ids:
        if uid not in index or state == 'complete' or index[uid] == 'unknown':
            index[uid] = state


def measure(items, profiles, rules):
    ledger = defaultdict(set)
    for row in items:
        if row['cat'] in METHODS:
            for folder in R.sources(row):
                ledger[folder.lower()].add(METHODS[row['cat']])
    messages, keys, solves = {}, {}, {}
    audit, held, review = {}, Counter(), defaultdict(list)
    for row in items:
        fid = R.folio(row)
        if fid in R.FOLIOS and row['cat'] in R.CATEGORIES:
            uid = 'ljs51corpus/' + fid
            keys[uid] = R.FOLIOS[fid]
            doc = next(d for d in profiles['ljs51corpus']['documents'] if d['id'] == fid)
            if doc.get('read') in READ:
                messages[uid] = READ[doc['read']]
    if rules.keys() - ledger.keys():
        raise ValueError(f'Unlinked progress rules: {rules.keys() - ledger.keys()}')
    for name in sorted(ledger):
        if name not in profiles:
            held['missing profile'] += 1
            continue
        p = profiles[name]
        o = p['outcome']
        rule = rules.get(name, {})
        docs = p['documents']
        ids = {d['id'] for d in docs}
        aliases = rule.get('messages', {})
        if len(ids) != len(docs) or aliases.keys() - ids:
            raise ValueError(f'Check document IDs in {name}')
        splits = rule.get('items', {})
        if (splits.keys() - ids - {'@companion'}) or splits.keys() & aliases.keys():
            raise ValueError(f'Check split document assignments in {name}')
        methods = {part['method'] for part in o.get('parts', [])} | {o.get('method')}
        if rule.get('allow_method_mismatch') and methods & M.KEY_RECOVERED and ledger[name] & M.KEY_RECOVERED:
            methods |= ledger[name]
        mixed = M.DECIPH in methods or M.NA in methods or M.NOT in methods
        entry = audit[name] = dict(messages={}, keys=[], solutions=[])
        if (o.get('class') in READ or splits) and methods & ledger[name]:
            for doc, parts in splits.items():
                if not parts or any(not uid or state not in READ.values() for uid, state in parts.items()):
                    raise ValueError(f'Invalid message breakdown in {name}/{doc}')
                entry['messages'][doc] = list(parts)
                for uid, state in parts.items():
                    record(messages, [uid], state)
            for d in docs:
                doc = d['id']
                # Outside a successful profile, only explicitly reviewed messages qualify.
                if doc in splits or o.get('class') not in READ:
                    continue
                state = extent(p, d)
                if not state:
                    held['unread, missing or conflicting extent'] += 1
                    continue
                if mixed and doc not in aliases:
                    held['mixed methods needing review'] += 1
                    review[name].append(doc)
                    continue
                group = aliases.get(doc, [f'{name}/{doc}'])
                if (not isinstance(group, list) or not all(isinstance(x, str) and x for x in group)
                        or len(group) != len(set(group))):
                    raise ValueError(f'Invalid message IDs in {name}')
                entry['messages'][doc] = group
                record(messages, group, state)
        recovery = methods & ledger[name] & M.KEY_RECOVERED
        key_state = {'recovered': 'complete', 'partial': 'partial'}.get(o.get('key'))
        if not key_state:
            key_state = rule.get('key_state')
        if key_state and key_state not in ('complete', 'partial', 'unknown'):
            raise ValueError(f'Invalid key state for {name}')
        if recovery and key_state:
            entry['keys'] = rule.get('keys', [name])
        elif recovery and o.get('key') != 'none':
            held['unconfirmed key'] += 1
        if recovery and o.get('class') in READ and any(entry['messages'].values()):
            # A ciphertext-only reading is evidence of an independent attack.
            # Other cases require explicit review, including mixed-method profiles.
            default = [name] if methods == {M.CT} else []
            entry['solutions'] = rule.get('solutions', default)
        for field in ('keys', 'solutions'):
            if field in rule and entry[field] != rule[field]:
                raise ValueError(f'Stale {field} override for {name}')
            if not isinstance(entry[field], list) or not all(isinstance(x, str) and x for x in entry[field]):
                raise ValueError(f'Invalid {field} in {name}')
        overrides = rule.get('key_extents', {})
        if overrides.keys() - set(entry['keys']) or any(v not in READ.values() for v in overrides.values()):
            raise ValueError(f'Invalid key extent in {name}')
        for uid in entry['keys']:
            record(keys, [uid], overrides.get(uid, key_state))
        # A split target's class covers all its parts: the extent of its ciphertext-only part can be given apart.
        extents = rule.get('solution_extents', {})
        if extents.keys() - set(entry['solutions']) or any(v not in READ.values() for v in extents.values()):
            raise ValueError(f'Invalid solution extent in {name}')
        for uid in entry['solutions']:
            record(solves, [uid], extents.get(uid, READ[o['class']]))
    indexes = dict(messages=messages, keys=keys, solutions=solves)
    totals = {metric: len(index) for metric, index in indexes.items()}
    breakdown = {}
    for metric, index in indexes.items():
        counts = Counter(index.values())
        breakdown[metric] = {state: counts[state] for state in READ.values()}
        if metric == 'keys' and counts['unknown']:
            breakdown[metric]['unknown'] = counts['unknown']
        if sum(breakdown[metric].values()) != totals[metric]:
            raise ValueError(f'Unclassified {metric}')
    totals.update(breakdown['messages'])  # Keep the original JSON fields for consumers.
    return dict(totals=totals, breakdown=breakdown, keys=keys, solutions=solves, held=dict(held), mixed_review=dict(review), messages=messages, profiles=audit)


def render(items, profiles, open_ciphers):
    rules = json.loads((HERE / '_progress_rules.json').read_text(encoding='utf-8'))
    data = measure(items, profiles, rules)
    rows = R.reconcile(items, profiles, rules, data)
    R.write_report(rows)
    R.write_messages(data, rules)
    R.write_profiles(data, profiles, rules)
    bridge = C.bridge(items, data)
    data['ciphertext_only'] = bridge
    data['recovery_rows'] = dict(Counter(row['status'] for row in rows))
    (HERE / 'progress.json').write_text(json.dumps(data, ensure_ascii=False, sort_keys=True,
        separators=(',', ':')) + '\n', encoding='utf-8', newline='\n')
    t = data['totals']
    labels = dict(messages='messages deciphered', keys='distinct keys recovered',
                  solutions='cases solved from ciphertext alone')
    # "full" and "part" speak of the text; "whole" and "partial" of the key (issue #5566)
    words = dict(messages=('read in full', 'read in part'), keys=('whole keys', 'partial keys'),
                 solutions=('read in full', 'read in part'))
    cards, summaries = [], []
    for metric, label in labels.items():
        counts = data['breakdown'][metric]
        total = t[metric]
        full, partial = counts['complete'], counts['partial']
        split = f'{full:,} {words[metric][0]} · {partial:,} {words[metric][1]}'
        if counts.get('unknown'):
            split += f" · {counts['unknown']} unclassified"
        cards.append(f'<a href="#scoreboard"><b>≈{total:,}</b> {label}<small>{split}</small></a>')
        summaries.append(f'<h3>About {total:,} {label}</h3>'
                         f'<meter min="0" max="{max(1, total)}" value="{full}" '
                         f'aria-label="{label}: share of {words[metric][0]}"></meter><p>{split}</p>')
        if metric == 'solutions':
            summaries.append(
                '<p>A solve counts when someone recovers a key from the encrypted text alone '
                'and reads at least part of a message with it. Read in full and read in part '
                'describe how much of the text was read, not how much of the key was found.</p>'
                f'<p>{C.bridge_text(bridge)}</p>')
    hero = f'''<p class="herostats">
{''.join(cards)}
<a href="catalogue.html"><b>{open_ciphers:,}</b> open ciphers<small>Find a cipher to try &rarr;</small></a>
</p>'''
    details = f'''<div class="progress-summary">
{''.join(summaries)}
<details><summary>How we count and why some totals are estimates</summary>
<p>We count letters and telegrams separately where the records identify them. We include messages read with known keys. We leave out transcriptions of earlier solutions. We merge copies and pages of the same message and exclude mechanical decodes with no readable text. Some collections have only a group score or unclear message boundaries, so the count and breakdown are estimates. <a href="message-audit.csv">Review individual messages (CSV)</a> or <a href="profile-audit.csv">trace all {len(data["profiles"]):,} profiles and exclusions (CSV)</a>.</p>
<p><strong>Keys.</strong> We count a reused key once. If a message uses two separately recovered keys, we count both. We assume one key per case unless the records show otherwise. A whole key replaces a partial one. Unclassified keys have evidence of recovery but no reliable extent. We include credited contributors. <a href="recovery-audit.csv">Trace all {len(rows):,} ledger entries (CSV)</a>.</p>
<p><strong>Cases solved from ciphertext alone</strong> (ciphertext-only solves). We usually count one solve per case. When a case mixes methods, we count it only after a review, and only if the key itself came from the ciphertext. A fresh solve of a previously deciphered message counts if it starts from the ciphertext alone.</p>
<p>The three totals overlap. For example, the eight Sarzana letters count as eight partial readings, one whole key and one case solved from ciphertext alone, read in part.</p>
<p><a href="progress.json">Download the counts and source IDs (JSON)</a> · <a href="https://github.com/dbourdeau/cyphersolver/blob/main/PROGRESS.md">Counting rules</a></p>
</details></div>'''
    return hero, details
