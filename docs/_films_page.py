"""Films: one list, two places.

FILMS below is the only list of the site's films. The build (_build_site.py) calls build_html(), which
  - writes films.html: every film with its own player, length, summary, write-up links and credits;
  - rewrites the poster shelf on index.html, between <!-- films:start --> and <!-- films:end -->: one small
    card per film (FILMS order) and a last card to films.html. The row scrolls sideways, so it keeps one height
    however many films there are;
  - makes each card's thumbnail, thumbs/film_<id>-480.webp, from the film's poster when it is missing.
On the home page a card opens the player dialog with the same data-film id (home.js); a card with no dialog is a
plain link to films.html#<id>. To add a film: put the .mp4 (and .vtt, poster) in docs/, add an entry here, and
add its dialog to index.html only if it should play in place on the home page. A YouTube video takes `youtube=<id>`
in place of src, vtt and poster: the build writes its dialog itself, the thumbnail comes from YouTube, and the player
loads only when the card is opened (home.js). `added` is the day the film's
.mp4 first landed in the repository: films.html tells search engines each film's upload date from it
(structured_data() in _build_site.py), and a film without it is left out of that record.
"""
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent

FILMS = [
    dict(id='brut', youtube='0smPXTeLBYc', card='Brut interview', secs=1667,
         title='Zodiac Killer, “Napoleon”, Enigma… Is AI cracking thousands of secret messages?',
         about='Brut’s video report on the use of AI to decipher secret messages: what has been read, what is doubtful '
               'and where the risks lie. Made in French, with English captions and an English dub: if you hear French, choose Settings, Audio track, English.',
         links=[('https://www.youtube.com/watch?v=0smPXTeLBYc&hl=en', 'Watch on YouTube')],
         credit='Video: Brut, 13 December 2026, played from YouTube.'),
    dict(id='ljs51casebook', card='Can you read a tree?', title='Can you read a tree? Ibn al-Durayhim’s Cipher Casebook (Penn LJS 51)',
         src='ljs51casebook.mp4?v=6', vtt='ljs51casebook.vtt?v=6', poster='ljs51casebook-poster.jpg', secs=293, added='2026-12-28',
         about='Learn to read the tree script of f. 63v by counting branches, then see why the book it comes from matters: a medieval casebook of more than '
               'two hundred ciphers, very probably by Ibn al-Durayhim. Seven of them were left without a full answer. The film follows how '
               'six were read, by verse search, a misbound leaf, two dots and a computer, and stops at the 36 signs still unread.',
         links=[('ljs51corpus.html', 'Ibn al-Durayhim’s Cipher Casebook (Penn LJS 51)'), ('ljs51-cipher-98v-10.html', 'The old fur'), ('ljs51-cipher-1r-2.html', 'The last one')],
         credit='Manuscript images: University of Pennsylvania Libraries, Kislak Center, LJS 51, via OPenn (public domain). '
                'Readings made with AI (Claude, Anthropic); checked, corrected or solved in part by Brice Dudout, Cameron Wendt and '
                'Alan Elbaum. Room: 3D model of the Sultan Hasan complex, Cairo, after Pascal Coste (1818–26). Synthetic voice: Kokoro. Original score.'),
    dict(id='siena1496', card='The Emperor’s cipher', title='The Emperor’s Cipher: Maximilian I to Siena, 1496',
         src='siena1496.mp4?v=1', vtt='siena1496.vtt?v=1', poster='siena1496_poster.jpg', secs=190, added='2026-11-25',
         about='Maximilian I, camped at Pisa in November 1496, puts his terms to Siena in a cipher of sixty invented signs. The key was '
               'recovered from the cipher alone twice, a month apart, by this project and by George Lasry with Claude; the film shows '
               'both routes on one word, compares the two keys sign by sign, and reads the terms.',
         links=[('siena18.html', 'The write-up')],
         credit='Reading: George Lasry, with Claude. Manuscript: Archivio di Stato di Siena, via DECODE. Portrait: Dürer, public domain. '
                'Synthetic narration (Kokoro); score synthesised.'),
    dict(id='codebooks1787', card='Jefferson’s lost codebooks', title='The Lost Codebooks: Jefferson’s Code No. 11 and No. 16',
         src='codebooks1787.mp4?v=1', vtt='codebooks1787.vtt?v=1', poster='codebooks1787_poster.jpg', secs=203, added='2026-11-25',
         about='No codebook survives for two of Jefferson’s diplomatic codes. Starting from Thomas Barclay’s arrest at Bordeaux in '
               '1787, the film rebuilds them from the meanings written over the numbers, tests the editors’ guess “sea”, finds '
               'Pinckney’s London code of 1793 at Tunis in 1801, and reads a passage of 1807 that no one had decoded.',
         links=[('jefferson1787.html', 'Code No. 11'), ('pinckney1793.html', 'Code No. 16')],
         credit='Code No. 16 key: Andrew Beling. Images: Library of Congress; US National Archives; portraits from Wikimedia Commons, '
                'public domain. Synthetic narration (Kokoro); score synthesised.'),
    dict(id='burr', card='Burr’s secret letters', title='Aaron Burr’s two ciphers, 1804 and 1808',
         src='burr1804.mp4?v=2', vtt='burr1804.vtt?v=2', poster='burr1804_poster.jpg', secs=215, added='2026-11-24',
         about='The Burr–Hamilton duel in cut paper, then Burr’s cipher letter to Joseph Alston a week later, deciphered sign by '
               'sign: whether to stand trial or go to Europe. Then Baltimore in 1808, where Burr in hiding writes to his daughter '
               'Theodosia in a six-alphabet number cipher, and sails for England.',
         links=[('burr1804.html', 'The 1804 letter'), ('burr1808.html', 'The 1808 letters')],
         credit='Letters: Gilder Lehrman Institute of American History, GLC01523, via the Hamilton Education Program. Portraits: '
                'Vanderlyn, Trumbull, Wikimedia Commons, public domain. Synthetic voices (Kokoro); score synthesised.'),
    dict(id='qabaqibi1350', card='A Mamluk love poem', title='A Mamluk cipher poem deciphered, step by step',
         src='qabaqibi1350.mp4?v=1', vtt='qabaqibi1350.vtt?v=1', poster='qabaqibi1350_poster.jpg', secs=195, added='2026-11-24',
         about='Ibn al-Qabāqibī’s cipher verses in a Mamluk secretary’s book (Penn LJS 51, f. 106v): transcribed sign by sign, '
               'deciphered from five red letters, a repeated word and the metre, corrected by Alan Elbaum, and read aloud in '
               'Arabic and in English.',
         links=[('qaysarani1350.html', 'The write-up')],
         credit='Images: University of Pennsylvania, Kislak Center, via OPenn (public domain). Synthetic voices (Kokoro, Piper); '
                'score synthesised.'),
    dict(id='genoa1527', card='A cipher being solved', title='A 1527 cipher letter deciphered, step by step',
         src='genoa1527.mp4', vtt=None, poster='genoa1527_poster.jpg', secs=104, added='2026-11-23',
         about='Lope de Soria’s cipher letter from Genoa, 7 March 1527, transcribed sign by sign and deciphered from its own '
               'patterns, with every stage on the page.',
         links=[('lannoy1527.html', 'The write-up')],
         credit='Synthetic narration (Kokoro); score synthesised.'),
    dict(id='intro', card='Cyphersolver in 45 seconds', title='Cyphersolver in under forty-five seconds',
         src='hero.mp4?v=6', vtt=None, poster='hero_poster.png', secs=41, added='2026-10-27',
         about='What the project does, in a narrated pixel-art film: a real cipher passage, taken from the page to its reading.',
         links=[('writeups.html', 'All write-ups')],
         credit='Narration synthetic; captions in the picture.'),
]


def mmss(s):
    return f'{s // 60}:{s % 60:02d}'


def embed(f, attr='src'):
    """The YouTube player. The dialog on the home page gets data-src, which home.js loads on opening and drops on closing."""
    return (f'<iframe {attr}="https://www.youtube-nocookie.com/embed/{f["youtube"]}?hl=en&cc_lang_pref=en&cc_load_policy=1{"&autoplay=1" if attr == "data-src" else ""}" '
            f'title="{html.escape(f["title"])}" loading="lazy" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>')


def thumb(f):
    if f.get('youtube'):
        return f"https://i.ytimg.com/vi/{f['youtube']}/mqdefault.jpg"
    out = HERE / 'thumbs' / f"film_{f['id']}-480.webp"
    if not out.exists():
        from PIL import Image
        im = Image.open(HERE / f['poster']).convert('RGB')
        im.thumbnail((480, 270))
        out.parent.mkdir(exist_ok=True)
        im.save(out, 'WEBP', quality=78)
    return f"thumbs/{out.name}"


def shelf():
    cards = []
    for f in FILMS:
        cards.append(f'<li><a class="filmcard" href="films.html#{f["id"]}" data-film="{f["id"]}">'
                     f'<span class="fc-img"><img src="{thumb(f)}" width="240" height="135" alt="" loading="lazy" decoding="async">'
                     f'<span class="fc-play" aria-hidden="true"></span><span class="fc-len">{mmss(f["secs"])}</span></span>'
                     f'<span class="fc-t">{html.escape(f["card"])}</span></a></li>')
    cards.append(f'<li><a class="filmcard fc-all" href="films.html"><span class="fc-img"><span class="fc-n">{len(FILMS)}</span>'
                 f'<span class="fc-nl">films</span></span><span class="fc-t">All films &rarr;</span></a></li>')
    dialogs = ''.join(f'<dialog class="filmdlg" data-film="{f["id"]}" aria-label="{html.escape(f["title"])}">\n'
                      f'<button type="button" class="film-x" aria-label="Close the film">Close</button>\n{embed(f, "data-src")}\n'
                      '<p class="yt-hint">Hearing French? In the player, choose Settings, then Audio track, then English.</p>\n</dialog>\n'
                      for f in FILMS if f.get('youtube'))
    return ('<!-- films:start -->\n<nav class="filmshelf" aria-label="Films">\n'
            f'  <h2 id="short-films" class="fs-h">Short films</h2>\n  <ul>{"".join(cards)}</ul>\n</nav>\n'
            f'{dialogs}<!-- films:end -->')


def player(f):
    if f.get('youtube'):
        return embed(f)
    track = (f'<track kind="captions" src="{f["vtt"]}" srclang="en" label="English" default>' if f['vtt'] else '')
    return (f'<video controls playsinline preload="none" poster="{f["poster"]}" aria-label="{html.escape(f["title"])}, {mmss(f["secs"])}">'
            f'<source src="{f["src"]}" type="video/mp4">{track}</video>')


def page(version):
    items = []
    for f in FILMS:
        links = ' &middot; '.join(f'<a href="{h}">{html.escape(t)} &rarr;</a>' for h, t in f['links'])
        # Preserve the existing chapter link when the casebook film title changes.
        heading_id = (' id="can-you-read-a-tree-the-cipher-casebook-"'
                      if f['id'] == 'ljs51casebook' else '')
        items.append(
            f'<article class="film" id="{f["id"]}">\n'
            f'  {player(f)}\n'
            f'  <h2{heading_id}>{html.escape(f["title"])} <span class="fl">{mmss(f["secs"])}</span></h2>\n'
            f'  <p>{html.escape(f["about"])}</p>\n  <p class="flinks">{links}</p>\n'
            f'  <p class="hv-credit">{html.escape(f["credit"])}</p>\n</article>')
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>Films &mdash; {len(FILMS)} short films of ciphers being deciphered</title>\n'
            '<meta name="description" content="Short narrated films of historical ciphers being deciphered on this site, each with its '
            'write-up: the manuscript, every stage of the work and the reading.">\n'
            f'<link rel="stylesheet" href="style.css?v={version}">\n</head>\n<body id="top">\n<!-- site:nav -->\n\n'
            '<section class="hero">\n'
            f'  <p class="kicker">Films &middot; {len(FILMS)}</p>\n'
            '  <h1>The decipherments, on film</h1>\n'
            '  <p class="sub">Short narrated films of ciphers worked on here: the manuscript, each stage of the decipherment and the '
            'reading, with captions. Each film links to its write-up, where the evidence is.</p>\n'
            '  <p class="meta">Daniel Bourdeau</p>\n</section>\n\n<main>\n<div class="filmlist">\n'
            + '\n'.join(items) + '\n</div>\n</main>\n</body>\n</html>\n')


def build_html(version):
    (HERE / 'films.html').write_text(page(version), encoding='utf-8')
    idx = HERE / 'index.html'
    s = idx.read_text(encoding='utf-8')
    a, b = s.find('<!-- films:start -->'), s.find('<!-- films:end -->')
    if a >= 0 and b > a:
        s = s[:a] + shelf() + s[b + len('<!-- films:end -->'):]
        idx.write_text(s, encoding='utf-8')
    return len(FILMS)


if __name__ == '__main__':
    print(build_html('dev'), 'films')
