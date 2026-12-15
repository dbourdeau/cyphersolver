"""Set 12v.8 and 12v.11 as answered (from an external source) in chains_0006_0029.jsonl and chains_all.json."""
import json
D = 'targets/ljs51corpus/'
SRC = ("not in the manuscript; found 1 Dec 2026 by isomorph search of the poetry corpus (solve_12v/REPORT.md): "
       "Abd al-Samad ibn al-Muadhdhal (d. c. 240/853), two verses, aldiwan.net / poetry.dctabudhabi.ae poem 53826")
NEW = {
 '12v.8': dict(text='تكلفني اذلال نفسي لعزها وهان عليها ان اهان لتكرما', letters=41, words=9, signs=41, div=9,
               fit='fits: 41 signs = 41 letters, 9 groups = 9 words, group lengths equal; one key for 40 of 41 signs (keys_eye/12v.8.json)'),
 '12v.11': dict(text='تقول سل المعروف يحيى ابن اكثم فقلت سليه رب', letters=34, words=9, signs=34, div=9,
               fit='fits: 34 signs = 34 letters, 9 groups = 9 words (two run over a line end); one key, S1 for ت and ث (keys_eye/12v.11.json); the cipher stops at رب, before the repeated يحيى بن أكثما'),
}
def fix(r):
    n = NEW.get(r.get('chain_id'))
    if not n: return r
    r['plaintext'] = {'text': n['text'], 'folio_lines': SRC, 'certainty': 'high (external text, isomorph fit)', 'source': 'external'}
    r['plaintext_letters'] = n['letters']; r['plaintext_words'] = n['words']
    r['signs_total'] = n['signs']; r['dividers_total'] = n['div']
    r['fit_check'] = n['fit']
    r['answered'] = 'yes (by the project, from an external source: the manuscript has no plaintext)'
    r['notes'] = (r.get('notes') or '') + ' Answered 1 Dec 2026 from outside the manuscript: the two verses of Abd al-Samad ibn al-Muadhdhal (solve_12v/REPORT.md).'
    r.setdefault('corrections', []).append({'note': 'answered from an external source (poetry corpus isomorph search); the 13r candidates stay withdrawn', 'source': 'solve_12v/REPORT.md (1 Dec 2026)'})
    return r
p = D + 'chains_0006_0029.jsonl'
out = [json.dumps(fix(json.loads(l)), ensure_ascii=False) for l in open(p, encoding='utf8') if l.strip()]
open(p, 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
p = D + 'chains_all.json'
raw = open(p, encoding='utf8').read()
allr = [fix(r) for r in json.loads(raw)]
json.dump(allr, open(p, 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=0)
print('done')
