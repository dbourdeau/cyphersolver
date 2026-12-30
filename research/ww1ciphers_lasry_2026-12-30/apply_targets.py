"""For each target that holds messages of George Lasry's list: copy his readings of those messages into
targets/<t>/ww1ciphers_lasry.md (at his request), credit him, and note it in NOTES.md and profile.json.
Part 9 single-message SWET targets and swet1921no560 are handled by apply_part9_credits.py (credit only)."""
import json, re, collections
from common import ROOT, HERE, load, save, add_credit, add_step, append_notes, EMAIL

CREDIT_ONLY = {'swet1921latin_apr26', 'swet1921no184', 'swet1921no315', 'swet1921no422', 'swet1921no725',
               'swet1921no400', 'swet1921no560'}
recs = json.loads((HERE / 'assigned.json').read_text(encoding='utf8'))
by = collections.OrderedDict()
for x in recs:
    if x['target'] and x['target'] not in CREDIT_ONLY:
        if x['target'] == 'kodst1920':
            continue                      # sheets 6732 Paris/Rome/Washington are not documents of the target: kodst1920_6732_sheets.md
        if x['target'] == 'swet1921' and x['part'] == 9:
            continue                      # credit-order change only, done in apply_part9_credits.py
        by.setdefault(x['target'], []).append(x)


def counts(f):
    for k in ('Code groups read', 'Groups read', 'Groups read site/CS/total (estimate)', 'Counts', 'Code words read', 'Read'):
        if k in f:
            return f'{k}: {f[k]}'
    return ''


def credit_line(f):
    for k in ('Requested credit', 'Requested credit (as on ww1ciphers)', 'Requested credit list', 'ww1ciphers credit', 'Site credit'):
        if k in f:
            return f[k]
    return ''


def is_clear_text(f):
    return bool(re.match(r'(contemporary )?clear text', credit_line(f), re.I))


summary = {}
for t, xs in by.items():
    out = [f'# George Lasry\'s readings on the WWI Cipher Repository: {t}', '',
           f'Copied on 30 December 2026 at George Lasry\'s request, from {EMAIL}. Each reading is his, on',
           'ww1ciphers.com, unless the credit line names someone else; the page link is the authority. Our own',
           'readings, where we have one, stay in their files; this file does not replace them. Counts are his.', '']
    for x in xs:
        out += [f'## {x["title"]}', '', f'- ww1ciphers: {x["ww1"]}']
        if x['section_request']:
            out += [f'- Request ({x["section"]}): ' + ' '.join(x['section_request'].split())]
        out += ['', x['raw'], '']
    (ROOT / 'targets' / t / 'ww1ciphers_lasry.md').write_text('\n'.join(out).rstrip() + '\n', encoding='utf8', newline='\n')

    p = load(t)
    reads = [x for x in xs if not is_clear_text(x['fields'])]
    clear = [x for x in xs if is_clear_text(x['fields'])]
    lab = lambda ys: '; '.join(f'{y["title"]} ({y["ww1"]})' for y in ys)
    if reads:
        add_credit(p, {'who': 'lasry', 'role': 'solution', 'date': '2026-12', 'covers': 'ww1ciphers readings, list of 30 Dec 2026',
                       'source': reads[0]['ww1'],
                       'note': f'Readings on the WWI Cipher Repository (ww1ciphers.com), fuller than ours or where we had none, of {len(reads)} message(s): {lab(reads)}. '
                               f'Copied into ww1ciphers_lasry.md at his request ({EMAIL}); our own readings are not changed by them.'})
    if clear:
        add_credit(p, {'who': 'lasry', 'role': 'pointer', 'date': '2026-12', 'covers': 'contemporary clear texts, list of 30 Dec 2026',
                       'source': clear[0]['ww1'],
                       'note': f'Contemporary clear texts identified for {len(clear)} message(s): {lab(clear)}. In ww1ciphers_lasry.md.'})
    add_step(p, f'{EMAIL}: {len(xs)} message(s) of this target read further (or first) on ww1ciphers.com; his readings and credit lines copied into ww1ciphers_lasry.md and credited.',
             kind='literature search')
    save(t, p)
    lines = []
    for x in xs:
        c = counts(x['fields'])
        lines.append(f'- {x["title"]}: {x["ww1"]}' + (f' ({c})' if c else '') + (f'. Credit asked: {credit_line(x["fields"])}' if credit_line(x['fields']) else ''))
    append_notes(t, '## Readings on ww1ciphers.com, from George Lasry\'s list of 30 December 2026',
                 f'George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings '
                 f'and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts '
                 f'(fraction_read) are of our reading and are not raised by his.\n\n' + '\n'.join(lines))
    summary[t] = len(xs)
print(json.dumps(summary, indent=1))
