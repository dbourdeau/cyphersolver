"""Convert the working readings (readings/working/*/READING_No*.md, frozen and stamped 3 Dec 2026) into reading and
translation files in the Cyphersolver convention (README Conventions, 16 and 19 Nov 2026), mechanically.

    python3 -I scripts/to_cs_reading.py            (run from the target folder; writes readings/No<n>.fr.md and .en.md)

Rules, applied in this order to the French text (section "1. French text") and to the English (section "2."):
  R1  `[s334R]` page labels               -> [scan 334 right] / [scan 335 left]   (a marker, not a word)
  R2  <word?|code>, <word??|code>          -> [?word]   a reader's guess: a hole (one per word it covers)
  R3  [sic], [sens: x], [sense: x]         -> HTML comment (editorial, not text)
  R4  [--]                                 -> removed: a dash written in the line, not a cipher group (decoder note N1)
  R5  {...} clear text not transcribed     -> HTML comment (the clear words are not cipher words)
  R6  «x» (+ ‡ or °)                       -> [?x]      a key value kept as it stands because it gives no word: a hole
  R7  a word carrying ° (T value) or ‡     -> [?word]   T is the project's grade M (uncertain): a hole (19 Nov 2026 rule)
  R8  everything else unchanged: [code] and [?code] are unvalued or doubtful groups (one hole each); letters or words
      in square brackets (pû[t], [moi]) are supplied by the reader and stay holes; ¶ is a paragraph mark.
Nothing else is edited. The key values in the reading are those of key v6.3 (key/v6_3/key_v6_3.tsv), the key of the
decryption the reader worked from (decryptions/v6_3_frozen/).
"""
import re, glob, os, sys, json

HERE = os.getcwd()
SRC = sorted(glob.glob('readings/working/reading_b*/READING_No*.md'))
OUT = 'readings/'
SIDE = {'L': 'left', 'R': 'right'}

def section(txt, n):
    m = re.search(r'^## %d\. [^\n]*\n(.*?)(?=^## \d+\. )' % n, txt, re.S | re.M)
    return m.group(1).strip() if m else None

def wordwrap(m):
    tok = m.group(0)
    lead = re.match(r'^[(«"“\'¶]*', tok).group(0)
    trail = re.search(r'[.,;:!?)»"”]*$', tok[len(lead):]).group(0)
    core = tok[len(lead):len(tok) - len(trail)] if trail else tok[len(lead):]
    core = core.replace('°', '').replace('‡', '').replace('[', '').replace(']', '').replace('?', '')
    if not re.search(r'[^\W\d_]', core):
        return lead + '[?]' + trail
    return lead + '[?' + core + ']' + trail

def convert(t, stats):
    t = re.sub(r'`\[s(\d+)([LR])\]`', lambda m: '[scan %s %s]' % (m.group(1), SIDE[m.group(2)]), t)            # R1
    n2 = len(re.findall(r'<[^<>|]*?\?+\|[^<>]*>', t)); stats['guess_tags'] += n2
    t = re.sub(r'<([^<>|]*?)\?+\|[^<>]*>', lambda m: '[?' + m.group(1).strip().strip('-').replace('-', '') + ']', t)  # R2
    t = re.sub(r'\[(sic|sens?e?:[^\]]*)\]', lambda m: '<!-- %s -->' % m.group(1), t, flags=re.I)                  # R3
    stats['dash_groups_removed'] += t.count('[--]'); t = t.replace('[--]', ' ')                                 # R4
    t = re.sub(r'\{[^{}]*\}', '<!-- clear text in the original, not transcribed -->', t)                       # R5
    stats['kept_values'] += len(re.findall(r'«[^«»]*»', t))
    t = re.sub(r'«([^«»]*)»[‡°]*', lambda m: '[?' + m.group(1).replace('-', ' ').strip() + ']', t)              # R6
    stats['T_or_flag_words'] += len(re.findall(r'[^\s<>]*[°‡][^\s<>]*', t))
    t = re.sub(r'[^\s<>]*[°‡][^\s<>]*', wordwrap, t)                                                           # R7
    t = t.replace(' ¶ ', '\n\n¶ ')
    return t

def main():
    index = []
    for f in SRC:
        txt = open(f, encoding='utf8').read()
        no = os.path.basename(f)[len('READING_No'):-3]
        title = txt.split('\n', 1)[0].lstrip('# ').strip()
        fr, en = section(txt, 1), section(txt, 2)
        assert fr and en, f
        en = '\n'.join(l for l in en.split('\n') if not l.startswith('Same gaps'))
        st = {'guess_tags': 0, 'dash_groups_removed': 0, 'kept_values': 0, 'T_or_flag_words': 0}
        frc = convert(fr, st)
        ste = {'guess_tags': 0, 'dash_groups_removed': 0, 'kept_values': 0, 'T_or_flag_words': 0}
        enc = convert(en, ste)
        src = os.path.relpath(f)
        head = ('# %s\n\nReading in French, made from the unedited decryption with key v6.3 (`decryptions/v6_3_frozen/`). '
                'Converted mechanically from `%s` by `scripts/to_cs_reading.py` (rules R1-R8 in its head). Made by AI agents; '
                'no person has checked it against the images.\n\nMarks: `[?word]` a hole (a reader\'s guess, a T value, a value that '
                'gives no word, or a word carrying one of these); `[1234]` and `[?1234]` an unvalued or doubtful code group, one hole '
                'each; letters or words in square brackets were supplied by the reader and are holes; `[scan 334 right]` is a page '
                'marker. Opening and closing groups that have no place in the sentence stand as unvalued groups and are counted as '
                'holes (conservative). Spelling follows the key (étoit, tems, connoissance); accents and capitals on names are '
                'editorial and not marked.\n\n## Reading\n\n') % (title, src)
        open(OUT + 'No%s.fr.md' % no, 'w', encoding='utf8').write(head + frc + '\n')
        heade = ('# %s: English translation\n\nTranslation of `readings/No%s.fr.md`, with its holes: guesses `[?word]` (the English '
                 'word for the guess), unvalued groups `[1234]`, supplied words in square brackets. Words resting on a T value are '
                 'marked in the French only (the working file did not repeat that mark in the English); the French file is the '
                 'one measured. Converted from `%s` by `scripts/to_cs_reading.py`. Made by AI agents; not checked by a person.\n\n'
                 '## Translation\n\n') % (title, no, src)
        open(OUT + 'No%s.en.md' % no, 'w', encoding='utf8').write(heade + enc + '\n')
        index.append({'no': no, 'title': title, 'source': src, **st})
    json.dump(index, open(OUT + 'conversion_counts.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(index), 'readings converted')

if __name__ == '__main__':
    main()
