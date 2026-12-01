"""python targets/ljs51corpus/signs_story.py: write docs/ljs51-signs/story.html: a reading of the LJS 51 signs, every sign image a link into index.html#<cipher>/<label>."""
import html, sys, json, collections
from pathlib import Path
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
from signs_story_tiles import cat, tile, letter, top, by_letter, TR, D

PX = 64


def g(c, lab, cap=None, which=0):
    t = tile(c, lab, which)
    if not t:
        raise SystemExit(f'no tile {c} {lab}')
    img, n, count = t
    let = letter(c, lab)
    cap = cap if cap is not None else f'{c} · {lab}'
    title = f'Cipher {c}, sign {lab}' + (f' = {let}' if let else '') + f', {count}× in the cipher. Open its row in the sign list.'
    pos = f'{-(n % 16) * PX}px {-(n // 16) * PX}px'
    return (f'<a class="g" href="index.html#{html.escape(c)}/{html.escape(lab)}" title="{html.escape(title)}">'
            f'<i style="background-image:url(../ljs51-book/glyphs/{img}.jpg);background-position:{pos}"></i>'
            f'<b lang="ar">{let or "&nbsp;"}</b><small>{html.escape(cap)}</small></a>')


def strip(items):
    return '<div class="strip">' + ''.join(items) + '</div>'


def alphabet(c, n=40, cap=lambda c, l: l):
    return strip(g(c, l, cap(c, l)) for l in top(c, n))


def by(c, name):
    return by_letter(c, TR[name])


# verified by eye on the tiles (check1.png): these are the 8s, Ts and Hs; others the descriptions named are other shapes
EIGHT = [('77v.9', 'alif'), ('88r.12', "ha'"), ('89r.4', "'ayn"), ('95v.10', 'alif'), ('98r.2', 'nun'), ('101v.2', "ra'"),
         ('102r.12', 'qaf'), ('103v.11', "ha'"), ('105r.1', 'alif'), ('105r.11', 'sad')]
TEE = [('78r.12', 'ta'), ('83v.12', 'ra'), ('86r.4', "ra'"), ('89v.4', 'mim'), ('103v.2', "ra'"), ('103v.11', 'shin'),
       ('105r.1', 'nun'), ('106r.11', "fa'"), ('91v.10', 'alif')]
AITCH = [('72v.9', 'alif'), ('95r.10', 'alif'), ('83v.12', 'dal'), ('88r.12', 'lam'), ('89r.4', 'sin'), ('99v.13', 'sin'),
         ('90v.12', "fa'"), ('103v.11', "ya'"), ('104v.2', "ra'")]


def same(lst):
    return strip(g(c, by(c, l), c) for c, l in lst)


def nletters(lst):
    return len({letter(c, by(c, l)) for c, l in lst})


# 80r.9 and 81r.5: one shape, two values (pairs matched by eye on check2.png)
PAIRS = [('S8', 'S11'), ('S7', 'S2'), ('S15', 'S9'), ('S9', 'S8')]

# 20r.8 and 47r.1 are the two halves of one cipher kept as two entries of the sign list (shapes/features.py): pooled for
# every count of ciphers and signs on this page
sys.path.insert(0, str(Path(__file__).parent / 'shapes'))
from features import CIPHER_ALIAS, LABEL_ALIAS
pooled = collections.defaultdict(lambda: collections.defaultdict(list))
for c0, labs0 in cat['chains'].items():
    for l0, inst in labs0.items():
        pooled[CIPHER_ALIAS.get(c0, c0)][LABEL_ALIAS.get((c0, l0), l0)] += inst
labels = sum(len(v) for v in pooled.values())
occ = sum(len(x) for v in pooled.values() for x in v.values())
sizes = sorted(len(v) for v in pooled.values())
NCIPH = len(pooled)


def lead(labs):
    l0 = max(labs, key=lambda l: len(labs[l]))
    lt = collections.Counter(x[3] for x in labs[l0] if x[3])
    return lt.most_common(1)[0][0] if lt else ''


_lead = [lead(v) for v in pooled.values()]
ALIF = (sum(x == 'ا' for x in _lead), sum(1 for x in _lead if x))
RASM = [set('بتثني'), set('جحخ'), set('دذ'), set('رز'), set('سش'), set('صض'), set('طظ'), set('عغ'), set('فق')]
_dot = [(c, l) for c, v in pooled.items() for l, inst in v.items()
        if any(len({x[3] for x in inst if x[3]} & r) >= 2 for r in RASM)]
DOTS = (len(_dot), len({c for c, _ in _dot}))
FAM = json.loads((D / 'ljs51-book/families.json').read_text(encoding='utf-8'))['families']
FAMS = (len(FAM), sum(len(v) == 1 for v in FAM.values()))
TOT19 = sum(len(v) for v in pooled['19r.7'].values())
L49 = len(pooled['4r.9'])
import numpy as np
_used = [(len(v), len({x[3] for i in v.values() for x in i if x[3]})) for v in pooled.values()]
_used = [(n, u) for n, u in _used if u]

parts = []
A = parts.append
A(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The signs of LJS 51: how they are used, how they are shared · Penn LJS 51</title>
<meta name="description" content="A reading of the {len(cat['chains'])} cipher alphabets of Penn LJS 51: how a sign is used, which shapes are shared, and the strangest signs in the book. Every sign links to its row in the full sign list.">
<link rel="stylesheet" href="../ljs51-keys/keys.css">
<link rel="stylesheet" href="story.css">
</head>
<body><a class="skip" href="#main" onclick="document.getElementById('main').focus();return false">Skip to the story</a>
<header><div class="wrap"><a href="index.html">← All cipher signs, grouped</a> · <a href="../ljs51corpus.html">Ibn al-Durayhim’s Cipher Casebook (Penn LJS 51)</a>
<h1>A book of invented alphabets</h1>
<p>{NCIPH} ciphers, {labels:,} different signs and {occ:,} places where they occur, cut from the pages of Penn LJS 51. This page tells how the signs are used, which of them are shared, and which are the strangest. Every sign below is the sign itself, cut from the manuscript: click it to open its row in the <a href="index.html">full sign list</a>, where every occurrence is shown and each links to the page in the 3D book.</p></div></header>
<main id="main" tabindex="-1" class="wrap story">

<section><h2>How a sign is used: 4r.9</h2>
<p>Start with a short one. Cipher 4r.9 is a single verse in signs like a triangle, a U, a ring, a caret, a hook like the numeral ٢ and a little zigzag. The compiler’s answer is a line of love poetry:</p>
<blockquote lang="ar" dir="rtl">قالت وما حب الديار شغفن قلبي ولكن حب من سكن الديارا</blockquote>
<p class="tr">“She said: it is not love of the dwellings that has taken my heart, but love of the one who lived in them.”</p>
<p>Each sign is one Arabic letter, written in the order of the words, right to left. The triangle is <span lang="ar">ح</span> and the U is <span lang="ar">ب</span>: together they spell <i>ḥubb</i>, love. Here is the whole alphabet of the cipher, most frequent sign first:</p>
{alphabet('4r.9')}
<p>Every cipher in the book works this way: an enciphered poem, riddle or piece of rhymed prose, and, for all but a handful, the compiler’s answer in plain script, usually next to it, sometimes with small red letters over the signs.</p></section>

<section><h2>Rules that hold across the book</h2>
<h3>The alphabets are small</h3>
<p>An alphabet has between {sizes[0]} and {sizes[-1]} signs, {sizes[len(sizes)//2]} in the middle of the range, against 28 letters in Arabic. Mostly this is because a short text does not use every letter: across the {len(_used)} lettered ciphers an alphabet has on average {np.mean([n - u for n, u in _used]):.1f} more signs than its text uses different letters, and the verse of 4r.9 uses 17 different letters for an alphabet of {L49} signs. But a few signs also stand for the bare shape of a letter rather than the letter, serving two letters that differ only by their dots, as in everyday handwriting: d and dh, ʿayn and ghayn, f and q. In the reviewed sign list {DOTS[0]} signs in {DOTS[1]} ciphers do this. The reader puts the dots back.</p>
{strip([g('3r.7', 'S10'), g('7r.5', 'S5'), g('81r.5', 'S20')])}
<h3>The word divider changes through the book</h3>
<p>Words are separated by a mark that is not a letter. In the transcribers’ descriptions it is a dotted alif on ff. 1–12 (27 ciphers), a stem with dots from f. 14 to f. 95 (73), and a stroke with three dots above from f. 37 to the end (51). Where the styles overlap there may be different hands or periods: the divider is a clue for dating the blocks.</p>
<h3>The commonest sign is alif, and it gives the cipher away</h3>
<p>Alif is the commonest letter in Arabic, and in {ALIF[0]} of the {ALIF[1]} lettered ciphers its sign is the one that occurs most. In 19r.7 it occurs {len(pooled['19r.7']['Et'])} times in the {TOT19} signs of the list:</p>
{strip([g('19r.7', l) for l in top('19r.7', 6)])}
</section>

<section><h2>How signs are shared, or mostly not</h2>
<p>Whole alphabets are almost never shared. Grouped by how alike their alphabets are, the ciphers fall into {FAMS[0]} families, and {FAMS[1]} of those families have a single member: nearly every cipher has an alphabet of its own. What the compiler reused was a stock of <em>shapes</em>, given a new letter each time. <a href="shapes.html">The signs grouped by shape</a> follows every shape across the book.</p>
<h3>The figure 8 means {nletters(EIGHT)} different letters</h3>
{same(EIGHT)}
<h3>The T means {nletters(TEE)} different letters (the last one stands on its head)</h3>
{same(TEE)}
<h3>The H means {nletters(AITCH)} different letters</h3>
{same(AITCH)}
<h3>The stick figure: b in one cipher, m in another</h3>
{strip([g('19r.7', 'X'), g('47r.1', 'X')])}
<h3>The real families</h3>
<p>The few alphabets that are used more than once show the compiler at work. 100r.8, 100v.6 and 101r.2 share one rounded alphabet: the caret is alif and the 4 is lam in all three.</p>
{strip([g('100r.8', 'S2', '100r.8'), g('100v.6', 'S2', '100v.6'), g('101r.2', 'S2', '101r.2'), g('100r.8', 'S13', '100r.8'), g('100v.6', 'S3', '100v.6'), g('101r.2', 'S14', '101r.2')])}
<p>80r.9 and 81r.5 share their shapes, but on 81r.5 the compiler notes <i>“I changed the letters”</i>: the same signs with a new key. Each pair below is one shape, first in 80r.9, then in 81r.5:</p>
<div class="strip pairs">{''.join('<span class="pair">' + g('80r.9', a, '80r.9') + g('81r.5', b, '81r.5') + '</span>' for a, b in PAIRS)}</div>
<p>One cipher was cut in two by the binding. 20r.8 and 47r.1 are the two halves of a single cipher, the verses of a riddle, separated when a quire was bound out of order: {sum(len(v) for v in pooled['20r.8+47r.1'].values())} signs in the list, the longest cipher in the book, with a stick figure for m, a ringed 5 for alif and a 3 for lam. The same misbinding split another one: the cipher that starts on 48r, in signs of the same family, ends on 21r.</p>
{alphabet('20r.8+47r.1', 16)}
</section>

<section><h2>The strangest signs</h2>
<h3>1. The tree script (f. 63v)</h3>
<p>Each sign is a small tree, a stem with pairs of branches. The number of branches on the right picks a word of the <i>abjad</i> mnemonic (<span lang="ar">ابجد هوز حطي كلمن سعفص قرشت ثخذ ضظغ</span>), and the number on the left picks the letter’s place in that word. 78 of the 79 trees fit the rule; the one that does not is torn. The last leaf of Gotha A 2758 (f. 120v) has trees that appear to follow the same rule (one reader’s count, not yet reviewed). The most beautiful system in the book carries a bawdy couplet. The same couplet is also enciphered in letter-like signs on the same page (63v.1).</p>
{strip(g('63v.trees', l, l.replace('tree ', 'tree ')) for l in top('63v.trees', 22))}
<h3>2. Seven pens (80r.9)</h3>
<p>The heading says the signs are taken from seven scripts, and the poem is a pun on their names, used as ordinary words in a prayer for pardon: <i>ghubār, riqāʿ, muḥaqqaq, naskh, tawqīʿ, rayḥānī, thuluth</i>. “The dust of my sins in the scrolls is verified by the copying of noble, upright scribes; and the signature of my fragrant hope for pardon from your court in the third of the night …”</p>
{alphabet('80r.9', 18)}
<h3>3. An alphabet poem in Latin- and Greek-like letters (78r.12)</h3>
<p>X is y, 1 is alif, and a heart is mīm. The poem’s words begin with the letters of the alphabet in order (<span lang="ar">اي بدر تم ثقه جودر حوى خدري دع ذكر …</span>), so the plaintext is itself a puzzle.</p>
{alphabet('78r.12', 18)}
<h3>4. Disguised as Latin capitals, or as Hebrew</h3>
<p>83v.12 and 106r.11 are written in shapes like A, N, K, B, M, I, Z, written right to left; 79v.1 and 83r.13 in shapes like square Hebrew letters.</p>
{alphabet('83v.12', 14, lambda c, l: c + ' · ' + l)}
{alphabet('106r.11', 12, lambda c, l: c + ' · ' + l)}
{alphabet('79v.1', 14, lambda c, l: c + ' · ' + l)}
<h3>5. Scissors</h3>
<p>Two crossed loops. In 58r.11 they are h, in a poem that plays on <i>wathabātihi</i> and <i>wa-thabātihi</i>, “his leaps” and “his firmness”. In 85r.5 they are s, in the line <span lang="ar">ما ركب الذل في طباعي</span>, “humiliation was never built into my nature”.</p>
{strip([g('58r.11', 'S8'), g('85r.5', 'S14')])}
<h3>6. Balances, flags and shields (85v.8)</h3>
<p>A balance or trident is ʿayn, a flag is ṣād, a triangle on a bar is tāʾ.</p>
{alphabet('85v.8', 16)}
<h3>7. The stick men and hourglasses (19r.7)</h3>
<p>163 signs of stick figures, stacked diamonds and hourglasses carry a riddle on a beloved who “called half his name”.</p>
{alphabet('19r.7', 18)}
<h3>8. The one that still resists (1r.2)</h3>
<p>On the damaged first page, a cipher of hooks and arches with an alphabet of {len(cat['chains']['1r.2'])} signs, the largest in the book, still has no answer: its plaintext is lost to the damage of the first leaf and the red gloss is too faint to read.</p>
{alphabet('1r.2', 18)}
</section>

<section><h2>The story underneath</h2>
<p>Read together, the signs look less like a code book than a workbook: one person showing, over and over, that any shape can be any letter. Numerals, Greek, Hebrew, hearts, trees, scissors. Each new puzzle gets a fresh alphabet built from a shared stock of shapes, the answer is always given, and now and then the trick is named: “I changed the letters”, “seven pens”, the tree rule.</p></section>

<section class="about"><h2>About this page</h2>
<p>The sign images are tiles from the reviewed sign list (<a href="index.html">All cipher signs, grouped</a>); each shows the first occurrence of its sign, with the letter the key gives it. The counts of ciphers, signs and occurrences are taken from that list, with one change: the list keeps 20r.8 and 47r.1, the two halves of one cipher, as two entries, and they are counted here as one cipher, their matching signs as one sign. The divider styles and the shape names come from the transcription records of the ciphers; the shapes shown under “shared” were checked by eye on the tiles, and shapes the records name that turned out to be other shapes were left out. The families are the similarity groups of the 3D book’s viewer.</p></section>
</main>
<footer class="wrap">Manuscript images: University of Pennsylvania, Kislak Center, LJS 51, via <a href="https://openn.library.upenn.edu/Data/0001/html/ljs51.html">OPenn</a>. See also the <a href="index.html">full sign list</a>, <a href="shapes.html">the signs grouped by shape</a>, the <a href="../ljs51-keys/index.html">visual keys by folio</a> and the <a href="../ljs51-book/index.html">3D book</a>.</footer>
</body></html>
''')
(D / 'ljs51-signs/story.html').write_text(''.join(parts), encoding='utf-8')
print('ok', labels, occ, sizes[0], sizes[-1], sizes[len(sizes) // 2], nletters(EIGHT), nletters(TEE), nletters(AITCH))
