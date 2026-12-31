"""Write README.md: what George Lasry's list of 30 Dec 2026 asked, what was done, and where each message went."""
import json, collections
from common import HERE
a = json.loads((HERE / 'assigned.json').read_text(encoding='utf8'))
cat = {str(e['id']): e for e in json.loads((HERE.parents[1] / 'catalogue.json').read_text(encoding='utf8'))['entries']}
CREDIT_ONLY = {'swet1921latin_apr26', 'swet1921no184', 'swet1921no315', 'swet1921no422', 'swet1921no725', 'swet1921no400', 'swet1921no560'}


def where(x):
    if x['target'] in CREDIT_ONLY or (x['target'] == 'swet1921' and x['part'] == 9):
        return f'credit changed in targets/{x["target"]}/profile.json'
    if x['target'] == 'kodst1920':
        return 'research/ww1ciphers_lasry_2026-12-30/kodst1920_6732_sheets.md (not documents of targets/kodst1920); catalogue 6732 noted in status'
    if x['target']:
        return f'targets/{x["target"]}/ww1ciphers_lasry.md'
    if x['cat']:
        return '; '.join(f'catalogue {c}: ' + ('read elsewhere' if (cat[c].get('outcome') or '').startswith('read elsewhere') else 'noted in status') for c in x['cat'])
    if x['section'] == 'nara_242':
        return 'research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here'
    return 'not in the catalogue or a target: listed here'


c = collections.Counter(where(x).split(':')[0].split('/ww1')[0] if x['target'] else where(x).split(';')[0].split(':')[1].strip() if x['cat'] else where(x) for x in a)
md = ['# George Lasry\'s credit and reading requests, 30 December 2026', '',
      'George Lasry sent `requests.md` by email on 30 December 2026: 409 messages, checked against main, where the credit',
      'here is wrong, where ww1ciphers.com reads at least 20% more groups than this repository, or where this repository has',
      'no reading. Prilep and WAINUT credits stay as they are (his words). Messages after 1922 are left out by him.', '',
      '## What was done', '',
      '- `parse.py` splits the list into `records.json` (one record per message); `assign.py` gives each a target and its',
      '  catalogue ids (`assigned.json`).',
      '- `apply_part9_credits.py`: six single-message SWET targets credit George Lasry as prior solution (his ww1ciphers',
      '  commits of 27 Dec 2026 came before the pull requests here; our times checked with `gh`, his as he gives them, his',
      '  site history being private), first_break set to false, "first-ever" dropped on swet1921no315; swet1921 nos. 198, 379,',
      '  208, 424 and the 17 June repeat: "which came first is not known" replaced by the order; swet1921no560: David',
      '  Oranchak credited as prior solution (partial reading of 21 Dec 2026).',
      '- `apply_targets.py`: every other target named in the list gets `ww1ciphers_lasry.md` (his readings and credit lines,',
      '  copied at his request), a credit in profile.json (solution, or pointer for a contemporary clear text), a NOTES.md',
      '  section and a solution step. Our own fraction_read is left as the measure of our reading.',
      '- `apply_pages.py`: the 13 of those targets with a page get a "Readings on the WWI Cipher Repository" section, with',
      '  links and credit lines only.',
      '- `apply_catalogue.py`: a single-message catalogue entry with no target here becomes "read elsewhere" (not counted)',
      '  with his credit line, in the wording of tools/ww1_sync.py; entries with several messages, or held by a target, keep',
      '  their outcome and get a status sentence (`by_catalogue.md` lists their messages).',
      '- research/hunt_2026-12-22/nara_242/held.json: entries 11, 44 and 52 carry `pairing_corrected` (his pairing with the',
      '  diary text).',
      '- Nothing went to decode_updates/queue.json: no message of the list is a DECODE record.',
      '- [credit_order.md](credit_order.md) (30 Dec 2026, after his note that earlier solutions must be credited as such): the messages of',
      '  the list that one of our targets read first, matched by archive reference and groups. His two 1913 letters',
      '  (CEHM LXVIII-1.2.56.1, 2.75.1) moved from gonzalez1913 to cuatrocienegas1913, where they are read, and his credit',
      '  there, on solnze1921c3 (S13) and on five NARA M316 targets of Brice Dudout is now verification (a later reading).', '',
      '## Count', '', '| Where | Messages |', '| --- | --- |'] + [f'| {k} | {v} |' for k, v in c.most_common()] + [
      '', '## Every message', '', '| Message | ww1ciphers | Recorded |', '| --- | --- | --- |']
md += [f'| {x["title"].replace("|", "/")} | {x["ww1"]} | {where(x)} |' for x in a]
(HERE / 'README.md').write_text('\n'.join(md) + '\n', encoding='utf8', newline='\n')
print(c.most_common())
