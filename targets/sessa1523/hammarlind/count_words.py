#!/usr/bin/env python3
"""Rebuilt word count for R9660 from the consolidated reading posted in dbourdeau/cyphersolver #5901.
Not the original counting script of #5901, which is lost. Deterministic.

How a word is counted
- Source: github/issue_5901_body.md, from the heading "## The letter to Bari" to "## Count".
- A token is a whitespace-separated string of the posted text. Markdown markers ** and * are removed.
- Clear words of the original (in *italics*) are not cipher-derived and are left out.
- The paragraph sign ¶ and tokens made only of punctuation are left out.
- A '?' printed as its own token right after a bold word ("respondido ?") belongs to that word.
- Classes of the remaining (cipher-derived) tokens:
    sure       letters, no '?', no brackets
    doubtful   contains '?'
    partial    contains a bracket and letters outside it, e.g. fue[..], lo[s], [mid]do
    open       a bracketed group name with no letters outside, e.g. [kor], [geg][..]
    gap        [..] alone: unread text, word count unknown
- Denominator A: sure + doubtful + partial + open (gaps not counted as words).
- Denominator B: denominator A + one word for each [..].
- Sure words: class 'sure' only.
- Variant 'corrected': [kor] = menos (comment 8271476998) counts as sure.
- Variant 'strict': also, words whose group value #5901 gives "by sense" (leh = muerte,
  3im = aún, fih = respondi-, sat = determina-) are not sure, even where printed without '?'.
- Rule used for the class: >= 40 % "read in part", >= 75 % "read".
"""
import re, sys, json, collections
sys.path.insert(0, '.')
from words import words

def count(ws):
    return collections.Counter(w['cls'] for w in ws)

def report(title, ws, kor_sure=False, strict_ids=()):
    c = count(ws)
    sure = c['sure']
    if kor_sure:
        sure += sum(1 for w in ws if w['cls']=='open' and w['text'].startswith('[kor]'))
    sure -= sum(1 for w in ws if w['i'] in strict_ids and w['cls']=='sure')
    A = c['sure'] + c['doubt'] + c['partial'] + c['partial_q'] + c['open']
    if kor_sure:
        pass
    B = A + c['gap']
    print(f'{title}')
    print(f'  sure words: {sure}')
    print(f'  doubtful (?): {c["doubt"]}; partial (bracket inside word): {c["partial"]+c["partial_q"]}; open [group]: {c["open"]}; [..] gaps: {c["gap"]}')
    for name, den in (('A, without [..] gaps', A), ('B, each [..] = one word', B)):
        pct = 100*sure/den
        cls = 'read' if pct >= 75 else ('read in part' if pct >= 40 else 'below 40 %')
        print(f'  denominator {name}: {den}; share {sure}/{den} = {pct:.1f} % -> {cls}')
    return sure, A, B

if __name__ == '__main__':
    U = json.load(open('interlinear_units.json'))
    strict_ids = set()
    for u in U:
        if u['sign'] in ('leh','3im','fih','sat'):
            strict_ids.update(u['wids'])
    c = count(words)
    print('Tokens in the posted consolidated text:', len(words))
    print('  clear (italics):', c['clear'], '; paragraph signs:', c['para'], '; punctuation only:', c['punct'], '; separate ? attached to previous word:', c['qmark_attached'])
    print()
    report('1. As posted in #5901', words)
    print()
    report('2. With the correction [kor] = menos (comment 8271476998)', words, kor_sure=True)
    print()
    print('  words tied to values given "by sense" in #5901:', ', '.join(f"{words[i]['text']}" for i in sorted(strict_ids)))
    report('3. Corrected, and sense-only values not counted as sure', words, kor_sure=True, strict_ids=strict_ids)
    print()
    print('Group count for comparison, as posted in #5901: 3,028 of 3,714 groups without "?" (81.5 %); 169 with "?"; 517 open.')
    gc = collections.Counter(u['status'] for u in U)
    tot = sum(v for k,v in gc.items() if k != 'mark')
    print('Group count of the rebuilt interlinear file (cipher groups incl. paragraph signs excluded):', tot)
    for k in sorted(gc): print(f'  {k}: {gc[k]}')
    print(f'  sure groups: {gc["sure"]} of {tot} = {100*gc["sure"]/tot:.1f} %')
